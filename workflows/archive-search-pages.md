# Archive And Search Page Workflow

Build or repair the public searchable page for one Voxel post type. This route owns the
archive/search URL and result surface, even when a sibling supplies the starting
layout. An existing CPT's filter definition, order or index schema repair goes to
[CPT repair](cpt-repair.md) when it is the requested delta or a separate prerequisite.
Give that owner the failing key/column and expected membership, then resume with live
read-back and run this workflow's result checks. A normal post-write reindex is part of
archive acceptance, not a second repair task. Own any authorized route-specific
archive switch/query changes here; do not enable a native archive over a Lean SEO
parent/index page that already owns the URL. Start with [Command surface](../references/core/command-surface.md#wpdev-mcp-vs-cli); commands below identify owner operations, not transport.

## Scaffolding A Native CPT Archive

For native archive scaffolding, require the owner’s reviewable preview for one CPT.
`voxel:archives` exposes that contract through `--dry-run --cpt=<key>` in its CLI form.
Use the canonical scaffold only through a discovered owner that binds apply to the
reviewed CPT/route and document preimages and proves assignment and derived effects.
A CLI preview alone is not a write-time guard; hold apply if the discovered owner
or an approved exception cannot preserve it. All-CPT scaffolding requires approval
for that scope. The emitted shape is: `main` > `header` (ef-card carrying the single h1 plus a link to the
CPT's search page) > `section` with `mode=pagination` owning `cols`/`rows` > the
`mode=template` loop wrapper. Useful flags: `--cpt`, `--columns`, `--rows`, `--force` to
rebuild an existing document, `--dry-run`, and `--skip-routing`.

Three gates decide whether a native archive is reachable:

1. **Voxel's render gate.** Voxel renders an archive template only when Elementor claims the
   document — `_elementor_edit_mode=builder` AND non-empty `_elementor_data`. A document can
   hold perfectly valid JSON and still be skipped, so never infer health from byte count.
2. **Voxel's archive switch**, at `voxel:post_types[<cpt>].settings.options.archive.has_archive`
   (`enabled|disabled|auto`). `disabled` registers the CPT with `has_archive=false`, making the
   URL unreachable no matter how good the document is. The command enables it by default.
3. **Voxel's native archive query**, at
   `voxel:post_types[<cpt>].settings.options.default_archive_query`, which ships `disabled`.
   While off, Voxel's search controller neuters the main query on the archive
   (`post__in=[0]`, `posts_per_page=1`), because its own AJAX search feeds fetch their own
   results. An EF loop archive renders FROM the main query, so the symptom is asymmetric and
   easy to misread: page 1 renders fine while every `/page/N` returns 404. Owning an archive
   means owning its query — `voxel:archives` enables this for every routed CPT and
   `--verify` fails when it is off. The built-in `post` type needs it too, so set it before
   any per-type routing branch that can return early.

Verify all three gates, registration, data presence and published-post count. The
read-only `voxel:archives --verify` operation reports those checks for every eligible
CPT; absent a supported read, record the evidence gap rather than writing a probe.

## The Card An Archive Loop Actually Renders

The canonical `voxel:archives` EF loop carries an explicit `template_id`; it does **not**
implicitly render `templates.card`. The command selects a live card in this order: a registered
card whose label contains `medium`, then the CPT's primary card (`templates.card`), then the
first surviving registered card. It writes that selected id into the archive document, so the
selection stays fixed until the archive is rebuilt.

This creates two related but distinct failure classes:

1. A generated archive can point at an empty/deleted card despite a healthy grid and
   query. If a valid card exists, fix only this archive's explicit `template_id`. For a
   canonical scaffold rebuild, scope `--force` to the approved `--cpt=<key>`.
2. Voxel feeds without an explicit feed-level/card-template override still fall back to the
   CPT's primary card. A dangling or empty `templates.card` can therefore break other feeds even
   when a generated archive uses a healthy explicit card.

Audit the registered card family to distinguish missing/empty cards
from a bad explicit ID. If a usable sized family is missing, hand off an authorized
[preview-card prerequisite](preview-cards.md); if a healthy document is assigned to
the wrong native role, hand off [assignment repair](cpt-repair.md). Resume with the
verified card IDs. Inventory empty-but-bound templates through the template owner;
retirement requires separate scope, dependency proof and rollback through the template
owner. Missing results alone do not authorize `--prune`.

Never guess a `/search/<cpt>` link target: WordPress answers ANY unmatched `/search/*` path
with a native search page at HTTP 200, so a guessed link is a soft 404 that looks reachable.
Resolve real published pages under the search root by slug (tolerating the plural/singular
gap between a CPT key and a page slug) and read permalinks rather than building them.

A CPT archive does not outrank a real WordPress page on the same URL. When a page already
owns `/<cpt>`, the archive renders correctly yet stays unreachable there; resolve that
ownership explicitly instead of assuming the archive won.

CLI writes to `_elementor_data` go through `cli/src/utils/elementor/write-document.php`, the
single shared writer. A guard test rejects any new `update_post_meta`/SQL writer outside that
directory; add a caller, never a second write path.

## Entry Criteria

1. Site, post type, search-root page, desired URL, and intended legacy-preservation policy
   are known.

## Phase 0 - Inspect Sibling Pattern

**Entry:** Entry criteria are met; no write has occurred.

1. List search-root children and inspect available comparable Elementor trees; use
   at least two when available. Record the current target and URL owner before
   assuming a sibling's roles or legacy behavior transfer.
2. Select a sibling by URL role, filters, result shape and empty state. If none
   fits, document the baseline and Plan a greenfield EF result surface against the
   verified CPT and assigned cards; do not guess a donor or adopt a marketing page.
3. Export the selected sibling and existing target if present. If no suitable real
   page exists, record the [draft page shell prerequisite](build.md#new-public-page-shell)
   without creating it until Phase 1 resolves the URL.

**Exit:** Existing documents and their recovery exports, or the missing sibling/shell
and the greenfield inputs, are recorded.

## Phase 1 - Define URL And Ownership

**Entry:** Phase 0 baseline is recorded.

1. Record target `post_parent`, slug, localized title, canonical URL, and post type.
2. Check conflicts with native archives, standalone marketing pages, and sibling routes.
3. Preserve native Voxel wiring outside the approved route; keep the Lean SEO
   parent/index owner where it already serves the canonical URL. A conflict blocks
   the write until the operator approves the specific route owner.
4. When Voxel binds an archive to a regular page, record both the bound page ID and the
   WordPress reading option. A curated page that owns `/blog` independently of the built-in
   `post` archive requires `page_for_posts=0`; otherwise Voxel's `home.php` route can shadow
   the page while the stored Elementor tree remains correct. WordPress Reading
   settings own this change; do not update the option directly or reset it for an
   unrelated archive.

5. If Phase 0 found no suitable page, obtain the approved draft shell receipt for
   the selected URL and role before applying the tree; only the page-backed branch
   needs that shell.

**Exit:** One non-conflicting URL owner and, for page-backed work, its target page ID
are recorded. Existing landing pages are preserved outside the approved scope.

## Phase 2 - Retarget Elementor Data

**Entry:** Phase 1 ownership is unambiguous and a tree delta is authorized. If a
prerequisite's read-back restores expected behavior without a tree change, go to
Phase 3 with the existing document and the prerequisite receipt.

1. Pass the approved route/filter scope, assigned card IDs and sibling or greenfield
   evidence to [page planning](page-planning.md) for non-trivial authoring. Require
   §2g before authoring. Retarget only a suitable sibling, mapping its site-specific IDs;
   otherwise build from the reviewed greenfield Plan.
2. Configure the EF query-backed loop for the target post type. The loop is an `ef-wrapper`
   carrying FOUR coordinated settings; a partial set silently degrades to raw iteration:
   `mode` = `template`; `_vx_loop` = `{tag: "@site(loop_<cpt>)", limit, offset}` (vx-loop
   envelope); `_ef_loop_query` = `{post_type, order, search_form}` (ef-loop-query envelope);
   `template_id` = a registered card id from `voxel:post_types[<cpt>].custom_templates.card[]`
   (never hand-authored — core rule 3). `ef_voxel_loop_query_config()` returns null when BOTH
   `order` and `search_form` are empty, so always set one. Read valid `order` keys live from
   `voxel:post_types[<cpt>].search.order[].key`; `order` maps to Voxel `sort`, a bound search
   form overrides it, and `rand` is an EF sentinel realized as SQL RAND(), not a Voxel sort.
   These two envelopes are runtime-injected reserved cells: their shapes come from
   `schemas/parts/rows/_envelope-loop.schema.json`, NOT the widget codegen SSOT.
3. Put the loop and the LAYOUT on SEPARATE wrappers. A `mode=template` wrapper suppresses its
   own shell (`should_suppress_template_shell`, default true) and hoists rendered cards into
   the PARENT, so `cols`/`rows` set on the loop wrapper itself are silently discarded. Grid
   tracks and pager mode belong on the parent; `mode=pagination` there gives native EF paging
   (items per page = cols x rows, exposed as `--ef-items` / `--ef-pager-cols` /
   `--ef-pager-rows`). EF paging needs no `ts-*` widget.
4. Preserve existing `ts-search-form`/`ts-post-feed` nodes verbatim only when legacy search
   behavior is explicitly retained; never add new `ts-*` nodes.
5. Validate offline, then use the [guarded Elementor write + verify contract](../references/core/command-surface.md#write--verify). Confirm stored readback and native save separately; stop if either a required guard or save effect is missing. For a new shell, verify the held draft first and publish through its owner only when authorized; Phase 3 closes the public checks.

**Exit:** Stored target data matches the retargeted tree, sibling layout remains intentional,
and result/filter ownership points to the target CPT.

## Phase 3 - Reindex And Verify

**Entry:** The changed tree reads back, or prerequisite evidence shows no tree change
is needed and identifies the existing document.

1. After an archive write, run applicable [reindex/CSS/purge operations](../references/core/command-surface.md)
   and record each outcome separately. Reindex rows without recreating a valid schema.
   When only verifying a prerequisite, use its column/index and refresh receipts rather
   than repeating mutations.
2. Verify tree, Voxel index/published counts, HTTP 200, canonical URL, browser heading,
   filters/results, empty state, and console/page errors.
3. For an EF query-backed loop, require browser assertions for visible card count,
   computed grid tracks, distinct card column offsets, pager size, dynamic-tag
   leakage, and console/page errors. `elementor:verify:loop-render` is the existing
   CLI probe for these assertions, subject to command-surface routing. A collapsed
   grid can return HTTP 200 with the expected number of cards.
4. For paginated results, freeze the expected page-one and page-two record IDs from
   the authoritative query/index for the same filters, deterministic order and page
   size. Navigate the real pager and capture rendered record IDs (or map verified
   canonical links to IDs). Compare membership on both pages and order when defined;
   reject repeats within or across a single paged result set. Rerun after registry-only
   repair even if sort and tree did not change. One-page loop smoke and equal counts
   cannot close the gate; use a qualifying multi-page sample or report it unverified.
   Compare a complete and sparse result record for visibility/fallback behavior.
5. For a page-backed archive, prove the rendered Elementor document ID and canonical query
   owner, not just the requested URL. A `200` from the wrong WordPress template is a failure.
6. When interval filters are touched, run [interval filter acceptance](../references/interval-filter-acceptance.md)
   for discovery, request/reload, active bounds, index readiness, and result membership.

**Exit:** The archive/search URL, EF/approved legacy surface, index, results, and browser
assertions all pass.

## Indexed Provider Migrations

When a source moves from WordPress storage to a native Voxel search index, audit custom public search adapters for hard-coded `engine=wordpress` restrictions. Preserve provider and binding validation, but pass keywords through `ef_search_prepare_keywords()` before `ef_search_candidates()`; raw query text does not represent every engine's search syntax. Prove a positive match, a sparse record, no-match and input bounds, then submit the real form and navigate a result. A working result adapter does not accept a legacy plain-HTML presentation as a finished native EF search layout.

## Native Mixed-Archive Prerequisites

A copied `@site(loop_archive)` / `@site(archive.title)` surface depends on Voxel Addon's archive-context controller, not EF props alone. Verify that the plugin is linked/active and `ArchiveSourceResolver::sources_for_document()` resolves the intended assigned-header sources before import. Snapshot native config before activation and recheck after an admin bootstrap: default-enabled unrelated modules can auto-provision fields and filters. Disable unneeded modules through their canonical settings, restore only proven incidental config deltas through the native Voxel config owner, and rerun strict preservation. Never expand a deliberately minimal CPT model merely to silence a drift check.

## Native Save And Reactive Acceptance

Do not assume a reviewed/imported page is activated: confirm `_elementor_edit_mode=builder` after actual native Save. Capture `post_content` separately before opening the editor; Save may clear a legacy shortcode body. Opening Elementor alone can also restore builder mode even without Save; an inactive candidate preview is not guaranteed to leave public routing inactive. Before previewing a held candidate, require guarded recovery for the render flag and core content under their owners. After preview, close the session and re-read both; if either changed, reconcile through the approved restore path and verify the public route. If recovery is unavailable, skip preview and report the block. Verify query-bearing headings after interactive filter changes, not just after reload: an archive title resolved only during SSR can contradict freshly updated result cards. Likewise date controls need real persisted browser interaction; an accepted CLI fill with an unchanged empty input is not a passing filter test.

## Native Date Input Browser Interaction

When a Chromium native date input stays empty after a successful generic fill or picker click, inspect its actual `.value` before blaming filter transport. Focus the input and enter month, day, and four-digit year using native key presses with ArrowRight segment navigation, then Tab to commit. Require both the ISO value and settled filter URL/results to change; serializing a DOM-injected value is not browser acceptance. This can establish a working donor interaction without authoring changes, but target acceptance must still repeat it on the target.

## Stored Search Config Drift

Renaming or deleting a Voxel filter or taxonomy does NOT rewrite the search widgets that
reference it. `ts_filter_list__<cpt>[].ts_choose_filter`, `ts__<cpt>__taxonomies`, and the
per-CPT `ts_card_template__<cpt>` keys keep the old key forever, and the widget silently
renders nothing for that row. `elementor:lint` and `voxel:filters --audit` both pass: lint
does not know Voxel's filter registry, and the audit only inspects `voxel:post_types`, not
`_elementor_data`. Audit stored configs explicitly after every filter/taxonomy rename.

1. Read the live key sets first — filters live at `voxel:post_types[<cpt>].search.filters[].key`
   (NOT `[<cpt>].filters`, which does not exist), taxonomies at `get_object_taxonomies(<cpt>)`.
2. Scan every `_elementor_data` row, not just the page you were sent to. Drift spreads across
   archive pages, `elementor_library` templates, and single-term templates alike.
3. Classify each stale key as rename (a live key covers the same source field) or drop.
   Carry the row's `<oldkey>:*` / `<oldkey>__*` option keys across on a rename; strip them on
   a drop, or they linger as dead payload.
4. Drop `heading-*` rows left with no filter before the next heading — they label nothing.
5. Remove only approved stale per-CPT settings after proving the full live registry
   is loaded (including `elementor_library`); `--skip-plugins` invalidates that proof.
   Freeze the affected document IDs and candidate diffs. Use the guarded Elementor
   document owner for tree-only repairs. A filter rename spanning Voxel config and
   active Elementor consumers needs a coordinated owner with a complete preflight,
   stale-edit checks and recovery; independent writes do not replace that contract.
   The local `voxel:filter-rekey` CLI contract covers one filter-key rename, not
   taxonomy renames or stale-setting deletion. The registry denies catalog MCP
   execution of that verb. Follow the command surface for a separately approved
   CLI exception. If the needed owner path or live-registry proof is missing,
   report the blocked repair and preserve the stored settings.
6. Re-run the audit to zero, then verify rendered filters, not just HTTP 200. Flushing
   Elementor CSS 404s every per-post stylesheet until each page is re-rendered once, so
   fetch the affected URLs before trusting a console scan.

## Rationalizations To Reject

- Do not invent a new archive pattern before inspecting siblings.
- Do not repurpose a marketing page silently.
- Do not add Voxel search/feed widgets to a new EF build.
- Do not report success from a tree or HTTP check without rendered result/filter evidence.
