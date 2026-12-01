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
4. Clone the complete group and regenerate `_rid` values for it and every nested
   child; when copying a whole card, regenerate its node ID too. Preserve dynamic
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
   than adding a second tooltip implementation.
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

## Card action grouping

1. Enumerate current published pages and reusable templates, then export their complete
   `data` arrays. Traverse atomic `elType: ef-card` nodes and nested content-row children;
   classify matching bottom action pairs as loose rows, existing groups needing settings,
   or already-converged groups. Keep revisions, trash and unrelated single-button cards
   outside the write set; count changed and already-correct owners separately.
2. Resolve the current group Part before authoring. For inline footer actions, use
   `inline: {"$$type":"boolean","value":true}` and
   `placement: {"$$type":"string","value":"footer"}` on a root `kind=group` row.
   `position` selects alignment, not the card surface; preserve it unless alignment is
   requested. Historical `layout=inline` examples do not establish the current shape.
3. Reuse an existing action group when possible; otherwise wrap the original button rows
   in `children: {"$$type":"ef-content-block-rows","value":[...]}` without rewriting
   their labels, IDs, action payloads, variants or order. Prove the bounded delta by
   cloning the candidate, restoring only the allowlisted content-block paths from the
   preimage, and requiring full typed-tree equality with the original.
4. Validate complete candidates, then [choose the supported writer](elementor-mutation-tools.md#choosing-the-mutation-tool). For reviewed
   settings-only changes that do not require editor-save hooks, prepare an
   `elementor:apply-data` manifest and apply its original hashes with a private rollback
   bundle. Re-export every changed document and compare the entire tree; finish with
   live lint and full rebuild-purge rather than treating exact persistence as rendering.
5. In the browser, require the owning `.ef-card-footer` to contain
   `.ef-card-content-group--inline.ef-card-content-group--footer`; inspect its
   `.ef-card-content-group__members` for row direction, wrapping, exactly the expected
   controls, and in-bounds button rectangles at desktop and mobile widths. Inspect
   settled screenshots for every label's actual paint and exercise preserved actions.
   A transparent action-only card can have a valid footer without a visible card border;
   use owner-scoped DOM structure as well as pixels to identify its surface.

## Dynamic tooltips on existing card rows

For an all-row tooltip request, export the current complete document and inventory every current `_rid`, including newly authored headings and relation rows. Set only native `tooltip_enabled: boolean(true)` and `tooltip: vx(expression)` cells; inverse those cells and require full-tree equality with the fresh preimage. Preserve row values, variants, icons, loops, actions, limits and visibility.

Resolve relation tooltips inside the current row loop: a financeur loop can expose its member through `@post(title)`, while other relation loops may retain their qualified path. Verify actual per-item text rather than assuming all loops use identical context. Explain computed statuses with the same branch precedence as their value expression; describe missing dates honestly instead of implying guaranteed availability. Date tooltips can format their own source without changing the displayed date binding.

Test native hover and real Tab entry, `aria-describedby`, Escape, raw-tag absence and viewport bounds. The tooltip runtime suppresses pointer dwell for 150 ms after scrolling: settle scrolling, move away, then re-enter the target before asserting hover. Native one-row overflow reparents hidden members, so compare complete value/link membership independently of mobile DOM order and verify the saved loop ordering separately. Inspect settled desktop/mobile screenshots after dismissing consent through its native visitor control; offscreen consent buttons can retain nonzero rectangles after dismissal.

## Native comparison tables

1. Resolve the comparison's actual public owner and export its complete tree. Record
   the current options, criteria, values, subtitles and icons as an ordered matrix;
   establish expected values before authoring. Compare card criteria by identity and
   label before transposing them, because equal list lengths do not prove row alignment.
   Prove the native table is absent on the baseline when replacing a card grid.
2. Use one `ef-card` with a `content_blocks` row of kind `table`. Verify the current
   `content-block-table`, `table-column-row`, `table-body-row` and `table-cell-row`
   Parts and the native renderer. Give each column a durable `_rid`; bind each
   cell's `column` and the single `table_row_heading` to those identities, not labels
   or indexes. Supply a localized caption; move existing criterion icons to native
   media on the row-heading cells and keep qualifying notes in `subtitle_enabled` +
   `description` on their original value cells. Keep the section anchor and introduction;
   use the native responsive `col_span` to fill the existing grid at each breakpoint.
3. Confirm that replacing only the comparison subtree explains the full typed-tree
   delta. Run `wpdev elementor:validate --file <candidate.json> --strict --json`,
   then use the [guarded data-only writer](elementor-mutation-tools.md#choosing-the-mutation-tool) if there are no editor-save or
   derived-manifest changes. Re-export for exact equality, run live lint, and purge
   before loading the canonical URL again.
4. In desktop and mobile browsers, require exactly one native `.ef-card .ef-table > table`,
   the ordered `th[scope=col]` and `th[scope=row]` labels, exact cell text (including
   notes), retained icons, and no legacy cards. Inspect settled captures for wrapping.
   At a narrow viewport, focus the named `.ef-table` region and use real Right Arrow
   presses until the last column is fully inside the region. Require the region's
   `scrollLeft` to change while the page stays horizontally stationary. Content
   outside the initial screenshot is not lost if reachable; DOM presence and
   `scrollWidth` alone do not prove reachability.

## Native text and media row capabilities

For native actionable text rows, use a scalar semantic tag such as `p` or `span`; `tag: rich_text` disables actions by design even when `action_enabled` and `action_payload` validate. Confirm an actual anchor and click its destination, not only its label. For profile images, resolve `@post(voxel:avatar.id)` rather than the avatar container tag; verify decoded media in the browser.

For native text rows, wire supporting copy through `subtitle_enabled`, not the reviews-only `description_enabled`. Use consecutive `tag: ol_item` rows for a native ordered procedure; `numbering_enabled` only applies to rich text and is inert on h3. Resolve the exact authored rows before import: schema membership does not prove an active capability. When comparing resolved text, decode HTML entities so safe `R&amp;D` encoding is not mistaken for lost copy.
