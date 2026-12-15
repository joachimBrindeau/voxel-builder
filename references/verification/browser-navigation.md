# Browser navigation, action and input verification

Use for native links, CTAs, consent occlusion, Back, focus, dialogs and date controls. The [browser protocol](browser.md) owns session isolation and commands.

## Navigation and conversion defect triage

For header utilities, trace responsive visibility through the containing breadcrumb before calling absent mobile controls a regression: an explicit responsive false value establishes configured absence, not unintended behavior. Treat exposing them as a design decision unless a required journey proves loss. For Markdown links, inspect target and native tab history before requiring Back; a newly opened tab with one history entry returns by closing the tab. For Share, record native API availability before testing a share-sheet lifecycle; a clipboard-only fallback has no dialog to trap or restore focus. For TOC links, verify scroll/focus separately from fragment/history behavior, and classify absent history updates as an enhancement until an explicit contract requires them. For a script-owned jump to an embedded player, capture the opener’s settled bounds after Enter and the exact next native Tab target independently of the scroll or reduced-motion result. A visible player does not imply focus arrived there. If the first Tab reaches the iframe in one run but skips it in another, record player readiness and focus ancestry before attributing the difference to the motion preference.

Resolve the public entry from the authoritative record permalink and a real incoming control before auditing a localized path. A translated title does not establish a translated slug; an attachment can own that slug and redirect to its image. Report an unlinked guessed-path mismatch as an audit-target correction, not a critical visitor defect, unless a supported incoming journey or URL contract proves impact. Preserve the working canonical route until a route change is authorized. Reconcile the requested path, settled browser URL, canonical URL, and native record ID before aggregating. A crawler reporting 200 for a supplied path may have followed a redirect; attribute its result to the observed destination, not to an independently audited page on another path.

1. Record the initial consent state before testing. When a native consent panel intercepts
   a pointer click, record the panel and covered target separately; occlusion alone does
   not prove the underlying link is broken. In a task-owned session, make an authorized
   necessary-only/refuse choice through the real UI, wait for dismissal, and repeat the
   same click. If consent choices must remain unchanged, leave post-choice pointer
   behavior unverified; keyboard navigation is separate evidence, not a pointer pass.
2. Test each button-shaped CTA as an actual control. Capture its accessible role, rendered
   tag, href/action, owning widget ID and row ID; then activate it with pointer and keyboard
   at desktop and mobile widths and observe the settled destination or dialog. Record the
   actual activation method per result: `focus` plus Enter proves activation, not actual
   Tab-entry reachability, even when a script prints “clicked.” For Tab acceptance, reach
   the control with real key presses and inspect its focused paint before Enter; a correct
   destination does not prove that a drawer or backdrop leaves focus unobscured. Identify
   anchors by label and resolved URL, then use their actual `getAttribute('href')` when
   constructing an authored-attribute selector; relative hrefs need not equal resolved URLs.
   For responsive clones, assert text and destination on all emitted anchors, but check accessible names and activation on the visible instance at each breakpoint; a hidden clone is not an unnamed visitor control. If the link opens a new tab, arm the new-page listener before activating it, then assert the settled URL and destination-specific content in that tab. For modal-to-link cutovers, also assert the source page did not open the former dialog or request the provider embed; do not submit the external form.
   For corpus-wide links, persist each observed URL
   and destination heading incrementally and compare the deduplicated set with the complete
   expected inventory; direct navigation to the destination is not link activation.
   For multiline inline anchors, inspect text Range client rectangles and `elementFromPoint`
   before pointer input: the union-box center can lie in an unlinked line gap. Use a
   verified text-fragment center with native mouse move/down/up, rounding CLI coordinates
   to integers when the installed parser rejects decimals. Recheck URL and H1 after input;
   neither the hit test nor a successful pointer command proves navigation. For Back,
   record the active element and `:focus-visible` separately, and preserve input modality
   in the evidence. Pointer-triggered Back can restore focus without painting a keyboard
   ring. Test keyboard-triggered navigation and Back separately before calling that an
   accessibility defect; re-tabbing checks ordinary keyboard paint, not Back itself.
   For cross-document Back followed by Reload, capture them as separate checkpoints.
   Compare document time origin, restored scroll, the exact opener’s settled bounds and
   focus; a successful history restoration can precede a reload that loses the opener.
   Use a warm reload control before generalizing a cold-layout observation.
   For same-document fragment Back, record the pre-jump scroll and opener, Tab into the
   destination, then check restored scroll, focused bounds and the next sequential Tab
   separately. Back can restore source scroll while retaining an offscreen destination
   control. A fresh tab or reload can recover the journey but does not pass the Back check.
   When comparing widths, match the opener input, panel focus before Back, and Back input.
   Otherwise report separate journeys, not a viewport-specific cause.
   After actual Tab-entry, allow native smooth scrolling to settle before measuring focus
   visibility or capturing its paint; an immediate offscreen rectangle can be transient.
   Derive expected URLs and destination H1s independently from current records: menu labels,
   WordPress titles, custom H1s and slugs need not match. After each hierarchical drill click,
   wait for the active panel and its finite transition to settle before clicking the next
   control; a short bounded wait is a diagnostic fallback when no stable readiness signal
   exists. If a click or text wait times out, inspect the actual URL, active panel and H1
   before classifying a site failure. For search, inspect the settled results visually and
   click a real result, checking its authoritative destination rather than a guessed slug.
   A styled span with no action and an anchor that only appends `#` are distinct failure
   classes; successful schema lint does not establish either control's usability.
