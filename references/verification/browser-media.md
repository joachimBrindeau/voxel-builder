# Browser media, carousel and map verification

Use for provider playback and consent, responsive sources, painted image fit, native lightboxes and map tiles. Use the [browser protocol](browser.md) for sessions and screenshots.

## External-media console and consent attribution

1. Reproduce with `wpdev qa:console <site> --paths=<path> --json`. Keep stdout
   inside a subprocess, redact signed query strings from finding URLs and messages
   before printing or persisting, and preserve the original exit status. Read the
   per-URL report even on nonzero exit; HTTP 200 does not clear a failed crawl gate. When event ordering is missing, instrument the actual
   `crawlConsoleErrors` implementation in scratch,
   retaining the original audit verdict. Record elapsed time, frame origin, resource
   type, navigation/settlement phase and close-start; repeat with a longer settlement
   window. An abort before close falsifies teardown attribution even when listeners
   remain attached during close.
2. Exercise actual pointer/keyboard playback separately. Observe media time and decoded
   frames advancing, then pause/resume. Successful signed browser streams can coexist
   with canceled requests; a standalone unsigned media URL returning 401 does not prove
   player failure. Keep playback acceptance separate from console cleanliness. If the CLI
   frame selector cannot enter a cross-origin player, retain that harness failure and use
   read-only CDP on the task-owned iframe target; keep actual input on the native browser
   controls. Sample media time, decoded frames and bounded presented-frame callbacks on
   both sides of play, pause and resume. Record where focus actually started: a provider
   may already own focus before Tab, even when its iframe is offscreen. Measure outer
   iframe fit separately from the painted video and control hit targets; an oversized but
   usable player is a layout finding, not a reason to skip its playback test.
3. Trace CSP warnings to the document supplying the header, including child frames.
   After the canonical crawler reproduces the exact warning, inspect the top document's
   CSP headers. If ownership remains unclear, use the pinned Playwright runtime as a
   supplementary read-only probe: collect `response` events for document requests,
   their enforced/report-only CSP headers, and the matching console message's
   `location().url`. Navigate normally with certificate verification and a bounded
   settlement wait; leave consent and provider-loading state unchanged. Match the
   directive to the actual document response and console source before choosing a fix.
   For example, Chromium ignores `upgrade-insecure-requests` in a report-only policy;
   that directive on a provider iframe does not justify editing the host policy.
   Preserve first-party policy when the warning belongs to the provider. Keep the
   canonical failed gate and unresolved request failures visible; a narrower clean
   browser observation does not supersede it. Classify only with positive attribution
   and healthy/broken controls, not host/extension/media/ERR_ABORTED exclusions. Persist
   only relevant policy fields and origin/path, excluding cookies and signed queries.
4. Audit consent in independent scopes: fresh untouched visit, in-view without play,
   native optional refusal, actual play after refusal, then persisted-refusal reload
   without play. Compare request timing with the complete registered-service config,
   not category toggles alone; an unregistered provider is outside that registry, not
   evidence of bypassing an existing provider gate. Inspect actual provider render
   branches before proposing native conversion, because a fallback may emit a live
   iframe without entering another provider's consent hook.
5. Include provider analytics domains even when their names differ from the player
   domain. Persist only origin/path, method, type, timing and status; omit signed
   queries, headers, cookies and payloads. Capture `network requests --json` inside
   an in-process decoder and emit only that allowlisted projection: direct terminal
   output can persist headers and queries in automatic spill files before a later
   sanitizer runs. Verify the wrapper on its real CLI entry before delegation. Report technical connections separately
   from legal conclusions. Request the owner decision before changing an intentional
   loading policy; if gating is authorized, prefer the existing explicit service and
   inert-iframe contract over broad DOM interception, then verify refusal, grant and
   withdrawal as separate behaviors.

## Responsive image selection history

Record browser version, DPR, viewport sequence, reloads, consent and decode timing when comparing `currentSrc`: a desktop-first session can retain larger candidates after resizing while cold mobile selects smaller members of the same unchanged `srcset`. Reproduce both histories through native navigation and viewport changes, comparing authored attributes, selected candidate membership, intrinsic dimensions and rendered boxes separately. Density-corrected intrinsic dimensions can differ by one pixel without a changed rendered box. Preserve exact failed comparisons; a reproduced history explains only its matching images. Leave unreproduced selections unknown, bound the investigation, and retain the immutable baseline rather than normalizing keys or forcing image attributes to match.

