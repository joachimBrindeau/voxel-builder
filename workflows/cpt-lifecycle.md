# Voxel CPT Lifecycle
Register a new Voxel custom post type with full lean-seo integration: fields, permalinks, schema, sitemap, search filters, index table, and Elementor template scaffolding. Use [Command surface](../references/core/command-surface.md#wpdev-mcp-vs-cli)
for all site operations. Internal APIs below identify owners, not invocation methods.

## Entry criteria

1. User request names a concrete CPT purpose, audience, and minimum record shape.
2. Target site runs Voxel, lean-seo, and elementor-framework.
3. Blueprint path is writable and committed source of truth can be updated before runtime config.
4. Required slugs/permalink defaults are known before creating posts. Discovery identifies owners for registration, blueprint apply, permalink setup and index creation; unresolved prerequisites block dependent writes.

## Exit criteria

1. Blueprint JSON is updated and imported without manual dashboard drift.
2. CPT fields, filters, search, schema, sitemap, and index table pass their workflow gates.
3. Representative post/template renders and passes Elementor lint plus browser verification.
4. Rollback/export artifacts exist for any destructive or schema-changing step.

## Essential principles

1. **Order matters.** Permalink defaults must be configured BEFORE creating any CPT posts. The auto-parent `wp_insert_post` hook only fires if the default already exists.
2. **Blueprint is the source of truth.** Managed fields, filters, search and options live in a blueprint JSON at `plugins/custom/voxel-addon/modules/Templates/blueprints/<key>/post_types.json`. Never configure fields manually — always create/update the blueprint.
3. **`has_archive` must be disabled.** Voxel defaults to `has_archive: true`, which creates a WP rewrite rule conflicting with lean-seo's parent-page permalink model. Always set `settings.options.archive.has_archive: "disabled"` in the blueprint.
4. **All 4 templates must exist.** `wpdev voxel:create` scaffolds single, card, archive, and form templates. The card (preview) template is required for `ts-post-feed` to render items.
5. **Index table before feeds.** Voxel feeds query an index table, not `wp_posts`. Create the table and index existing posts before testing feeds.

## Route boundary

Use this lifecycle for a genuinely new Voxel type in the supported plugin baseline below.
A stored or blueprint-managed type missing at runtime is an existing type: send its
registration, field, search or index repair to [`cpt-repair.md`](cpt-repair.md). For
editor-only field descriptions, placeholders or supported bounds, use
[`field-metadata.md`](field-metadata.md). A new post of an existing type goes to its
record owner (normally [`curation.md`](curation.md)); taxonomy creation uses the taxonomy
blueprint system. Sites without Lean SEO are outside this lifecycle.

## Decision fork: public-content vs transactional CPT

**Before Phase 1**, decide which recipe applies. The 7-phase walkthrough below is the **public-content default** (glossaire, services, profile, org — content meant for SEO discovery, indexed, sitemap-included, with explicit Lean SEO Schema Builder JSON-LD).

A **transactional / private CPT** (RFQ board, leads, support tickets, inquiries, internal workflow items) inverts most of Phase 4's assumptions: singles should be `noindex`, the CPT must be excluded from the sitemap, no per-post `schema:set` Article JSON-LD, and contact happens via in-platform DMs rather than rendered email addresses.

| Dimension | Public-content (default) | Transactional / private |
|---|---|---|
| Examples | glossaire, services, profile, org | RFQ board, leads, support tickets, inquiries |
| `publicly_queryable` | enabled | enabled (board renders) |
| Singles in sitemap | yes (Phase 4) | **excluded** via `lean_seo_sitemap_exclude` |
| Singles indexed | yes | **noindex** |
| Per-post schema (`schema:set`) | yes | skip |
| Parent page schema | optional | CollectionPage (optional) |
| Contact channel | publicly rendered | `messages.enabled: true` (in-platform DMs) |
| Workflow fields (`status`, `assigned-to`) | n/a | admin-only via `visibility_rules` (see [`voxel-field-visibility.md`](../references/voxel/voxel-field-visibility.md)) |
| Submission status default | `publish` | `pending` (moderated) |
| Anonymity switcher | n/a | optional buyer-anonymity field |
| Phase 4 work | full (schema + sitemap + markdown) | minimal — sitemap-exclude only |

If the CPT is transactional, read the [transactional recipe](../references/voxel/transactional-cpt-recipe.md)
before Phase 2. Its deltas replace the matching public-content steps and verification
assertions in Phases 2, 4, 6 and 7; this workflow still owns registration and sequence.

## Phase 0 — Prerequisites

**Entry:** A target site has been chosen and the lifecycle is about to run.

1. Verify required/optional plugin activation and surface activation side effects.
2. Check EF data migrations and resolve any stuck lock before template writes.
3. Detect conflicting permalink plugins and obtain agreement before deactivation.
4. Record the prerequisite verdict and any operator decisions.

### Plugin activation gates

Use discovered site/plugin inventory for Voxel, Voxel Addon (blueprints), Lean SEO
(permalinks and projections), and EF (template schema and runtime). The optional
Essential Addons for Voxel form whitelist is ineffective when that plugin is
inactive; use native [`visibility_rules`](../references/voxel/voxel-field-visibility.md)
for the form’s access/display contract. If a required plugin is inactive, surface
its activation effects and require explicit consent and a supported owner before
continuing. Activation can seed options, terms and tables.

### EF data-migration health check (run before any Phase 5 `elementor:import`)

A stale EF install — `_elementor_data` written against an older EF schema than the plugin at HEAD — silently renders broken (props the current renderer no longer reads, envelopes the migrator hasn't upgraded). Confirm no migration steps are pending before the lifecycle writes template data:

Discover EF migration status before template writes. `elementor:ef:migrate status`,
`run`, and `release-lock` identify separate operations in the
[command surface](../references/core/command-surface.md#ef-plugin-cli-surfaces-elementoref).
Pending migrations or a reported lock block template writes. Site-wide migration
and lock release need their own approved scope and owner path.

### Permalink-routing prerequisite

`lean-seo` owns CPT permalink routing across the workspace — its `permalink_default` model is authoritative for the rewrite layer. No third-party permalink plugin (e.g. the now-removed Permalink Manager Pro) should be installed. If any such plugin is unexpectedly present it will hijack rewrites and singles will 404, so treat its presence as drift to remove, not a supported branch:

Use active plugin inventory, not a missing grep match, as evidence. If a conflicting
plugin is active, obtain agreement and use its supported deactivation path before
Phase 3. Otherwise leave permalink setup blocked.

**Exit:** `voxel-addon` and `lean-seo` confirmed active; no third-party permalink plugin present (or its removal agreed with the user); operator has agreed to any plugin-activation side effects.

## Phase 1 — CPT Registration

**Entry:** Phase 0 prerequisites met, registration is authorized, and the key is valid
(lowercase alphanumeric + underscores, max 20 chars). Runtime, persisted registry and
managed blueprint inventory all confirm this is a new type.

1. Use the native Voxel registration/scaffold owner for the new key (`voxel:create` is the CLI contract). Do not substitute a generic post create.
2. Read back the registered key and four template roles (single, card, archive, form).

**Exit:** CPT exists in `voxel:post_types`, 4 blank Elementor template pages created.

## Phase 2 — Blueprint Creation + Apply

**Entry:** Phase 1 complete. Template IDs recorded.

1. Ask the user what fields the CPT needs (or accept a field list if provided)
2. Create blueprint JSON at `plugins/custom/voxel-addon/modules/Templates/blueprints/<key>/post_types.json`
   - Include fields, settings.options (`has_archive: "disabled"`, `hierarchical: "enabled"`, `publicly_queryable: "enabled"`), settings.permalinks (custom, slug, with_front: false)
   - Include search.filters (at minimum: keywords filter) and search.order (at minimum: alphabetical + latest)
   - Follow the blueprint schema in [`blueprint-format.md`](../references/core/blueprint-format.md)
   - Put field descriptions, placeholders, and limits in blueprint source before apply. For later or bulk metadata convergence (including repeater subfields), hand off to [`field-metadata.md`](field-metadata.md) with site, CPT key, blueprint path/source-owner status, and live inventory. Blueprint-managed CPTs update source first; runtime-only legacy CPTs record missing source ownership as debt. Exact writers belong to [`command-surface.md`](../references/core/command-surface.md).
3. Register in `modules/Templates/Templates.php` → `Templates::get_templates()`
4. Voxel Addon’s native Templates preview/apply delegates to `TemplateImporter`.
   Require the exact blueprint/target diff, preserve site-specific settings and
   template bindings, and read back the live config. If discovery offers no
   guarded operation, report blueprint apply as blocked; the native Templates
   screen is a separate operator handoff.
5. **Recreate and reindex after blueprint apply, before any test post.** Use the
   [index command contract](../references/core/command-surface.md#voxel-index_table--php-api)
   for `wpdev rebuild <site> --only reindex --recreate`. It rebuilds **all** managed CPT
   index tables; require authorization covering that scope or use a sanctioned
   target-scoped owner with equivalent rebuild and reindex evidence. Verify the
   target table’s actual columns through an audited read:
   `id`, `post_id`, `post_status`, `priority`, and each configured filter-source
   column (e.g. `_keywords`). Exit 0 or “0 posts indexed” alone is not evidence of
   a valid schema. For missing columns, diagnose with [Common failures](../references/voxel/cpt-lifecycle-operations.md#common-failures)
   and do not proceed to record creation.
6. Verify Voxel blueprint-cache invalidation and read live fields through the owner.
7. Require native index-health evidence for the CPT. CPT inventory is not index status. A non-`OK` result or missing evidence blocks record creation.

**Exit:** CPT has fields, filters, search config, and correct options. Blueprint committed. Reindex + table-recreate + cache + status all clean.

## Phase 3 — Parent Page + Permalinks

**Entry:** Phase 2 complete.

1. Resolve the actual front page and intended parent page from native WordPress
   reads. Use the page owner to create an authorized landing page if absent.
2. Configure the exact parent through [Lean SEO settings](settings.md#route-c--crawl--permalinks).
   Confirm persisted mapping and applicable rewrite refresh; a missing owner
   capability blocks fixture creation.
3. Create a tracked, authorized fixture through [curation](curation.md) only after
   the default is stored. Confirm `/<key>/<slug>/` resolves; retain it for Phases 4–7.
4. Configure title and description using [Metadata](settings.md#route-m--metadata).
   For glossary singles use a bounded teaser (e.g. `%hook%`, 35–120 chars), not
   the longer answer block; see the two-surface rule in
   [the defined-term recipe](../references/voxel/seo-defined-terms.md).

**Exit:** Parent page exists, permalink default configured, URL resolution verified, title/description templates set.

### Unexpected permalink plugin drift

Permalink Manager Pro has been fully removed from the workspace. If Phase 0 surfaces any active third-party permalink plugin, stop before Phase 3 and remove/deactivate it with user consent. Do not add one-off per-CPT rewrite workarounds; they bypass the lean-seo permalink-default SSOT and make schema/live URL verification unreliable.

## Phase 4 — Schema, Sitemap, and Markdown Maps

**Entry:** Phase 3 complete. Parent page ID known. For a private type, run the
transactional Phase 4 deltas and verify exclusion/noindex; do not execute the
public inclusion or singular graph steps below.

[Lean SEO’s schema contract](../references/core/command-surface.md#schema-lean-seo) owns tool discovery, exact-target preview and validated persistence. Use reviewed source filters only for projections that Schema Builder cannot express, not to bypass its validation.

Schema is config-only. Do not rely on or recreate hardcoded fallbacks for Organization, WebSite, WebPage, Article, FAQPage, DefinedTermSet, or BreadcrumbList. Every emitted node must come from the target config or an explicit developer filter.

1. Read and capture the exact current target config through the discovered schema owner. Show the scoped delta before writing.
2. **Compose new schema config:** Author the JSON-LD shape (e.g., `Article`, `LocalBusiness`, `DefinedTerm`, or an explicit `@graph` with `WebPage`, `BreadcrumbList`, and domain entity nodes).
   - **For a glossary / dictionary / defined-term CPT**, use the complete worked graph in [`../references/voxel/seo-defined-terms-schema.md`](../references/voxel/seo-defined-terms-schema.md) — `WebPage` + `DefinedTerm` (`sameAs` via `@each`/`@map`, `termCode`/`alternateName` from an acronym field) + a site-level `DefinedTermSet`, and the hard rule to **never emit `FAQPage`** (deprecated by Google May 7 2026) **from the defined-term target you own**; a shared `page`/`post` target's own gated `FAQPage` node is a separate, wider decision. Visible FAQ content is optional and on-page only: render it only for genuine term-specific follow-up questions, never as boilerplate. **The recipe is not just schema:** [`../references/voxel/seo-defined-terms.md`](../references/voxel/seo-defined-terms.md) also mandates a required 400-800 word `content` body per term (anti-thin-content), **flat URLs** (parent terms to the CPT landing page, category via taxonomy — never nest under a category post), lateral related-term links (the `hierarchy-<cpt>-siblings` relation, **derived** from `post_parent` — never set directly), and a named author. Ship a term only when its per-term completion checklist is fully green — a definition-only page is thin and risks a scaled-content penalty.
   - Use config sources such as `post:title`, `seo:desc`, `post:permalink`, `hierarchy:trail`, `hierarchy:ancestors`, and `hierarchy:children`.
   - Use `@id` convention: `@ref:self#<fragment>` (e.g., `@ref:self#definedterm`, `@ref:self#localbusiness`, `@ref:self#webpage`)
   - For graph targets, set fragments explicitly in list refs: `{"@each":"hierarchy:children","@ref":"service"}`. `@ref: true` uses the target's configured default fragment and can point to the wrong node when the target's first `@graph` node is `WebPage`.
   - Omit empty fields (graceful degradation)
   - Save the exact reviewed candidate as an artifact.
3. **Preview and write:** Use the schema contract on the exact target and representative published subject. Resolve validation failures before apply; never override validator findings. If the required preview, writer or validator is not available, report the step blocked.
4. **Static validation:** Require all touched configs to pass the owner’s structural validator.
5. **Live validation:** Verify emitted JSON-LD against the reviewed config at the exact published fixture URL. Diagnose missing or malformed properties before continuing.
6. **Rich-result validation:** Require zero blocking findings, including dangling `@id` references. A valid shape alone does not prove graph integrity. Report the gate unverified if no supported validation path is available.
7. **Code-side overlays (when needed):**
   - **Site-specific parent page schema:** Prefer an explicit page target config. If a filter is required, retrieve parent page ID via `lean_seo_settings_map('permalink_default')['<key>']` — NOT `get_page_by_path()`. Memoize with `static $cache`.
   - **No fallback cleanup filters:** Do not add filters that remove auto-emitted FAQ/Breadcrumb/etc.; those nodes should not be auto-emitted.
8. Verify sitemap inclusion and configure Markdown through the owning [settings routes](settings.md). Treat code-side overlays as separately reviewed source changes.

**Exit:** Public: live schema validation is clean, rich-result validation reports
0 blocking for the CPT target, and sitemap inclusion and the Markdown field map are
verified. Record the real tested URL; absence of an eligible fixture is a blocker.
Private: the transactional recipe's exclusion/noindex and graph checks pass.

## Phase 5 — Verify Index And Smart Internal Linking

**Entry:** Phase 4 complete.

1. Recheck the Phase 2 column proof, index status and membership after the URL probe.
   If the filter graph changed, return to Phase 2's rebuild and reindex gate;
   verification itself does not drop tables.
2. Verify Smart Internal Linking includes the CPT (default “Any Type” includes all
   public types; confirm the key is not in `silm_excluded_post_types`).

**Exit:** Index table exists (`wp_voxel_index_<key>`) with the full column set, posts indexed, Smart Internal Linking verified.

## Phase 6 — Elementor Templates

**Entry:** Phase 5 complete.

Templates are built in the Elementor editor. Provide the user with:

1. **Template URLs** for each of the 4 templates (from Phase 1 IDs).
2. **Preview cards:** use [`preview-cards.md`](preview-cards.md) and its scaffold,
   assignment, registry audit, lint and browser gates. Pass the new CPT key and IDs;
   do not separately scaffold the same card family here.
3. **Single / archive widget JSON:** hand off the single/general EF tree to
   [`build.md`](build.md) and a separately requested public archive/results surface to
   [`archive-search-pages.md`](archive-search-pages.md). Preserve the new CPT's chosen
   URL ownership. For non-trivial single/archive widget authoring, require the gated
   [`page-planning.md`](page-planning.md) Plan (§2a–§2g, per rule 8) before widget fan-out.
4. Collect the tree owners' stored read-back, save/CSS and lint receipts. Verify the
   served assets; a saved-tree receipt alone does not prove public rendering.

**Exit:** Four template URLs are recorded. Requested tree or card work has its
owner's apply and verification receipts (or explicit blockers); unbuilt scaffold IDs
are not accepted as finished templates. For non-trivial builds the §2g Plan gate
(`green` or operator-`APPROVED`) was recorded before widget fan-out.
## Phase 7 — Verification
**Entry:** Phase 6 complete.

1. Read back the tracked test fixture from Phase 3 and complete representative sample
   values for every field under test.
2. Verify:
   - URL resolves: `/<key>/<slug>/`
   - Breadcrumbs: Home → Parent → Post
   - Schema: `curl -sL <url> | grep ld+json` — correct `@type`
   - Sitemap: CPT appears in XML sitemap
   - Parent page: renders at `/<key>/`
   For the private variant, use the transactional Phase 7 schema, exclusion, and
   DM/anonymity acceptance instead of the public schema/sitemap assertions above.
3. **Visual smoke-test** the new CPT's templates (single + card-in-feed) using [`build.md`](build.md) Phase 6: batch representative URL leaves, keep unique browser sessions per URL, and confirm dynamic tags, CSS, layout assertions, and console/page errors.
4. Remove the tracked test fixture and confirm it is absent from the active index and
   discovery surfaces. A blocked run must report any remaining fixture and cleanup needed.
**Exit:** Registration, selected recipe and runtime checks pass. Report any pending
or blocked template design separately; do not claim production readiness for blank
scaffolds or unverified rendered behavior.

## Operational Reference

Use the [operational reference](../references/voxel/cpt-lifecycle-operations.md#field-and-setting-reference)
for field conventions, required options and failure diagnosis. Use the command
surface for recovery; preserve revision history during lifecycle work.

## Mistake guards

- Never configure Voxel fields manually when a blueprint is the SSOT.
- Never create posts before permalink defaults/parent pages are set.
- Never skip reindex/search/schema/sitemap verification after field or filter changes.
## Success criteria

- [ ] CPT registered with the intended route settings (`has_archive` disabled for
  the Lean SEO parent-page route; any separately authorized native archive has its
  own URL and acceptance evidence) and hierarchy enabled
- [ ] Blueprint created and committed
- [ ] Field definitions verified through the discovered Voxel owner
- [ ] Parent page exists at `/<key>/`
- [ ] Permalink default configured
- [ ] URL resolution verified with test post
- [ ] Public: schema renders correctly and sitemap includes CPT; private: recipe's
  noindex, sitemap exclusion, schema and access checks pass
- [ ] Index table created
- [ ] 4 template URLs provided to user
