/** Import exported legacy news through Shopify CLI. Dry run unless --apply. */
import { strict as assert } from 'node:assert';
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync, existsSync, renameSync } from 'node:fs';
import { join } from 'node:path';

const store = 'wild-sea-expeditions-fvadj9fv.myshopify.com';
const dir = 'data/news';
mkdirSync(dir, { recursive: true });
const save = (path: string, value: unknown) => {
  writeFileSync(`${path}.tmp`, JSON.stringify(value, null, 2) + '\n');
  renameSync(`${path}.tmp`, path);
};
const source = readFileSync('data/legacy_website/pages.json', 'utf8');
const pages = JSON.parse(source);
const pathOf = (url: string) => new URL(url).pathname.replace(/\/$/, '');
const isArticle = (url: string) => /^\/en\/news\/[^/]+$/.test(pathOf(url));
const articles = pages.filter((p: any) => isArticle(p.url));
const dateCovers = new Map<string, { date: string; cover: string; listing: string }>();
for (const p of pages.filter((p: any) => pathOf(p.url) === '/en/news')) {
  const pattern = /\[!\[[^\]]*\]\(([^\n]+)\)\]\((https:\/\/www\.wildseaexpedition\.com\/en\/news\/[^\s)]+)\)\s*\n\n[^\n]*?(\d{1,2})\/(\d{1,2})\/(\d{2})[^\n]*\n/g;
  for (const m of p.markdown.matchAll(pattern)) {
    const date = `20${m[5]}-${m[3].padStart(2, '0')}-${m[4].padStart(2, '0')}T12:00:00Z`;
    const previous = dateCovers.get(pathOf(m[2]));
    assert(!previous || previous.date === date, `Conflicting date: ${m[2]}`);
    dateCovers.set(pathOf(m[2]), { date, cover: m[1], listing: p.url });
  }
}
const importedPaths = new Set(articles.map((p: any) => pathOf(p.url)));
const missing = [...new Set<string>(pages.flatMap((p: any) => p.links.map((l: any) => l.url))
  .filter(isArticle).map(pathOf))].filter(path => !importedPaths.has(path));
