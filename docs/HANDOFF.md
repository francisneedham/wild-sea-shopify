# Handoff

Last updated: 2026-11-08

## Latest session — About original content and destination badges

- ABOUT-003 complete: Why us (three paragraphs) and Mission (two paragraphs) restored verbatim from legacy export in `templates/page.about.json`. Original headings restored, replacement summary points removed; existing photo/layout retained. Exact source equality and local preview DOM verified.
- DEST-002 complete: `/pages/destinations` closed badges now overlay photos, opaque sand background/dark text, top-left 16px inset. Nubian Flat/Reef checked at 1440/390px: label containment, no duplicate body badges, no overflow; mobile screenshot inspected.
- Final typecheck, CLI Theme Check (18 existing warnings), isolated final-source production build and diff whitespace check pass. Development server still owns repository build lock; generated production assets were not copied back. Rebuild after stopping dev before branch deployment. No commit/push/deployment.
- Remaining About audit findings: Instagram handle/gallery mismatch and added slogans/ecology material remain; user only requested Why us/Mission restoration. Other pending project tasks below remain open.

## Previous session — article photo strips and About content audit

- User resumed with 3+ consecutive article images → looping Embla, drag/swipe only, fixed height and full bleed. Implemented in article TS/section; NEWS-003 complete. Height 420px desktop/280px mobile, 55%/85% slide frames use cover cropping.
- Browser regression `node scripts/check-article-carousel.mjs` passes with Chrome debug port 9346 and Shopify preview on 9292. Typecheck, isolated final-source production build and Theme Check pass (18 existing warnings). Repository build blocked by active dev lock; generated production assets not copied back. Rebuild after stopping dev before branch deployment.
- User then requested About content comparison. ABOUT-002 audit complete; see [ABOUT-CONTENT-AUDIT.md](ABOUT-CONTENT-AUDIT.md). Main About copy is condensed/rephrased, Mission folded into story, new slogans, different Instagram handle/gallery. Five complete modal bios, six original hero slides, four partners retained. All 27 rendered image nodes decoded successfully. About content unchanged.
- Next: user reviews About findings; restore source wording/links only if requested. Remaining News import/listing work below remains open. No commit/push/deployment.

## Previous session — News; stopped at user request

User requested stopping implementation and saving handoff. Resume only when requested. Older project state and validation summaries below predate this session.

### Completed

- Imported and independently verified all **20 full exported news articles** into native Shopify `/blogs/news`, blog ID `gid://shopify/Blog/93220733041`. Preserved titles, published authors, tags, summaries, listing covers, body text/photo order and editorial credits. Removed old title/date/byline/navigation from bodies. Dates recovered from exported listings (2025-06-26 through 2026-11-05); original time unavailable, assigned 12:00 UTC.
- **416 photos** copied into Shopify Files and verified READY: 396 body references plus 20 covers. Body URLs rewritten to Shopify CDN. One cover-download timeout interrupted first import; rerun reused existing articles/files and completed.
- Importer: `scripts/import_news.ts`, Bun 1.4+ Markdown renderer, dry run by default; `--apply` writes and skips existing handles. Evidence: `data/news/manifest.json`, `journal.json`, `report.json`, GraphQL and request/response files. Source: `data/legacy_website/pages.json`, SHA-256 `6f59d3521c85fd22b9437c6e491732199df7bbf9c68e461943c137987d3407e0`.
- **15 linked older articles lack detail bodies in the export**; none imported as empty articles. All 20 imported bodies are nonempty. User requested legacy links to review: [missing-bodies.md](../data/news/missing-bodies.md). Full archive import remains incomplete until those bodies are recovered or explicitly excluded.
- Live Main menu News item `gid://shopify/MenuItem/553595175025` changed from Contact to native BLOG resource. Full menu readback matched before snapshot except this item; all other items/order preserved. Existing About item still points to Contact, outside requested change. Header desktop/mobile and footer fallback links now use `blogs['news'].url`.

### Layout work and unresolved checks

