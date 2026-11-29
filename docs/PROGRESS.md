# Progress log

Append entries per work session. Record task IDs, changes, checks/results, and remaining issues. This log starts on 2026-10-25; earlier work has not been audited.

## 2026-10-26 — DOC-001: reconcile rod-filter documentation

- Updated BRIEF, TODO, HANDOFF, DECISIONS, and PRODUCT-CONTENT-MODEL to match verified post-cleanup Shopify state: six PRODUCT and ten PRODUCTVARIANT `specs` definitions, three shopper-facing rod variant filters, PE endpoints retained for PDP, numeric casting endpoints removed.
- Marked the original product-owned rod spec decision superseded; preserved dated migration/audit entries as history. Replaced stale handoff steps that said PDP specs still needed rendering. Search & Discovery selection and user frontend QA remain open.
- Checked all local docs links and whitespace: no failures. `bun run typecheck`, `bun run build`, and `bun run theme-check` passed; Theme Check reported one RemoteAsset warning. Repository build refreshed generated assets and `snippets/vite-tag.liquid`; no commit or push.

## 2026-10-25 — CAST-FILTER-001: obsolete metafield cleanup

- Scanned all 336 store variants. Only rods used `rod_cast_min_g` (25 values) or `rod_cast_max_g` (29 values); every populated numeric interval matched its `rod_casting_weight` text label. Saved full pre-delete readback in [`data/catalog/pe-filter/`](../data/catalog/pe-filter/).
- Deleted the two variant numeric casting definitions and their 54 values. Mutation responses had zero user errors. Final definition and rod readbacks show numeric fields gone; casting text remains on 29/31 rods, supported PE on 30/31, maximum drag on 18/31.
- Kept PE endpoints: PDP uses them to show exact source range. No theme code changed. Search & Discovery still needs the three variant filter selections; user handles frontend QA.
- `bun run typecheck`, `bun run theme-check`, and scoped `git diff --check` passed. Theme Check reported 18 existing RemoteAsset warnings. `bun run build` hit the active dev-server lock held by process 454; no generated assets changed.

## 2026-10-25 — SPEC-FILTER-001 / CAST-FILTER-001 / DRAG-FILTER-001

- Created variant `specs.rod_pe_supported` (list of standard PE ratings) and `specs.rod_casting_weight` (exact text), plus numeric variant source endpoints for PE minimum and casting minimum. Existing variant PE/cast maximum and maximum drag definitions were reused.
- Wrote 182 variant metafields in eight batches with zero user errors. Readback matched all planned values on 31 variants: 30 PE filter values, 29 casting labels, 18 maximum drag values. Kusanagi's disputed PE and casting remain blank; Rodcom's mixed casting remains blank.
- Verified the five product source fields were used only on the 30 rod products across all 87 live products. Deleted those product-level definitions and 123 values after variant readback. Final readback confirmed all 30 rod products empty for the five fields and all 31 variants still match the plan. Backups and responses: [`data/catalog/pe-filter/`](../data/catalog/pe-filter/).
- PDP table now reads PE, casting and maximum drag from the selected variant. Search & Discovery still needs the three variant filter selections; user handles frontend QA.
- `bun run typecheck` passed. `bun run theme-check` passed with 18 existing RemoteAsset warnings. Local PDP HTML shows Jumprize PE 6–10, casting 60–180 g and max drag 18 kg. `bun run build` was attempted but blocked by the active dev-server lock owned by process 454; no generated assets changed.

## 2026-10-25 — SPEC-001: PDP metafield table

- Added `snippets/product-specifications.liquid` below the description in `sections/product.liquid`. It renders only populated rod/lure product and variant fields with semantic table headers and translated labels. Variant row groups switch with existing PDP variant state; product fields remain visible. Whole decimal values display without `.0`, retaining fractional PE ratings.
- Local HTML checks: Jumprize Monster Absorber 82-8 shows length 8'2", PE 6–10, casting 60–180 g, max drag 18 kg; Orquestra renders two distinct variant groups; MC Works Black & Chrome retains PE 0.8–2.5. This is source/HTML validation, not frontend visual QA.
- User asked about one PE filter in Search & Discovery. Native numeric metafield filters behave as exact-value lists; proposed a derived supported-PE list/bands while keeping min/max source fields. No new filter metafield or sidebar UI changed.
- Validation: `bun run typecheck` passed; CLI Theme Check passed with zero errors and 18 existing RemoteAsset warnings; Shopify toolkit Liquid validator could not run because bundled `@shopify/theme-check-common` is missing. Repository build hit active dev lock (process 454); isolated production build passed at `/private/tmp/wildsea-spec-build-vcc8cx9l`. User frontend/Theme Editor QA pending.

## 2026-10-25 — CAST-FILTER-001: casting interval audit

- Audited reviewed rod metafields and saved store readbacks: 29 single-model rods plus two Orquestra variants. Twenty-five complete intervals give 20 distinct range strings; four models have only a maximum, and two lack a defensible cast interval. Twenty-one of the 24 populated exact strings identify one model only, so one exact-range text filter is a poor storefront facet.
- Recommended retaining numeric endpoints for the PDP table and deriving one list of common supported lure weights for Search & Discovery. No store or theme filter changes were made. Confirmed rod length display uses `rod_length_label`; two legacy labels remain metric and need source-equivalent feet review.

## 2026-10-25 — MEDIA-001 / LURE-FILTER-001 / VENDOR-001

- Recovered legacy variant image links from live Squarespace product JSON, absent from the CSV. Matched exact SKU, options, source image URL, and Shopify media. Attached 267 explicit matches and six safe one-variant gallery fallbacks. Mutation responses and independent store readbacks match all 273 target IDs. Left 16 conflicting/missing source mappings blank; see [VARIANT-MEDIA.md](VARIANT-MEDIA.md).
- Created two product metafield definitions for lure type and buoyancy. Imported 64 explicit legacy-category values (40 type, 24 buoyancy) across 53 lure products. Store readback matched every planned value. Search & Discovery filter selection and frontend QA pending; see [LURE-FILTERS.md](LURE-FILTERS.md).
- Audited 87 live vendors; every product initially said `Wild Sea Expeditions`. Merchant resolved ambiguous labels. Updated 85 vendor fields in nine validated GraphQL batches; responses had no user errors. Independent readback verified vendors, titles, and handles for all 87. See [VENDOR-REVIEW.md](VENDOR-REVIEW.md).
- Validation: five staging/verification scripts parse; vendor response verification passed (85 writes and 87 independent reads); catalog count assertions passed; `bun run typecheck` passed. Theme Check passed with zero errors and 18 existing theme warnings after excluding non-theme data directories in `.theme-check.yml`. `bun run build` remains blocked by active development lock owned by process 454; no theme code changed in this work session.

