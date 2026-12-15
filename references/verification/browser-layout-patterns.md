# Browser acceptance for specific layout patterns

Use for reading measure, sticky split sections and metadata cards. Run the [shared layout assertions](browser.md#layout-assertions-are-mandatory--text-checks-alone-pass-on-broken-renders) using the [browser protocol](browser.md) first.

## Editorial reading measure

For long editorial prose, measure painted line lengths rather than assuming `--ef-measure` constrains cards: `.ef-card .ef-prose` can deliberately remove the prose max-width. When the native wrapper supports responsive `cols`, bound its reading track with `minmax(0, 68ch)` instead of adding CSS. A wider collection in the same section can retain its full width through a second native track and an explicit collection span; verify both the reading measure and collection geometry at desktop, tablet and mobile. Rebase this settings-only delta onto fresh post-editor-save data so schema-default pruning and harmless entity encoding are preserved.

## Sticky split-section acceptance

1. Resolve the actual section, introduction and repeated-card owners from the public DOM.
   Capture original text, heading order, link pairs, grid tracks and card count before
   changing settings; a static screenshot cannot establish whether sticky behavior works.
   Scope repeated items to `.ef-card[data-id="<loop-node>"]` within the section: a
   `display: contents` feed wrapper can share the same ID and report zero height.
   After fonts settle, group card rectangles by their rendered top (allow subpixel
   rounding). Require equal bottoms within each multi-card row and at least one
   actual paired row at a wide viewport. Check every breakpoint’s Own height state
   independently. A one-column view tests stacking, not equal heights; different
   rows need not match. Compare paragraph starts separately from card stretching.
2. At the desktop breakpoint, measure the sticky inset, introduction height, section
   content bounds and header clearance after fonts and layout settle. Require positive
   available sticky travel. Scroll to two distinct positions inside that interval and
   assert the introduction stays at the computed inset while the topic list moves; then
   scroll beyond the interval and assert it releases without crossing its section boundary.
   A computed `position: sticky` alone passes even when the containing block prevents motion.
3. At collapsed tablet/mobile breakpoints, assert normal-flow positioning and the complete
   introduction before the first card, with readable copy and no horizontal overflow.
   Check intermediate widths and long shared-template samples; an intro taller than the
   available viewport can obscure content even when its desktop setting is valid.
4. Verify each expected white card's computed surface and each icon's actual class,
   nonempty glyph, font and painted screenshot. Compare topic title/description pairs with
   record data and preserve native repeaters. Exercise a second consumer and unmatched
   icon-selection cases: a valid dynamic expression can still assign the same misleading
   fallback to every unrelated topic. For a shared split intro, require exactly one
   expected paragraph on each eligible consumer. Check the icon in the **intro’s**
   `.ef-card-edge-shell`: for a font icon verify `::before` content, positive bounds
   across the top edge and visible paint, not merely an SVG count.
5. Compare original text by excluding only the exact newly inserted DOM rows, preserving
   the unmodified raw capture. Do not remove every line matching a pill label: the same
   text may legitimately occur elsewhere. Keep stored validation, browser behavior and
   screenshot review as separate verdicts; unrun probes remain planned checks.

## Dynamic metadata card refinements

1. Bind each proposed pill to its authoritative record or relation field and inspect all
   records in the bounded rendered set. Insert metadata as native rows/groups beside the
   existing heading and excerpt, retaining the schema-default dynamic variant. Record
   populated samples and sparse controls separately; populated required fields alone do
   not establish empty-relation behavior.
2. Capture ordered headings, label/destination link pairs, and each card's original copy
   before writing. For a composition-only delta, compare those inventories after rendering.
   Exclude added metadata by its exact DOM row/group identity, not global string replacement:
   a relation title can also occur legitimately in an unchanged heading or excerpt. Preserve
   raw text and any whitespace qualification alongside the scoped comparison.
3. Check every card at each required width, not only the first item: expected pill values,
   full-label fit, card bounds, image decode and preserved CTA destinations. Inspect settled
   screenshots covering every row; a viewport ending at the pills cannot accept the footer.
   Read native image inset and frame geometry before claiming full-bleed media, because a
   top-main placement can retain padding. Describe the painted result, not the setting name.
4. Activate each bounded CTA through the real control and verify its canonical destination
   and independent expected H1. Re-export the changed template and untouched consumer tree
   at handoff, and compare core fields separately. Keep shared-template consumers outside
   the checked URL set explicitly unaccepted rather than extrapolating one page's verdict.