const manifest = articles.map((p: any) => {
  const header = p.markdown.match(/^# ([^\n]+)\n\n([^\n]+)\n\nWritten by \[([^\]]+)\]\([^\n]+\)\n\n/);
  assert(header, `Missing article header: ${p.url}`);
  const dateCover = dateCovers.get(pathOf(p.url));
  assert(dateCover, `Missing original date: ${p.url}`);
  assert.equal(new Date(dateCover.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric', timeZone: 'UTC' }), header[2]);
  const blocks = p.markdown.slice(header[0].length).split(/\n\n/);
  const end = blocks.findIndex((block: string) => /\/en\/news\/tag\//.test(block) || /memberAccountAvatars/.test(block));
  assert(end > 0, `Missing footer boundary: ${p.url}`);
  const markdown = blocks.slice(0, end).join('\n\n');
  assert(!/memberAccountAvatars|\nPrevious\n|\nNext\n/.test(markdown));
  const tags = [...p.markdown.matchAll(/\[([^\]]+)\]\(https:\/\/www\.wildseaexpedition\.com\/en\/news\/tag\/[^)]+\)/g)].map((m: any) => m[1]);
  const html = Bun.markdown.html(markdown);
  const images = [...html.matchAll(/<img src="([^"]+)"/g)].map(m => m[1].replaceAll('&amp;', '&'));
  assert.equal(images.length, p.images.filter((i: any) => !i.url.includes('memberAccountAvatars')).length, `Image loss: ${p.url}`);
  return { sourceUrl: p.url, handle: pathOf(p.url).split('/').pop()!, title: header[1], author: { name: header[3] },
    publishDate: dateCover.date, dateEvidence: dateCover.listing, cover: dateCover.cover,
    summary: Bun.markdown.html(p.description || ''), tags: [...new Set(tags)], markdown, html, images };
});
assert.equal(new Set(manifest.map((a: any) => a.handle)).size, manifest.length);
const sourceHash = createHash('sha256').update(source).digest('hex');
save(join(dir, 'manifest.json'), { sourceHash, dateAssumption: 'Original calendar date; time unavailable, assigned 12:00 UTC.',
  missingArticleUrls: missing.map(path => `https://www.wildseaexpedition.com${path}`), articles: manifest });
const links = pages.flatMap((p: any) => p.links);
writeFileSync(join(dir, 'missing-bodies.md'), '# Legacy news needing body export\n\n' +
  `${manifest.length} full article bodies available; none empty. These ${missing.length} articles are linked in the export but their detail pages are absent. They were not imported as empty articles.\n\n` +
  missing.map(path => {
    const title = links.find((link: any) => pathOf(link.url) === path && link.text && !/^(Read More|Next|Previous)/.test(link.text))?.text || path.split('/').pop();
    return `- [ ] [${title}](https://www.wildseaexpedition.com${path})`;
  }).join('\n') + '\n');

const operations: Record<string, string> = {
  blogs: 'query Blogs($after: String) { blogs(first: 100, after: $after) { nodes { id handle title } pageInfo { hasNextPage endCursor } } }',
  articles: 'query Articles($id: ID!, $after: String) { blog(id: $id) { articles(first: 100, after: $after) { nodes { id handle title body summary tags author { name } publishedAt image { url } } pageInfo { hasNextPage endCursor } } } }',
  blogCreate: 'mutation CreateBlog($blog: BlogCreateInput!) { blogCreate(blog: $blog) { blog { id handle title } userErrors { field message } } }',
  fileCreate: 'mutation CreateFiles($files: [FileCreateInput!]!) { fileCreate(files: $files) { files { id fileStatus ... on MediaImage { image { url } } } userErrors { field message } } }',
  files: 'query Files($ids: [ID!]!) { nodes(ids: $ids) { ... on MediaImage { id fileStatus fileErrors { code message } image { url } } } }',
  articleCreate: 'mutation CreateArticle($article: ArticleCreateInput!) { articleCreate(article: $article) { article { id handle title } userErrors { field message } } }',
};
for (const [name, query] of Object.entries(operations)) writeFileSync(join(dir, `${name}.graphql`), query + '\n');
console.log(`Prepared ${manifest.length} articles; ${missing.length} linked articles missing bodies.`);
if (!process.argv.includes('--apply')) process.exit(0);

let sequence = Date.now();
async function execute(name: string, variables: unknown, mutation = false) {
  const stem = join(dir, `${sequence++}-${name}`);
  save(`${stem}.variables.json`, variables);
  const args = ['bunx', '--bun', '@shopify/cli@latest', 'store', 'execute', '--store', store, '--version', '2026-10',
    '--query-file', join(dir, `${name}.graphql`), '--variable-file', `${stem}.variables.json`, '--json', '--no-input', '--output-file', `${stem}.response.json`];
  if (mutation) args.push('--allow-mutations');
  const child = Bun.spawn(args, { env: { ...process.env, SHOPIFY_CLI_AGENT_INFO: 'n:codex|v:none|p:openai|m:gpt-6' }, stdout: 'pipe', stderr: 'pipe' });
  const [out, err, code] = await Promise.all([new Response(child.stdout).text(), new Response(child.stderr).text(), child.exited]);
  assert.equal(code, 0, `${name}: ${err || out}`);
  const response = JSON.parse(readFileSync(`${stem}.response.json`, 'utf8'));
  assert(!response.errors?.length, JSON.stringify(response.errors));
  const data = response.data ?? response;
  assert(!data[name]?.userErrors?.length, JSON.stringify(data[name]?.userErrors));
  return data;
}
async function list(name: 'blogs' | 'articles', id?: string) {
  const nodes: any[] = [];
  let after: string | null = null;
  do {
    const data = await execute(name, { ...(id ? { id } : {}), after });
    const conn = name === 'blogs' ? data.blogs : data.blog.articles;
    nodes.push(...conn.nodes);
    after = conn.pageInfo.hasNextPage ? conn.pageInfo.endCursor : null;
  } while (after);
  return nodes;
}
const blogs = await list('blogs');
let blog = blogs.find(b => b.handle === 'news');
if (!blog) blog = (await execute('blogCreate', { blog: { title: 'News', handle: 'news', commentPolicy: 'CLOSED' } }, true)).blogCreate.blog;
assert.equal(blog.handle, 'news');
const existing = await list('articles', blog.id);
const journalPath = join(dir, 'journal.json');
const journal = existsSync(journalPath) ? JSON.parse(readFileSync(journalPath, 'utf8')) : { store, sourceHash, blog, files: {}, articles: {} };
assert.equal(journal.store, store);
assert.equal(journal.sourceHash, sourceHash, 'Export changed; review manifest before continuing.');
save(journalPath, journal);
const pending = manifest.filter((a: any) => !existing.some(e => e.handle === a.handle));
const urls = [...new Set<string>(pending.flatMap((a: any) => [...a.images, a.cover]))];
for (let offset = 0; offset < urls.length; offset += 100) {
  const batch = urls.slice(offset, offset + 100).filter(url => !journal.files[url]);
  if (!batch.length) continue;
  const result = await execute('fileCreate', { files: batch.map(url => ({ originalSource: url, contentType: 'IMAGE',
    filename: `legacy-news-${createHash('sha256').update(url).digest('hex').slice(0, 20)}${new URL(url).pathname.match(/\.[a-zA-Z0-9]+\/?$/)?.[0].replace(/\/$/, '') || '.jpg'}` })) }, true);
  assert.equal(result.fileCreate.files.length, batch.length);
  batch.forEach((url, index) => { journal.files[url] = result.fileCreate.files[index]; });
  save(journalPath, journal);
  console.log(`Uploaded ${offset + batch.length}/${urls.length} photos`);
}
for (let attempt = 0; attempt < 30; attempt++) {
  const waiting = urls.filter(url => journal.files[url].fileStatus !== 'READY');
  if (!waiting.length) break;
  for (let offset = 0; offset < waiting.length; offset += 100) {
    const batch = waiting.slice(offset, offset + 100);
    const result = await execute('files', { ids: batch.map(url => journal.files[url].id) });
    for (let i = 0; i < batch.length; i++) {
      assert(result.nodes[i], `Missing file ${batch[i]}`);
      journal.files[batch[i]] = result.nodes[i];
    }
    save(journalPath, journal);
    assert(!result.nodes.some((file: any) => file.fileStatus === 'FAILED'), JSON.stringify(result.nodes.filter((file: any) => file.fileStatus === 'FAILED')));
  }
  if (waiting.some(url => journal.files[url].fileStatus !== 'READY')) await Bun.sleep(2000);
}
assert(urls.every(url => journal.files[url].fileStatus === 'READY' && journal.files[url].image?.url), 'Images still processing; rerun.');
const escape = (value: string) => value.replaceAll('&', '&amp;').replaceAll('"', '&quot;');
function body(a: any) {
  let html = a.html.replace(/<img src="([^"]+)"/g, (_: string, raw: string) => {
    const url = raw.replaceAll('&amp;', '&');
    assert(journal.files[url]?.image?.url, `Unmapped photo ${url}`);
    return `<img loading="lazy" src="${escape(journal.files[url].image.url)}"`;
  });
  for (const other of manifest) html = html.replaceAll(`href="${other.sourceUrl}"`, `href="/blogs/news/${other.handle}"`);
  return html;
}
for (const a of pending) {
  const input = { blogId: blog.id, handle: a.handle, title: a.title, author: a.author, body: body(a), summary: a.summary,
    publishDate: a.publishDate, isPublished: true, tags: a.tags, image: { url: journal.files[a.cover].image.url, altText: a.title } };
  const result = await execute('articleCreate', { article: input }, true);
  assert.equal(result.articleCreate.article.handle, a.handle);
  journal.articles[a.handle] = { ...result.articleCreate.article, sourceUrl: a.sourceUrl };
  save(journalPath, journal);
  console.log(`Created ${a.handle}`);
}
const actual = await list('articles', blog.id);
for (const a of manifest) {
  const remote = actual.find(r => r.handle === a.handle);
  assert(remote, `Missing article ${a.handle}`);
  if (!journal.articles[a.handle]) continue; // Merchant-owned matching handles remain untouched.
  assert.equal(remote.title, a.title);
  assert.equal(remote.author.name, a.author.name);
  assert.equal(remote.publishedAt, a.publishDate);
  assert.deepEqual([...remote.tags].sort(), [...a.tags].sort());
  assert.equal(remote.body.replaceAll(' />', '>'), body(a).replaceAll(' />', '>'));
  assert(remote.image?.url.includes('cdn.shopify.com'), `Missing Shopify cover ${a.handle}`);
}
save(join(dir, 'report.json'), { store, blog, sourceHash, verifiedAt: new Date().toISOString(), available: manifest.length,
  created: Object.keys(journal.articles).length, preservedExisting: manifest.length - Object.keys(journal.articles).length,
  photos: Object.keys(journal.files).length, missingArticleUrls: missing, articles: actual.map(a => ({ id: a.id, handle: a.handle, title: a.title, publishedAt: a.publishedAt })) });
console.log(`Verified ${manifest.length} articles at /blogs/news.`);
