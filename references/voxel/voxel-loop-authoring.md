# Voxel And EF Loop Authoring

Canonical current loop behavior for EF V4 templates, verified against `includes/loop/`
and `includes/voxel/voxel.php` on 2026-07-10.

## Choose The Loop Source

| Source | Meaning |
|---|---|
| `@post(<repeater>)` | Current post repeater rows |
| `@post(<relation>)` | Voxel post-relation items |
| `@site(loop_<cpt>)` | Voxel site/CPT collection |
| `@children(<cpt>[,<cpt>])` | Direct `post_parent` children, optionally CPT-filtered |
| `@post(hierarchy-siblings)` | Precomputed siblings excluding current post |

`@children()` is EF-native and queries published WordPress children. It is not a Voxel
dynamic tag. Use `@children(exp).count()` for an EF visibility gate; EF resolves the
count before handing the rule to Voxel.

**`@children(...)` is a row-level loop source only.** Composite rows (`content_blocks`,
nav items) route it through `ef_with_parent_children_loop()`. A wrapper/card-level
`behavior.loop` is iterated by VoxelAddon `LoopController`, which parses the tag with
`Looper::parse_loopable()` and does not know `@children`; the element then renders once
in the host post's context (verified on my-proof 338, 2026-10-06). For an element-level
children loop use `@post(hierarchy-children)` plus an include filter
`@post(post_type.key) is_equal_to <cpt>`, and keep `@children(<cpt>).count()` as the
section gate.

**Template-mode loop wrappers do not own a grid.** An `ef-wrapper` with `mode: template`
and a loop renders as a `display: contents` feed shell (`.ef-loop-feed--contents`), so
its own `cols` is ignored and the repeated cards flow into the parent's grid. Nest the
template loop inside a plain `ef-wrapper` that carries the `cols` tracks.

## Count-source selection

1. Export the owner and locate both the number and singular/plural label rows in each
   target card. Inspect the exemplar's expressions rather than inferring its provider
   from the editor's group label or a matching rendered number.
2. Classify the source before choosing a replacement:

   | Expression family | Count owner |
   |---|---|
   | `@post(<relation>.id).count()` | Current record's related items |
   | `@site(loop_<cpt>).count()` | Site-level CPT collection |
   | `@site(loops.<loop-id>.count)` | Detected page loop and its query/filter context |

   Confirm the current native modifier and provider before authoring. Voxel's `count`
   modifier counts an object-list's items directly, or its nearest loopable ancestor
   for a scalar such as `.id`. For `@post(<outer>.<inner>.id).count()`, that can mean
   the inner list of only the current outer item, not a union across every outer item.
   Native `.list()` also follows the nearest loopable ancestor; adding it does not
   establish flattening across both levels. A site-wide collection count does not
   inherit a page loop's filters. Preserve the requested
   population, or obtain a decision when changing providers would change that scope.
3. Capture settled rendered counts and labels on a populated public consumer and a
   sparse consumer. Treat a template preview's selected record as context, not as the
   template's identity; obtain real record IDs with `voxel:sample` and their canonical
   URLs before evaluating contextual totals. Save full `voxel:data` output to scratch
   and reduce it to the relevant fields instead of flooding the transcript with relations.
4. When replacing the count source, update its label condition to use the same count
   expression before `.is_greater_than(1)`. Remove a count-only page-loop row only after
   checking every reference to its loop ID; an empty group can still own that descriptor.
   Preserve unrelated cards and visible collections, then use the guarded build writer.
5. Read back both expressions and verify resolved totals, singular/plural labels and
   unchanged layout in the public browser. Stored binding equality proves persistence,
   not that the provider counts the intended records.

## Zero-count card visibility

1. Export the fresh full owner tree and locate the target card's number binding and
   existing `settings.behavior`. Reuse that exact numeric source for eligibility; a
   numeric zero is not an empty string, so `is_not_empty` is the wrong comparator.
2. At the card's `settings.behavior` (`ef-row-behavior`), add or merge `query`
   (`ef-loop-query`) with `render_behavior` string `show` and `filters`
   (`ef-filter-item-rows`). The condition row is `ef-filter-item-row` with `scope`
   string `render` and `predicate` (`ef-predicate`); its string cells are `tag` = the
   numeric count expression, `compare` = `is_greater_than`, and `args` = `0`.
   Preserve existing capabilities and reconcile existing render groups before merging:
   separate groups are ORed, so appending an independent group can bypass the zero gate.
   Gate the whole card, not only its text row, to avoid leaving an empty bordered shell.
3. Prove that reversing only this behavior delta restores the complete preimage, validate
   the condition, then use the guarded build writer and exact immediate/final readbacks.
   Keep count, pluralization, neighboring cards and taxonomy assignments unchanged.
4. Reload a canonical zero-count consumer in the public browser. Assert that the target
   `data-id` is absent, sibling texts are unchanged and no empty slot or horizontal
   overflow remains at desktop/mobile widths; inspect settled screenshots separately.