## Card image fitting — source, frame, paint, and reachability

1. Bind each card ID and media-row ID to its exact attachment, source URL, alt and full
   copy. Inspect the original image alongside settled desktop/mobile captures after real
   slide activation and decode. Classify lost meaningful UI separately from lost margins;
   a crop percentage alone does not establish the same severity for every sibling.
2. Exercise existing pointer and keyboard controls before changing composition. Record
   every item's reachability and reading order. Keep a working carousel when repairing
   image fitting; a grid conversion is a separate design decision, not a remedy for an
   offscreen slide. If a grid is deliberately selected, read the current mode enum: the
   ordinary wrapper mode can be the empty string rather than the invented value `normal`.
3. Inspect the current row schema and renderer before proposing a native fit delta. Where
   supported, the media-row cell `media_contain_enabled: {"$$type":"boolean","value":true}`
   controls whole-source fitting independently of placement. Preserve the image compound,
   attachment, alt, loading, top-main placement and other row cells. Validate the complete
   proposal with `wpdev elementor:validate --file=<proposal.json> --strict --json`, then
   compute a type-sensitive full-tree diff; require exactly the planned cells before the
   existing-data write gate. Source support and strict validation are not rendered acceptance.
4. Distinguish the frame from the painted image. Top-main contain can retain the card's
   fixed frame ratio and native padding; a standalone-inline natural-height exception does
   not apply automatically. Read computed aspect ratio, padding, object-fit and position,
   plus actual serving stylesheet order. Count selector specificity before attributing a
   cascade: `.ef-media-frame.ef-media-frame` and `.ef-card > .ef-media-frame` both have
   specificity `(0,2,0)`, so equal-priority rules are resolved by source order.
5. Freeze the expected ordered item IDs and page membership before traversal. For each
   pointer and keyboard method at each width, assert the requested active page, decoded
   images and near-complete intersection inside the actual carousel viewport across
   consecutive stable positions; require the reached-item union to equal the expected set.
   Start activations from another page so a no-op handler cannot pass. DOM presence or
   loose browser-viewport overlap can falsely count clipped/offscreen siblings. Bind source
   families to each original attachment basename, stripping only known derivative suffixes;
   a shared uploads prefix does not establish image identity. Keep synthetic missing-item
   rejection controls separate from real traversal evidence.
   After an authorized write and purge, activate every item at the required widths and
   wait for stable track position and decoded images. Record currentSrc and intrinsic
   dimensions; compare source families and ratios with explicit derivative-rounding bounds,
   since responsive-image naturalWidth/naturalHeight may be density-corrected. If a tight
   source-ratio check fails, decode the same `currentSrc` in a separate `Image` without
   `srcset` to obtain actual derivative dimensions Aw×Ah. Check that derivative against
   the original ratio separately from browser intrinsics Nw×Nh. For integer density
   rounding, assert `abs(Nw/Aw - Nh/Ah) <= 1/min(Aw,Ah)` rather than widening an arbitrary
   ratio tolerance; retain the failed receipt and rerun the affected widths after correcting
   the harness. The paint must still preserve the browser intrinsic ratio within numeric
   precision. For an image content box Cw×Ch after padding and intrinsic size Nw×Nh, contain paints at
   `s=min(Cw/Nw,Ch/Nh)`, with dimensions `Nw*s`×`Nh*s`. Verify that paint fits the content
   box and preserves the whole source; the img DOM rectangle need not have the natural
   ratio. Inspect the actual UI edges in screenshots rather than inferring them from fit.
6. Judge legibility separately: containing a wide screenshot can reveal every pixel while
   making labels smaller. Inspect the full card composition at matched before/after widths,
   preserve complete explanatory copy, and report unreadable image detail honestly. Verify
   any enlargement action through real activation rather than assuming images are clickable.
   Keep navigation, copy preservation, fitting, legibility and console verdicts distinct.

## Native image enlargement

1. Preserve the accepted embedded-image baseline before adding interaction. Bind each
   node/row to its attachment, descriptive row alt, full asset, fitting and carousel
   settings. Activate every existing image once to establish whether enlargement already
   works; a schema switch alone does not diagnose the current visitor behavior.
