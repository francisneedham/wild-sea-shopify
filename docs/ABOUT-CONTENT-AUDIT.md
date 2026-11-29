# About content comparison — 2026-11-08

Follow-up: user requested restoration of Why us/Mission. Their headings and all
five original paragraphs are now restored in `templates/page.about.json`; rewritten
summary points removed. Other findings below describe the audit snapshot and remain
unchanged. Exact paragraph equality and live preview content verified.

Compared the rendered local `/pages/about`, including hidden biography dialogs,
with `data/legacy_website/pages/75156ef5d1560fb3.md` and its matching record in
`data/legacy_website/pages.json` (`https://www.wildseaexpedition.com/en/about`).
Local settings are in `templates/page.about.json`; imported image provenance is
in `data/pages/about-files.variables.json`.

The local page is an editorial adaptation, not a complete copy of the exported
About page. No About content was changed during this audit.

| Area | Export versus local page |
| --- | --- |
| Hero | Same six source slideshow photos, in order. Local adds “Born to explore.” and introductory copy absent from the export. |
| Why us | Three original paragraphs condensed into two, also incorporating Mission. Local omits the explicit countries Sudan, Eritrea, Saudi Arabia, Djibouti, Yemen and Somaliland; the “more than 12 years” statement; and the paragraph describing the premium destination selection and each destination's distinct character. |
| Mission | No separate Mission heading or complete original wording. Fishing, nature and culture themes remain in the story and its points. |
| Ecology | Release, barbless hooks, survival efforts and improving tackle/boats/practices remain. Local rewrites four bullets as two paragraphs and adds working with communities plus a conservation-story link absent from this About export. That link still points to the old website. |
| Statement | “Go further. Feel more. Leave less.” is added copy, absent from the export. |
| Team | All five members retained in original order: Nicola, Joshua, Robert, Johan, Gareth. Cards show new summaries; full modal biographies preserve the substantive source information with copy edits. Joshua's repetitive closing material is condensed. Roles are added labels. |
| Partners | All four retained: BKK, Glide Tackle, IATI, Maguro Pro Shop. Original logo source URLs and link destinations match, apart from harmless trailing-slash normalization. IATI referral query is retained. |
| Instagram | Export links to `instagram.com/wild_sea_expedition`; local links and label use `instagram.com/wildseaexpedition/`. This is a source mismatch; correct/current account ownership was not verified. Export has four photo entries with captions; local has five curated photos and generic text instead, with no original captions. Gallery also moves from before Team to after Partners. |

The export's broken Squarespace newsletter configuration message is absent locally;
it is an export of an old integration error, not editorial content to restore.

Browser checks: local DOM matches the template copy; all five full biography
dialogs exist; all 27 rendered image nodes decoded successfully, including the
five duplicate modal portraits. Six hero slides, five team portraits and four
partner logos were traced to the original URLs in the existing import request.

Potential follow-up, subject to user direction: restore original Why us/Mission
wording and structure; resolve Instagram account mismatch; restore the four source
gallery entries/captions if fidelity is required; replace the conservation link
with its native Shopify counterpart if available. Keep added slogans only if
desired. The “more than 12 years” claim is dated source copy and needs a decision
before reuse.
