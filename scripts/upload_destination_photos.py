"""Upload legacy destination photos (data/destinations/legacy-content/files.json) to Shopify Files.

Idempotent: files already present by filename are reused. Polls until every file is READY
and writes data/destinations/legacy-content/files-journal.json. Requires Shopify CLI store auth.
"""
import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / 'data/destinations/legacy-content'
STORE = 'wild-sea-expeditions-fvadj9fv.myshopify.com'
QUERIES = {
    'find': 'query Find($q: String!) { files(first: 100, query: $q) { nodes { id fileStatus ... on MediaImage { image { url } } } } }',
    'create': 'mutation Create($files: [FileCreateInput!]!) { fileCreate(files: $files) { files { id fileStatus } userErrors { field message } } }',
    'status': 'query Status($ids: [ID!]!) { nodes(ids: $ids) { ... on MediaImage { id fileStatus fileErrors { message } image { url } } } }',
}


def execute(name, variables):
    query = DIR / f'{name}.graphql'
    query.write_text(QUERIES[name] + '\n')
    var_file = DIR / f'{name}.variables.json'
    out_file = DIR / f'{name}.response.json'
    var_file.write_text(json.dumps(variables))
    subprocess.run(['bunx', '--bun', '@shopify/cli@latest', 'store', 'execute', '--store', STORE, '--version', '2026-10',
                    '--query-file', str(query), '--variable-file', str(var_file), '--json', '--no-input', '--output-file', str(out_file)] + (['--allow-mutations'] if name == 'create' else []),
                   check=True, capture_output=True)
    data = json.loads(out_file.read_text())
    return data.get('data', data)


files = json.loads((DIR / 'files.json').read_text())


def filename(planned):
    """Shopify requires the filename extension to match the source; keep the source extension (case included)."""
    path = files[planned]['url'].split('?')[0].rsplit('/', 1)[-1]
    if '.' not in path:
        return None  # extensionless source: Shopify names the file; templates use the returned name
    return planned.rsplit('.', 1)[0] + '.' + path.rsplit('.', 1)[-1]
journal_path = DIR / 'files-journal.json'
journal = json.loads(journal_path.read_text()) if journal_path.exists() else {}
names = list(files)

for prefix in sorted({n.rsplit('-', 1)[0] for n in names}):
    for node in execute('find', {'q': f'filename:{prefix}*'})['files']['nodes']:
        basename = ((node.get('image') or {}).get('url') or '').split('?')[0].rsplit('/', 1)[-1]
        planned = basename.rsplit('.', 1)[0] + '.jpg'
        if planned in files and planned not in journal:
            journal[planned] = {'id': node['id']}
journal_path.write_text(json.dumps(journal, indent=1) + '\n')

missing = [n for n in names if n not in journal]
for i in range(0, len(missing), 25):
    batch = missing[i:i + 25]
    result = execute('create', {'files': [{'originalSource': files[n]['url'], 'contentType': 'IMAGE', 'alt': files[n]['alt'], **({'filename': filename(n)} if filename(n) else {})} for n in batch]})['fileCreate']
    assert not result['userErrors'], result['userErrors']
    for n, f in zip(batch, result['files']):
        journal[n] = {'id': f['id']}
    journal_path.write_text(json.dumps(journal, indent=1) + '\n')
    print(f'created {i + len(batch)}/{len(missing)}')

for attempt in range(30):
    ids = [journal[n]['id'] for n in names]
    nodes = []
    for i in range(0, len(ids), 50):
        nodes += execute('status', {'ids': ids[i:i + 50]})['nodes']
    by_id = {n['id']: n for n in nodes if n}
    for n in names:
        node = by_id.get(journal[n]['id'], {})
        journal[n].update(status=node.get('fileStatus'), url=(node.get('image') or {}).get('url'), errors=node.get('fileErrors'))
    journal_path.write_text(json.dumps(journal, indent=1) + '\n')
    pending = [n for n in names if journal[n]['status'] not in ('READY', 'FAILED')]
    failed = [n for n in names if journal[n]['status'] == 'FAILED']
    print(f'ready {len(names) - len(pending) - len(failed)}/{len(names)}, failed {len(failed)}')
    if not pending:
        break
    time.sleep(10)
assert all(journal[n]['status'] == 'READY' for n in names), 'Not all files READY'
for n in names:
    journal[n]['filename'] = journal[n]['url'].split('?')[0].rsplit('/', 1)[1]
    # Shopify may convert to WebP, so only the stem is guaranteed.
    assert not filename(n) or journal[n]['filename'].rsplit('.', 1)[0] == n.rsplit('.', 1)[0], f'Filename mismatch {n}'
journal_path.write_text(json.dumps(journal, indent=1) + '\n')
print('all READY with expected filenames')