## 2026-10-25 — DOC-001: project tracking

- Created the docs index, scope brief, task list, progress log, handoff snapshot, and decision log.
- Linked project tracking from the root README and added upkeep rules to AGENTS.
- Seeded only confirmed documentation scope; broader store requirements remain open as SCOPE-001.
- Existing changes were present in `.agents/skills/**`, `skills-lock.json`, `snippets/vite-tag.liquid`, and the removal of `example.shopify.theme.toml`. These are outside DOC-001 and have not been reviewed.
- Validation: `bun run typecheck` passed. `bun run theme-check` exited successfully: 55 files inspected, 16 `RemoteAsset` warnings in the existing development version of `snippets/vite-tag.liquid`.
- Build: `bun run build` failed before transforming modules with `[shopify-theme:LOCK_ACTIVE]`; development process 39328 owns the theme lock. The active development process was left running. Retry the build after that process is stopped during a suitable development pause.
- Documentation validation: all 18 local links across the six tracking files and both root tracking links resolve. Scoped `git diff --check -- AGENTS.md README.md docs` and whitespace checks on the new docs passed. Repository-wide `git diff --check` reports an existing blank line at EOF in `.agents/skills/shopify/references/onboarding-merchant.md:194`, outside this task.
- Next: capture broader scope when supplied by the user.

## 2026-10-25 — SCOPE-001 / ARCH-001 / FND-001: migration direction and theme foundations

- User defined the Wild Sea Expeditions migration scope, confirmed English first, asked about per-destination templates, and replied “ok” to proceed. Later instructed that frontend checks will be performed by the user.
- Inspected the parent frontend: Vite/vanilla JS, seven expedition entries, rich Socotra layout, news, legacy catalog snapshot, and prototype form/cart flows. Recorded limitations and the reviewed architecture in MIGRATION-PLAN; updated BRIEF, TODO, and DECISIONS.
- Implemented global branding controls (primary/inverse logo, width, favicon, social sharing image), body/heading font pickers, layout variables, social URLs, and three seeded schemes. Existing body-font, page-width/margin, and input-radius IDs retained. The local settings had no saved legacy colors; legacy background/foreground controls were replaced with schemes.
- Added `snippets/theme-styles.liquid`; connected fonts/schemes to normal, password, and standalone gift-card layouts. Replaced placeholder font CSS with semantic Tailwind aliases; fixed the undefined focus color and removed touch-device outline suppression.
- Header consumes logo controls and offers an inverse-logo choice; header, footer, and custom section expose independent scheme selection. Footer consumes configured social links. Favicon/social fallback image settings are rendered by meta-tags. Asset pickers remain empty until the user selects/uploads real assets.
- Files changed: config settings schema/data; global CSS colors/typography/main; theme/password layouts; gift-card template; theme-styles/meta-tags snippets; header/footer/custom-section; English schema/storefront translations and matching Italian navigation labels; `.theme-check.yml`; project docs.
- Repo policy requires LiquidDoc on edited sections, but Shopify's `UnsupportedDocTag` check permits it only on snippets/blocks. Kept the required section docs and scoped check exceptions to the three edited sections. All other checks remain enabled. [Official check](https://shopify.dev/docs/storefronts/themes/tools/theme-check/checks/unsupported-doc-tag), checked 2026-10-25.
- Validation: `bun run typecheck` passed. `bun run theme-check --output json` passed with zero errors and 16 pre-existing RemoteAsset warnings in the development vite-tag snippet. Scoped `git diff --check` passed.
- Build: `bun run build` passed in `/private/tmp/wildsea-foundation-build-n_e6x4uz`, an isolated source copy sharing installed dependencies. The repository's active dev server retains its theme lock; production outputs were generated only in the copy. Repository assets and existing generated dev snippet were not replaced. A repository production build and committed generated artifacts remain necessary before branch-linked deployment.
- Toolkit validator could not run because its bundled environment lacks `@shopify/theme-check-common`. Used installed Shopify CLI Theme Check as the validation fallback; no dependency added to the project.
- A local HTML response confirmed both selected fonts, three scheme declarations, and expected header/footer classes. This is not visual or Theme Editor QA. A proposed headless-browser run was interrupted; no browser result was obtained and no further frontend checks were run after the user's instruction.
- Pending user QA: font/scheme changes and section reloads, logo/inverse/fallback, favicon/social image selections, gradients, layout dimensions, keyboard focus, and mobile appearance. Destination definitions/entries/templates have not yet been created.
- Next: collect user QA outcome and implement the reviewed destination field contract/Socotra slice; booking/payment model remains open.

## 2026-10-25 — HOME-001: editable home with legacy content

