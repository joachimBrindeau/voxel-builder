# lean-seo crawl / permalinks / linking — indexing, URL structure, Voxel CPTs

Three modules that govern how crawlers reach and traverse a Voxel site. Read [`lean-seo-settings-substrate.md`](lean-seo-settings-substrate.md) first.

## Crawl module — sitemap, robots, HTML sitemap, noindex

`modules/crawl/` (files: `sitemap.php`, `robots.php`, `html-sitemap.php`, plus `indexnow.php`, `sitemap-xsl.php`). Categories: `crawl`, `noindex`, `ai_crawler`.

### XML sitemap — CPT enumeration

Sitemap output is intentionally minimal: a featured image emits only the canonical `<image:loc>` element. Do not add deprecated `<image:title>` or `<image:caption>` children; deploys that change sitemap output require a rewrite flush plus cache purge and a fetch of both the root and representative per-CPT sitemap.

`lean_seo_get_sitemap_post_types()` (`includes/helpers.php`, memoized) is the single source:

```
types = get_post_types(['public'=>true])
      + lean_seo_sitemap_extra_types()      // tweak 'sitemap_extra_types' CSV + filter
      - lean_seo_sitemap_exclude()          // attachment, internals, noindex types, tweak 'sitemap_exclude_types'
```

**The list settings live in the `tweak` category, NOT `crawl`** (`sitemap_extra_types`, `sitemap_exclude_types`, `sitemap_high_priority_types` — default `['page']`). So **any Voxel CPT registered `public=true` is auto-included** — no per-CPT opt-in. To drop one: flag it noindex (below) or add its slug to `tweak.sitemap_exclude_types`. `lean_seo_is_sitemap_post_type($pt)` is the shared membership gate used by crawl/IndexNow/llms. The `crawl` category itself holds toggles like `sitemap_index` (flat vs split-index mode). Sitemap is index-mode-optional, batched (`LEAN_SEO_SITEMAP_QUERY_BATCH=2000`), transient-cached 1h, per-post entries rendered via `lean_seo_voxel_render_groups()`. Geo entries pull Voxel `geo-lat`/`geo-lng`.

### Noindex decisions — per-CPT + per-post overlay

`lean_seo_noindex_post_types()` (config.php, filter `lean_seo_noindex_post_types`) = `['attachment']` + any scope where the per-CPT `NOINDEX_POST_TYPE` meta kind is enabled. **This list is subtracted from the sitemap too**: the policy emits a singular `noindex` directive and excludes the type from XML sitemap, HTML sitemap and llms discovery. It does not remove the robots meta tag or make the content private.

#### Scoped CPT noindex configuration

1. Freeze the approved CPT slugs. Capture `./wpdev wp <site> option get lean_seo_meta --format=json`, effective `lean_seo_noindex_post_types()` and `lean_seo_get_sitemap_post_types()`, plus representative published IDs and canonical URLs. Back up the database before changing settings.
2. Open `/wp-admin/admin.php?page=lean-seo-crawl-robots` through `./wpdev browser <site> <path> --session=<unique>`. The generic `lean-seo-crawl` screen is Sitemaps, not the robots editor. The persisted owner is `lean_seo_meta`, with boolean rows `noindex_post_type_<cpt>`; `lean_seo_noindex` owns URL patterns. Read virtual/default rows from the UI too: a missing stored row can still render as an unchecked switch.
3. Match each native Tabulator row by its actual displayed scope label and “Noindex content type” meaning; labels can be singular while CPT keys are plural. Check the row's `input[role="switch"]`, wait for settlement, then read the option and revisit the screen before changing the next type. Re-resolve rows after saves instead of reusing positional selectors. If navigation fails after a save, read authoritative state and reopen the known admin URL before considering another write; a navigation failure does not establish a failed save.
4. Compare the complete stored option against its before-image: only approved scoped rows may change to `value:"1"`. In a fresh WordPress request, assert `after_noindex = before_noindex ∪ approved_types` and `after_sitemap = before_sitemap − approved_types`; fresh requests avoid memoized pre-write decisions. Preserve global staging visibility and all unrelated settings.
5. Run `./wpdev purge <site>`, then inspect public canonical URLs in a real browser for their identity and emitted `noindex`. Record sample IDs and counts explicitly. Reconcile actual XML `<loc>` URLs and llms links against native canonical inventories rather than assuming every CPT retains a `/<cpt>/` URL prefix. Check `/llms-full.txt` and its linked partitions independently; an unavailable output remains unverified, not excluded by inference. Type settings require no parent backfill, URI rewrite or placeholder page creation.