2. Trace the current schema through row resolution, media wrapper and frontend handler.
   Where supported, propose only `media_lightbox_enabled: {"$$type":"boolean","value":true}`
   on the existing image row. Resolve `Image::lightbox_source` against the real attachment
   and verify its full URL and dimensions. A WordPress `-scaled` full attachment is not
   necessarily the unscaled original. Read active kit zoom/fullscreen settings before
   proposing global changes; existing enabled controls need no kit mutation.
3. Trace accessibility metadata separately from the embedded image. Elementor's modal
   can derive alt/title from attachment metadata rather than the row's descriptive alt;
   preserving the row therefore does not prove descriptive modal alt. Require each computed
   trigger name to identify its screenshot and action, plus a named dialog with meaningful
   image alt or an actually referenced equivalent description. Nearby unreferenced copy
   and repeated action-only labels do not establish that meaning. Inspect both delegated
   click metadata and action-hash/deep-link settings: these can enter the viewer through
   different paths, so dataset-only propagation can leave the second path undescribed.
   Trace the shared prefix-aware Media/Image resolver before proposing source work; reuse
   its custom/inherited/decorative semantics rather than reading raw alt cells twice.
   Treat native title/description metadata as a candidate transfer path, not a proven fix:
   verify how the current viewer builds image alt, captions and dialog names before choosing
   fields. Keep attachment metadata and sitewide kit unchanged unless separately authorized.
   Inspect emitted grouping attributes too: separate lightbox anchors do not imply an
   in-dialog gallery. Keep the outer carousel as navigation owner unless grouping is
   separately configured and accepted.
4. Pin the exact setting-only diff and expected link delta in the Behavior Contract.
   Preserve the existing ordered link set as a subsequence and count the new full-image
   anchors separately; literal link-count equality would reject the intended feature.
   Apply only after the owning review/write gates, with expected-after-guarded rollback.
5. At each required viewport, reach every image through real carousel controls, activate
   it with pointer and Tab/Enter, and wait for a settled decoded modal. Verify the actual
   full asset, whole-source fit and larger painted size. Operate native zoom controls and
   inspect both scale and semantic state; a changed icon does not prove an updated
   `aria-checked`; require a full false→true→false cycle to match enlarged→fitted geometry.
   Before this run, inspect each original asset and bounded crops to bind essential labels
   to its hash, decoded dimensions and in-bounds source-pixel regions. Preserve uncertain
   source text as unknown rather than deriving it from nearby copy. At each required mobile
   width, use actual zoom/pan to reach the regions, inspect viewport captures and transcribe
   the known labels from rendered pixels. Source crops define targets, not a public pass;
   a high-resolution download and nominal zoom ratio do not establish mobile legibility.
   Label physical-device gestures unverified unless exercised; source hooks are capability
   evidence only.
6. Move focus into modal controls before testing close/Escape and exact-opener return.
   Check forward/reverse Tab boundaries, repeated opens without stale images, unchanged
   URL, released scroll lock and preserved carousel reachability. Inspect lazily loaded
   lightbox JS/CSS and console/network results. Retain failed acceptance and recover the
   bounded delta when required lifecycle or accessibility checks fail; source inspection,
   pure mocked units and strict JSON validation do not substitute for this workflow.

## Settled map verification

1. Scroll the map into view and capture readiness over a bounded interval: canvas size,
   marker, caption and visible street tiles. Compare an early capture with a settled one;
   an initialized marker on a blank basemap can precede tile paint, so canvas existence
   alone neither proves success nor a persistent failure.
2. Revisit each relevant route/query variant at desktop, tablet and mobile widths under
   the same recorded consent state. Record actual tile timing without altering provider
   policy or injecting consent. Classify a self-clearing loading blank separately from
   a persistent empty map; propose loading feedback separately from configuration repair.
3. Exercise native keyboard pan and pointer zoom, retaining before/after marker geometry
   and inspected images. Pixel changes alone do not prove zoom; corroborate with native
   zoom state or image registration. Keep forms untouched during read-only map checks.
   Accept network-failure fallback only after a separately scoped failure test; healthy
   loading and gestures do not cover that branch.
