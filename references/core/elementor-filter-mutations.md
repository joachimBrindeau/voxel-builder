# Elementor filter rows and collection readiness

Use for filter configuration, provider-owned option media or materialized source readiness. The [existing-data mutation contract](elementor-mutation-tools.md) owns the guarded tree write; readiness is a separate gate.

## Complete filter configuration and option media

Use this branch for a selected filter row; retain the existing query population and layout
unless their replacement is authorized.

1. Export the complete current document and locate the supplied node and nested `_rid`.
   Read `content-block-filter.schema.json`, its `filter-item-row` Part, the live
   `elementor:schema <site> ef-card --prop content_blocks` projection, and the renderer
   together. Build a setting ledger covering target loops, ordered predicates, labels,
   widths, presentation, automatic/authored choices, login policy and applicable bounds.
   Keep irrelevant range bounds empty and automatic indexed choices automatic; filling
   every possible cell can constrain valid options or activate unrelated behavior.
2. Distinguish filter criteria from option presentation and from search-result source rows.
   Trace `Filter_Item::resolve_row`, `ef_filter_combobox_config` and
   `ef_combobox_post_option` before choosing a binding. A media control supported by a
   search-source row is not thereby supported by a filter-item row. Prefer current source
   and live schema over copied JSON or guessed properties.
3. For post-backed choices, inspect each relation's actual target CPT with
   `wpdev voxel:fields <site> <cpt>`; a relation key need not equal its target CPT key.
   Trace `ef_combobox_post_media` and `ef_combobox_post_icon_media`: the native provider
   reads a typed Voxel `icon` field first, then the featured image when no usable icon
   resolves. It derives labels from post titles, with an ID fallback for an empty title.
   Treat this as provider-owned presentation, not a missing per-filter `@post(icon)` cell.
   Verify representative stored values separately; a provider fallback does not prove
   that any particular record has an image or that an icon paints correctly.
4. If an explicitly requested icon binding has no source field, classify it as missing
   schema rather than empty content or broken filtering. Present the concrete choice
   between authorized field provisioning/backfill and retaining existing media. Preserve
   the current model pending that decision; adding a dangling tag produces empty output,
   and inventing icons or labels changes record-owned content. Complete independent
   authorized settings without treating an unanswered scope question as approval.
5. For visitor sorts on relation loops, verify neutral state through both the row renderer
   and server state decoder. An empty UI option is insufficient if the decoder coerces it
   to the first authored visitor sort. Compare initial order, A–Z, clear, filtered reset and
   fresh navigation against native membership/order; test both boundaries before acceptance.
6. Apply only supported settings through the [guarded mutation procedure](elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs), read back the
   complete tree, and use [filter-row derived-state recovery](#filter-row-derived-state-recovery) for manifest/index
   readiness before final purge. In a public browser, open the actual option menus and
   inspect labels/media, select and clear choices, combine filters, reload and page
   results. Verify media on populated and sparse options at desktop/mobile widths.
   Record stored configuration, provider-derived values, browser acceptance and
   missing-source decisions separately; requested icons left unresolved keep the
   complete-configuration requirement open.

## Filter-row derived-state recovery

A guarded `elementor:apply-data` write does not run the editor save hook. Reconcile the published document against its expected-after hash even if live lint reports no findings: fixed-only loops can pass lint with an old manifest. Moving a predicate between post types keeps its expression hash but changes its typed source ID. Verify/build the destination type's source and invalidate page cache only after its generation is complete.

After a guarded filter-row write, re-export even if `elementor:mutate` exits during lint: persistence can succeed before lint rejects a stale manifest or unrelated baseline findings. Reconcile only the affected document with `ef_filter_reconcile_document`, register each canonical typed source through `ef_filter_index_register_source` when absent, complete its bounded build chunks through `ef_filter_index_build_source`, and require active complete generations before browser testing. A build call on an unregistered source silently does nothing; inspect source status and active generation rather than trusting the call's exit status. These are derived-state maintenance operations, not replacements for the guarded tree writer. A full cache purge can warm an intermediate filterless page before reconciliation; purge the affected canonical public URLs after readiness and verify without cache-bypass parameters. Treat rebuild warm-up timeouts separately from a completed purge.

## Profile collections and new filter readiness

For author-owned article lists, validate `@post(author.id)` against the native inclusion provider; `@post(:author.id)` can resolve empty. The candidate-side tag and source-context argument may use the same expression because the argument resolves before iteration. After registering a new materialized predicate, execute its queued native backfill before purging and checking cardinality; ordinary Voxel reindex alone need not fill EF's separate filter table. A lint readiness probe that suppresses registration writes is an unmet readiness gate, not malformed stored data.

Prove profile collection context before choosing a query-backed child loop. A non-public native profile CPT can yield valid child counts but no query results; some child aliases render an empty template in the wrong context. Prefer a supported native site-profile loop with explicit parent-scoped render eligibility when that is the proven owner path; compare the expected published child IDs, test a nonmatching parent, and retain the native preview template instead of duplicating its card. Do not make the entire profile CPT public merely to satisfy a listing.