On top of type-level selection, `lean_seo_post_is_index_excluded($post)` (`includes/helpers/noindex.php`) is the SEO index-exclusion SSOT: non-published state, noindex post type, per-post `_lean_seo_noindex`, primary-org duplicate, titleless placeholder, and excluded URL path. `lean_seo_post_is_publicly_discoverable($post)` adds password privacy plus sitemap/crawl-corpus membership. Every plugin-owned discovery path must use one of these two predicates rather than repeating a partial `post_status` check: XML flat/type sitemaps and their index, HTML sitemap, llms indexes/full output, direct or negotiated markdown and its advertised actions/head links/cache/CLI regeneration, singular/archive schema and post-ID relations, IndexNow, internal-link generation/detection/acceptance, author/profile canonicalization, and frontend compatibility links. The other `noindex_*` meta kinds gate search/404/paginated/archive-subpages/empty-taxonomy/password-protected views.

Noindex mutations are lifecycle events, not only render-time decisions. Per-post meta add/update/delete purges stored markdown, sitemap/llms/page caches, and stale internal-link rows; type/path/list option changes flush settings and discovery caches and discard generated suggestions so excluded records cannot remain advertised from cached state.

For release verification, distinguish storage from rendered behavior: a per-post noindex removal passes only when `_lean_seo_noindex` is absent (`metadata_exists(...) === false`) and the served page has no noindex directive. Use `wpdev voxel:apply-content` with a prepared hash-locked manifest and explicit JSON `null` for atomic metadata deletion; retain its rollback bundle. After the write, purge, regenerate stored Markdown, and audit every touched URL with redirects disabled so an old URL cannot pass by silently following a chain.

The discovery outputs have different contracts and must be checked independently:

- XML sitemap: canonical indexable URLs only.
- `/llms.txt`: bounded curated index; configured featured IDs may be required but the hard cap still applies.
- `/llms-full.txt`: complete discoverable corpus, either inline or through listed `/llms-full-<type>.txt` partitions. Fetch the manifest's linked partitions before checking article membership; absence from the manifest body alone is not missing content.
- Per-post `.md`: current generated content, including configured structured repeater projections.

Keep machine-readable counts and per-URL results. A corpus-level total without the touched-ID membership list is insufficient release evidence.

### robots.txt + AI crawlers

Verify private-site policy through both a canonical page's robots meta and `/robots.txt`; a stored `blog_public=0` is not served-output proof. When changing the robots filter, test WordPress false-like visibility inputs (`false`, `0`, `'0'`) and the public counterparts, since a strict string comparison can allow crawling on a private site. Keep global staging visibility separate from editorial noindex exclusions so local QA need not publish the site.

For native robots settings, save one intended switch, wait for settlement, reload, and read back the owner before the next mutation; rapid whole-category saves can overwrite one another. If a shared table projects metadata rows, preserve the robots table's editable boolean schema and the titles screen's Configure-only schema as separate contracts.

`robots.php` → `lean_seo_robots_txt_lines()` emits the standard block + one `Disallow:` per `lean_seo_noindex_paths()` pattern + llms.txt pointers + the AI-crawler block from `lean_seo_settings_map('ai_crawler')` (category `ai_crawler`, a `bot-name => allow|disallow` map, bot names validated `^[a-zA-Z0-9_-]+$`) + `Sitemap:` lines. `indexnow.php` pings IndexNow on publish. HTML sitemap is the `[sitemap]` shortcode, rendering hierarchical types as a `post_parent` tree and non-hierarchical types grouped under their archive link, filtered through the same `lean_seo_post_is_index_excluded()` so it matches XML exactly.

## Permalinks module — URL structure + parent nesting

