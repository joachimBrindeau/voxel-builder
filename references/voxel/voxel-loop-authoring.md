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

## Loop filter diagnosis

1. Read the selected node with the site MCP `elementor_get_page_structure` scoped to its ID with `include_content: true`. Inspect the loop source and each `behavior.query.filters` row’s `scope`, tag, operator, and arguments. Distinguish **Include loop items** (`include`, changes membership before counting and pagination) from **visibility** (`render`, changes display). The editor’s **Conditions** button alone does not distinguish them.
2. If the editor URL belongs to a template, resolve its assignment with `voxel_templates` and find the actual post being previewed via its rendered heading and `published_subjects`. Read the predicate fields on that post with `voxel_post_data`, not on the template ID. Compare ordered repeater rows with the visible repeated instances in the editor canvas and on the canonical signed-out page. Scope by the node’s `data-id` and exclude the feed shell; titles can repeat, so compare the tested subfield too.
3. Evaluate the saved predicates against the observed values before blaming cache, indexing, or rendering. **Not empty** does not mean **contains meaningful copy**: a saved placeholder string passes. Route accidental placeholders to the owning record; if excluding a specific literal is intentional template policy, propose a separate **Is not equal to** inclusion rule and keep the empty check. Verify the exact operator is offered in the live row before giving click instructions. If a truly nonmatching row still renders, carry that row and a passing control into runtime diagnosis without saving changes to the shared template.

## Regional service filters

