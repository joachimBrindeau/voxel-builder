# Elementor card row mutations

Use for changes to existing card rows: propagate, add, or reconfigure native content, Fields, actions and tables. The [existing-data mutation contract](elementor-mutation-tools.md) owns the baseline, writer and rollback.

## Selected-row propagation

1. Resolve the supplied document, node ID and row ID from a fresh `elementor_export`.
   Traverse both node `elements` and content-row `children`; match `_rid.value`, not
   the visible label or array index. Retain the complete source subtree as evidence.
2. Enumerate non-revision documents and template usage before selecting destinations.
   For header cards, inspect each card's own tag, ancestor tags and heading role:
   a hero card can inherit its header role from a wrapper. Keep global navigation,
   preview/listing cards and unrelated section cards outside that set. Record source,
   changed, already-correct and excluded owners separately.
3. Compare destination metadata recursively before insertion. Replace only proven
   duplicates of the copied information; retain distinct metadata such as reading
   time and author attribution. Place the group relative to its semantic anchor
   (for example, immediately before the h1), preserving existing media order.
4. When **copying**, regenerate `_rid` for the group and every nested child and remint any copied legacy `_id` that would collide. When copying a whole card, regenerate its node ID too. Check `_rid` and `_id` separately within their owning repeater: the editor flattens `children` into that tree, but independent menus and filters have their own identities. For existing collisions, preserve the first claimant and remint only later duplicates after checking references. A repeated ID in another independent list is not a defect. Preserve dynamic
   expressions, action envelopes, field labels, icons and tooltips; equality of
   visible text alone misses those behaviors. Apply the standing
   pill/button variant rule: selecting a source row does not by itself authorize an
   exception to `dynamic`; resolve a conflicting source variant before propagation.
