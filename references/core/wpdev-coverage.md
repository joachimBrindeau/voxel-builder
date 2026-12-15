# Voxel-builder wpdev namespace coverage map

Skill-scoped CLI inventory. The coverage checker defines scope; the rows map each
registered command to its status and owner. Namespace-help rows are explanatory,
not additional registered commands. For execution, use [Command surface](command-surface.md).

How to keep this current: when wpdev gains a new command in any of the namespaces above, add a row here. Status taxonomy is a closed set — pick exactly one:

- `surfaced` — the plugin actively invokes the command via at least one agent, command, or reference.
- `surface-pending` — relevant to the skill's mission, but not yet wired up. Each row carries a 1-line plan for where it will land.
- `out-of-scope` — wpdev exposes it, but it lives outside the build / audit / CPT-lifecycle / introspection mission. Each row carries a 1-line rationale.
- `defer` — relevant but waiting on usage data, ergonomics work, or a CLI-side flag the plugin needs. Each row carries a 1-line rationale.

Completeness is checked by `scripts/lint.sh` → wpdev coverage drift against the workspace's generated command manifest, emitted with the registry used by `cli/src/index.ts`. Each in-scope registered command gets one row; verified-absent names and invocations are checked separately. This map records CLI registration, not MCP execution eligibility or live site availability. Use [MCP discovery](command-surface.md#wpdev-mcp-vs-cli) before any site operation.

## `voxel:` namespace