- `sections/blog.liquid`: parent `../src/main.js` `newsPage()`/`newsCard()` layout, editorial intro, two-column photo cards, date/tag, excerpt, native pagination (12/page), editable copy/filters/page size/scheme. Mobile single column, 12px type floor.
- Chrome passed listing 12 cards, page 2 eight cards, native `/tagged/socotra` four cards, desktop two columns and mobile 390px one column without horizontal overflow/Liquid errors. Header desktop/mobile News resolves `/blogs/news`. Screenshots: `/private/tmp/wildsea-news-listing-desktop.png` and `/private/tmp/wildsea-news-listing-mobile.png`.
- **Listing filter bar shows only “All stories”**. Configured destination chips did not render, although native tag filtering works. Investigate rendered `section.settings.filter_tags` and `blog.all_tags`; no fix verified.
- Latest scope: style `/blogs/news/socotra-uncovered-new-frontiers-in-fly-fishing`. `sections/article.liquid` edited with centered heading/date/published byline, wide cover, 720px prose, photo sequences, tags/adjacent links/related cards; original content and native comments retained. **Article layout unverified**: Chrome script's article step returned undefined and failed before assertions/screenshots. Source has 25 body photos; preserve published Robert byline plus body credits Nicola Vitali/Johan PerssonFriberg.
- Final `bun run theme-check`: **2 UnsupportedDocTag errors** on new section LiquidDoc headers (`blog.liquid`, `article.liquid`), one existing RemoteAsset warning. Repo requires section LiquidDoc but installed checker rejects it; investigate checker/CLI version and preview sync. Earlier pre-layout Theme Check passed with 18 warnings (dev URLs and gallery). Do not claim final checks pass.
- Admin GraphQL operations passed toolkit schema validation. Toolkit Liquid validator unavailable: missing `@shopify/theme-check-common`. `bun run typecheck` passed before final Liquid presentation edits; storefront TS unchanged.
- Repository build blocked by active dev lock PID 33081; user server untouched. Isolated production build in `/private/tmp/wildsea-news-build-l9nld956` passed **before blog/article layout edits**. Final layout build not run. No generated assets copied back, commit, push or production deployment.
- Existing generated assets/docs changes predated this session. Session changes: importer, `data/news/`, `sections/blog.liquid`, `sections/article.liquid`, header/footer fallback links. Home news selection unchanged. Temporary headless Chrome port 9345 stopped at handoff.

### Next action when user resumes

1. Resolve article preview/sync and LiquidDoc/checker compatibility; verify article desktop/mobile, all photos and credits.
2. Fix absent listing destination chips; verify active state and filtered pagination.
3. Run final Theme Check/typecheck/build and touched-template smoke checks. Recopy final sections for isolated build if dev remains active.
4. Merchant reviews the 15 missing-body legacy URLs; recover detail export for later import.

## Current state

