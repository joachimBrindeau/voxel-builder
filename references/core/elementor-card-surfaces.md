# Card surfaces

Use with [card row mutations](elementor-card-row-mutations.md) for comparison tables, preview-card surfaces and row media on existing cards.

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
   Spans are derived, not authored: adjacent non-heading cells with identical rendered
   HTML merge horizontally first, then vertically into one `colspan`/`rowspan` rectangle.
   Repeat the exact value to merge ("Included" across plans, one note over three rows);
   vary the wording to keep cells separate. Omit a cell for a shaded `ef-table-cell--empty`
   slot: a group band is the row-heading cell alone, a "not included" dash is an omitted
   cell plus `table_empty_value` or a literal `–`. Never author `&nbsp;` or placeholder
   cells to fake bands. They render as unshaded data cells.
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

## Preview-card surfaces

1. Identify the exact public node and confirm its published owner as in [Intake](../../SKILL.md#intake-and-routing). Inventory the Voxel `card`/`custom_card` variants and Elementor template includes, including explicit loop overrides. Classify each variant as affected, already correct or inapplicable before editing. A compact/link card with no pills or no main media is not a reason to add either surface.
2. For a record logo, reuse the typed per-record image source already proven on that card (for example `@post(_thumbnail_id.id)` when the record's featured image is its logo). Repoint only `media_image.value.src` in the existing root edge-media row; preserve the responsive position and contain fit. When the same logo was beside the title, disable that duplicate heading image without changing the title row or action. Treat no-logo records as a separate fallback check, not authorization to backfill or reuse the site logo.
3. For post pills, verify the `content-block-group` Part and the current renderer. Set the existing root `kind: group` row's `placement` to `{"$$type":"string","value":"over-media"}` when it has a main-media surface. Legacy `modifiers` containing `over-media` can pass lint while rendering in Content: the renderer reads `placement`. Remove the obsolete token without discarding still-active settings; preserve alignment, inline/stacked layout, children, variants, actions and visibility. Do not copy the other settings from a working exemplar.
4. Capture public before/after projections at matching desktop and phone widths. A featured or repeated slot can render the same record more than once: count occurrences by section and card, and track unique record destinations separately. Compare titles, body copy, pill labels and links. Require each edge image to decode and match that record's baseline logo, and the moved pills to occur once in `.ef-card-over-media-group` inside the main-media frame, not in `.ef-card-body`. Inspect the densest pile of pills for clipping and exercise an actual link. Test a real sparse record when available; distinguish missing public samples from verified fallbacks.

## Native text and media row capabilities

Apply the [Card media placement policy](../../SKILL.md#card-media-placement) only to the scoped rows. For default image fit, remove the `media_contain_enabled` override and verify the actual image’s computed `object-fit` on each carousel page after decode. When removing heading media from a split section, check that the text fills the intended track rather than leaving an empty column.

For numbered Card edge icons, pin each number to the card's authored sibling order
before writing. Add or update a root `ef-content-block-row` with a stable `_rid` and
string cells `kind: media`, `media_type: icon`, and `media_icon: efn:efn efn-N`,
where `N` is the intended number. Use `media_position` as an `ef-responsive-string`
with `desktop: {"$$type":"string","value":"top-edge"}`. Keep the row outside groups
because nested media leads its group rather than occupying the Card edge. Preserve
heading and action rows. On desktop and mobile, check that `.ef-card-edge-shell`
contains the expected `.efn.efn-N`, that `getComputedStyle(icon, '::before').content`
resolves the number, and that the icon has nonzero geometry above the heading. The
CSS pseudo-element paints the glyph; the icon class and `textContent` alone cannot
prove it rendered.

For native actionable text rows, use a scalar semantic tag such as `p` or `span`; `tag: rich_text` disables actions by design even when `action_enabled` and `action_payload` validate. Confirm an actual anchor and click its destination, not only its label. For profile images, resolve `@post(voxel:avatar.id)` rather than the avatar container tag; verify decoded media in the browser.

For native text rows, wire supporting copy through `subtitle_enabled`, not the reviews-only `description_enabled`. Use consecutive `tag: ol_item` rows for a native ordered procedure; `numbering_enabled` only applies to rich text and is inert on h3. Resolve the exact authored rows before import: schema membership does not prove an active capability. When comparing resolved text, decode HTML entities so safe `R&amp;D` encoding is not mistaken for lost copy.