For filtered archive canonicals, reopen the exact address-bar URL and the exact emitted canonical in separate fresh anonymous sessions. Compare the settled active chip/clear controls and result identities; two successful HTTP responses can represent different selections. Inspect the raw response head as well as the post-interaction DOM so metadata copied by live filtering is not mistaken for its source. A packed value that parses after one URL decoding in one URL but not the other is evidence of a transport difference, not by itself the responsible encoder or a reason to change indexing policy.

For native modal keyboard probes, distinguish `document.activeElement === document.body` at a browser-focus boundary from focus landing on an actual background control. Record `dialog.matches(':modal')`, the active target, and `document.hasFocus()` across repeated Tab/Shift+Tab cycles; BODY observations can occur with either focus flag, so neither flag alone proves chrome-only focus. Test background inertness separately and label programmatic focus attempts diagnostic, not a real keyboard journey. Keep strict DOM-containment and descriptive accessible-name criteria qualified when the evidence does not satisfy them; a nonempty generic dialog title is not automatically descriptive enough.

For contextual prose anchors with an empty `href`, read both the current record and any related-record description projected by the template before changing data. A retained `[current_permalink]` placeholder can occur in either source; replacing all occurrences with the visitor's current URL can silently turn related-record navigation into self-links. Record actual activation outcomes and resolve each intended record context independently, then route href-only corrections to the content owner rather than rewriting template bindings or factual prose.

When repeated examples establish the same mechanism, stop sampling for prevalence. Freeze the published ID/permalink set through the typed site reader, reconcile unique IDs and page totals, and cross-check the stored field with independent single-record reads. Pair exact stored anchors with server-emitted anchors inside the verified template/widget owner on every canonical page; fail closed on redirect, identity, owner or anchor-match ambiguity. Count this as corpus-wide source/HTML coverage, not corpus-wide browser activation. Use disjoint browser samples across feature groups and an already-corrected destination as a positive control. Native feature/industry relations are evidence for evaluating intent, not a bulk destination map.

For per-record destination review, record the exact linked phrase and governing sentence, native parent/industry identity, and the candidate landing heading plus the content that fulfills that phrase. Separate identity from fit: a verified parent page for an audience can still be too broad for an anchor naming a specific task, and a same-named global menu item does not establish intent in an unrelated paragraph. Use the existing breadcrumb and native Back as a route control where available; this verifies the destination journey without repeating the established failure or claiming activation of a replacement inline link.