1. Trace ancestors before editing the selected card. A query-only parent can synthesize a collection despite an empty explicit loop tag. Apply predicates on the real repeating owner and remove redundant same-collection child loops only after proving they are suppressed. Follow [guarded existing-data mutation](../core/elementor-mutation-tools.md#choosing-the-mutation-tool).
2. For services linked to hierarchical companies, include `@post(companies.hierarchy-ancestors.id)` containing `@site(queried.id)`. For nested companies, include `@post(hierarchy-ancestors.id)` containing `@site(queried.id)`. Check both paths against live schemas. The queried host remains stable across item contexts; a CLI probe needs a real main `WP_Query`, not just `queried_object_id`.
3. A content group lifts only its first media child. For all company logos, use stacked repeating native text rows with company name, `media,action` modifiers and avatar/contain media; this avoids the media-only full-width rule. Verify each member's logo and destination context, not only row count: eager resolution can leave the outer service permalink.
4. Exercise the actual editor filter: `args` holds the comparison value, `options` visitor choices. Verify the native dynamic input is editable and survives operator/source changes. If an empty loop tag makes the editor classify the predicate as render scope, make the canonical collection explicit on the same owner, then verify saved inclusion scope and unchanged intended output. Use authenticated validation: `@site(queried.id)` must be `template-request` with no diagnostics; require rejection of `@user(id)` as a control. Report non-reproduction if fresh validation already passes.
5. Save/reload through Elementor, compare stored data and test public service/company destinations against independent published-relation joins on populated and empty regions, excluding trashed companies. Check settled layout, console and failed requests. If document lint already failed, compare exact findings; a mutation stopped at lint has not run its cache/CSS tail. Use the supported save and purge paths separately before claiming frontend proof.

## Private owned relation constraints

- Keep `AccountProposalsController::query_scope` as the principal/status owner for `@user(account_proposals)`. Voxel Addon hierarchy siblings are published/indexability-bound and capped, not a private account collection. Do not index private posts publicly. The supported fixed pair is `@post(parent.id) is_equal_to <positive integer>` and `@post(id) is_not_equal_to <positive integer>`; unsupported forms fail closed, never drop a predicate.
- Bind `@site(queried.post.parent.id)` and `@site(queried.id)` from an authorized host `WP_Post`. Server feed definitions carry `_owned_context_post_id`; direct rendering falls back to the queried object. Keep the four-argument page API. Compile before both COUNT and LIMIT/OFFSET and use the same constrained query for options; do not filter after pagination. Include host and principal in request-local cache identity when constraints are unresolved.
- Trace `plugins/custom/elementor-framework/includes/filtering/{owned-query,endpoints,loops}.php`. Verify via `tests/plugins/voxel-addon/Integration/API/ProposalRelatedOwnedQueryTest.php` in isolated MariaDB: two requests; exclude the current proposal and the other request's proposal; keep nonempty siblings, own draft/pending/unpublished and received publish-only; check anonymous/outsider, client principal not overriding authenticated identity, matching options and exact totals. Run focused owned units, full EF units, Voxel Addon integration, owning quality and the working-tree PHPMD architecture ratchet (plugin quality alone does not enforce the parameter limit).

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

## Bounded recommendations

1. Start with the actual public consumer. Record ordered destinations, current record,
   parent and section presence; trace the rendered node to its owner. Check shared
   inclusions separately from inline lookalikes so an edit to one does not masquerade
   as coverage of the other.
2. Define eligible items before applying the limit: published relation membership,
   allowed type/level and queried-record exclusion as required. Keep item-side fields
   and host-side arguments distinct; verify their contexts with a nonmatching item.
   Inspect the live `/ef/v1/loop-query-settings` catalogue for the exact CPT and loop.
   Choose similarity only if its eligible sources distinguish candidates **after**
   filtering: a common parent alone ties a sibling set. Otherwise choose a supported,
   deterministic order that serves the visitor and verify ties at the cutoff.
3. If links disappear, use the discovered non-persisting `/ef/v1/render-batch` route
   to compare ID-keyed variants on the **same resolved preview record**. Start with a
   known-good collection, add one predicate or sort at a time, then compare ordered
   `href`s. A successful response or rendered shell with no links is not a pass. If
   one change removes all items, inspect its typed source and, if indexed, the active
   generation. The differential identifies the failing change, not the cause. See
   [derived-state readiness](../core/elementor-filter-mutations.md#filter-row-derived-state-recovery).
4. Gate the entire section on eligible rendered results, not raw relation size. When
   using a named page-loop count, prove it resolves the intended loop in the included
   document; a count that works in isolation does not prove it works in a consumer.
   Recheck the whole candidate with populated and zero-eligible controls, including
   a nonempty raw relation whose members are all filtered out. Record query-unavailable
   separately from genuinely empty results.
5. After guarded apply and readiness checks, verify the actual anonymous consumers:
   assert the exact ordered links and limit, no duplicate/self links, no empty section
   shell, and unchanged parent intro where retained. Click a representative link and
   confirm its destination. Preview validity is not public acceptance.

## Shared navigation projections

Treat repeated feature listings as dynamic everywhere supported, not just on the single. Inventory the actual desktop and mobile navbar, footer, homepage cards, related content, contextual tabs and text links. One source-owned record should supply the label, hook, URL, icon and CTA; keep contextual copy on the owning relation or record. Anchor a curated single destination and resolve its permalink dynamically instead of storing its slug. Preserve bespoke narrative and avoid replacing unrelated menu items.

For direct children of a fixed hub, use a single anchored `@children(<cpt>)` row for navbar and footer, and `@post(hierarchy-children)` with an explicit post-type include predicate on the hub's repeated card. Verify real membership after purge, including on each child itself. A sorted `@site(loop_<cpt>)` can validate but yield an empty result; prove the rendered set and order before relying on it.

For repeater-backed industry tabs, the loop copy's identity is replaced by Voxel Addon's `LoopRenderer::inject_loop_identity()`. A dynamic `_cssid` directly on a non-post loop can therefore produce generic numbered tab names. Loop the transparent template host and let the included panel's non-looped root bind the related feature name. Verify each label, fragment target, image, link, scoped description and the repeater's maximum; remove an obsolete fixed maximum only within authorized schema scope.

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

## Empty donor navigation after a port

If a donor card's `@post(hierarchy-children)` row renders no links on the target while its visibility gate passes, first establish direct published `post_parent` membership. For a composite row listing only direct children, bind the row to `@children(<cpt>)` and gate the whole card on the same `@children(<cpt>).count() > 0`. Keep the donor's row/pill/action styling and sort, not a second fallback feed. Prove exact permalink/title coverage on a real parent and card absence on a leaf; do not fix a row-owner issue by rewriting the hierarchy.

## Missing loop permalinks

1. Start on the affected public page. Use `agent-browser eval` to capture ordered labels
   and actual `a[href]` values in each repeated group. Count rows and linked rows by
   hierarchy level; linked headings can hide unlinked children in a footer-wide count.
   Compare the same owner on local and production and, if only production fails, repeat
   there on a confirmed page-cache miss. A fresh browser alone does not bypass page cache.
2. Match the rendered Elementor document and widget `data-id` to the stored owner and
   nested row `_rid`. Export the affected environment through the [supported read
   path](../core/command-surface.md#wpdev-mcp-vs-cli) and compare the loop source, text
   `tag`, `source_format`, `action_enabled`, `type` and `action_payload` with a working
   peer. For a permalink action, verify the existing `action_link` envelope resolves
   `@post(permalink)` against the current item, not the parent. A correct local export
   is a control, not proof of what production stores.
3. If the binding is absent or wrong, repair only the affected rows through the guarded
   document writer. If the binding is correct, preserve it and trace the running row
   capability gate and renderer: rich-text rows can suppress an otherwise valid link;
   EF's plain-source rich-text path supports canonical `action_link` on compatible code.
   Compare actual runtime behavior before blaming version drift: plugin version headers
   and a successful deployment or a zero-operation site-state plan do not prove that the
   saved row renders as a link. If target readback is unavailable, leave the cause
   unconfirmed rather than importing a local tree over it.
4. Verify the same ordered labels, one correctly targeted anchor per intended row, and
   unchanged unrelated footer links. Use the [native navigation
   checks](../verification/browser-navigation.md#navigation-and-conversion-defect-triage)
   to click representative root and child links and confirm the settled URL and heading.
   In dense footers, center the exact child anchor and verify its hit target before
   clicking so a neighboring heading does not masquerade as child-link activation.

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