| Command | Status | Location | Rationale |
|---|---|---|---|
| `voxel:admin-menu` | `defer` | n/a | Reads or adjusts Voxel admin-menu settings. Operator/admin UX territory; surface only if a future curation workflow needs deterministic menu repair. |
| `voxel:apply-structure-routes` | `defer` | n/a | Hash-locked atomic writer for structure geography, Permalink Manager URIs, and redirects. Relevant to geolocation publishing, but keep deferred until that workflow owns its manifest, rollback, and read-back contract. |
| `voxel:apply-taxonomy` | `defer` | n/a | Hash-locked hierarchical taxonomy replacement. Relevant to CPT lifecycle and curation, but keep deferred until a workflow defines term-level evidence, rollback, and browser verification. |
| `voxel:archives` | `surfaced` | `workflows/archive-search-pages.md` (archive scaffolding); pairs with `elementor:verify:loop-render` for the post-build proof | Scaffolds Voxel CPT archive templates as EF query-backed loops (header + paginated results grid). Mission-critical: archives are EF loops, so this is the supported alternative to hand-authoring `_elementor_data`. |
| `voxel:assign` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 6 | Assigns templates to roles; canonical Phase 6 step. |
| `voxel:backfill-authors` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 6 | Useful for CPTs whose posts are missing or have stale `post_author`. |
| `voxel:cache` | `surfaced` | `references/core/command-surface.md`; called after CPT-registry mutations | Site-level Voxel cache clear; companion to `rebuild --only purge`. Only action is `clear`. |
| `voxel:cards` | `surfaced` | [Preview cards](../../workflows/preview-cards.md) | Canonical card-family scaffold, subject to discovery and the review gate. |
| `voxel:comparator` | `surfaced` | `references/voxel/voxel-field-visibility.md` §Choosing the right comparator for dtag visibility rules | Resolves the correct dtag visibility comparator (`is_equal_to` vs `contains`) for a Voxel field / repeater sub-field from its field type — the SSOT for the "fragile vis-gate on structured fields" fix class. |
| `voxel:compare` | `defer` | n/a | Read-only comparison of stored CPT configurations across local sites. Relevant to site-port drift checks; surface once `workflows/site-port.md` defines a config-diff gate. |
| `voxel:config` | `surfaced` | [CPT introspection](command-surface.md#cpt-introspection) | Exact Voxel config reads and typed create/update/delete previews for CPTs, taxonomies, fields, filters, sorts and assignments. Apply is disabled; catalog MCP execution is denied. |
| `voxel:create` | `surfaced` | the CPT lifecycle (`workflows/cpt-lifecycle.md`), `workflows/cpt-lifecycle.md` Phase 1 | Creates CPT + 4 blank templates. |
| `voxel:data` | `surfaced` | `voxel-widget-builder` (data introspection step), `voxel-schema-detective` (CPT-key fallback), `workflows/content-generation.md` / `workflows/curation.md` write gates | Reads rendered field values and `core` (`post_title`, `post_excerpt`, `post_content`) on a real post; required before/after evidence for content writes. |
| `voxel:delete` | `out-of-scope` | n/a | Destructive operational tooling. The plugin's mission is build/audit/lifecycle, not CPT teardown. |
| `voxel:empty` | `surfaced` | `voxel-page-auditor` `[G]`-tier (advisory) | Finds Voxel fields with no data across published posts — surfaces unused fields as audit Improvement findings. |
| `voxel:export` | `defer` | n/a | Cross-site CPT migration. Useful but not part of the audit/build mission. Revisit when usage data justifies. |
| `voxel:field-schema` | `surfaced` | [Field provisioning and replacement](command-surface.md#exact-field-replacement) | Field-definition merge/insert and guarded single-field replacement. The merge is not a batch conflict barrier; use the documented preview and apply gates. |
| `voxel:fields` | `surfaced` | the CPT lifecycle Phase 2 (`workflows/cpt-lifecycle.md`), `voxel-widget-builder`, `voxel-schema-detective` | Lists CPT fields — valid `@post(<key>)` tags. |
| `voxel:filters` | `surfaced` | `references/core/command-surface.md` §CPT introspection; `workflows/audit.md` reindex-after-filter failure class | Audits or upserts Voxel CPT search filters (`--mode baseline` universal filters, `--mode derive` per-field filters, `--prune` orphan cleanup); changed filters require recreate+reindex. Scope note: reads only `voxel:post_types[<cpt>].search.filters`, so it never sees stale filter keys stored in `_elementor_data` — audit those separately per `workflows/archive-search-pages.md` §Stored Search Config Drift. |
| `voxel:filter-rekey` | `defer` | n/a | Atomically renames one Voxel filter key and its exact Elementor consumers from a hash-locked manifest. Keep deferred until archive/search repair owns the prepare/apply/rollback workflow. |
| `voxel:heading-curator` | `surface-pending` | will surface in the `voxel-heading-curator` agent (read the cache instead of re-extracting) | Extracts production heading phrasings from peer single templates and writes a per-site cache the `voxel-heading-curator` agent should consume — replaces re-running `voxel:templates` + `elementor:dump` extraction on every plan dispatch. |
| `voxel:lint-fields` | `surfaced` | `workflows/field-metadata.md` baseline scan | Read-only finder of CPT fields missing descriptions or supported placeholders; the entry evidence for field-metadata convergence. |
| `voxel:imports` | `surfaced` | `workflows/database-cleanup.md` (halt a running import before cleanup mutates rows underneath it) | Halts, resumes, or inspects Voxel Addon import execution on a site. Use it to stop a running import before mutating the CPT registry underneath it. |
| `voxel:import-policy` | `surfaced` | `workflows/database-cleanup.md` (the criterion that decides what `voxel:imports` admits) | Shows, sets, or clears the LLM eligibility criterion product imports are screened against (`show`/`set`/`clear`/`check`, `--scope` defaulting to `products:default:all`, which every brand inherits). Pairs with `voxel:imports`: that command controls whether an import runs, this one controls what it is allowed to admit, so a surprising import result is worth checking here before blaming the importer. |
| `voxel:integrity` | `surfaced` | `references/subagents/voxel-integrity-reviewer.md`, `workflows/integrity-loop.md` | Read-only, resumable integrity scan across all Voxel CPT records and registered taxonomy terms. Read-only, so it is always safe as a first probe. |
| `voxel:product-price-parity` | `surfaced` | `references/voxel/voxel-commerce-products.md` (price rendering) | Proves `@post(product_price)` matches the `ts-product-price` widget byte-for-byte across real posts, so a dtag-rendered price in an EF card cannot silently diverge from the widget. Reports which pricing branches it actually saw and warns on any branch the sample never exercised, rather than printing a green tick over untested cases. `--source` loads the controller from a voxel-addon checkout for a pre-merge proof, where the default answers the different question of whether the code the site currently runs is correct. |
| `voxel:products-cleanup` | `defer` | n/a | Classifies Voxel products as matcha / non-matcha / ambiguous and can trash the non-matcha bucket. Site-specific (best-matcha) curation policy rather than a general Voxel verb; revisit if a second site needs the same split. |
| `voxel:sample` | `surfaced` | the build workflow (`workflows/build.md`) Phase 1, `page-planning.md` §2a | Ranks published posts of a CPT by completeness (filled fields + relations + repeaters); exports the top N to a temp folder so the Field Inventory samples the richest real data. |
| `voxel:apply-content` | `surfaced` | [Content writes](command-surface.md#content-writes) | Manifest preflight, guarded per-record apply, readback and indexing. Local recovery is conditional; remote recovery is manual. |
| `voxel:set-field` | `surfaced` | [Content writes](command-surface.md#content-writes) | Narrow field/core writer without a caller preimage. Not a substitute for review-bound CAS. |
| `voxel:settings` | `surfaced` | `references/icons/material-symbols/lookup-and-repair.md` (icon field repair/provisioning companion), `references/core/command-surface.md` | Reads and mutates `voxel:post_types`, including `ensure-field` for icon fields and `--migrate-image-ids` for legacy attachment-backed SVG icon metadata. |
| `voxel:sorting` | `surfaced` | `references/core/command-surface.md` §CPT introspection; `workflows/audit.md` reindex-after-filter failure class | Audits or upserts the standard Voxel search-order set across one or all CPTs; preserves custom orders by default, can `--replace`, and reindexes changed CPTs unless disabled. |
| `voxel:page` | `surfaced` | `references/voxel/template-resolution.md` (referenced as introspection helper) | Shows Voxel templates used on a page given its URL path. |
| `voxel:product-form` | `surfaced` | `references/voxel/voxel-commerce-products.md` (product-form gotcha) | Read-only gate that every enabled product subfield resolves to a shipped Vue component or create-post template, exiting non-zero when one cannot render. Reach for it after enabling a product module, and before trusting a product edit screen: an enabled module whose component was never shipped does not degrade, it throws while Vue stringifies the bound props, so the Fields metabox renders blank and a save through it writes a null payload over existing product meta. A site with no Voxel product types reports "nothing to check" rather than passing clean. |
| `voxel:rekey` | `surfaced` | `workflows/cpt-lifecycle.md` (renaming a key after posts exist), `workflows/database-cleanup.md` (orphans left by a partial rename) | Renames a Voxel post-type or taxonomy key everywhere it is stored: registry, posts, Elementor data, plugins, indexes. Reach for this instead of editing the registry key by hand — a manual rename leaves stored `_elementor_data` and index tables pointing at the old key, which surfaces later as empty archives rather than as an error. |
| `voxel:relation-integrity` | `surfaced` | `workflows/database-cleanup.md` (orphaned relation endpoints), `references/voxel/voxel-platform-widgets-relations.md` | Read-only check over `wp_voxel_relations` for cross-parent bleed, orphaned endpoints, and post-type mismatches. Reach for it when a relation field returns another parent's children: a binder that mutates a shared field prototype produces bleed that is invisible per-post and only shows up as an aggregate. |
| `voxel:repair-options` | `defer` | n/a | Repairs corrupted Voxel option blobs (post-type registry, template assignments, etc.). Operator territory; surface if a Phase 0 environment check needs it. |
| `voxel:status` | `surfaced` | `voxel-page-auditor` `[G]`-tier, `voxel-schema-detective`, `references/voxel/voxel-commerce-products.md` (product-form gotcha) | Shows Voxel index health for all post types — surfaces stale/broken indexes. Also proves every enabled product subfield resolves to a shipped form component: a module left enabled in `voxel:product_types` after its component was removed renders the wp-admin Fields metabox entirely blank and can erase product meta on save. |
| `voxel:templates` | `surfaced` | `voxel-schema-detective`, `references/voxel/template-resolution.md` | Lists Voxel + Elementor templates with usage signals. |

## `elementor:` namespace

| Command | Status | Location | Rationale |
|---|---|---|---|
| `elementor:action-drift` | `defer` | n/a | EF action-type registry drift gate — verifies EF covers every Voxel advanced-list action; exits non-zero on un-accounted drift. Surface if an action-row audit recipe needs the registry-drift signal. |
| `elementor:anchors` | `surfaced` | `references/core/command-surface.md`; pre-input for `elementor:set-cssid` / `set-value` repair | Read-only anchor-link orphan finder. Its JSON output is the canonical input for the two batch-repair verbs below. |
| `elementor:animations` | `defer` | n/a | List/remove all Elementor animations and motion effects. Niche; revisit when animation cleanup becomes a recurring task. |
| `elementor:apply-data` | `defer` | n/a | CAS-validated manifest writer for reviewed Elementor data with mandatory rollback bundles on apply. Keep deferred until build/migration adopts it as a primary batch write path. |
| `elementor:codegen` | `surfaced` | `rules.md` rule 1 (unconditional regen at start of every build); `page-planning.md` entry criteria; `references/core/command-surface.md` §Schema | Generates the committed SSOT widget-schemas artifact (`cli/src/generated/widget-schemas.json`) from EF widget-registration source. Run unconditionally at the start of every run. |
| `elementor:codegen:tokens` | `defer` | n/a | Sibling codegen for design-token SSOT. Build-time tooling; surface if token-edit recipes need a deterministic regen step. |
| `elementor:codegen:verify` | `surfaced` | `references/core/rules.md` rule 1 (live-site drift gate, companion to `elementor:codegen --check`) | CI-gated drift check between `cli/src/generated/widget-schemas.json` and live registration. Cited next to rule 1 so agents know how the SSOT stays current. |
| `elementor:clean-test-pages` | `out-of-scope` | n/a | Deletes orphaned `elementor-widget-test` pages (`ewt-*` slugs). Test-fixture hygiene, not Voxel build/audit/reference work. |
| `elementor:controls:check` | `defer` | n/a | Per-control schema validation. Niche debugging tool; revisit when an audit recipe needs it. |
| `elementor:create` | `out-of-scope` | n/a | Creates blank Elementor template — handled by `voxel:create` (CPT lifecycle) or directly by the user when scaffolding a single template outside CPT context. |
| `elementor:defaults` | `surfaced` | [Saved-setting inventory](saved-setting-inventory.md#explicit-schema-default-matches) | Read-only audit of explicit EF schema-default literals, not a removal verdict. |
| `elementor:diagnose` | `defer` | n/a | Runs Elementor Framework diagnostics for a site or one post. Useful for environment/runtime triage, but not yet owned by a specific Voxel workflow; surface it when a recurring diagnosis route defines its evidence and handoff contract. |
| `elementor:docs:gen` | `out-of-scope` | n/a | Regenerates EF widget docs. Documentation tooling, not build/audit. |
| `elementor:dx` | `defer` | n/a | EF DX cleanup suite (comment pruning, LLM context-map, OCD quality gate). Build-time developer hygiene on the EF plugin source, not a Voxel build/audit/reference recipe step; revisit if a quality-gate recipe needs it. |
| `elementor:dump` | `surfaced` | `voxel-widget-builder` (rule 2 — golden snapshot), `voxel-schema-detective` (`ts-*` fallback), `examples/README.md` (refresh workflow), `command-surface.md` §wpdev MCP vs CLI | Headless/raw DB instance JSON for widgets and corpus sweeps. CLI-only; no MCP equivalent. |
| `elementor:export` | `surfaced` | `command-surface.md` §wpdev MCP vs CLI; `workflows/migrate.md` migration round-trip | Headless whole-page raw `_elementor_data` export for controlled migration files. Structured MCP equivalent: `elementor_export`. |
| `elementor:fetch-flags` | `defer` | n/a | Pulls EF experiment / feature flags. Niche; surface if a build recipe needs to gate on a flag. |
| `elementor:fetch-phosphor` | `defer` | n/a | Regenerates the EF Phosphor icon CSS/JSON/font artifacts from upstream. Developer asset maintenance, not a per-site Voxel build/audit step; surface in the icon workflow only if Phosphor-specific authoring or drift repair becomes recurring. |
| `elementor:fetch-simple-icons` | `defer` | n/a | Builds a subset-aware Simple Icons SVG pack with pinned brand glyphs. Icon-pack maintenance, not a build/audit step; surface only if a brand-icon workflow needs deterministic refreshes. |
| `elementor:import` | `surfaced` | `workflows/build.md` Phase 5, `references/core/command-surface.md` | Writes `_elementor_data` from a JSON file. The single write path. |
| `elementor:icon-search` | `surfaced` | `references/icons/material-symbols/lookup-and-repair.md` | Ranked EF Material Symbols lookup over the generated `search.tsv` enriched with Google Symbols metadata. Use before choosing a new icon value. |
| `elementor:icons` | `surfaced` | `references/icons/material-symbols/lookup-and-repair.md`; `references/icons/material-symbols/README.md` | DB scanner for all stored Elementor icon values across pages and templates; verifies wrong-icon repairs and audits existing icon-library usage. |
| `elementor:data:converge` | `defer` | n/a | Inventories and converges live `_elementor_data` storage (dry-run by default). Storage-level convergence sits outside the build/audit routes; surface it when a site shows mixed/legacy `_elementor_data` storage shapes rather than per-post prop drift. |
| `elementor:lint` | `surfaced` | `voxel-page-auditor` `[G]`-tier, `workflows/build.md` Phase 4 | Validates against the live schema — catches `unknown-prop` / `type-mismatch`. |
| `elementor:fix-row-tags` | `surface-pending` | n/a | Restores missing content-block row tags from a database backup. Operational repair command; document a workflow only when the defect class recurs outside its owning regression tests. |
| `elementor:loop-filter` | `defer` | n/a | Loop-filter inspection / debugging. Niche; revisit when loop-filter audit recipes recur. |
| `elementor:mutate` | `surfaced` | `workflows/build.md` §Choosing the mutation tool; `commands/fix-known.md` | Canonical single-post scripted-repair wrapper — runs a PHP mutator on `_elementor_data`, then atomically lints → regenerates per-post CSS → purges caches → optionally HTTP-fetches the URL. The single-post mutation path; prefer over raw `wp eval-file`. |
| `elementor:normalize` | `defer` | n/a | Normalizes _elementor_data shape (whitespace, key order). Surface if a fix-loop recipe needs a deterministic normalizer step before diff. |
| `elementor:rename` | `surfaced` | `workflows/node-naming.md` | Native `_title` labels only where the installed editor honors them. EF Navigator names use `_cssid` via `elementor:set-cssid`, with anchor-dependency checks. |
| `elementor:schema` | `surfaced` | rule 1 of `rules.md`, `voxel-widget-builder`, `voxel-schema-detective` | EF V4 atomic widget schema — the canonical prop / `$$type` source. |
| `elementor:schema:check` | `defer` | n/a | Schema drift verification companion to `codegen:verify`. Surface alongside the codegen pair when the SSOT gate is wired in. |
| `elementor:sections` | `defer` | n/a | Manages framework section variants through the plugin service on explicitly selected local sites. Keep deferred until the section-template workflow adopts its catalog/plan/apply lifecycle. |
| `elementor:semantic` | `surfaced` | `voxel-page-auditor` `[G]`-tier (per-post) | Semantic HTML structure analysis — single-post audit input. |
| `elementor:set-cssid` | `surfaced` | `references/core/command-surface.md` §Anchor repair; consumed by `voxel-elementor-fixer` Pass 2 when audit finds anchor-target gaps from `elementor:anchors` | Writes a node's `_cssid` (single or `--map` batch) to repair broken in-page anchors. The repair path for `elementor:anchors` output. |
| `elementor:set-value` | `surfaced` | `references/core/command-surface.md` §Anchor repair; consumed by `voxel-elementor-fixer` Pass 2 to repoint broken links / URLs / strings | Scalar-at-path writer — repoints a link or fixes a URL/string at any node-settings key path. Batched via `--map`. |
| `elementor:structure` | `surfaced` | `voxel-page-auditor` `[G]`-tier | Site-wide `<main>`/`<header>`/`<section>` semantic-compliance audit (filter by `--type`). |
| `elementor:styles` | `surfaced` | `voxel-elementor-fixer` Pass 2 (when audit flags style drift); `references/core/command-surface.md` | Audits + fixes Elementor style inconsistencies. Now ships `--fix`, `--sync-voxel`, `--only buttons,shadowed,voxel,units,colors,typography,headings,bloat`. Pair `--dry` with `--fix` for preview. |
| `elementor:templates` | `surfaced` | `voxel-schema-detective` | Lists Elementor saved templates with usage counts. Companion to `voxel:templates`. |
| `elementor:tree` | `surfaced` | `voxel-page-auditor` `[G]`-tier, `workflows/build.md`, `command-surface.md` §wpdev MCP vs CLI | Headless/raw DB widget-tree summary — audit structural input. Structured MCP equivalent: `elementor_tree`. |
| `elementor:validate` | `defer` | n/a | Offline Ajv validation of `_elementor_data` against the schema SSOT (`--all-sites` validates the whole corpus). The skill uses the live `elementor:lint` as the canonical per-post gate (Phase 4 / `[G]`-tier); surface `elementor:validate` for offline or corpus-wide sweeps (CI-style) when no live site is required. |
| `elementor:verify:idle-churn` | `surfaced` | `workflows/audit.md` (runtime defect class), companion to `elementor:verify:loop-render` | Browser-verifies that a page settles when idle, failing when a widget runtime keeps mutating its own DOM (runaway ResizeObserver/MutationObserver loops). Catches the defect class that looks fine in a screenshot and in stored data, because it exists only in motion. |
| `elementor:verify:loop-filter` | `surfaced` | `workflows/archive-search-pages.md` filter step; companion to `elementor:verify:loop-render` | Browser-verifies the EF loop-filter AUTHOR path end to end: authors a filter the way the editor does, then proves the loop is empty before cron and correctly narrowed after. Every cheaper check stops at the PHP boundary — calling the indexer directly proves the indexer works, not that saving a filter registers a predicate, schedules the cold-start backfill, and ends with the right posts. Refuses a predicate that would not split the corpus, so a non-discriminating run cannot pass green. |
| `elementor:verify:loop-render` | `surfaced` | `workflows/archive-search-pages.md` render-proof step; companion to `voxel:archives` | Browser-verifies a rendered EF query-backed loop: card count, computed grid tracks, pager page size, column offsets, dtag leakage, console/page errors. This is the loop equivalent of a smoke test — it proves the built loop actually renders. |
| `elementor:widgets` | `surfaced` | `voxel-page-auditor` `[G]`-tier (rare-widget findings), `voxel-schema-detective` (`widget=usage`) | Widget usage across all pages. `--migrate` flag surfaces legacy-widget pages — directly feeds Pass 2 migration fork. |

## `elementor:ef:*` namespace (EF plugin CLI surfaces)

| Command | Status | Location | Rationale |
|---|---|---|---|
| `elementor:ef:migrate` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 0 §EF data-migration health check | EF data migrator — `status` shows pending steps, `run` executes, `release-lock` clears stuck locks. Mission-critical before any Phase 5 `elementor:import` lands on a stale EF install. |
| `elementor:ef:submissions` | `defer` | n/a | Lists EF form submissions with decoded fields. Useful for verifying a built `ef-form` widget after deploy; revisit if form-build flows become recurring. |
| `elementor:ef:tool` | `defer` | n/a | Tools-tab tool dispatcher (`list` / `run <slug>`). Catalog of one-off ops scripts in `plugins/custom/elementor-framework/migrations/tools/`; surface specific tools individually if a build/audit flow needs them. |

## `elementor:migrate:*` namespace (schema-churn fixers)

| Command | Status | Location | Rationale |
|---|---|---|---|
| `elementor:migrate:containers` | `surfaced` | `references/core/command-surface.md` §Fix-loop mutations; `workflows/migrate.md` Phase 1 | Converts legacy `<container>` nodes to clean `ef-wrapper` (tag from `html_tag`; `cols=N×1fr` only when horizontal). Drops all other styling. |
| `elementor:migrate:loop-index` | `surfaced` | `references/core/command-surface.md` §Fix-loop mutations; `voxel-elementor-fixer` Pass 2 fork point | Rewrites `@<group>(<path>.index)` (broken) → `@<group>(<path>.title).loop_index()` (Voxel canonical). Run on every CPT page that uses loop iteration indexes. |
| `elementor:migrate:main` | `surfaced` | `references/core/command-surface.md` §Fix-loop mutations; `workflows/migrate.md` Phase 1 | Converts every root `<main>` container (`html_tag=main`) into a clean `ef-wrapper(tag=main)`, preserving children. Structural Phase 1 of migration. |

## `elementor:strip:*` namespace (cleanup mutations)

| Command | Status | Location | Rationale |
|---|---|---|---|
| `elementor:strip:styles` | `surfaced` | `voxel-elementor-fixer` Pass 2 | Removes per-node style overrides (local + globals), keeping content, behavior, and layout settings intact; Pass 2 mutation when audit finds redundant styles. |
| `elementor:strip:wrappers` | `surfaced` | `references/core/command-surface.md`, `voxel-elementor-fixer` Pass 2, success-criteria checklist | Removes unnecessary wrapper containers around `ef-*` widgets (any depth, including root); covers the single-`ef-card` root-wrapper case. |

## `elementor:reset:*` namespace

| Command | Status | Location | Rationale |
|---|---|---|---|


## `elementor:revisions:*` namespace

| Command | Status | Location | Rationale |
|---|---|---|---|
| `elementor:revisions:prune` | `surfaced` | [Revision retention](command-surface.md#revisions) | Can delete revisions and autosaves only as separate authorized retention work; never part of a normal edit. |
| `elementor:revisions:restore` | `surfaced` | [Revision retention](command-surface.md#revisions) | Applies a selected snapshot to the current document; it does not reconstruct revision history. |

## Current encoding repair command (retired `elementor:fix:*` namespace)

| Command | Status | Location | Rationale |
|---|---|---|---|
| `db:encoding` | `surfaced` | `voxel-elementor-fixer` Pass 2 (when audit finds unicode corruption); `voxel-page-auditor` detects via `elementor:dump` regex grep | Site-wide mojibake fix (the `elementor:fix:unicode` verb was retired in `c939f922f`; `db:encoding` replaces it and repairs at the DB layer, so it covers post meta beyond `_elementor_data`) (`u00e9` → `é`). Workspace has documented `u00e9`-leakage history. |

## `audit*` namespace (workspace-level)

| Command | Status | Location | Rationale |
|---|---|---|---|
| `audit` | `surfaced` | Namespace help | Dispatches namespace help, not a full-site audit. Use [Audit](../../workflows/audit.md) for page/template review. |
| `audit:ai` | `defer` | [Content Review](../../workflows/content-review.md) | AI-content audit; not a general template or site audit. |

## `schema:*` namespace (lean-seo)

| Command | Status | Location | Rationale |
|---|---|---|---|
| `schema` | `surfaced` | Namespace help | Prints the schema subcommands; does not preview or apply schema. |
| `schema:apply` | `defer` | n/a | Applies an exact reviewed plan ID to selected site-owned schema targets. Keep deferred until settings/CPT lifecycle adopts the plan/apply transaction as its canonical writer. |
| `schema:compile` | `defer` | n/a | Schema compilation. Used inside `schema:set`/`validate`; not directly invoked by the plugin. |
| `schema:delete` | `out-of-scope` | n/a | Destructive operational. CPT lifecycle Phase 4 only sets/validates; deletion is operator territory. |
| `schema:export` | `defer` | n/a | Cross-site schema migration. Same posture as `voxel:export`. |
| `schema:get` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 4 | Reads the existing schema mapping for a CPT target. |
| `schema:import` | `defer` | n/a | Cross-site schema migration. Pair with `schema:export`. |
| `schema:plan` | `defer` | n/a | Produces a targeted live-change plan from site-owned Lean SEO schema configs. Keep paired with `schema:apply` until a workflow owns both steps. |
| `schema:set` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 4 | Writes a new schema config for a CPT target (JSON blob). |
| `schema:validate` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 4 | Static validation against JSON-LD shape. |
| `schema:validate-live` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 4 (gating step before Phase 5) | Live validation against rendered pages — Phase 4's verification step. |
| `schema:rich-results` | `surfaced` | `workflows/cpt-lifecycle.md` Phase 4 (gating step before Phase 5) | Validates emitted JSON-LD against Google Rich Results rules and reports dangling `@id` references — catches the `@ref: true` mis-binding Phase 4 warns about, which `schema:validate-live` does not detect. |

## Rebuild, purge and smoke

| Command | Status | Location | Rationale |
|---|---|---|---|
| `rebuild` | `surfaced` | [Command surface](command-surface.md) | Site-wide derived-state refresh. Select only the approved layers (for example `--only tokens`, `--only purge`, `--only reindex`); `--recreate` rebuilds index column sets. |
| `purge` | `surfaced` | [Performance](../../workflows/performance.md#phase-4--purge-regenerate-warm) | Standalone site-wide cache purge, including LiteSpeed optimizer assets and Elementor CSS regeneration. Discover a matching scoped owner and confirm cache-layer results. |
| `smoke` | `defer` | n/a | Deterministic `_elementor_data` fingerprint diff harness. Useful for fix-loop verification but currently superseded by browser-screenshot rule (rule 7). Revisit if fingerprint diffs prove faster. |

## Other

| Command | Status | Location | Rationale |
|---|---|---|---|
| `headings` | `defer` | n/a | Live-page heading hierarchy. Subset of `elementor:semantic --headings`; revisit if standalone usage justifies. |
| `perf` | `surfaced` | `voxel-page-auditor` diagnostic findings (not a mission verb but cross-referenced) | Site performance metrics. Referenced by audit findings but not a build command. |
| `quality` | `out-of-scope` | n/a | PHP quality stack on `plugins/custom/`. Wrong layer — quality runs against PHP plugins, not Voxel content. |

## Out-of-scope namespaces (entire surface)

These wpdev namespaces are out of the voxel-builder mission entirely — listed once here so future drift checks don't re-evaluate row by row:

- **Site lifecycle / scaffolding**: `init`, `work`, `new`, `destroy`, `site-rename`, `list`, `link`, `unlink`, `links`, `update`, `open`, `scaffold`, `doctor`, `config`, `mcp`, `plugins`, `themes`, `test`.
- **Database operations** (`db:*`): `db:encoding`, `db:hierarchy`, `db:export`, `db:import`, `db:reset` — DBA territory.
- **Debug** (`debug:*`): `debug:on`, `debug:off`, `debug:tail` — runtime troubleshooting, not build/audit.
- **Backup** (`backup:*`): `backup:create`, `backup:delete`, `backup:list`, `backup:remote`, `backup:restore` — pre-deploy safety, not voxel-builder.
- **Core** (`core:*`): `core:update`, `core:version` — WP core management.
- **Remote** (`remote:*`): `remote:add`, `remote:edit`, `remote:list`, `remote:remove`, `remote:sql`, `remote:ssh`, `remote:wp`, `remote:tunnel`, `remote:sync:push`, `remote:sync:pull` — deploy / SSH territory.
- **Uploads / Media / Settings / Post-import**: `uploads:migrate`, `media:prune`, `media:unused`, `settings:dump`, `settings:pull`, `post-import` — operational tooling. WebP backfill lives in `media:prune` (`--no-webp` opts out); there is no `valet:*` namespace, and Valet is not installed on this Linux host.
- **Scrum** (`scrum:*`): no longer exists. The namespace was removed from the CLI; `scrum` appears nowhere in `cli/src`. Do not reference it.

## Coverage summary (post audit)

Run `scripts/check-wpdev-coverage.py` for current counts. The command rows are the inventory; do not maintain a second set of totals.

**Verbs verified absent from the CLI (do NOT reference):**

- `elementor:strip:card-wrappers` — not a verb. Use `elementor:strip:wrappers` (it handles the single-`ef-card` root-wrapper case among others).
- `elementor:migrate:buttons` — not a verb. Button-shape migration is handled inside the EF data-migrator (`elementor:ef:migrate run`).
- `elementor:migrate:icon-heading` — not a verb. The retired `ef-icon-heading` widget migration is handled inside the EF data-migrator (`elementor:ef:migrate run`).
- `elementor:rollback` — not a verb. Restore via `elementor:revisions:restore`.
- `elementor:migrate:loop` — not a verb (the bare shorthand). The loop-index migrator is `elementor:migrate:loop-index`.
- `voxel:fields-validate` — not a verb. Re-read the registered field list with `voxel:fields`.