- User requested home implementation next, using legacy site content; frontend QA remains with the user.
- Inspected the parent reference and fetched the live legacy home, destinations, About, Shop, and latest news. Senior review settled native-resource precedence, selected-empty-blog behavior, real newsletter feedback, and privacy linking.
- Replaced the placeholder home with eight seeded sections using six section types: hero, editorial card grids (destinations/categories/gallery), story, news, native newsletter, and reassurance. Copy, cards, photographs, links, order, and color schemes are editable.
- Added three shared snippets for responsive images, cards, and Shopify section styles. No JS, dependencies, entrypoints, or `data-js` hooks added. Added English storefront labels and matching Italian translations for existing locale validation.
- Converted 16 existing legacy photographs into 33 responsive WebP assets (approximately 1.8 MB total across all variants). Original image pickers override bundled photographs. Hero is eager/high-priority; remaining images lazy-load.
- Home starts with three destination cards and two verified news stories. Collection and blog/article selectors use native resource URLs when configured. Destination data remains temporary editorial blocks until DEST-001; live legacy links keep the home usable while native store content is pending. Two unverified category paths were replaced with the general legacy catalog link.
- Newsletter uses Shopify customer signup with consent and actual server feedback. It was not submitted; provider/delivery configuration and user QA remain open. Gallery is explicitly curated. Hero has a poster and external film link; autoplay/player work deferred.
- Files: `templates/index.json`, `sections/index.liquid`, five new `sections/home-*.liquid` files, three `snippets/home-*.liquid` files, 33 `assets/wildsea-*.webp` files, English/Italian storefront locales, `.theme-check.yml`, and project docs.
- Validation: `bun run typecheck` passed. CLI `bun run theme-check --output json` passed with zero errors and the same 16 existing dev RemoteAsset warnings. Home template/schema/block references and bundled media presence passed static integrity checks. Scoped `git diff --check` passed. Section LiquidDoc exceptions remain limited to the edited sections, as required by repo policy.
- Build: `bun run build` passed in isolated `/private/tmp/wildsea-home-build-x_eohvm9`. Generated JS/CSS outputs remain in that copy to preserve the active dev workflow; run the repository production build and commit generated artifacts before branch-linked release.
- The toolkit theme validator remains unavailable due to its missing `@shopify/theme-check-common` dependency; installed Shopify CLI Theme Check provided validation. No browser, visual, Theme Editor, or live signup checks were performed.
- Sources, editing instructions, interim links, and user QA checklist: [HOME-CONTENT.md](HOME-CONTENT.md).
- Next: record user home QA feedback; continue DEST-001 and migrate native catalog/News content before replacing legacy links.

## 2026-10-25 — HOME-001: fix Shopify upload validation