- Rod filters: maximum drag (`specs.rod_drag_max_kg`), supported PE (`specs.rod_pe_supported`), and exact text casting weight (`specs.rod_casting_weight`) are variant metafields. Final readback: PE 30/31, casting 29/31, max drag 18/31. Select these three PRODUCTVARIANT filters in Search & Discovery; app configuration and user storefront QA remain open. See [PRODUCT-CONTENT-MODEL.md](PRODUCT-CONTENT-MODEL.md) and [`data/catalog/pe-filter/`](../data/catalog/pe-filter/).
- Five corresponding product definitions/123 values and obsolete variant `rod_cast_min_g`/`rod_cast_max_g` definitions/54 values are removed. All 336 variants were audited before casting cleanup; final readback confirms filter values unchanged. PE min/max stay on variants for the PDP range. See [DECISIONS.md](DECISIONS.md).
- PDP specs: `snippets/product-specifications.liquid` renders populated product and selected-variant metafields below description; `product/sync.ts` swaps variant row groups. Jumprize Monster Absorber shows 8'2", PE 6–10, cast 60–180 g, max drag 18 kg in local HTML. Orquestra's two model groups and PE 0.8–2.5 formatting checked. Typecheck, Theme Check, and isolated build passed. Merchant frontend QA and legacy description cleanup pending.
- Casting-weight audit: 31 rod models, 25 complete intervals, four maximum-only, two missing. Merchant chose exact text ranges. Rod length display already has a label field; two legacy labels still use metres and await source-equivalent feet review.
- Lure variant media: 273/289 attached and independently read back; 16 unresolved legacy conflicts/missing photos. See [VARIANT-MEDIA.md](VARIANT-MEDIA.md). This includes the missing Nemo image tracked by CATALOG-MEDIA-001.
- Lure filtering: `specs.lure_types` and `specs.lure_buoyancy` definitions created; 64 values across 53 products read back exactly. Search & Discovery selection and user frontend QA pending. See [LURE-FILTERS.md](LURE-FILTERS.md).
- Vendor: merchant resolved labels; 85 fields updated and all 87 products independently read back. `Glide Tackle`, `MC Works` collaborations, `SOHO Trippers x Fish Trippers Village` for Concierto, and canonical brand spellings applied. See [VENDOR-REVIEW.md](VENDOR-REVIEW.md).
- CATALOG-001 complete. Final store audit: 87 ACTIVE products on Online Store and POS, 336 variants, 407 stock units. 387 of 388 source gallery references are ready; one original URL returns HTTP 404. Evidence: [live import report](../data/catalog/live-import-report.json) and `data/catalog/live-run/`. Do not rerun creation.
- Frontend (header, footer/pre-footer, home hero, PLP, PDP, Socotra, About) aligned to the legacy theme and checked by the agent in Chrome on desktop at user request; mobile and Theme Editor QA still with the user. Details under "Latest session (frontend)" below.
- Scope: migrate the parent frontend into a native Wild Sea Expeditions Shopify theme, English first. Parent source is Vite/vanilla JS rather than Nuxt.
- Destination model uses merchant-owned `destinations` metaobject with one dedicated template per entry. All seven legacy expeditions now imported; two Sudan entries marked `closed`. See [DESTINATIONS.md](DESTINATIONS.md).
- FND-001 code complete; user frontend/Theme Editor QA pending. Branding/favicon/social image controls, Shopify fonts, schemes, layout variables, header/footer/custom-section scheme pickers, and social links are implemented. Real brand assets still need selection in the editor.
- HOME-001 code complete; user QA pending. Eight editable home sections now use sourced legacy content and responsive local WebP imagery. See [HOME-CONTENT.md](HOME-CONTENT.md) for editor controls and provenance.
- User reported upload failures after the initial home work. Four invalid external URL schema defaults were moved into presets in hero/story/news; template re-saved for sync. Block type `story` is correctly defined locally. Static checks/build pass; successful remote upload still needs confirmation.
- Latest validation: typecheck and repository production build pass. Theme Check inspected 93 files: 0 errors, 1 RemoteAsset warning in `sections/destination-gallery.liquid`. Build refreshed generated assets and `snippets/vite-tag.liquid`; no commit or push performed. `.theme-check.yml` ignores `data/**` and `legacy_data/**`.
- Detailed outcomes and toolkit-validator limitation: latest entry in [PROGRESS.md](PROGRESS.md).

## Working tree context

At session start, branch was `main` with existing changes in `.agents/skills/**`, `skills-lock.json`, `snippets/vite-tag.liquid`, and a deleted `example.shopify.theme.toml`. Preserve these changes; do not infer their intent or readiness. Recheck branch and status when resuming.

## Blockers / unknowns

- Catalog access resolved: current CLI runs through `bunx --bun @shopify/cli@latest`; user authorized Admin scopes. Preflight confirmed the correct EUR store, empty initial catalog, one active fulfillment location (Shop location, ID 80787898481), and Online Store/POS publications. Local Shopify plugin is installed/enabled but its MCP tools are not exposed in this session. Source still has 122 zero-weight variants and two uncategorized products; no weights/categories were invented.
- User owns final frontend checks. On 2026-10-25 the user asked the agent to use Chrome on `http://127.0.0.1:9292` ("guarda pure in chrome"); desktop checks since then are agent-run. Mobile and Theme Editor QA remain the user's.
- Editing `vite.config.js` while `bun run dev` runs restarts Vite, rebuilds the devtools mirror and can drop snippets/sections from the remote dev theme ("Could not find asset snippets/…"). Touch theme sources (or restart dev) to re-upload.
- Expedition enquiry versus paid booking, service integrations, catalog reconciliation, confirmed departures, and release criteria remain unresolved.
- Store definition ID `gid://shopify/MetaobjectDefinition/37090918513` (type `destinations`) now includes `listing_image`, `region`, `technique`, and validated `status` (`available`, `last slots`, `closed`). All seven entries ACTIVE; Socotra ID `gid://shopify/Metaobject/650226630769` preserved. Listing Page ID `gid://shopify/Page/162994716785` published. Saved API operations, entry IDs and audit: `data/destinations/`. Theme code is local; sync/deploy and user QA pending.
- Home Destinations, Socotra, Djibouti and Gabon cards now target native pages. Categories and news can select Shopify resources. Newsletter is native Shopify signup; no submission/delivery QA yet.
- No commit, push, or production deployment was performed. Before branch-linked release, review and commit generated assets with the theme code, then push through the branch flow.