5. Exercise a positive-count consumer when available. If all live counts are zero, report
   only zero-state browser acceptance and distinguish nonzero unit/predicate coverage
   from unobserved public rendering; do not assign entity data merely to create a control.

## Nested relation aggregation

Use this read-only diagnosis before changing a related-item counter or proposing a
new provider. Resolve the population first: direct related records, unique second-hop
records, and globally available site records are different contracts.

1. Inspect a fresh owner export for number, label and auxiliary loop/query rows. Run
   `./wpdev voxel:fields <site> <source-cpt>` and the same command for intermediate
   and target CPTs. Trace actual relation keys and targets; the command's single-type
   traversal support describes field access, not aggregation across list items.
2. Read the installed native relation `dynamic_data()` exporter and count/list
   modifiers. Follow which object-list owns each cursor before interpreting a nested
   expression. A second-hop count can be correct for one intermediate record while
   wrong for the requested union.
3. Establish expected membership independently through read-only
   `./wpdev wp <site> eval '…'`: resolve the source with `Voxel\Post::get($id)`, read
   every first-hop ID through `get_field($key)->get_value()`, then accumulate positive
   second-hop IDs as associative keys. Count those keys. Evaluate the authored tag
   against the same explicit post with the existing
   `ef_voxel_render_post_tag($tag, $id)` helper after confirming its definition. This
   avoids ambient template-preview context. Emit compact counts and relevant IDs,
   not thousands of unrelated fields. Compare sparse and dense sources, including
   overlapping targets; one coincidentally correct total cannot establish semantics.
4. Search existing addon aggregators before designing an extension.
   `RelatedTaxonomyTagController` already demonstrates deriving a property tree from
   live field definitions and collecting unique IDs across all related posts, but its
   `related_terms` output is a comma-separated **term-ID string**, not a post collection.
   For a distinct assigned-term count, use the numeric sibling
   `@post(related_term_counts.<relation-field>.<taxonomy-field>)`; it reuses the same
   live union and returns zero when empty. Bind both the number and plural condition
   to that numeric source rather than scanning the entire taxonomy or counting a
   cursor-scoped nested list. Reuse the applicable aggregation pattern rather than
   treating either provider as an existing post-list API.
   Inspect `RelatedPostTagController` and its exported `related_posts` tree before proposing
   a new post-union provider. For EF include filters, compare the exact typed source
   materializer (`ef_filter_source_materialize`, after confirming its current signature)
   with the independent relation union. A scalar `Voxel\render()` preview of
   `@post(related_posts.<relation>.<nested-relation>.id)` can show only the first item
   while EF's typed set contains every member; scalar output alone cannot reject the
   collection binding. Include multi-target and overlapping cases, and compare full ID
   sets rather than counts. Then check filter-source index readiness and execute the
   actual row query through its sanctioned owner: materializer parity proves source
   semantics, not indexed-query readiness or public rendering. Treat source registration
   and index building as writes, outside a read-only reviewer scope.
   Present proposed tag names as proposals until implementation and export are proven.
5. For a reusable post-collection extension, derive relation fields and target groups
   from Voxel definitions, emit unique valid post IDs through native `Object_List`,
   and reuse `Dynamic_Data/PostDataGroupResolver` for target properties and mock export.
   Keep the native `.count()` unchanged. Trace bootstrap registration, dynamic-tag
   catalog/toggles and EF reserved post roots alongside the runtime provider; otherwise
   an expression may render yet be missing or misclassified in the editor. Keep site
   field names in authored bindings rather than hard-coding them into plugin logic.
6. Before implementation, report confirmed cursor behavior, the smallest owning-file
   changes and reference counts separately from unimplemented design. For delivery,
   require tests of empty/missing relations, overlapping targets and native export,
   then apply the binding replacement through the guarded writer and complete the
   public/browser count-and-label checks above. Code inspection and WP-CLI probes
   establish diagnosis only, not Elementor acceptance.

## Envelope And Placement

```json
{"$$type":"vx-loop","value":{"tag":"@post(hierarchy-children)","limit":null,"offset":null}}
```

`tag` is raw inside the `vx-loop` envelope. Do not nest a string envelope. Put the loop
on the repeated unit: a card for cards, wrapper for templates, or composite row when only
that row repeats. Never put a row-only loop on the host widget.

## Iteration Context

Current EF rebinds Voxel's current post for post-id loops. Bare `@post(title)` and
`@post(permalink)` are canonical inside an iteration. For compatibility,
`ef_apply_loop_relation_context()` rewrites `@post(<active-relation>.title)` to
`@post(title)`, preventing historical self-traversal. Do not rely on that rewrite in new
content.

Use bare `.permalink`; `.:url` is its supported alias. `.:permalink` and relation `.url`
are not valid assumptions. Query `wpdev voxel:fields` for traversable fields.

Iteration numbers come from EF's loop stack (`@loop(iteration)` and qualified active-loop
bridges). Do not patch Voxel vendor files to inject `index`/`index_zero`; that historical
approach is upgrade-fragile and superseded.

## Mixed-Type Relations