3. Trace confirmed inert controls to the exact native action cells. For EF content rows,
   inspect `action_enabled`, `type` and `action_payload` against the complete current row
   schema. Find a same-label working peer, export its exact cells, then activate it in the
   public browser and inspect the settled destination/template. A peer proves shape by
   inspection; it supports restoration of an existing journey only after that behavior is
   observed. Describe the actual outcome: a demo/contact modal is not immediate creation.
   Inspect referenced template content and action-specific payload placement before using
   residual fields as intent: an obsolete top-level `flyout_template` does not wire a
   flyout, and changing only `type` can leave the action broken. Clone the verified native
   type/payload envelopes, remove only reviewed unsupported cells, and preserve IDs, labels,
   enabled state and styling. Require an owner decision for a new destination or promise;
   a login/contact URL is not an inferred creation route. After readback and purge, rerun
   every repaired owner with pointer and Enter on desktop/mobile; compare main text/headings
   exactly and allow only the planned anchor-to-button link-set delta.
   For modal actions, add actual Tab reachability/visible focus, Space activation, accessible
   name and initial focus, Tab/Shift+Tab traversal, close/Escape focus return to the exact
   opener, unchanged page URL and released scroll lock. Move focus into dialog controls
   before each close method, then reopen from each tested opener to expose stale lifecycle
   state. Require both restored overflow styles and actual page scrolling after dismissal;
   an unchanged style alone does not prove scrolling works. Record native `:modal` state
   separately from strict focus containment and background pointer inertness, because
   successful activation and focus return do not establish either boundary. Wait for the
   dialog's finite animations before bounds/screenshots; nonzero geometry alone can capture
   its entrance. To verify scroll lock, start from a nonzero page offset and send a
   native wheel event at explicit coordinates outside the settled dialog box but inside
   the viewport. The top-layer backdrop can retarget `elementFromPoint()` to the dialog
   even outside its box; use geometry to classify the input. Compare against the same
   wheel input inside the dialog and distinguish root scroll from internal overflow.
   After Escape, check exact opener focus **and** its viewport bounds; focus restoration
   with `preventScroll` can return to an offscreen opener if the background moved.
4. For a pure navigation group with a separate drill control, verify native empty-URL
   rendering before replacing a `#` placeholder with another destination. When supported,
   use the existing typed source envelope with an empty URL so the label becomes a
   nonfocusable span. Check both mobile label/drill and desktop panel caption/arrow;
   one source URL can render in both places. Accept only after real pointer and Tab/Enter
   journeys reach the retained children, Retour restores drill focus, Escape restores
   opener focus, and page/navigation text and destinations remain preserved.
5. Compare authored accessibility attributes with rendered attributes before proposing
   content edits. If distinct navigation names already exist in storage but disappear in
   the DOM, investigate the renderer boundary instead of adding duplicate names to data.
   For a generic dialog name, trace the computed accessible name to its actual source
   before choosing a repair. A saved-template host can derive `aria-label` from the
   template's WordPress title rather than its visible heading; a nonempty attribute
   therefore does not establish a descriptive name. Record both strings and the source
   owner. For a title-derived name, first audit numeric-ID versus title-based consumers,
   then consider a native template-title rename to the existing descriptive heading.
   Disclose picker labels, ordering, admin listings and preview-title changes; the title
   is not strictly internal. Preserve the existing slug and routes. Capture full core,
   raw metadata and affected template/consumer trees, review save hooks, then use the
   supported explicit core writer (`wpdev wp <site> post update <id> --post_title=...`).
   Prefer normal plugin/theme loading when that review finds no concrete unsafe hook;
   skipping hooks changes registration/invalidation and is not proof of preservation.
   Compare pre/post reads under identical loading flags: an unregistered library type
   can report `?p=<id>` where the normal runtime reports its registered permalink, even
   with unchanged stored fields. Allow only the reviewed title and operational modified
   timestamps; require all unrelated core fields, raw metadata and trees to remain exact.
   Read immediately before writing in an exclusive coordinator window, but do not call
   that atomic CAS. Purge, reopen each affected consumer, and verify the descriptive name
   in `snapshot --full` alongside unchanged visible content, routes and focus restoration.
   Interactive `snapshot -i` omits the dialog node; its absence cannot fail a naming test.
   If DOM state is current but the accessibility tree is transient, wait for the settled
   open state and take a fresh full snapshot before classifying a product failure. Keep
   strict focus-boundary and console qualifications separate from a successful rename.

## Native date range controls

For paired native date inputs, check visible range direction separately from accessible naming. Chromium can paint its own date-format hint instead of the authored placeholder, while associated From/To labels remain screen-reader-only; valid names therefore do not establish a visually distinguishable range. Inspect both settled controls, trace clipping to the shared control renderer, and check native schema support before proposing page-data changes. Test calendar activation from its actual keyboard segment: Space can open the focused calendar button even when Alt+ArrowDown does not; retain unsuccessful methods separately.

Use the [interval filter acceptance contract](../interval-filter-acceptance.md) for the full date/range round-trip.

For native Chromium date inputs, a successful generic fill can still leave an empty value. Read the actual value and settled results; if needed, use fresh AX Month/Day/Year segment refs with individual digit key presses and blur. Derive expected range membership from native published dates and canonical URLs. Never replace the interaction with DOM setters or fabricated filter requests.