## Latest session (frontend)

- Header: legacy layout, compact 72/60px, solid backgrounds (no backdrop blur: it stuttered over parallax), hero overlay on home, destination pages and page templates listed in the header setting (default `about`). Right-hand mobile drawer. Store menus still unset (header shows store default menu; footer columns use fallbacks); social URLs empty.
- Footer group: newsletter pre-footer (site-wide, hidden on 404/policy) + legacy footer with assurance blocks.
- Motion: Lenis on the GSAP ticker, ScrollTrigger reveals (`title` SplitText line masks, `image` scale only, `default`, `fade`), composited parallax, triggers refresh on page-height changes. Type scale with a 12px floor. Entrypoints start with `onReady()`.
- Home hero 1:1 with legacy (YouTube background video, film modal, manifesto strip).
- PLP: legacy cards (square, cover, vendor · type, filtered colour variant image/price/link), sticky category bar, Filters & sort drawer (sort select, range sliders for price / lure length / lure weight, collapsible groups, one chip per range, Clear all and apply both close the drawer), numbered pagination.
- PDP: Embla gallery (server-rendered on the selected variant, instant variant jumps, idle preload), legacy info column, quantity stepper, accordion blocks, photo carousel.
- Socotra destination page 1:1 with legacy: 15 sections, anchor bar, gallery filters + lightbox, booking bar. Destination buttons read metaobject `booking_url` / `brochure_url` (currently mailto placeholders).
- About page `/pages/about` (native page, Theme Editor only): slideshow hero with slow zoom, story/ecology editorials, statement band, team with bio modal, partners with original logos (dark tiles), Instagram grid. Images in Shopify Files (`data/pages/`).

## Earlier session (product specs import)

- `SPEC-001` remains in progress. Initial import populated both lure dimensions on 257 of 289 variants, one dimension on another 24, and sourced rod specs across all 30 rod products. Later rod migrations moved PE, casting weight and maximum drag to variants and removed obsolete definitions; use **Current state** above for live ownership. Initial import journal: `data/catalog/rod-spec-reviewed.json`, `data/catalog/spec-definitions/`, `data/catalog/spec-write/`; final model: [PRODUCT-CONTENT-MODEL.md](PRODUCT-CONTENT-MODEL.md).
- Eight lure variants remain blank and 24 have only one sourced dimension. Ambiguous rod fields remain blank (Kusanagi PE, Onikiri drag, Rodcom cast, Raging Bull 98XS2 length, approximate OceanSprinter drag). Existing product descriptions and shipping weights were preserved. Search & Discovery selection, duplicate legacy description cleanup, and user frontend QA remain open; PDP specification display is implemented.

## Latest session (color grouping)

- `COLOR-001` in progress. Merchant chose one `Pattern / Natural` family for named and mixed lure patterns. Audited 126 exact Color labels across 297 variants. Created 14 merchant-owned `wildsea_color_family` entries and one storefront-readable PRODUCTVARIANT `specs.color_family` metaobject-reference definition. Wrote and read back all 297 variant references with zero mismatches. Exact map: `data/catalog/color-group-map.csv`; API journal: `data/catalog/color-family/`; setup: [COLOR-GROUPING.md](COLOR-GROUPING.md).
- `sections/collection.liquid` now supports image swatches and the Pattern / Natural gradient; `snippets/variant-picker.liquid` uses native or variant family swatches. Original Color option labels remain unchanged. Search & Discovery must be switched from the raw Color option filter to the Color family variant metafield visual filter in its app UI. User owns storefront/Theme Editor QA.

## Next action

Frontend: user checks mobile + Theme Editor for header, PLP drawer/sliders, PDP gallery, Socotra and About; configure main/footer menus and social links; provide real booking form/brochure URLs per destination (replace mailto placeholders) and review About bios and FAQ copy. Catalog/specs:

Select the Color family visual filter plus the three rod PRODUCTVARIANT filters (Maximum drag, Line PE, Casting weight) in Search & Discovery, then user checks collection filters and PDP swatches. Review unresolved spec fields and clean duplicated description text; PDP spec table already renders. Separately configure menus and sync/deploy destination theme code; replace missing catalog photo when source asset supplied.