5. Validate complete candidates against the deployed schema and prove an allowlisted
   full-tree delta. Inspect inherited/referenced row Parts when a nested key is absent
   from a flattened prop listing; missing there alone does not establish invalidity.
   Apply through the [writer selected for the delta](elementor-mutation-tools.md#choosing-the-mutation-tool)
   and follow [guarded recovery](elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs).
6. Verify each destination's render context, including a record with no parent.
   Check parent-link destinations, date values, resolved tooltip text, duplicate
   metadata counts and desktop/mobile bounds. For cloned AI-summary or share actions,
   decode every rendered link's query parameters and require the destination record's
   title and canonical content URL, not the donor's. Compare provider order/count,
   accessible labels and icons against the donor; click a representative action and
   inspect its settled new tab. Report outbound-link behavior separately from provider
   execution: a third-party service cannot be assumed to fetch a local `.test` URL.
   Keep preparation, application/readback and browser acceptance as separate verdicts;
   a prepared manifest or successful dry-run establishes no saved or rendered change.

## Static row copy edits

Use when a request names a document, node ID and row ID and asks for different wording
in that one row (body, heading, pill or button label).

1. Read the row through the site MCP `get-page-structure` (`element_id`,
   `include_content: true`) for ownership and staged state, then take the typed preimage
   from a fresh export. Match `_rid.value`. Confirm the cell is a static `string`, not a
   `vx` or `@tags()` binding, and keep its tag, style and markup envelope: a `rich_text`
   body keeps its single `<p>`.
2. Read the sibling rows of the same card (pill, heading, buttons, action types and
   destinations) and the rendered card on a consumer before drafting, so the wording
   agrees with what the neighbouring controls do. Confirm consumers by fetching each
   candidate URL and requiring the card's `data-id` in the HTML. A
   `_elementor_data LIKE '%<template id>%'` query only lists candidates: it also matches
   unrelated numbers and reused section anchors.
3. Draft from facts the site already states, then run the mandatory Humanizer and a
   hash-bound independent review per SKILL.md Natural editorial writing. Dispatch the
   reviewer as soon as the receipt exists; prepare the write and the browser baseline
   while it runs, and apply only after its verdict.
4. Capture live lint for the document before choosing the writer.
   `elementor:apply-data` validates the complete candidate, so one baseline finding
   anywhere in the document refuses `--prepare` for an otherwise one-cell change. The
   usual case is `stale-action-payload` on a sibling button that was duplicated in the
   editor and switched to another action type. A wording request is scalar-only: use
   the scalar route in [dynamic label modifiers](#dynamic-label-modifiers) step 4 and
   keep the baseline finding out of the delta. Report it with its row ID and the
   [stored action repair](../ef/actions.md#stored-action-repair) it needs; that cleanup
   is a separate authorization, not a way to make the manifest validate.
5. A request sent from a `wp-admin/post.php?action=elementor` URL means the user has
   that document open. The editor keeps the tree it loaded, so a later Update from that
   tab overwrites a data-level write. Check `post_modified_gmt` for a save made minutes
   earlier, bind the write to the current stored preimage, and tell the user to reload
   the editor before saving again.
6. After exact readback and purge, verify on at least two consumer types at desktop and
   phone widths: the new paragraph, unchanged sibling labels and destinations, and one
   real activation per action (settled URL for links, the specific open dialog for
   modals) compared with the pre-write baseline.

## Heading-adjacent label propagation

Use this recipe when a site brief requires native labels before headings; the site's
standing label policy remains in SKILL.md.

1. Export current owners and their included templates with `elementor_export`. Traverse
   node `elements` and nested row `children`, retaining heading cells, parent paths,
   ordered siblings, loops and visibility envelopes. Count stored headings separately
   from rendered occurrences: loops multiply rows and conditional fallbacks suppress them.
   Reconcile the owner/consumer inventory before claiming site-wide coverage.
   For a read-only WordPress document inventory, enumerate registered post types explicitly
   (including `elementor_library`); `post_type: any` can omit non-searchable template types.
   Traverse reverse references and then resolve actual public template assignments separately:
   an inclusion graph alone does not identify every eligible record or rendered occurrence.
   Deduplicate eligible public IDs and canonical URLs separately from the browser-tested
   set; report representative template/viewport checks as samples, not acceptance of every
   eligible consumer. Preserve exclusions and conditional overrides in the inventory.
2. Classify each heading as already labeled, an existing plain eyebrow suitable for
   conversion, or missing a label. Reuse suitable labels; inspect conditional heading
   pairs and loop-generated headings in their actual public context before inserting,
   because blind adjacency can produce duplicate or orphaned labels.
3. For missing labels, clone a schema-valid native text row, assign a unique `_rid`,
   use a non-heading semantic tag such as `span`, and disable inherited actions and
   unrelated media/tooltip/subtitle/numbering capabilities. Preserve original heading
   cells and their eligibility. Prove the bounded delta by removing only new rows from
   a candidate copy and requiring full typed-tree equality with the preimage; for
   conversions, restore only the explicitly allowed cells before that comparison.
4. Capture ordered headings, ordered link label/URL pairs and original main text before
   writing. Project native action/accessibility attributes and media identities across both
   the full main and each affected semantic section, not only the heading card: sibling
   controls and media can drift while heading text remains equal. Include accessible names,
   tabindex and native action attributes. Hash complete media URLs, including query/hash,
   srcset, currentSrc and poster sources, in-process; retain digests rather than signed URLs
   in evidence so identity checks preserve sensitivity without retaining credentials.
   Derive DOM selectors from the current renderer rather than assuming stored row IDs
   become HTML attributes. Freeze the final label contract and make the AFTER runner and
   subtraction projection consume those same labels while retaining immutable BEFORE
   captures; revised labels must not leave stale expectations in a copied harness. Bind
   candidate review to current schema and renderer hashes, then use the guarded mutation
   procedure for apply and exact readback.
5. In desktop/mobile acceptance, assert each expected visible heading has exactly one
   suitable native preceding label, with no new links, buttons or tab stops. Compare
   ordered headings and links exactly. Resolve adjacency at the native row-wrapper level:
   the heading's preceding `.ef-text-row--pill` wrapper contains exactly one `.ef-pill`
   span; the inner pill is not necessarily the heading's direct sibling. Require the
   frozen label, a noninteractive span, and no anchor, button, action or focusable descendant.
   Compare original text after excluding only the identified additions in a detached DOM
   clone; retain the raw capture and assert equality rather than merely collecting the
   subtraction result. For small label text, require WCAG contrast of at least 4.5:1
   against the actual painted surface, resolving alpha-composited ancestor backgrounds.
   Fail the automated color verdict closed for unresolved background images, filters,
   blending or opacity instead of assuming white; use a separately justified visual method
   for those surfaces. Exercise positive and negative controls for wrapper, interactivity
   and contrast assertions, labeling them synthetic rather than public acceptance.
   Select comparator controls from inspected DOM: assert that a real sibling control or
   media target exists before changing its aria-label, tabindex, native action attribute or
   media source in a detached clone. A missing mutation target is a setup failure, not a
   rejected regression. Require the changed projection to fail equality and an unchanged
   positive control to pass; keep these synthetic verdicts separate from public acceptance.
   Verify the complete pill rectangle lies inside both its owning card and the viewport
   on both axes; add above-card, below-card and horizontal-escape controls so viewport-only
   checks cannot pass a misplaced pill. Compare content projections and settled geometry
   immediately before and after each screenshot, binding evidence to source pins throughout.
   Inspect wrapping and painted bounds, then exercise actual navigation separately from
   stored-data equality.

## Dynamic label modifiers

Use this bounded recipe for capitalization or other display-only modifiers on labels
or headings.

1. Inventory non-revision owner documents and included templates. For all-preview-card
   requests, union Elementor library candidates with Voxel `card` and `custom_card`
   assignments; names alone miss assigned variants. Deduplicate by document ID and
   classify heading-bearing, headingless and empty/missing owners separately. Retain
   per-owner export errors while continuing discovery; reconcile them before claiming
   coverage instead of silently dropping failed exports.
   Traverse node `elements` and nested row `children`. For pills, select
   `appearance.value == pill`; for headings, select native text rows with
   `kind.value == text` and `tag.value` matching `h[1-6]`, plus legacy
   `widgetType == heading` nodes using `settings.title`. Inspect each selected value's
   dynamic expression, including `string` cells with `@tags()…@endtags()` wrappers
   as well as `vx` cells. Keep unrequested static text, tooltips, destinations and
   predicates outside the write set. Inspect runtime-generated pills separately:
   a `.ef-pill` in the DOM need not correspond to an authored pill row.
2. Verify the requested modifier's registered implementation before choosing expected
   output. Voxel `.capitalize()` uses `ucwords`, so expect word capitalization rather
   than sentence case; preserve its actual accented-character behavior. Count changed,
   already-correct and excluded bindings separately in a document/node/row ledger.
3. Extend the existing modifier chain without changing its envelope. For example,
   `@post(date_modified).date_format(j F Y)` becomes
   `@post(date_modified).date_format(j F Y).capitalize()`; inside a wrapped string,
   insert the modifier before `@endtags()`. Transform each parsed expression rather
   than appending to arbitrary mixed prose, and skip an already-present modifier.
4. Restore only the changed scalar paths in a candidate copy and require full typed-tree
   equality with the immutable preimage. Capture live lint before writing. Per the
   [writer table](elementor-mutation-tools.md#choosing-the-mutation-tool), for scalar-only changes use
   `wpdev elementor:set-value <site> --map <file> --yes` with records containing
   `post`, `node`, `path`, `value`; derive each dot-joined path relative to its owning
   node's settings, retaining typed envelopes. When unrelated baseline lint blocks
   full-document preparation, this supported scalar route can keep the change bounded;
   inspect its current guards and eligibility rather than bypassing validation or
   normalizing unrelated data. Immediately re-export every changed document and compare
   its complete tree with the exact expected candidate. Apply the no-new-findings and
   failed-tail rules in [guarded recovery for surgical repairs](elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs), then purge before public
   checks. A display-only request does not authorize variant, layout or schema cleanup.
5. Verify representative public consumers, not template preview URLs alone. Check
   resolved labels/headings, ordered destinations, absence of literal tag leakage,
   desktop/mobile painted bounds and actual navigation. Include formatted dates,
   multiword labels and sparse relations when present; unchanged numeric output still
   needs stored-chain verification. Keep consent state consistent across DOM captures:
   if native dismissal removes a dialog heading, retain raw snapshots and exclude only
   that identified dialog from comparison, leaving page headings and links exact.
6. Re-export the complete write set at handoff and reconcile the ledger against current
   bindings. If a later write removed the modifier alongside other tree changes, retain
   the successful immediate receipt but report that binding as currently unmet. Preserve
   the newer tree and coordinate overlapping ownership before reapplying; source drift
   alone does not identify an editor, user or agent as its author.

## Computed Field states

1. Export the current owner, locate the target card, and record the existing row count.
   Inspect the live field exports and registered control structures before composing
   expressions. For date status, use each date's native `is_finished` boolean export
   rather than formatting a date and comparing its display text; the native export
   owns the date boundary semantics. Treat missing inputs as explicit test cases.
2. Write a decision table with the highest-priority branch first. For an opening and
   closing date, closing-finished takes precedence even when opening-finished is also
   true. Use the same nested predicate order for both output properties. A verified
   VoxelScript pair for fields named `date_debut` and `date_fin` is:

   ```text
   value:
   @post(date_fin.is_finished).is_checked().then(Terminé).else(@post(date_debut.is_finished).is_checked().then(Ouvert).else(Prévu))

   variant:
   @post(date_fin.is_finished).is_checked().then(negative).else(@post(date_debut.is_finished).is_checked().then(positive).else(white))
   ```

   These explicit variants implement a requested status-color policy; they do not
   replace the standing default-variant rule for unrelated pills.
3. Exercise those exact strings through the native VoxelScript renderer before writing.
   A read-only `wpdev wp <site> eval-file <probe.php>` can render real record contexts;
   for combinations absent from published records, a synthetic `Base_Data_Group` with
   object tags and boolean leaves can feed `VoxelScript\Renderer`. Require false/false
   → Prévu/white, true/false → Ouvert/positive, false/true and true/true → Terminé/negative,
   null/null → Prévu/white, and true/null → Ouvert/positive. Label the synthetic results
   separately; neither changing record dates nor inventing a public sample is necessary.
4. Create exactly one `ef-content-block-row` with typed `kind: text`,
   `field_enabled: true`, `label_text`, `appearance: pill`, a unique `_rid`, and `vx`
   cells for `value` and `variant`. An unconditional fallback state needs neither a
   source loop nor a visibility gate. Remove the inserted row from a candidate copy
   and require full typed-tree equality with the preimage, then validate and apply
   through the [guarded mutation procedure](elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs).
5. Re-export and require exact candidate equality. Reload the editor and inspect its
   in-memory row settings separately: require one matching row and both exact `vx`
   strings, not merely a visible label. If an existing editor session stalls, open a
   fresh authenticated session through `wpdev browser <site> <editor-path> --session=<name>`
   and prove the loaded tree before considering a content repair; session recovery
   does not itself justify rewriting the document.
6. On real canonical consumers at desktop/mobile widths, require exactly one state
   field, the resolved label and native variant, readable painted pills, and no
   horizontal overflow. Inspect the parsed console report rather than inferring a
   clean crawl from a later successful command. Report saved configuration, editor
   readback, real-state rendering and synthetic truth-table coverage independently,
   naming states without a real published sample as unexercised publicly.

## Linked Field pills

For related-post Field values, preserve the complete source loop and enable the native `action_link` with `action_payload.link` as an `ef-source-value` (`source: custom`, `value: @post(<relation>.permalink)`). Loop context resolves each item's own URL. Set `appearance: pill`, `variant: white` for white linked pills. Keep display modifiers such as `.capitalize()` on the value binding only, never on URL or nonempty predicates. Voxel `.capitalize()` uses `ucwords`, including French month names. Verify exact per-item URLs and real click destinations, not just anchor presence.

## Looping Field row limits

For multi-value metadata repairs, bind the row to its own verified label/title export and loop over the complete source collection; a scalar export without a loop can show only the first item. Gate each row on its own unformatted source being nonempty, and format dates only in the displayed value. Inspect painted separation as well as DOM membership: adjacent native plain values can be difficult to distinguish despite passing exact-text and bounds checks. Prefer native dynamic pills when separate values need visible boundaries, preserving source ordering and all collection members.

1. Inventory all in-scope `ef-card` nodes with
   `wpdev elementor:dump <site> ef-card --json`, then export complete matching owners.
   Apply the [export and parsing rules](elementor-mutation-tools.md#capture-current-state) and recursively inspect nested content rows.
   Select rows whose unwrapped `kind` is `text`, `field_enabled` is true, and
   `behavior.value.loop` contains an active loop source. Keep Field-only and loop-only
   rows outside the write set. Persist a document/node/row ledger and reconcile changed,
   already-correct and excluded counts before claiming all-card coverage.
2. Inspect `content-block-overflow` and `overflow-clamp` Parts together with the current
   renderer. Configure native typed cells: `limit` as boolean true, `overflow_limit` as
   number 1, and `overflow_suffix` / `overflow_suffix_plural` as localized strings.
   Derive suffixes from the hidden entity, not blindly from the visible field label:
   French Domaines uses `domaine` / `domaines`, while Type uses `type` / `types`.
   Author the noun only; the native control supplies the count. Preserve the loop's
   source, query limit/offset, value bindings, links and field label: visual rows are
   not item counts, so several short values may correctly fit on one row.
3. Use the guarded full-document data writer when adding boolean/number cells. The
   string-only `elementor:set-value` interface is suitable for existing string leaves,
   not for creating typed numeric or boolean values. Prepare, dry-run and apply an
   object-preserving candidate with a fresh rollback bundle; prove the full-tree delta
   contains only the four allowed overflow cells. Re-export immediately and at handoff,
   lint, purge, and compare the complete card corpus to detect unrelated changes.
4. Resolve the actual consumer's card variant before browser testing: an archive may
   use a compact template rather than the changed main card. Use the supported native
   template preview for isolated template checks when needed, but label that evidence
   separately from an actual public consumer. Inspect rendered `.ef-datafield-values`
   attributes `data-ef-tags-rows`, `data-ef-tags-suffix` and
   `data-ef-tags-suffix-plural`; settings alone do not prove disclosure behavior.
5. Test fit and overflow separately using real viewport resizing and populated records.
   When values fit, require one painted row without an unnecessary overflow trigger.
   When they overflow, click the native trigger and verify every hidden value and its
   destination remain accessible; close it with Escape and recheck settled geometry.
   Exercise hidden counts of one and multiple when claiming singular/plural rendering;
   stored suffix equality alone proves configuration, not both rendered branches.
   Classify unusually narrow viewports as stress checks rather than normal-phone
   acceptance, and inspect settled screenshots after consent-dismissal animations.

## Dynamic label truncation

1. Resolve the actual shared-template owner from a public consumer, then export its
   complete tree. Locate the dynamic label cell and preserve its typed envelope and
   existing expression. Append `.truncate_lines(1)` for a one-line request, for example
   `@post(sources.source-title).truncate_lines(1)`; do not shorten the record-owned title,
   duplicate the shared template into consumers, or introduce CSS for this native behavior.
2. Capture ordered full labels, destinations, row counts and icons before writing. Prove
   the candidate changes only the intended binding, validate it, and apply through the
   guarded mutation owner. Re-export and compare the entire saved tree, lint and purge
   before reloading the canonical consumer URL; an already-open DOM can still be stale.
3. Inspect every bounded label at desktop and mobile widths. For the current modifier,
   inspect `.vxa-truncate-lines-preview`: require computed `webkitLineClamp === '1'`
   and a painted height no greater than one resolved line-height plus rounding tolerance.
   Read settled screenshots to confirm ellipses, preserved icons and column bounds;
   a clamp declaration alone does not prove readable paint. Exercise another shared
   consumer and report unchecked consumers separately.
4. Verify full-label access as an interaction, not a dataset assertion. Focus the actual
   `.vxa-truncate-lines` trigger with the browser's focus command; wait for
   `.ef-tooltip-bubble`, then require `aria-hidden="false"`, positive geometry and the
   complete expected label. Test hover separately when claiming pointer support: a
   hover timeout does not negate a passing focus path or establish pointer acceptance.
   Inspect current emitted markup and handler when selectors or behavior differ rather
   than adding a second tooltip implementation. For touch, distinguish an independent
   hit target from a tooltip span nested inside a navigation link. Verify trusted touch
   on the intended target; adjacent inert taps do not test the anchor. Without an open
   tooltip, leave full-label paint, clipping, dismissal and re-reveal untested.
5. Compare the original ordered label/destination inventory and icon/count checks after
   rendering. Scope visible-label collection to the preview when a tooltip duplicates
   text in the DOM; whole-trigger `textContent` can otherwise manufacture a preservation
   mismatch. Keep exact saved-tree equality, visual truncation, full-label access and
   destination preservation as distinct verdicts.

## Dynamic section-introduction rows

1. Open the public target profile and identify its actual Elementor template owner before exporting. Locate the section H2 by node ID and confirm whether an adequate paragraph already follows it; a profile's core body and its reusable template are different owners.
2. Clone a known-good native text row from the current tree. Keep the typed row structure, set the semantic tag to `p`, and give the new row a unique `_rid`. Insert it immediately after the H2 in the same card, before any accordion or collection content. Preserve all existing rows and subsequent ordering.
3. For profile-name interpolation, reuse a binding already proven in that template's heading. A verified native shape is `value: {"$$type":"vx","value":"Retrouvez les articles de <strong>@post(voxel:name)</strong>…"}`. Keep the `vx` envelope when adding prose or semantic HTML; converting it to a literal string can leave tags unresolved. Treat `@post(voxel:name)` as profile-context-specific, not a universal author binding inside article loops.
4. Prove an allowlisted full-tree delta before preparing the guarded manifest. If full-document validation rejects pre-existing cells, separate them from the paragraph change; inspect current schema/default semantics before any minimal normalization and capture computed-layout baselines for affected nodes. A validator's objection alone does not authorize broad cleanup or prove that omission preserves rendering.
5. Apply through the supported mutation owner, read back the entire tree, and purge. On the public profile, assert that the H2's next element is the paragraph in the same `.ef-card`, the expected profile name resolves, and no literal `@post` expression remains. Inspect `strong`, `em`, and `br` descendants, settled desktop/mobile screenshots, horizontal overflow, and console findings. Compare any normalized layout nodes against their pre-write computed columns and widths; report normalization separately from copy changes.

## Shared benefit grids

1. Match the screenshot’s H2 on the public **detail** URL to its `.ef-card[data-id]`, section and Elementor document. Confirm the `single` assignment with `voxel_templates`, then inspect `elementor_export` and `voxel_post_data`. A sector hub can mention the same use case but use another template. Enumerate published CPT IDs and permalinks through the paginated REST collection, reconcile unique IDs with `X-WP-Total`, and check the rendered document on each URL. A sector path prefix misses records outside that hierarchy.
2. Separate layout consumers from editorial targets. For MyProof `usage`, inspect `features_selection`, `industry`, `pros_title` and `pros_list`. Select copy targets by the verified feature relation, not slug fragments or a nonempty industry. Keep the H2 and loop bound to the record. Check the full text of any proposed intro source: a populated excerpt can repeat unsupported claims or belong to a related preview. When there is no suitable intro field, use mutually exclusive native render predicates on the verified feature binding (e.g. `@post(features_selection.:title)`), with one [paragraph after the H2](#dynamic-section-introduction-rows) per branch. Inventory missing and multiple matches before writing.
3. Inspect the left card’s root `content_blocks` for an actual `kind: media`, `media_type: icon`, `media_icon` row with responsive `media_position: top-edge`. Preserve slug-gated screenshots; they serve a different purpose. A dormant icon cell on a text row is not edge media. On the right loop card set `own_height` as `ef-responsive-boolean` with `boolean(false)` at desktop, tablet and mobile. Leave the sticky intro’s independent sizing alone: sticky can force own height. Preserve tracks, loop bindings and unrelated rows.
4. Reverse only the intended changes on a copy and require typed-tree equality before the [guarded write](elementor-mutation-tools.md#choosing-the-mutation-tool). For combined layout and copy work, [measure the grid](../verification/browser-layout-patterns.md#sticky-split-section-acceptance) with the original varying-length titles first, then repeat against the reviewed record copy. Uniform short headings can conceal an unfixed sizing setting.

## Header metadata grouping

1. Resolve the target and exemplar `single` assignments with `voxel_templates`, then confirm each against a public record. Match the rendered header card's `data-id` to the typed export: a localized post-type label can differ from both its registry key and the library title. Export both owners and take the target badge text, destination and heading as the browser baseline.
2. Reuse the target badge's existing group; keep the badge, action and order intact. For a same-row spread, set native `inline: true` and `position: spread`, and append one Text row with Field enabled and a new `_rid` to the group's `children`. Match the exemplar's active label, value, typography and label media, not its unrelated siblings or article-specific tooltip. For “Mis à jour le,” keep the label separate from the `vx` value `@post(date_modified).date_format(j F Y)` when that is the exemplar's binding: the date belongs to the current record, not its parent, the template, or a source-review timestamp.
3. Reverse only the alignment change and row insertion in a candidate copy; require exact typed-tree equality with the export before strict validation. Use the [guarded writer](elementor-mutation-tools.md#choosing-the-mutation-tool). Until save and readback pass, report the candidate as prepared, not applied.
4. On two public records with different modification dates, compare each rendered `.ef-datafield-label` and `.ef-datafield-value` against that record's native REST modified date in the site's locale. In the identified header card, require exactly one matching Field in the badge's inline Spread group. After layout settles at desktop width, compare the badge and Field rectangles: require vertical overlap and check their intended left-to-right order with no horizontal overlap. Click the badge and check the settled parent URL; an unchanged stored action does not prove navigation. Resize to a representative phone width and measure the same group again: native Spread styling can make Fields full width, so record whether the Field wraps and stays within the card and viewport. If one line is required on mobile too, wrapping is an unmet requirement, not a pass or permission to add custom CSS.

## Card action grouping

For suspected stale JSON, mismatched button styling or copied destinations, first follow [stored action repair](../ef/actions.md#stored-action-repair) to separate intentional presentation from persisted defects.

1. For a selected card set, match the public section's ordered card `data-id` values and
   headings to the same parent in a fresh typed export. For a site-wide change, enumerate
   published pages and reusable templates first. Classify actions as loose rows, existing
   groups needing changes, or already correct; exclude revisions and unrelated cards.
2. Resolve the group Part before authoring. For inline footer actions, use
   `inline: {"$$type":"boolean","value":true}` and
   `placement: {"$$type":"string","value":"footer"}` on a root `kind=group` row.
   For right alignment, set `position: {"$$type":"string","value":"right"}` on the
   existing footer group, not on the card or its buttons. Preserve `position` when
   alignment is outside scope. Historical `layout=inline` examples do not establish
   the current shape.
3. Distinguish **move** from **copy**. For a column move, match the heading, media and CTA to their nearest `.ef-card[data-id]` inside the same section. Trace the button's label and link to its nested `_rid` and parent group in `settings.content_blocks.value`; a footer may render after the image even when it is stored first. If the requested action is the group's only child, move the entire group once to the target card after its copy. Preserve group and child `_rid`, legacy `_id`, placement, tooltip and action payload. If the group has other children, keep unrelated actions in place. Check for an existing destination footer and ID collisions before moving. Apply [core rule 5a](rules.md) to the moved button only: record any removal of an explicit variant separately from the move, and verify the resulting paint rather than copying the previous section’s color. Reverse the move and only the recorded cell changes on a detached copy; require exact preimage equality. Never regenerate IDs as for propagation.

   Reuse an existing action group when possible; otherwise wrap the original button rows
   in `children: {"$$type":"ef-content-block-rows","value":[...]}` without rewriting
   their labels, IDs, action payloads, variants or order. Prove the bounded delta by
   cloning the candidate, restoring only the allowlisted content-block paths from the
   preimage, and requiring full typed-tree equality with the original.
4. Validate complete candidates, then [choose the supported writer](elementor-mutation-tools.md#choosing-the-mutation-tool). For reviewed
   settings-only changes that do not require editor-save hooks, prepare an
   `elementor:apply-data` manifest and apply its original hashes with a private rollback
   bundle. Re-export every changed document and compare the entire tree; finish with
   live lint and full rebuild-purge rather than treating exact persistence as rendering.
5. For each requested split, require one CTA with the expected label and link in the text card and none in the photo card. At desktop, tablet and phone widths, compare the CTA’s left edge with the heading and its top with the bottom of the last copy block. Check the actual grid tracks and stacked reading order; an image-first section stays image first. Click through to the settled destination. Compare the decoded image’s frame, `object-fit` and crop before and after: removing the last footer can turn the source into a media-only card that fills the taller grid row. Inspect the resulting crop before proposing any separate `own_height` change.

   For an inline footer group, require the owning `.ef-card-footer` to contain
   `.ef-card-content-group--inline.ef-card-content-group--footer`; inspect its
   `.ef-card-content-group__members` for row direction, wrapping, exactly the expected
   controls, and in-bounds button rectangles at desktop and mobile widths. For right
   alignment, compare the last action's right edge to the members container's right
   edge; the `--position-right` class alone does not establish layout. Inspect settled
   screenshots for label paint and click preserved actions; for a scroll action,
   require the intended section to enter the viewport. A transparent action-only
   card can have a valid footer without a visible card border;
   use owner-scoped DOM structure as well as pixels to identify its surface.

## Dynamic tooltips on existing card rows

For an all-row tooltip request, export the current complete document and inventory every current `_rid`, including newly authored headings and relation rows. Set only native `tooltip_enabled: boolean(true)` and `tooltip: vx(expression)` cells; inverse those cells and require full-tree equality with the fresh preimage. Preserve row values, variants, icons, loops, actions, limits and visibility.

Resolve relation tooltips inside the current row loop: a financeur loop can expose its member through `@post(title)`, while other relation loops may retain their qualified path. Verify actual per-item text rather than assuming all loops use identical context. Explain computed statuses with the same branch precedence as their value expression; describe missing dates honestly instead of implying guaranteed availability. Date tooltips can format their own source without changing the displayed date binding.

Test native hover and real Tab entry, `aria-describedby`, Escape, raw-tag absence and viewport bounds. The tooltip runtime suppresses pointer dwell for 150 ms after scrolling: settle scrolling, move away, then re-enter the target before asserting hover. Native one-row overflow reparents hidden members, so compare complete value/link membership independently of mobile DOM order and verify the saved loop ordering separately. Inspect settled desktop/mobile screenshots after dismissing consent through its native visitor control; offscreen consent buttons can retain nonzero rectangles after dismissal.

Comparison tables, preview-card surfaces and row media capabilities: [card surfaces](elementor-card-surfaces.md).