`modules/permalinks/` (files: `permalinks.php`, `breadcrumbs.php`, `inc/url-resolution.php`, `inc/canonical-uri.php`, `inc/url-generation.php`, `inc/redirects.php`, `inc/meta-box.php`, `inc/default-parent.php`, `inc/auto-parent.php`). Categories: `permalink_default`, `permalink_nesting`.

### Imported hierarchy acceptance

1. Freeze an explicit editorial ID/slug set and map each record to its intended parent and canonical URL; exclude system pages and template records from editorial counts.
2. Capture old served paths before changing parents or URIs. Use the scoped URI
   reconciliation below; require zero missing/stale URIs and collisions for the
   approved IDs, allowing documented front-page/root exceptions.
3. Compare every old path with its new canonical. Import any missing historical redirects through the native CSV importer (`path_old,path_new`); backfill alone does not establish that imported legacy aliases redirect.
4. Fetch each canonical and old alias with automatic redirects disabled. Require canonical HTTP 200 with exactly one self-canonical, and each changed old path a one-hop permanent redirect to its terminal canonical. Count unique URLs in code and reconcile against the frozen ID set.
5. Purge and check sitemap, curated index, full-corpus partitions and Markdown independently, then click child → parent breadcrumb → child in a public browser. Storage, HTTP and navigation are separate gates.

### Adding an index parent above existing guide roots

Before reparenting, freeze the exact root IDs and their complete descendant set, including
current URLs. Preserve descendant parent assignments: moving the roots already changes
the ancestry of the whole subtree.

Audit hierarchy consumers before the write. A query selecting `@post(parent.id)` with
`is_empty` stops matching the former roots once an index becomes their parent. Inspect
homepage loops, index loops, shared navbar/mega-menu rows, and included templates; adapt
the intended root selection to the verified index identity using the current native query
schema. Preserve child-loop context and native ordering. Prefer record-backed permalinks;
review authored links to the former homepage anchor separately.

After the authorized move, reconcile both selection and URL contracts: require the exact
expected root/child IDs in each directory and menu, plus the existing per-URL canonical
and redirect checks for every descendant. An empty menu after reparenting can be a stale
predicate rather than missing content; do not recreate records to compensate.

### Canonical-URI SSOT — `_lean_seo_uri`