- User reported rejected `link` defaults in home hero/story and an undefined `responsible_tourism` template block type.
- Root cause: external URLs were incorrectly placed in URL-setting schema defaults. Shopify permits only `/collections` and `/collections/all` there; external URL values remain valid in preset/template settings. The installed Theme Check did not catch this server-side restriction. [Official URL setting rules](https://shopify.dev/docs/storefronts/themes/architecture/settings/input-settings#url), checked 2026-10-25.
- Moved four defaults (hero link/film, story link, news link) into section preset settings. Existing home template links remain unchanged.
- News already defines block type `story`, matching both template news blocks. Its external URL schema default had the same defect; rejection of that section is the likely cause of the downstream template error. Remote upload confirmation remains pending.
- Re-saved `templates/index.json` with equivalent Unicode formatting to trigger template resync after fixing sections; parsed content and block types are unchanged.
- Validation: audited URL defaults across all sections and their blocks; checked every home block type against its section schema. Typecheck, CLI Theme Check (zero errors, 16 existing warnings), scoped diff check, and isolated production build passed. No frontend checks performed.

## 2026-10-25 — CATALOG-001: legacy catalog import preparation

- User requested the full legacy CSV catalog import; located `legacy_data/shop.csv` (not a file under `data/`). Source is a Squarespace export with continuation rows for variants.
- Source audit: 87 products, 336 variants/unique SKUs, 388 image references (382 unique URLs), 407 stock units, maximum 17 variants per product and two options. All source product types are physical. Two products lack categories; 122 variants have zero source weight.
- User confirmed EUR currency and kilogram weights. Kept numeric prices and converted kg to whole grams. The only sale maps current EUR 500 / compare-at EUR 600. Publication question remains unanswered; bundle uses draft/unpublished staging.
- Senior review confirmed grouping, default-variant handling, Decimal prices, image order, and separating inventory-location work. Added stdlib converter `scripts/prepare_catalog.py` and generated `data/catalog/products.shopify.csv`, `legacy-variant-data.csv`, `import-report.json`, and README.
- Preserved source handles, HTML descriptions, SKUs, option values, image order, IDs in the audit snapshot, and all source stock. Normalized only option names Colore/Taglia to Color/Size. Source file unchanged; SHA-256 recorded. Categories become product types/tags; collections and vendor/taxonomy inference are not created automatically.
- Product CSV has 434 rows: 336 actual variants plus 98 gallery-only rows. No invented per-variant image associations. Inventory quantity is intentionally excluded pending location verification; stock remains in the audit file and new tracked variants will initially have zero quantity.
- Validation: source/output SKU, product, image-order, stock-total, default-option, single-sale, draft/publication, and image-only-row invariants passed. All 336 weight conversions checked. Converter syntax and typecheck passed. No theme files changed; no frontend checks performed.
- Access discovery: CLI 3.85.5 has no store import/execution commands. No connected Shopify tools available; found and suggested the available Shopify integration using plugin-management. Connection has not been confirmed. No credentials inspected, no Shopify auth/mutations/uploads performed.
- Next: obtain Admin access, verify target EUR currency/location and existing product matches/backup, then execute import and reconcile actual store results. [Bundle notes](../data/catalog/README.md) list remaining decisions and source issues.

## 2026-10-25 — CATALOG-001: live import complete

- Authorized Shopify CLI Admin import created 87 ACTIVE products, 336 verified variants, and 407 stock units at Shop location. Final product summary and 87 per-product audits confirm all 87 published to both discovered channels: Online Store and POS.
- 387 of 388 source gallery references are READY. The missing image is `stickpop-22-nemo.jpg` on `floating-22cm-120g`; direct source request returned HTTP 404. Product has 13 other READY images. No substitute photo was invented. Follow-up CATALOG-MEDIA-001.
- Shopify stripped trailing hyphens on two source handles; both mappings are in [live import report](../data/catalog/live-import-report.json). Durable journal and saved API responses remain under `data/catalog/live-run/`; do not rerun product creation.
- Store was empty before import; no preexisting products were overwritten. The prepared CSV remains an earlier draft staging artifact, separate from live API records.

## 2026-10-25 — PDP-001 / PLP-001 / HEADER-001: legacy layout migration

- Added `lucide@1.61.0` with named icon imports and global/Theme Editor icon hydration. Rebuilt announcement, logo/wordmark, desktop/mobile menu, and search/cart/account actions from parent header; menus and branding remain editable. Legacy links are fallback when menu is empty.
- Rebuilt product detail: contained gallery with one active image, thumbnails, type/title, variant price and compare-at price, stock status, rich description, variant controls, quantity/cart form, optional dynamic checkout, native related products, and a reused editable catch gallery. Existing Shopify cart actions retained.
- Rebuilt collection listing: editorial heading, product count, four/three/two-column card grid, Shopify sort/filters, right drawer, active chips, native pagination/load more, and quick buy. Filter values use major currency units. Replaced roots rehydrate icons and retain focused control. Product and collection sections reinitialize after Theme Editor reload.
- User reported header upload failure from a Liquid comparison inside `{{ }}`. Corrected with a Liquid `if` in the attribute. Theme Check then passed with zero errors; the section-group error was downstream of that parse failure.
- Validation: `bun run typecheck`, Shopify Theme Check (zero errors; 16 existing development RemoteAsset warnings), and isolated `bun run build` passed. Header/product template JSONC parsed successfully. No frontend/browser/Theme Editor checks run; user owns them. Built artifacts remain in isolated copy because repo dev process owns Vite lock.

## 2026-10-25 — HEADER-001: restore missing icons

- User reported invisible search and cart icons. Header had empty `<i data-lucide>` placeholders; the current generated `snippets/vite-tag.liquid` points to `localhost:5173`, so uploaded copies cannot rely on that JavaScript running.
- Added reusable `snippets/lucide-icon.liquid` with the installed Lucide icon paths. Header and collection filter icons now render SVG from Liquid immediately; Lucide may hydrate the same `data-lucide` icons when JavaScript is available.
- Validation: typecheck and Shopify Theme Check pass with zero errors; 16 existing RemoteAsset warnings still come from the development vite-tag snippet. User frontend/Theme Editor verification remains pending.

## 2026-10-25 — DEST-001: Socotra and destinations index

- Inspected merchant-owned `destinations` definition, enabled for storefront/web pages and SEO. Added optional `listing_image` image reference, `region`, and `technique`. Created Socotra Shopify File (READY), then ACTIVE Socotra entry with `socotra` template suffix. Published Destinations Page with `destinations` template suffix. API operations and returned IDs live in `data/destinations/`.
- Added dynamic listing (`metaobjects.destinations.values`), required default metaobject template, and dedicated Socotra template. Legacy Socotra story, facts, gallery, seasons, camp, fishing technique and enquiry copy seeded as editable Theme Editor sections. Photographs sourced from `../public/images/socotra-*.jpg` and converted to bundled WebP assets. Dates, prices, legal/travel conditions and catches are not presented as confirmed booking terms.
- Home Socotra card and fallback Destinations navigation now point at native URLs. Other destinations stay on legacy links until their records and templates exist.
- Validation: `bun run typecheck`, isolated `bun run build`, and `bun run theme-check` passed. Theme Check reported only 16 pre-existing localhost `RemoteAsset` warnings in generated `snippets/vite-tag.liquid`. No browser/Theme Editor QA run; user owns it. Theme files remain local pending sync/deploy.

## 2026-10-25 — HEADER-001 / FOOTER-001 / MOTION-001 / TYPE-001: legacy alignment, motion, type scale

- Header aligned to parent `header()`/CSS: 64/35/22px gutters (new `--site-gutter` in `theme-styles`), 1100/760 breakpoints, 15/18px icons, sand pill cart count, `link.active` underline, account hidden on mobile. Hero mode now covers home and destination (metaobject) pages: transparent gradient, then dark glass on scroll (legacy `.hero-header.is-scrolled`); other pages keep light glass driven by the header color scheme. Glass moved to `::before` so the fixed mobile drawer is not trapped. Mobile menu became legacy right drawer (backdrop, eyebrow/heading settings, large heading links, close button + Escape in `ts/theme.ts`).
- Shared `snippets/site-brand.liquid` (logo + wordmark) used by header and footer. `lucide-icon` gained compass, users-round, fish, shield-check, arrow-up-right and brand icons (instagram/youtube/facebook, last Lucide paths; no `data-lucide` so hydration skips them).
- Pre-footer: `home-newsletter` renamed to `sections/newsletter.liquid`, moved from home template to `footer-group.json` (site-wide, hidden on 404/policy like legacy), restyled to legacy underline form with legacy copy.
- Footer rebuilt: assurance blocks (4, icon select), brand + tagline + social icons, two editable menu columns + contact column (email + links), legal bar with store policies and note; payment icons default off. Empty menus fall back to legacy links. `home-reassurance` section deleted (duplicated footer assurances) and removed from home template.
- Motion: added `lenis`; `ts/utils/motion.ts` runs Lenis (off for reduced motion and Theme Editor; dialogs excluded) and IntersectionObserver reveal for `[data-reveal]` (legacy 22px/.7s). `html.js` set inline in layout so no-JS content stays visible. Reveal applied to home cards, home section tops, product cards, destination cards. No skill named "animation" exists in this environment; implemented without it.
- Type scale (user request: avoid tiny text): tokens `--text-label` 12px floor, `--text-sm` 14px, `--text-base` 16px, `--text-lg` 18px in `css/typography.css`. Replaced every sub-12px size in header, footer, newsletter, collection, product, recommendations, destination styles, product card and home styles. Exceptions: logotype subtitle in `site-brand` (artwork) and 11px numeric cart badge.
- Validation: `bun run typecheck` passed; Shopify Theme Check zero errors (16 existing localhost RemoteAsset warnings); isolated `bun run build` passed (repo dev server owns Vite lock, artifacts not copied back). No browser/Theme Editor QA run; user owns it.
- Follow-up after user browser feedback (header without background on scroll; reveal elements stuck invisible): `ts/theme.ts` init was bound only to `DOMContentLoaded`, which had already fired when the module evaluated in Vite dev, so no scroll listener/reveal ran. Init now runs immediately when the DOM is ready. Verified in Chrome at `127.0.0.1:9292`: `html.js.lenis`, `data-scrolled` toggles, dark glass applied, reveals turn visible.
- User requested a compact header with glass: `--header-height` 72px desktop / 60px mobile (was 102/82), glass always on (hero top uses light dark tint, scrolled uses legacy dark glass), brand lockup scaled down.
- Content wraps (home, destination, collection, product, recommendations) switched from `--page-margin` width to `--site-gutter` padding so page content lines up with header/footer.
- Re-validated: typecheck pass, Theme Check zero errors (16 existing warnings). Agent screenshots checked home top, scrolled header, newsletter and footer on desktop only.

## 2026-10-25 — HOME-001 hero 1:1 with legacy + motion extensions

- `sections/index.liquid` rebuilt from parent `home()`: poster + optional muted YouTube background video (fades in on playback via postMessage, hidden on mobile), eyebrow with rule, "Beyond the ordinary." with sand accent word, legacy description, sand CTA, location line with map-pin, "Watch the Wildsea film" button opening a native `<dialog>` player, then the manifesto strip (statement, text, 2012 / 07 figures). All copy editable; home template seeded with legacy text. Content anchors to the bottom so short viewports don't overlap the bottom bar. Previous texts came from the production site, not the parent theme.
- Motion: titles clip-reveal from bottom (`data-reveal="title"`, parent observed because a fully clipped element never intersects), images scale 1.15→1 (`data-reveal="image"`), light parallax (`data-parallax`) on home hero, home story image and destination hero. `home-top` fade removed in favour of title reveal.
- Validation: typecheck pass; Theme Check zero errors (16 existing warnings). Chrome desktop at 127.0.0.1:9292: hero matches legacy layout/copy, video fades in, titles/images reveal on scroll, parallax values update. Mobile not checked by agent.
- Per user: image reveal is scale only, no opacity. Removed the fade `data-reveal` from home-card, product-card and destination-card roots.

## 2026-10-25 — MOTION-001: port anonima-fe reveal setup

- User pointed to `~/Sites/anonimacucchiaino/anonima-fe/app/frontend/motion/` as the clip-reveal reference. Added `gsap@3.13.0`; `ts/utils/motion.ts` now mirrors it: Lenis driven by the GSAP ticker with `ScrollTrigger.update`, preset-based `[data-reveal]` timelines (title = SplitText line masks yPercent 105→0 expo.out stagger .08; image = inner img zoom 1.12→1, no opacity per user; default/fade), started after `document.fonts.ready`, plus ScrollTrigger-scrubbed `[data-parallax]`. CSS hidden states and the inline `html.js` script removed (JS sets hidden states, so no-JS content stays visible).
- Validation: typecheck pass. Chrome: no console errors, titles split into clipped lines waiting at 105%, images start at scale 1.12 with opacity 1, parallax var scrubs.

## 2026-10-25 — DEST-001: import all legacy expeditions

- Read all seven expeditions from the live legacy index and linked details. Added `destinations.status` with validated choices `available`, `last slots`, `closed`. Updated existing Socotra entry only with `available`; preserved its ID, other fields and `socotra` suffix.
- Imported six remaining ACTIVE metaobjects with dedicated template suffixes and verified READY Shopify File listing images. Djibouti, Gabon, Los Roques and Socotra Fly Fishing are `available`; Nubian Reef and Nubian Flat are `closed`, matching the legacy listing. No source proves `last slots`, so none uses it. Source map and API responses are under `data/destinations/`.
- Added six individual Theme Editor templates and status badges on listing and detail hero. Home Djibouti/Gabon cards now link to native detail URLs. Avoided copying obsolete safety, travel, visa and booking claims from legacy pages.
- Admin audit returned seven ACTIVE entries, all with status, image reference and template suffix. Typecheck and isolated build pass. Theme Check passes with 16 existing localhost asset warnings; one intermediate run caught an unrelated product-card translation key while another working-tree edit was in flight. Final run has zero errors. User owns frontend and Theme Editor QA; theme code is not deployed.

## 2026-10-25 — PLP-001 / PDP-001: listing and product detail aligned to legacy

- Listing (`sections/collection.liquid`, `snippets/product-card.liquid`): legacy card (square black frame, contained image, vendor · type kicker, title, price row with arrow; quick buy now an opt-in section setting, default off). Sticky category subnav (shop menu setting; fallback All gear + collections, excluding `frontpage`), legacy intro (uppercase breadcrumb with chevrons, ruled eyebrow, large title, intro fallback), product-type chips (only render when the store exposes a `product_type` filter with 2+ values), "Filters & sort" trigger with active count, drawer with sort radios (2 columns) + collapsible filter groups + "N products" button, legacy active chips. Load more removed per user: numbered pagination (circular prev/next, heading-font page numbers, range summary); page change swaps the root in place and scrolls to the grid. Dead load-more TS and contracts removed.
- Found the same `DOMContentLoaded` race in collection/product/cart/search entrypoints (pagination clicks did full reloads). Added `ts/utils/ready.ts` `onReady()` and switched every entrypoint.
- Product (`sections/product.liquid`): Embla gallery (swipe, arrows, counter, thumbnails synced, variant featured media scrolls into view), square black frame, sticky media column; images via `image_url`/`image_tag` widths 400–1600 with `sizes` matched to the real column (690px max / 50vw / full width mobile), first image eager + high priority, 80/160px thumbnails. Legacy info column: breadcrumb with collection, ruled vendor · type eyebrow, price, stock dot, description, swatch-aware variant buttons, quantity stepper, dark add-to-cart with icon (sync now updates only the label span), note setting. Accordion section blocks (heading, rich text or page content, open by default) seeded with "Equipment advice" and "Ordering & delivery".
- Embla added (`embla-carousel`); generic `[data-carousel]` lazy-loaded by theme.ts. `home-card-grid` gained a "Photo carousel" layout (two per view, arrows), used for the PDP "Made for these moments" gallery.
- Validation: typecheck pass; Theme Check zero errors (16 existing warnings). Chrome desktop: listing grid/cards/drawer/pagination swap verified; PDP gallery arrows/counter/thumbnails, quantity stepper, icon kept on add to cart, accordions, photo carousel verified. Catalog variants currently have no featured media, so variant-to-image scrolling cannot be exercised until variant images are assigned in admin. "Ordering & delivery" copy is a neutral placeholder pending real shipping text.

## 2026-10-25 — SPEC-001: product specification normalization

- Audited 87 catalog products: 30 rods and 53 lures. Lures have 289 variants; 10 products expose multiple `Size` choices. Nine use length for Size, while Glide Popper uses weight. Source shipping weight is unsuitable as lure spec weight (120 lure variants are zero and other values often disagree).
- Created 11 `specs` metafield definitions (nine PRODUCT, two PRODUCTVARIANT), all storefront-readable. Used product fields for rod specs and variant fields for lure length/actual weight because Shopify Search & Discovery filters these directly. No per-product spec metaobject was created: its reference would filter by the whole entry rather than each numeric attribute.
- Matched description/title evidence to 257 lure variants, wrote 514 metafields in 22 atomic batches, and read all 257 variants back with zero mismatches. Added 21 evidenced lengths from Size options and three evidenced Craftbait weights from its title; readback matched all 24 partial values. Eight variants remain blank and 24 have only one dimension pending source review. Wrote and read eight fields on pilot rod Truth White Insight 7610; `recommended` drag stays separate from `maximum` drag. Existing descriptions and shipping weight unchanged.
- Source audits, schema, mutation journal and readback are in `data/catalog/`; model and unresolved cases in [PRODUCT-CONTENT-MODEL.md](PRODUCT-CONTENT-MODEL.md). Search & Discovery filter activation, remaining rods, and PDP description cleanup remain open. No browser/frontend QA performed.

## 2026-10-25 — SPEC-001: fill rod specifications

- Corrected prior pilot-only state after user feedback. Reviewed all 30 rod products against legacy text, and OceanSprinter 711RS against the official TRUTH JAPAN product specification. Recorded accepted values and omissions in `data/catalog/rod-spec-reviewed.json`.
- Wrote 182 new product metafields across 27 rods, five maker-sourced values on OceanSprinter 711RS, and 11 values for Orquestra (shared Japan origin on product, five distinct values on each of its two variants). Existing eight-field Truth White Insight 7610 pilot retained. All 30 rod products now have sourced structured values: 196 product metafields plus 10 variant metafields. Readback matched all 206 values with zero mismatches.
- Created five PRODUCTVARIANT rod definitions for Orquestra; total merchant-owned `specs` definitions now 16. Conflicting Kusanagi PE and ambiguous/approximate values remain blank, documented in [PRODUCT-CONTENT-MODEL.md](PRODUCT-CONTENT-MODEL.md). Descriptions unchanged; native Search & Discovery filter selection and PDP spec rendering still pending.
- Validation: GraphQL readback queries validated against Admin 2026-10; `bun run typecheck` pass; Theme Check pass with 18 existing warnings; repository build blocked by active dev lock, isolated production build pass at `/private/tmp/wildsea-rods-build-efq837q1`. No browser/Theme Editor QA performed, per user ownership.

## 2026-10-25 — COLOR-001: Color families and swatches

- Audited 126 distinct Color labels on 297 variants. Merchant chose one `Pattern / Natural` bucket for named and mixed-color patterns. Generated [exact map](../data/catalog/color-group-map.csv): 71 single-hue labels (152 variants), 55 pattern/mixed labels (145 variants), 14 resulting families.
- Created merchant-owned `wildsea_color_family` definition (`label`, optional `swatch_color`) and 14 entries. Created storefront-readable PRODUCTVARIANT `specs.color_family` metaobject-reference definition. Wrote 297 variant references in 13 atomic batches; readback matched 297/297. Source option labels and existing Search & Discovery app filter were untouched.
- Updated `sections/collection.liquid` for swatch images and Pattern / Natural gradient; `snippets/variant-picker.liquid` and `sections/product.liquid` for native or family swatches. Search & Discovery app still needs to select the new variant metafield visual filter. See [COLOR-GROUPING.md](COLOR-GROUPING.md).
- Validation: Admin 2026-10 GraphQL mutations/queries validated; 14 entries and 297 variant references independently read back; mapping generator self-check passed. `bun run typecheck` passed; Theme Check passed with 18 existing warnings; isolated `bun run build` passed at `/private/tmp/wildsea-colors-build-_icqfj21`. Shopify Liquid skill validator could not start because its bundled `@shopify/theme-check-common` dependency is missing; CLI Theme Check covered the Liquid files. No browser/Theme Editor QA performed, per user ownership.

## 2026-10-25 — DEST-001: Socotra page 1:1 with legacy socotra.js

- Rebuilt destination sections from the legacy markup/CSS: `destination-hero` (gradient hero, chevron breadcrumb, region + kicker eyebrow, sand second title line, intro, sand CTA + scroll link, recap strip with icons from the metaobject), new `destination-nav` (sticky dark anchor bar, active link follows scroll), `destination-editorial` (multi-line title, rich text, focus-point / spec-row / button blocks, photo + caption, reverse, flush top), `destination-cards` (one section, "Card style": numbered techniques + species strip, outlined seasons + wind note, trip options with "Label | Value" specs and dark variant, equipment spec cards + callout, inclusions lists), `destination-gallery` (group filter chips, count, featured tile, lightbox with prev/next/keys reusing the tile srcset), `destination-faq` (rotating plus), `destination-cta` (dark band, booking + brochure), new `destination-booking-bar` (fixed bottom). Shared `destination-top` and `destination-button` snippets; `destination-styles` rewritten from legacy CSS with the 12px floor. Image `sizes` set per slot.
- New entrypoint `metaobject.ts` (vite entries + layout router). `home-news` reused for "Latest news".
- Data entry: destinations definition gained `booking_url` and `brochure_url` (url). Socotra entry updated to legacy recap values (Oct–Nov / Mar–Apr; 6 full days · Standard trip; 4 anglers · 2 boats; Giant trevally · Popping) and mailto booking/brochure links (legacy used Netlify forms; real form/PDF still to provide). Saved under `data/destinations/add-link-fields.*` and `update-socotra-legacy.*`. Socotra template rewritten with all legacy copy (15 sections, 17 gallery photos with groups/captions).
- Fixes found while checking: anchor bar must be sticky on its `.shopify-section` wrapper; Tailwind preflight zeroes dialog margin (lightbox and home film dialog now `margin: auto`); ScrollTrigger positions went stale after lazy layout changes so later titles never revealed — `initMotion` now refreshes on body height changes. Liquid filter inside `render` (upload error reported by user) fixed in `destination-button`.
- Dev incident: editing `vite.config.js` restarted Vite and rebuilt the devtools mirror; `shopify theme dev` dropped remote snippets/sections ("Could not find asset snippets/…"). Touching the theme sources re-uploaded everything; page clean afterwards. Avoid config edits while dev runs, or touch sources after.
- Validation: typecheck pass; Theme Check zero errors (17 localhost warnings in generated vite-tag). Chrome desktop: every section checked against legacy, nav active state, gallery filter (Base camp → 4) and lightbox navigation, all 14 titles reveal on scroll. Mobile not checked by agent.
- Per user: header glass removed (backdrop-filter blur over the parallax hero caused scroll stutter). Solid backgrounds now: theme background on normal pages, #0a2021 on hero pages once scrolled, flat 28% dark tint over the hero at the top.
- Title clip reveal: forced <br> breaks became extra empty lines between SplitText line wrappers and masks clipped glyphs, so titles jumped when the split reverted. Breaks now become block spans before splitting; masks use overflow-clip-margin. Verified heights identical before/after reveal. Also removed backdrop blur from the booking bar and shop subnav, and parallax now tweens the img transform directly (composited) instead of a CSS variable: measured frame p95 34ms → 18ms on the Socotra page.

## 2026-10-25 — PLP-001: filter drawer (lures)

- Sort is now a select. Numeric metafield filters listed in the collection section setting "Filters shown as a range slider" (default `specs.lure_length_mm, specs.lure_weight_g, specs.rod_length_cm`) render as a two-thumb range over the values Shopify returns for the current results (sorted numerically, zero-count values skipped). Releasing a thumb ticks the matching value checkboxes (full range clears the filter) and the form auto-submits; without JS the checkboxes stay visible. Active chips collapse each range into one chip ("165 – 250 mm").
- Bug fixed: the "N products" button now closes the drawer (`collection-filters-apply`); auto-applied filter changes keep it open.
- Sticky subnavs (destination anchor bar, shop categories) moved up 1px so content no longer shows through the header's translucent bottom border.
- Validation: typecheck pass; Theme Check zero errors. Chrome /collections/lures: length 100–280 mm and weight 46–210 g ranges, 165–280 mm → 44 products, max moved → 41 products, one chip per range, drawer closes on apply and body scroll restored.

## 2026-10-25 — PLP-001: price slider, clear all, color-aware cards

- Price filter uses the same two-thumb UI (continuous, whole currency units, 0 → filter max) writing Shopify's native `filter.v.price.gte/lte` inputs; full range clears the bound. Number inputs remain without JS.
- "Clear all" worked but left the drawer open over the refreshed grid; it now closes the drawer. A "Clear all" link also sits after the active chips.
- Product card images switched to `object-fit: cover` (user request).
- Color filter: cards now show the first variant (available, with its own image preferred) whose `specs.color_family` matches the active color filter, using its image, price and `?variant=` link. Verified: Blue → 17 products, blue variant images. 273 of 289 lure variants currently have a variant image.
- Theme Check: the 632 "errors" were ValidJSON on agent data files under `data/catalog/`; `.theme-check.yml` now ignores `data/**` and `legacy_data/**`. Theme files: 0 errors, 18 known warnings.
- PDP flash on `?variant=` fixed: the gallery is rendered server-side on the selected variant image (track offset, counter, pressed thumbnail, eager/high-priority image), matching Embla startIndex, so nothing jumps after load. Variant/thumbnail changes now jump instantly instead of animating across lazy slides, and remaining gallery images are switched to eager at idle. Verified on hammerhead-sharapoa-250-slim-lv: server track at -300% (slide 4), variant click lands on slide 3 within two frames.

## 2026-10-25 — SITE-001: About page (/pages/about)

- Native Page created via Admin API: "About", handle `about`, template suffix `about`, published, empty body (content lives in the Theme Editor), SEO title/description via `global.title_tag` / `global.description_tag`. ID `gid://shopify/Page/162999959665`; request/response in `data/pages/`.
- `templates/page.about.json` follows legacy `aboutPage()` with facts from wildseaexpedition.com/en/about: page hero ("Born to explore."), story editorial (why us + mission, focus points), statement band ("Go further. Feel more. Leave less."), ecology editorial (barbless hooks, release, conservation link), team (5 guides: roles and short bios rewritten from the live site facts), partners (BKK Hooks, Glide Tackle, IATI Travel Insurance, Maguro Pro Shop with links), Instagram gallery (reused home-card-grid).
- New reusable sections: `page-hero`, `page-quote` (Statement), `page-team`, `page-partners`. `destination-editorial` renamed "Editorial story" and accepts bundled about/news photos too. Converted `about-0` (480/960/1500), `about-2`, `about-10`…`about-14` (480/960) from `../public/images` to WebP; `home-image` knows their sizes.
- Header: new setting "Page templates with a full-bleed hero" (default `about`) so the header overlays the About hero like legacy. Fallback About links in header/footer and the home story link now point to `/pages/about`.
- Validation: Theme Check zero errors (18 known warnings). Chrome desktop: 7 sections render, title "About us — Wild Sea Expeditions", hero uses the 1500w asset, header overlay on hero. Live site's own copy was used as source facts, not reproduced verbatim; merchant should review bios.

## 2026-10-25 — SITE-001: About page, round 2

- Source: `legacy_data/squarepsace.xml` (Squarespace WordPress export) `/en/about` item. Uploaded to Shopify Files with stable names (`data/pages/about-files.*`): 6 original hero slides, 5 original team portraits, 4 partner logos (Shopify converted some to WebP; template references use the stored names).
- `page-hero` gained Slide blocks: crossfade slideshow (interval setting, dots, autoplay paused for reduced motion and hidden tabs, next slide preloaded), first slide eager/high priority, parallax moves the whole slide layer. About hero uses the 6 original slides.
- Team: short bio on the card + "Read more" opening a modal (sticky portrait left, full bio right, close button / backdrop / Esc). Full bios restored from the original site text with light copy-editing; Johan's nationality (Norway) now from source.
- Partners: logos from the original site; new "Logo tiles" setting, dark by default because the original logos are white.
- Statement band fixed: `.page-quote span` (meant for the caption) also hit the spans created by the title reveal, shrinking the quote to 12px. Caption now has its own class; typography reworked (larger, tighter, balanced, ruled caption). Same latent bug prevented on hero accent words via `span:not(.reveal-break)`.
- Validation: typecheck pass; Theme Check zero errors (18 known warnings). Chrome desktop: 6 slides advance every 6 s, modal opens with 3 paragraphs and closes, statement at ~106px, logos visible on dark tiles.
- Per user: About hero slideshow has no parallax; the active slide zooms slowly and constantly (1 → 1.1 over interval + 2 s, linear) and crossfades to the next. Zoom is a JS-added `is-zoom` class one frame after activation (the first slide is already active in the HTML); a leaving slide keeps its scale until faded out. Reduced motion: no zoom. Single-image page heroes keep parallax.


## 2026-11-08 — NEWS-001 / NEWS-002: import, navigation, layouts; stopped

- Imported and independently verified 20 native News articles and 416 Shopify-hosted photos. Source dates, authors, tags, summaries, covers and body content preserved. Importer/evidence in `scripts/import_news.ts` and `data/news/`. Fifteen linked article bodies absent; legacy review checklist in `data/news/missing-bodies.md`.
- Updated live Main menu News from Contact to News blog. Full readback confirms no other menu changes. Header/mobile/footer fallback URLs now native.
- Styled listing against parent reference. Chrome: 12 cards page 1, eight page 2, four on Socotra tag route; desktop/mobile geometry and News links pass. Destination filter chips remain missing.
- Wrote article layout preserving body/photos/credits and comments. Article Chrome check failed before verification; no article visual success claimed.
- Checks: Admin GraphQL schema validation passed; typecheck passed before final Liquid edits. Earlier Theme Check passed with warnings; final Theme Check fails with two UnsupportedDocTag errors in new blog/article section headers and one existing warning. Toolkit Liquid validator missing dependency. Repository build blocked by active dev lock; isolated build passed before final layout edits only.
- User stopped work and requested saved handoff. Updated HANDOFF/BRIEF/TODO; no commit/push/deployment. Preserve pre-existing assets/docs changes.


## 2026-11-08 — NEWS-003: article photo strips; ABOUT-002: content comparison

- Added article-only initialization in `frontend/entrypoints/ts/article.ts`; moves original image-only paragraph runs of 3+ into a Liquid template in `sections/article.liquid`. Reuses owned Embla with `loop`/`dragFree`, 420px desktop and 280px mobile, full viewport bleed, native previous/next buttons, no automatic scrolling. One/two-image runs retain existing layout; no-JS retains original content. Section load/unload lifecycle supported; hooks documented in AGENTS.
- Isolated senior review flagged duplicate generic carousel initialization and loop fallback with insufficient widths; used owned carousels and 55%/85% slide widths. Fixed frames use cover cropping.
- `scripts/check-article-carousel.mjs` passes against Chrome 9346/local preview: Djibouti groups [3,3,5], all 16 images retained, viewport-edge geometry/no document overflow at 1440 and 390px, repeated wrap navigation, 1/2/3-image threshold and text/caption boundaries, repeated section load. First test attempt had a fixture-string escape error; corrected and reran successfully.
- `bun run typecheck` passed. Repository `bun run build` blocked by active development lock PID 51835; isolated production build passed in `/private/tmp/wildsea-article-build-bxdcngpr` with final source. Generated production files not copied over active dev state. `bun run theme-check` passed with 18 existing warnings (17 dev URLs, one gallery asset). Added blog/article to the existing section LiquidDoc compatibility exclusions; previously these caused two checker errors. Toolkit Liquid validator remains unavailable due to missing `@shopify/theme-check-common`.
- User then requested About content comparison. Read exported About markdown/JSON, local template and live browser DOM including all five hidden modal biographies. Forced image decoding: all 27 rendered image nodes loaded. Six hero slides, five portraits and four partner logos traced to import request source URLs. Findings recorded in `docs/ABOUT-CONTENT-AUDIT.md`; no About content edits.
- No commit, push or production deployment. Existing working-tree changes preserved.


## 2026-11-08 — ABOUT-003: original copy; DEST-002: closed photo badges

- Restored `templates/page.about.json` story heading to Why us, cleared replacement kicker/points, and replaced shortened text with three exact original Why us paragraphs plus a Mission subheading and both original Mission paragraphs. Source `data/legacy_website/pages/75156ef5d1560fb3.md`; retained source's “more than 12 years” wording as requested. Same existing section/photo; no new layout or JS. Exact paragraph equality checked locally; all five source paragraphs and both headings verified in live preview DOM.
- User then requested prominent closed labels on destination listing photos. Moved existing `closed` badge inside photo wrapper in `sections/destination-listing.liquid`; scoped overlay styling in `snippets/destination-styles.liquid` uses solid sand/dark colors, 16px inset, bounded width and full opacity. Last-slots behavior unchanged; no new hooks.
- Isolated senior reviews passed both approaches. Chrome on local `/pages/destinations`: seven cards, exactly two photo badges (Nubian Flat/Reef), no closed body badges, label bounds inside photos, opaque absolute placement and 12px font, no page overflow at 1440px and 390px. Mobile screenshot inspected: `/private/tmp/wildsea-closed-badges-390.png`; desktop counterpart also saved.
- Final `bun run typecheck` passed. Final `bun run theme-check` passed with 18 existing warnings. Final isolated production build passed in `/private/tmp/wildsea-article-build-bxdcngpr` after copying final About template, destination listing section and shared stylesheet. Active dev server/lock preserved; no production assets copied back over dev state. `git diff --check` passed. Toolkit Liquid validator still has the previously recorded missing dependency. No commit/push/deployment.

## 2026-11-08 — Destination content from legacy export

- Article strips: Embla loop removed, uncropped variable-width slides, centred when static.
- Six destination templates populated from `data/legacy_website` via `scripts/build_destination_templates.py`; 99 photos uploaded READY; six metaobjects updated (booking/brochure mailto, missing season/duration). Socotra news → native articles. See DESTINATIONS.md.
- Validation: all seven destination pages HTTP 200 on 127.0.0.1:9292, 0 Liquid errors, every planned image and news article rendered; Chrome desktop check of Djibouti and Nubian Reef hero/liveaboard. Theme Check: 0 errors, 18 existing warnings. Mobile/Theme Editor QA with user. No build, commit or push.