A traversal such as `@post(hierarchy-children.post_type.key)` returns the first item's
scalar, not the full type set. It cannot prove any `exp` exists in a mixed relation.
For direct children, gate the section with:

```text
tag: @children(exp).count()
compare: is_greater_than
arguments: ["0"]
```

If the loop remains relation-backed, also filter each item:

```text
tag: @post(post_type.key)
compare: is_equal_to
arguments: ["exp"]
```

## Shared navigation projections

Use this recipe when a footer, directory or card grid must expose the same hierarchy as
an existing mega menu.

1. Export both complete templates with `wpdev elementor:export <site> <id>` and inspect
   the menu's root, child and deeper-level behavior envelopes. Identify the hierarchy
   anchor, source, filters, sort and exclusion policy at every level. Reuse those native
   semantics rather than transcribing the current rendered links into static rows.
2. Put the root loop on one authored `ef-card`. Bind its linked heading to bare
   `@post(title)` and `@post(permalink)` in the iteration context. Keep unrelated brand
   cards as separate siblings; distinguish authored-card count from rendered-card count.
3. Put the direct-child loop on a native content group and its deeper-level loop on
   the nested row/group supported by the current schema. Use the element-versus-row
   source rules above. Inspect a working native action-link row and clone its typed
   action envelope; a dynamic title alone does not make a row navigable. Preserve sibling
   ordering, and include deeper levels only where the hierarchy calls for them.
4. For complete shared navigation, explicitly set `exclude_queried_id=false` in each
   applicable query envelope; self-exclusion otherwise removes links on their own pages
   and makes the footer disagree with the menu. Retain any different exclusion policy
   only when it is part of the requested navigation contract.
5. Validate the full candidate, apply through the build workflow's guarded writer and
   read back the complete tree. Assert one authored root card, unchanged unrelated
   siblings and the intended dynamic envelopes; a standalone-card validation cannot
   certify its containing document.
6. Save menu and footer inventories to JSON, then compare ordered `(title, canonical
   URL)` pairs per root in code, checking root order, child membership and uniqueness
   separately. Inspect all menu panels, not only the active tab. Derive expected counts
   from the current hierarchy rather than pinning one site's totals. Exercise real root
   and child footer links at desktop and mobile widths, wait for the destination URL
   and rendered heading, then verify the complete footer still appears on both root
   and leaf pages. Inspect grid tracks, overflow and settled screenshots separately.
   Treat preserved legal-link storage, desktop visibility and mobile disclosure as
   distinct checks: a responsive legal menu can be hidden behind a native overflow
   control while its links remain present in the DOM.

## Dynamic icons in hierarchical navigation

Use this procedure when native record icons exist but a footer or directory does not
show them at the requested hierarchy level.

1. Export the complete owning template and inventory the current hierarchy. Match visible
   link destinations to nested row `_rid` values and loop sources; an icon binding on a
   deeper row proves nothing when that row's source is empty. Identify the populated row
   that actually emits the requested leaf links before debugging the icon resolver.
2. Read expected icons through native record fields and capture ordered `(title, URL)`
   pairs from the current public footer. Keep record assignment and template rendering
   as separate scopes; populated values need no backfill merely because markup is absent.
3. Inspect the current row schema. For a native content-block icon row, the typed cells
   are `media_enabled={"$$type":"boolean","value":true}`,
   `media_type={"$$type":"string","value":"icon"}`, and
   `media_icon={"$$type":"vx","value":"@post(icon)"}`. Bind to the confirmed field key
   in the current iteration context. Preserve all loop/query/sort envelopes, headings,
   legal links and unrelated cells; prove that removing only the intended cell delta
   restores the complete preimage. Validate and use the build workflow's guarded writer,
   then read back the full tree and purge through the supported owner path.
4. Verify the **leading subject icon**, not any `.ms` descendant of the anchor. Native
   icon-text rows can place the subject glyph beside the anchor while a trailing link
   arrow lives inside it; counting anchor icons can falsely pass an unchanged footer.
   For this markup, inspect each anchor's closest `.ef-icon-text` and its direct
   `:scope > .ef-ih-icon i`. Confirm the current renderer's structure before using that
   selector. Compare each glyph class with the native icon for that link's destination
   (for example, strip only the pack prefix from `ms:ms ms-info`).
5. Derive expected leaf count from the current hierarchy, require exact URL-to-icon
   coverage, and compare ordered titles/URLs before and after. Check pseudo-element
   content, nonzero geometry and settled screenshots at desktop and mobile widths.
   Click root and leaf links and recheck the shared footer on both destinations; verify
   overflow and console separately. Generic arrow counts or screenshots alone cannot
   establish subject-specific icon coverage.

## Verification Matrix

1. Empty source: repeated output absent and owning section gate false.
2. One item: one distinct title and real permalink.
3. Multiple items: unique titles/permalinks and expected order.
4. Mixed relation: only allowed CPTs render.
5. Nested relation: no self-traversal or grandchild leakage.
6. Browser: count roots, inspect hrefs, console, and network.

Use complete, sparse, mixed, and empty posts. Lint/schema success cannot prove loop
context or item filtering.