lean-seo is a native permalink engine that derives clean URLs from the **`post_parent` ancestor chain** and stores the result in one indexed post meta, `_lean_seo_uri` (const `LEAN_SEO_URI_META_KEY`, e.g. `services/discovery/early-stage-biotech`, no leading/trailing slash). Generation (`lean_seo_build_uri` — walks `get_post_ancestors()`, cleans slugs, strips the front-page slug) and reverse resolution (`lean_seo_resolve_uri_meta` — a single indexed `meta_query`) key off the **same** string, so the round-trip is symmetric and path-independent (posts are addressed by `page_id`/`p`). After an import or hierarchy change, use the [scoped URI reconciliation gate](#full-existing-record-parent-backfill) for missing/stale values.

### Request-filter query-var contract

`inc/url-resolution.php` hooks `request` at priority 1, **after** core and CPT rewrite rules have already matched the raw path and set their own query vars. A clean lean-seo path therefore arrives carrying vars that describe the wrong target — most often core's generic `([^/]+)/([^/]+)/?$ ⇒ attachment` rule, which turns any two-segment taxonomy path into an attachment lookup. Both resolution branches must start from `lean_seo_resolution_clear_vars()`, the single owner of that cleanup (`pagename`, `name`, `error`, `attachment`, `post_type`, `p`, `page_id`, plus every public/managed post type and its `query_var`). Setting the resolved var while leaving the stale one in place lets WordPress serve the stale match: a taxonomy archive silently 301s to an identically-slugged attachment, and every lean-seo head tag, canonical, and JSON-LD block disappears from that URL. When adding a new resolution branch, clear first, then set.

**Structural post types** come from public hierarchical CPTs plus Voxel-owned hierarchy types exposed through `voxel_addon_hierarchy_post_parent_owned_cpts`. `lean_seo_permalink_nesting_post_types()` filters that list to public, viewable, non-built-in CPTs with a safe, unique rewrite base. `lean_seo_permalink_managed_post_types()` includes `page`, configured default-parent CPTs, and only the structural CPTs whose Lean SEO nesting switch remains enabled. Persist gate: pages always; non-page CPTs only when `post_parent > 0`.

### Parent-derived URLs + auto-parent

Two auto-parent behaviors (`inc/auto-parent.php`, closures un-hooked during their own write to avoid recursion):

- **CPT auto-parent on creation** — new non-`page` posts get a default parent via `lean_seo_apply_default_parent()`.
- **Pages under front page** — new pages with no parent are re-parented under `page_on_front`.

### Per-CPT default parent

The `permalink_default` category stores per-CPT parent-source rows (`<cpt> => {value:<parent_page_id>,type:"parent_source",description:…}`). Inspect the live registered schema before constructing a payload: the native selector can also expose relation sources, so the value is not necessarily a page ID. `lean_seo_apply_default_parent($id,$prev,$dry)` classifies via `lean_seo_default_parent_status()` (`applied`, `already_default`, `manual_parent`, `manual_opt_out`, `no_default`, …) and only `wp_update_post` on `applied`. A page source must resolve to a published `page`, not self/ancestor. `_lean_seo_parent_manual` marks an explicit divergence and blocks auto-application (set/cleared by the admin **Parent Page** meta box, `inc/meta-box.php`). Voxel relations feed the managed-type list through the `voxel_addon_hierarchy_*` filters above.

For bounded default-parent configuration:

1. Use [command discovery](../core/command-surface.md#wpdev-mcp-vs-cli) to read the
   exact default mappings and published source candidates. Check other page
   statuses for a missing index; `page_for_posts` is context, not proof of its URL.
2. Resolve each requested source against the live selector (page or supported
   relation). Retain already-correct mappings and leave unmatched types unchanged.
   An empty native `post_parent` does not imply a missing default mapping.
3. Capture recovery evidence and use a discovered validated settings owner. If
   unavailable, hand off only the mapping to an authorized operator in Lean SEO
   → Permalinks; the existing-content catch-up button is a different operation.
4. Read back each saved mapping, compare neighboring rows against the preimage
   and verify the published destination and preview. Report configured,
   already-correct and blocked mappings. This proves configuration, not
   retroactive coverage; mappings-only work runs neither backfill.

### Full existing-record parent backfill

1. Freeze the authorized selector and baseline exact IDs with native status,
   current/intended parent, manual flag, slug, content/tree fingerprint, stored URI
   and canonical URL. Enumerate the complete affected descendant URI/redirect set,
   including descendants of another type. Use native eligibility and classify
   manual, opt-out and hierarchy-owned exclusions; a published-only query and
   aggregate dry-run counts are not ID-level proof. Stop here for impact-only.
2. Before any mutation (including clearing opt-outs), require a restorable backup
   and proof that each writer can enforce the approved parent, flag, descendant
   URI and redirect scope, including concurrent changes. Native `parent-backfill`
   accepts `--post-type` and optional `--previous-default`, but no ID allowlist.
   Under an approved CLI exception, preview with those exact approved selectors
   plus `--dry-run`; apply with the same selectors, removing only `--dry-run`.
   Omit `--post-type` only for explicitly authorized all-configured-type scope.
   Block a strict subset or drifted scope unless a typed owner can enforce it.
3. Preserve manual parents and opt-outs by default. An explicitly approved
   override requires a scoped owner and validated recovery for the flags and the
   resulting reparenting; do not clear flags first if subsequent scoped apply is
   not guaranteed. For interrupted operations reconcile persisted state and wait
   for the original writer to stop before any newly verified retry.
4. Reconcile exact parents, flags, excluded records and stored/computed descendant
   URIs against the reviewed plan; rerun the same scoped preview for zero remaining
   eligible writes. Native parent apply refreshes its URI subtree. Any remaining
   URI correction requires a scoped owner or separate authorization for the
   complete write set: native `backfill` enumerates **all managed published posts**
   and is not a CPT-scoped continuation. Read-only `verify` checks coverage and
   collisions, not per-ID URI equality. Do not require `already_default` if the
   verified exact parent now classifies as `hierarchy_owned`.
5. Compute the old/new canonical map (a canonical suffix can change without
   `post_name` changing). Use [imported hierarchy acceptance](#imported-hierarchy-acceptance)
   for the redirect and browser checks. Report applied, preserved/excluded,
   remaining and URL-change counts; a timeout or queued job is not completion.

### Per-CPT public URL nesting

The required virtual `permalink_nesting` category stores one boolean row per eligible structural CPT (`<cpt> => {value:"1"|"0"}`). It defaults to `1`:

- `1` — publish the ancestor-derived nested URL and persist `_lean_seo_uri`.
- `0` — preserve `post_parent` and derived relations, but publish `/rewrite-base/slug/`; old nested GET/HEAD requests 301 to the flat canonical.

Disabling nesting is rejected when the CPT has an unsafe or conflicting rewrite base, or when existing posts contain duplicate slugs that would collide once flattened. While flat, `wp_unique_post_slug` enforces CPT-wide slug uniqueness. Option add/update/delete hooks reconcile `_lean_seo_uri`, invalidate rewrite health, and schedule the shared verified repair after all rule producers register.

### Rewrite health — persisted rules are a derived cache

Lean SEO owns an ordered manifest for every enabled plugin rewrite producer: flat CPT rules, sitemap endpoints (including conditional split sitemaps), and llms endpoints. On `init` priority 99 it compares the manifest with the persisted `rewrite_rules` option. A matching signature is only an audit marker; persisted rules are verified on every request, so stale or corrupted rules self-repair after a file-only deploy with no activation hook or plugin version bump.

Repair uses an atomic five-minute lock, a failure-only five-minute backoff, `flush_rewrite_rules(false)`, post-flush verification, and one cache purge. Activation only invalidates the signature; the first complete `init` owns repair. Healthy requests do not flush or purge.

Use these read-only deployment proofs locally and remotely:

```bash
./wpdev wp <site> rewrite list --match='<representative-path>' --format=table
./wpdev remote:wp <site> rewrite list --match='<representative-path>' --format=table
```

For a flat CPT, confirm the exact one-segment rule precedes broader rules with the same rewrite base.

### Automatic historical redirects

When a published post slug or parent changes through normal WordPress APIs, the enabled Redirects module snapshots the old canonical root/subtree before the row changes and reconciles after `_lean_seo_uri` persistence. Every changed root/descendant path becomes an active exact 301 in one transactional batch. Moves back to a historical live path delete the stale source first, so the live canonical never redirects away.

The redirects table is the only persisted redirect source. Its repository normalizes active exact graphs to terminal one-hop destinations, rejects cycles atomically, preserves each source row's status code, leaves wildcard semantics unchanged, flushes its active-map cache once, and purges affected URLs once per committed transaction. If the table is not InnoDB, mutations fail closed while existing redirects continue serving read-only.

### Voxel author/profile URL canonicalization

Voxel rewrites `author_base` to the `profile` CPT, producing `/profile/<nicename>` for author archives. lean-seo canonicalizes those to the linked profile post's parent-derived permalink (substrate §author↔profile) so sitemap + canonical + theme links all agree — otherwise duplicate URLs.

### Breadcrumbs

`breadcrumbs.php` → `lean_seo_breadcrumb_trail()` (shared with schema so they never diverge) walks the same `get_post_ancestors()` chain on singulars (`lean_seo_post_text_value(...,'title')`), and derives archive/taxonomy ancestors from the URL path via `get_page_by_path()`.

#### Shared label transformations

1. Inspect `modules/permalinks/breadcrumbs.php`, `modules/schema/breadcrumb.php` and the existing breadcrumb suites before changing output. Trace the home item separately: custom icon markup can read a raw site name while other items already consume the shared trail.
2. Resolve hierarchy and duplicate-label H1 fallbacks before applying presentation transforms. Make the visible home, ancestors and current item consume the same final `lean_seo_breadcrumb_trail()` names as JSON-LD. Preserve every ancestor URL, current-item URL omission, homepage collapse and shallow-trail schema eligibility.
3. For equivalence with Voxel `.capitalize()`, inspect `themes/vendor/voxel/app/dynamic-data/modifiers/capitalize-modifier.php`: its operation is `ucwords()`. Preserve the remaining letter casing and acronyms; do not substitute lowercase-then-title-case, add apostrophe/hyphen boundaries, or promise multibyte capitalization of lowercase accented initials. CSS-only capitalization cannot update JSON-LD or accessible labels. Keep HTML escaping at the renderer, not in shared schema names.
4. Add a failing output regression with literal expected values for a lowercase multiword home name, an acronym-bearing ancestor and a multiword current item. Assert home text/accessibility label, linked text/title, leaf text, schema names and retained URLs. Search sibling breadcrumb tests: update conflicting sentence-case literals while retaining duplicate-label and first-paint/disclosure assertions. Run `./wpdev test lean-seo --suite=unit --filter=Breadcrumb`, then the full owning unit suite and quality gate.
5. Browser-check a real deep canonical page with emitted BreadcrumbList data, not only the homepage. Compare HTML labels with JSON-LD, open the mobile disclosure, click an ancestor and verify its settled destination. Report unrelated failed resources separately; working breadcrumbs do not turn a failed console crawl into a clean result.

### WP-CLI surface — `wp lean-seo permalinks <sub>`

`includes/cli/permalinks.php` (loaded only under `WP_CLI`):

- **`backfill [--dry-run]`** — compute + persist `_lean_seo_uri` for every published managed-type post; idempotent; reports written/cleared per type.
- **`parent-backfill [--dry-run] [--post-type=<slug>] [--previous-default=<id>]`** — apply configured default parents to eligible posts; never overwrites manual parents; `--previous-default` migrates posts still under a prior default; re-persists the URI subtree per applied post.
- **`verify [--format=...]`** — read-only coverage report (with-URI / legitimately-empty / MISSING) + a collision report (posts sharing a `_lean_seo_uri`).

## Linking module — internal link suggestions

`modules/linking/` (category `linking`). Generates automated internal-link suggestions with manual approval (admin: **Internal Linking**, `lean_seo_linking_admin_page`). Its selectable field catalog is Voxel-aware — `voxel:post_types` is decoded into selectable `meta:<key>` fields — and its hierarchy enforcement matches either native `post_parent` **or** a Voxel relation meta (single ID / serialized / JSON / CSV). Files: `modules/linking/inc/admin.php`, `inc/ajax.php`, `inc/fields.php`.

## Configure

Use [Settings Route C](../../workflows/settings.md#route-c--crawl--permalinks).
For retroactive parent or URI changes, use the [scope gate above](#full-existing-record-parent-backfill).

## Gotchas

- **List settings are in `tweak`, not `crawl`** — `sitemap_extra_types` / `sitemap_exclude_types` / `sitemap_high_priority_types` live in `lean_seo_tweak`; looking in `lean_seo_crawl` for them is the common miss.
- **Rewrite health is automatic** — split-sitemap, llms, flat permalink, module-toggle, and nesting changes invalidate the shared manifest signature; a complete `init` repairs and verifies persisted rules. Do not add a parallel direct flush path. Use the read-only `rewrite list` commands above for rollout proof.
- **File deploys still need canary proof** — runtime self-repair removes the manual flush dependency, but a public representative route and rule-precedence check remain required before declaring a deployment healthy.
- **Imported or moved records** — a missing/stale `_lean_seo_uri` silently falls back to legacy resolution. Check the entire affected subtree through the scoped acceptance gate; never infer from the root record alone.
- **Backfill order** — configure `permalink_default` *before* `parent-backfill`; it reads the configured default.
- **Cache purge** — sitemap/HTML/permalink/noindex outputs can be transient- and page-cached. Use the authorized cache owner and verify the affected served outputs; the storage readback is not freshness evidence.
- **Memoization** — `lean_seo_get_sitemap_post_types()` / `lean_seo_noindex_post_types()` are `static`; registration/setting changes within a request won't re-read.
- **Sitemap inclusion** — a Voxel CPT missing from the sitemap is usually non-public, in `sitemap_exclude_types`, noindex, or titleless — not a bug.
- **Author duplicate URLs** — if `/profile/...` and the CPT permalink both index, the author-canonicalization filter isn't active (Voxel/voxel-addon inactive or overridden).
