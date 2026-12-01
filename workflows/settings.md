# lean-seo Settings Workflow

Configure a lean-seo SEO surface — metadata, generated OG images, schema, markdown-for-agents, or crawl/permalinks/linking — for a Voxel CPT, correctly and site-agnostically. This is a **routing** workflow: pick the surface, then follow that route's phases. Every route shares one substrate (option store + field catalog + Voxel guard layer) documented in [`../references/voxel/lean-seo-settings-substrate.md`](../references/voxel/lean-seo-settings-substrate.md) — read it before any route.

Mandatory companion reads before configuring: the substrate reference (above), plus the one surface reference for your route (linked per route below). These describe storage and resolvers; use [Command surface](../references/core/command-surface.md#wpdev-mcp-vs-cli) for execution. Linked examples of direct option writes or PHP calls are implementation notes, not operating paths.

## When to run this workflow

- "Configure lean-seo title/description/OG for the `<cpt>` CPT"
- "Set up JSON-LD schema for `<cpt>` / add a Voxel relation to the schema graph"
- "The markdown-for-agents `.md` twin is missing content" (routes to the markdown surface)
- "Add this CPT to the sitemap / noindex it / fix its permalink parent"
- "Audit whether lean-seo is configured well for this site's CPTs"

Own Lean SEO's projection, not the values it reads: for visible Q&A use [FAQ](faq-authoring.md),
for new field copy use [content generation](content-generation.md), and for an existing
CPT's missing definition use [CPT repair](cpt-repair.md). Configure against verified live
fields. A wrong Elementor tree or Cloudflare cache policy belongs to its own owner.
For configuration inspection only, run the shared preflight, compare current output to
the selected surface's reference, and use Phase V's read-only checks; skip writes,
regeneration and purges. Report evidence and gaps, not a converged configuration.

## Hard stops

Halt and resolve before mutating:

- Site slug or target CPT/taxonomy is unknown.
- The CPT's field/relation keys have not been read from the live field catalog (`lean_seo_available_field_groups`) — never guess a Voxel field key.
- You are about to write with the wrong token dialect for the surface (see substrate §token dialects).
- No discovered owner operation preserves the scoped write, validation and recovery. Report the blocked capability; do not substitute a storage edit. A native settings screen may be a separate operator handoff, not an automation pass.
- Verification (Phase V) cannot run.

## Entry criteria (all routes)

1. MCP discovery confirms the exact workspace/site and available capabilities.
2. Owner evidence confirms Voxel and Lean SEO (including the module in scope) are active.
3. The target CPT exists and is public (or in `sitemap_extra_types`).
4. You know which **surface** you are configuring → pick the route.

## Route table

| Surface | Route | Surface reference | Option / store |
|---|---|---|---|
| Title, description, canonical, OG/Twitter, per-CPT noindex | §Route M — Metadata | [`lean-seo-metadata.md`](../references/voxel/lean-seo-metadata.md) | `lean_seo_meta` |
| Dynamic generated OG cards, featured-image composition, EF branding | §Route O — OG Images | [`lean-seo-og-images.md`](../references/voxel/lean-seo-og-images.md) | `lean_seo_og_images` (separate from metadata fallbacks) |
| JSON-LD structured data (incl. Voxel relations) | §Route S — Schema | [`lean-seo-schema.md`](../references/voxel/lean-seo-schema.md) | `lean_seo_schema:{target}` (+ index `lean_seo_schema_targets`) |
| Markdown-for-agents `.md` twin | §Route K — Markdown | [`lean-seo-markdown.md`](../references/voxel/lean-seo-markdown.md) | `lean_seo_markdown_field_maps` (JSON string) |
| Sitemap / robots / noindex / permalink parent / internal linking | §Route C — Crawl & Permalinks | [`crawl-permalinks-linking-reference.md`](../references/voxel/lean-seo-crawl-permalinks.md) | `lean_seo_crawl` / `lean_seo_noindex` / `lean_seo_tweak` (lists) / `lean_seo_permalink_default` / `lean_seo_linking` |

**Other surfaces (no CPT-routing needed — read the reference and apply directly):** 301 redirects → [`lean-seo-redirects.md`](../references/voxel/lean-seo-redirects.md); analytics + Search Console/Bing/Yandex verification → [`lean-seo-code.md`](../references/voxel/lean-seo-code.md); WebP/image handling → [`lean-seo-media.md`](../references/voxel/lean-seo-media.md); SEO-safe 503 maintenance → [`lean-seo-maintenance.md`](../references/voxel/lean-seo-maintenance.md); cache purge / Last-Modified epoch → [`lean-seo-purge.md`](../references/voxel/lean-seo-purge.md). These are per-site or automatic, not per-CPT, so they skip the Phase-0→V routing below — but still verify the rendered/served result.

---

## Phase 0 — Shared preflight (every route)

**Entry:** Entry criteria met; route chosen.

**Actions:**

1. Read the live target’s field catalog through the selected owner. The Lean SEO
   picker is backed by `lean_seo_available_field_groups`; use only entries valid
   in that surface. For schema, use the discovered `schema_catalog`.
2. Read the current scoped config and capture recovery evidence. Storage names in
   the table identify state, not write APIs. Missing authoritative readback blocks
   the affected mutation.
3. **Confirm the token dialect** for this surface from the substrate reference (§token dialects). Wrong dialect is the #1 misconfiguration.

**Exit:** You have the CPT's field-key inventory and the current stored config for the route.

---

## Route M — Metadata

Reference: [`lean-seo-metadata.md`](../references/voxel/lean-seo-metadata.md). Dialect: `%token%`.

**Entry:** Phase 0 done. Catalog + current `lean_seo_meta` in hand.

**Actions:**

1. **Pick the kinds to set** from `lean_seo_meta_setting_kinds()` — typically `TITLE_TEMPLATE`, `DESC_TEMPLATE`, `OG_TYPE`, `DEFAULT_OG_IMAGE`, and any `noindex_*`.
2. **Author templates in `%token%`** using only tokens from the Phase-0 catalog (`%title%`, `%excerpt%`, `%{voxel_field}%`, `%site_name%`, `%sep%`). For a full Voxel dynamic tag, use the `%vx(@post(key))%` wrapper — a bare `%key%` only does a meta fallback. Prefer native fields (`%title%`, `%excerpt%`) over Voxel fields when both carry the SERP-worthy text.
3. Scope the edit by bare CPT slug or `taxonomy-<slug>`; global kinds use bare
   keys. An OG fallback is an attachment ID, not a URL. The native Metadata
   settings handler owns the validated settings-store write. If discovery does
   not yield an equivalent guarded operation, leave the change to a separately
   authorized operator in the Metadata screen.

**Exit:** Owner readback shows the reviewed scoped settings and preserved neighbors.

---

## Route O — OG Images

This route owns Lean SEO profile/generated-card behavior. For a new source image file
or attachment, use [image generation](image-generation.md) and take its verified
attachment ID; do not rerun authoring to change a resolver.

Reference: [`lean-seo-og-images.md`](../references/voxel/lean-seo-og-images.md). Dialect: typed native `@source` bindings in ordered slot fallback chains, not metadata `%token%` strings.

**Entry:** Phase 0 done; public targets, dynamic catalogs and exact profile/default snapshots captured.

**Actions:**

1. Follow the reference's inventory → canonical design → save/preview/generate → public acceptance sequence. Complete SEO setup closes this route separately from metadata: a default image row is not dynamic generated-card configuration.
2. Inherit EF branding, bind subject featured images dynamically, and prove missing-photo fallback and actual font output before bulk backfill.
3. Reconcile every published subject with ready generated state and its served OG/Twitter image. Keep empty targets, font warnings, queued work and failed generation explicit.

**Exit:** Required subjects are generated and publicly verified, representative admin previews and image pixels are accepted, and rollback/readback evidence exists. Continue to applicable Phase V checks; OG-only work does not require unrelated sitemap/schema changes.

---

## Route S — Schema

Reference: [`lean-seo-schema.md`](../references/voxel/lean-seo-schema.md). Dialect: `prefix:key|transform`.

**Entry:** Phase 0 done. Catalog and current per-target schema in hand.

**Actions:**

1. **Choose the `@type`** (or `@graph` of types) for the CPT from the schema.org vocabulary the module allows (`vocabulary.php`).
2. **Preflight every referenced live Voxel field definition.** Blueprint deployment
   alone does not apply `voxel:post_types`. For a missing field, hold the dependent
   projection and hand off the exact CPT/key/shape to [CPT repair](cpt-repair.md).
   Resume after a fresh owner read confirms the live definition. Field provisioning does not authorize entity writes.
3. **Map each schema property to a source string** using the Phase-0 keys:
   - core → `post:title`, `post:permalink`, `post:date|iso8601`
   - Voxel field → `voxel:<key>` (dot-path for structured values, e.g. `voxel:location.address`)
   - Voxel relation as a list → `{ "@each": "relation:<rel_key>", "value": { ... "related:title" ... } }`
   - single related field → `relation_field:<rel_key>.<field_key>`
   - ancestry → `hierarchy:...`; literal → `@value:...`; reference → `@ref:...`
4. **Validate mentally against `voxel:` vs `meta:`** — always `voxel:` for Voxel fields; `relation:` needs an `@each` wrapper (never assign a bare ID array to a property).
5. Use the [schema contract](../references/core/command-surface.md#schema-lean-seo)
   for preview, authorized apply and readback. The schema store maintains the
   target index. A rejected preview or write blocks apply.

**Exit:** Owner readback matches the reviewed per-target config and preview resolved
its sources on the intended subject.

---

## Route K — Markdown

Reference: [`lean-seo-markdown.md`](../references/voxel/lean-seo-markdown.md). Dialect: `@post(key)` in `dtag_fields`. Option: `lean_seo_markdown_field_maps` (standalone JSON string, per-CPT map).

**Entry:** Phase 0 done. Current `lean_seo_markdown_field_maps` in hand.

**Actions:**

1. **Assemble the per-CPT map** from the shapes `text_fields`, `sections`, `repeaters`, `dtag_fields`, `relations` (see reference). Reference only Phase-0 field/relation keys. For repeaters whose row keys differ from the conventional `title`/`question` + `description`/`answer` shape, configure an explicit projection with `label`, `title`, `body`, `url`, and optional `columns` (`field_key => reader label`). Keep the legacy `field_key => section label` form only for conventional rows.
2. **Prefer structured field ownership for reader content.** A CPT with no configured field map always uses the rendered-page HTML-to-Markdown path; this applies uniformly to built-in posts and custom post types and is not a setting. Once any field map is configured, structured fields become the sole output owner; there is no fallback toggle or mixed structured/rendered path. Cover the CPT's complete reader-facing article before saving its first map. For content only available through the rendered template, configure `@post(lean_seo:rendered_html)` explicitly in a `dtag_fields` body. A nonempty `.md` response does not prove a complete map: verify expected repeater rows appear as native reader-facing Markdown sections rather than only inside JSON-LD or incidentally in rendered prose.
3. Save only through a discovered operation equivalent to the Lean SEO Markdown
   Fields handler (`markdown_field_map_save`). If none is exposed with the required
   gates, report automation blocked; the native Markdown Fields screen is an
   operator handoff. Read back the target and confirm other maps were preserved.

**Exit:** Owner readback confirms the CPT map; Phase V confirms rendered parity.

---

## Route C — Crawl & Permalinks

Reference: [`crawl-permalinks-linking-reference.md`](../references/voxel/lean-seo-crawl-permalinks.md).

**Entry:** Phase 0 done. Current `lean_seo_crawl` / `lean_seo_noindex` / `lean_seo_permalink_default` in hand.

**Actions:**

1. **Sitemap inclusion** — public CPTs are auto-included; use the native settings owner for additions to `tweak` → `sitemap_extra_types` or exclusions via `sitemap_exclude_types`.
2. **Noindex** — set the `NOINDEX_POST_TYPE` meta kind (or a `noindex_*` rule) to exclude the CPT / state from indexing (this also drops it from the sitemap + llms).
3. **Permalink parent** — use the [default-parent configuration gate](../references/voxel/lean-seo-crawl-permalinks.md#per-cpt-default-parent).
   Verify the live parent-source selector, persisted mapping and published destination.
   Default-parent or noindex settings do not authorize existing-record changes. For
   an impact report, use the [read-only backfill preview](../references/voxel/lean-seo-crawl-permalinks.md#full-existing-record-parent-backfill)
   and stop before apply. For a separately approved retroactive change, that gate
   governs the exact parent, opt-out and URI write sets.
4. **Internal linking** — enable the module; suggestions are generated and require manual approval in the admin.
5. **Verify sitemap rollout** — for emitter changes, use the authorized deploy, rewrite and cache owners. Check real sitemap XML for canonical featured-image `<image:loc>` with no deprecated `<image:title>` or `<image:caption>` children.

**Exit:** The approved config reads back; authorized `_lean_seo_uri` backfills read
back separately, rewrites are flushed where routing changed, and touched crawl/cache
outputs are fresh. Noindex-only work leaves hierarchy unchanged.

---

## Phase V — Verify (every route)

**Entry:** The route's write completed, or report-only preflight confirms the scope.
In report-only mode, only observe and report current stored and served state; no
apply, purge, flush or regeneration steps run.

**Actions:**

1. Read back the exact scoped config through its owner. Reconcile schema target
   inventory against separately proven per-target configs: an empty index beside
   valid configs is derived-index corruption. Report drift in inspection mode; an
   authorized repair must use the schema owner and preserve target configs.
2. A separately authorized editorial release belongs to [curation](curation.md#write-path-gate).
   Verify its record and recovery receipts before inspecting public projections.
3. **Render a real sample post** of the CPT and assert the output:
   - Metadata: inspect the served permalink’s `<title>`, description, `og:*`, and canonical link.
   - Schema: fetch the page, extract `<script type="application/ld+json">`, confirm properties resolved (no bare source strings, no missing relations).
   - Markdown: fetch the public `.md` URL; verify expected sections and no unresolved tags or source strings.
   - Crawl/permalinks: fetch the sitemap / robots / the post URL; confirm inclusion/exclusion and the parent-nested URL; check no duplicate author/profile URL.
4. **Prove every touched public URL, not only one sample.** For each URL, record the final status, canonical, robots/noindex state, expected schema nodes, rendered citations, and redirect history with automatic redirects disabled in the crawler. Exact per-post noindex cleanup means the `_lean_seo_noindex` metadata row is absent; an empty or false-like value is not equivalent proof.
5. **Cross-check all discovery surfaces separately.** Confirm every intended URL is in the XML sitemap, the bounded curated `/llms.txt` when selected, and the complete `/llms-full.txt`. A pass on one surface does not imply a pass on the others. Regenerate stored Markdown after content or field-map changes and inspect every touched `.md` page for its required headings, body, repeater projections, and citations.
6. **Verify rendered ownership and accessibility when templates changed.** On representative desktop and mobile viewports, assert exactly one page-level `main`, the intended header/footer landmark ownership, zero Axe violations, and no console or failed-request errors. Fix the source owner of duplicate landmarks; do not hide the symptom with selector exclusions.
7. **Cross-check agnosticism** — every key you wrote appears in the Phase-0 catalog; no hardcoded field/relation that only exists on this site's snapshot by accident.
8. **Purge cache** if the surface is page-cached (metadata, schema, crawl, permalinks).
   After the purge, compare the plain canonical URL with a unique cache-busted fetch; a
   disagreement is unresolved cache state. For schema, inspect every touched canonical URL
   directly: `schema:validate-live` samples only one published URL per target. Noindexed singular
   pages intentionally emit no JSON-LD, so prove their robots/no-schema state and defer positive
   graph validation until the guarded noindex-removal release.
   The live validator resolves an indexable published sample for each post-type target; a
   noindexed first-created record is not representative because singular schema is intentionally
   suppressed there. If a target has published records but all are noindexed, report the target
   as runtime-unverifiable and validate the configured graph separately until one is released.
9. **Complete the recovery lifecycle** — flush rewrites when required, purge caches, regenerate Markdown, then repeat the touched-URL checks against the served runtime. Keep machine-readable evidence plus an independent reviewer verdict for editorial/source-heavy batches.
10. **Run repository tests for source changes** — `./wpdev test lean-seo --suite=unit`, plus
   `./wpdev test lean-seo --suite=integration` when the integration environment is installed.
   The declared `phpunit-integration.xml.dist` suite additionally requires its Composer
   toolchain and the WordPress test library; if either is absent, report integration as
   environment-unavailable rather than passed.
   CLI config validation must run with active plugins loaded so custom
   `lean_seo_schema_sources` / `lean_seo_schema_transforms` filters participate, and it must fail
   closed when the validator is unavailable. Verify any page-scoped `page:<id>` target against
   that exact published page rather than treating the target key as a post type.

**Exit:** Inspection returns stored and rendered evidence with gaps, without changing
state. An apply passes only when the approved config reads back, rollback material
exists, and all touched URLs and discovery surfaces meet the applicable token,
canonical, landmark and freshness checks.

## Verification quick reference

| Surface | One-line check |
|---|---|
| Metadata | fetch permalink → `<title>` / `og:*` / canonical correct |
| Schema | fetch permalink → ld+json properties all resolved |
| Markdown | fetch the `.md` URL → no unresolved tags, expected sections present |
| Crawl | fetch sitemap/robots → CPT included/excluded as intended |
| Permalinks | fetch post URL → parent-nested, single canonical |
