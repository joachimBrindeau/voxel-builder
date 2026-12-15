# Browser verification — the `agent-browser` CLI protocol (SSOT)

The single source of truth for **how** every voxel-builder phase drives a browser: Phase 6 of [`build.md`](../../workflows/build.md), Stream D of [`audit.md`](../../workflows/audit.md), Phase 5 of [`migrate.md`](../../workflows/migrate.md), the CPT smoke-test in [`cpt-lifecycle.md`](../../workflows/cpt-lifecycle.md), the Behavior-Contract DOM baseline in [`behavior-contract.md`](behavior-contract.md), and the migration-preservation production baseline in [`page-planning.md`](../../workflows/page-planning.md). Those files describe **what** to assert; this file owns the **tool surface**. Do not duplicate the command list anywhere else — link here.

## The tool is `agent-browser` — a CLI, not an MCP server

Use the **`agent-browser` CLI** as the primary harness, invoked through the session's shell tool. Discover alternative browser tools from the current tool catalog when needed; MCP server names are installation-dependent, so invoke only names actually exposed. Load the installed agent-browser skill for host-specific guidance and use the CLI's live, version-matched command reference:

```bash
agent-browser skills get core           # workflows + common patterns — read first if unfamiliar
agent-browser skills get core --full     # full command reference + templates
agent-browser doctor --offline --quick   # confirm Chrome + daemon are healthy before a run
```

Any subagent with `Bash` can drive it; there is nothing to "connect" first.

## Parallel isolation — one `--session` per subagent (fixes the profile-lock)

The single hardest-won lesson from past sessions: a shared browser profile **locks** when two verification subagents run at once, and the pipeline then silently degrades to `curl` text-scraping that misses every layout regression. `agent-browser` solves this natively — **each `--session <name>` is a fully isolated browser** (own cookies, tabs, refs, Chrome process).

**Rule: every parallel subagent MUST pass a unique `--session` on every command.** Name it `vb-<post_id>-<n>` (n = the subagent's URL index). The orchestrator dispatches all URL subagents in one message; isolation is what makes that safe.

```bash
# subagent #1
agent-browser --session vb-<post_id>-1 open "<URL_1>"
# subagent #2 (concurrent — different session, no lock)
agent-browser --session vb-<post_id>-2 open "<URL_2>"
```

Always `agent-browser --session vb-<post_id>-<n> close` at the end of the subagent so the Chrome process is reclaimed.

## The verification loop (the command surface)

| Step | Command | Replaces the old phantom call |
|---|---|---|
| Navigate | `agent-browser --session <s> open "<URL>"` | `browser_navigate` |
| Settle | `agent-browser --session <s> wait --text "<expected destination heading>"` or `wait --fn "<ready condition>"`; use `networkidle` only on pages known to become quiet | implicit |
| Wait for a known node | `agent-browser --session <s> wait --text "<expected>"` or `wait "<css-selector>"` | `browser_wait_for_selector` |
| Controls and action refs | `agent-browser --session <s> snapshot -i` | interactive accessibility subset |
| Dialog/landmark accessible names | `agent-browser --session <s> snapshot --full` | complete accessibility tree |
| Full-page screenshot | `agent-browser --session <s> screenshot --full /tmp/verify-<post_id>-<n>.png` | `browser_screenshot` |
| HTML of a node | `agent-browser --session <s> get html "#<_cssid>"` | `browser_get_html` |
| Visible text | `agent-browser --session <s> get text "#<_cssid>"` | — |
| Element count | `agent-browser --session <s> get count ".<feed-card-class>"` | — |
| Bounding box (width/height) | `agent-browser --session <s> get box "#<_cssid>"` | layout assertion |
| Computed styles | `agent-browser --session <s> get styles "#<_cssid>"` | layout assertion |
| Custom JS assertion | `agent-browser --session <s> eval --stdin <<'EOF' … EOF` | `browser_evaluate` |
| Console logs | `agent-browser --session <s> console` | `browser_get_console` |
| Uncaught page errors | `agent-browser --session <s> errors` | — |
| Failed network requests | `agent-browser --session <s> network requests --filter "<glob>"` | `browser_get_network` |
| Current URL / HTTP redirect target | `agent-browser --session <s> get url` | — |
| Close (always) | `agent-browser --session <s> close` | `browser_close_session` |

For any JS with quotes/braces use the heredoc form (`eval --stdin`), never inline `eval "..."` — inline parses fragile for anything past a one-token expression.

## Harness boundary smoke

Before collecting acceptance evidence with a new or changed evaluator, privacy wrapper or result decoder:

1. Inspect the real evaluator implementation and its existing callers. Inventory expression, multi-statement and asynchronous inputs, plus object, string and no-value returns actually used by navigation, scrolling and capture. Include those exact shapes in regression controls; a mock accepting only expressions can miss valid statement-form callers.
2. Run the exact versioned harness entry path through `agent-browser --session <unique> eval --stdin` on the authorized public page, with normal certificate verification and the required native browser APIs. Exercise scrolling and one complete observation through the actual wrapper and result decoder. Keep the smoke read-only and task-owned; a substitute evaluator or Node parse check diagnoses a boundary but cannot certify browser execution.
3. Verify the decoded observation and confidentiality boundary before persistence, then capture and inspect a settled target screenshot. Record smoke results separately from the full acceptance matrix. Synthetic mutation controls establish discrimination and privacy only within their tested adapter; they do not prove native API availability, evaluator syntax compatibility or visitor behavior.
4. Classify an exception before target capture as a harness error with the actual observed-state count, not intended-behavior RED. Preserve the receipt and isolate the failing boundary before changing page data. Version and review any correction, then rerun the smoke and complete bounded matrix with those exact bytes. Record a diagnosed cause separately from a working remedy; certify the remedy only after the real entry path succeeds.

## Layout assertions are MANDATORY — text checks alone pass on broken renders

`elementor:lint` validates schema; a screenshot proves CSS loaded; but **the assertion that catches collapsed columns and the CSS-custom-property inheritance bug is a computed-style read**. Text-grep verification has passed on completely-collapsed pages — that is the regression this section exists to prevent. Every Phase-6 / Stream-D / Phase-5 run includes these:

```bash
# Per-section width + grid + inherited token, in one machine-readable pass.
agent-browser --session <s> eval --stdin <<'EOF'
const ids = ["<section-cssid>","<left-cssid>","<right-cssid>"]; // _cssids from the §2d Layout map
const vw = window.innerWidth;
JSON.stringify(ids.map(id => {
  const e = document.getElementById(id);
  if (!e) return { id, missing: true };
  const cs = getComputedStyle(e);
  return {
    id,
    width: Math.round(e.getBoundingClientRect().width),
    vw,
    grid: cs.gridTemplateColumns,
    ef_cols: cs.getPropertyValue('--ef-cols').trim(),
    tag: e.tagName,
  };
}));
EOF
```

Gate the orchestrator on the returned JSON:

- **Section never collapses.** Every top-level section wrapper width ≥ `vw − 240`. A section at < 60% of viewport width is a collapse → Fail.
- **2-track sections report two tracks.** A `1fr 2fr` / `2fr 1fr` section's `grid` has exactly two pixel tracks where one is ≥ 1.5× the other (e.g. `778px 389px`). One track, or a near-equal split when the plan declared asymmetry → Fail.
- **Inner wrappers don't inherit the parent grid.** Inner column wrappers report `ef_cols === "1fr"` (or their own explicit override) — NOT the parent's `2fr 1fr`. A `grid-template-columns: 497px 248px` on a wrapper whose data declared `1fr` is the CSS-custom-property inheritance bug (fixed 2026-05-29; assert it never returns).
- **Hero card is semantic.** The hero card's `tag` is `ARTICLE` (CPT single) or `HEADER` (global header). A `DIV` hero → Fail.

`get box` and `get styles` are the single-element shortcuts when you only need one node; `eval --stdin` is the batch form for the whole section list. Use `get count` to assert feed cards rendered (a feed that silently returns zero is otherwise invisible to a screenshot of an empty band).

For loops, assert a meaningful cardinality rather than `> 0`: derive expected membership
from the final target corpus, not a partial-import sample or the donor's count. For
hierarchical articles, compare exact canonical URL sets: root children, leaf ancestors,
and siblings excluding self, parent and other branches. Exercise both populated and empty
relations so a permanently visible gate cannot pass. A gate on a heading card does not hide a sibling loop's default placeholder: when an optional relation should be silent, set the loop owner's `empty_icon`, `empty_title`, and `empty_subtitle` to empty strings and assert absence on the leaf. Walk native pagination, deduplicate
all rendered article URLs, and compare the complete set with the import ledger; one page's
count cannot prove corpus coverage. Verify the first and last expected titles, then assert
the first non-loop sibling still contains its heading/copy/form. EF/Voxel loop context can
leak into following siblings and empty otherwise-valid static cards without producing
schema findings or console errors.

For long copy in shared cards, see [editorial reading measure](browser-layout-patterns.md#editorial-reading-measure).

For navigation and modal UI, include a visible-fixed-overlay scan. Report large visible
`position: fixed` drawers/dialogs with class, dimensions, and visibility state. Compare an
untouched source or another target page before blaming the changed artifact; shared header
state is a separate defect, not evidence that the port itself opened the drawer.

## Compare the same runtime state

1. Establish the intended visitor identity and consent state before capturing a baseline.
   For public acceptance, use a fresh anonymous task-owned session; if an isolated session
   contains admin cookies, clear only that session's cookies and reopen the canonical URL.
   Dismiss consent occlusion through the real native choice when authorized, then recapture
   the complete baseline at every required width. Mark admin/occluded captures superseded
   rather than comparing them with anonymous after-images; do not change site consent policy.
   Capture a fresh-load DOM baseline before scrolling or opening deferred components,
   then capture the same lifecycle state after the repair. Compare raw text, ordered
   headings, links and owning geometry exactly; permit only the planned semantic delta,
   such as two placeholder anchors becoming native buttons.
2. Verify the interacted state separately. Carousels and other deferred components can
   change newline whitespace after initialization; retain the raw mismatch and attribute
   its exact characters instead of normalizing every comparison into a pass. Keep any
   approved exception bounded to its exact fragment and occurrence count, retaining the
   failed strict verdict. An independent mismatch outside that exception reopens the text
   gate; unchanged stored data does not explain a runtime omission. Fresh-load equality
   does not claim post-interaction byte equality.
3. Attribute incomplete images to their actual slide and viewport bounds before calling
   them broken. Scroll the owning carousel into view, activate the intended slide through
   its real controls, and wait for decode before judging visible media. Offscreen lazy
   slides with `naturalWidth === 0` are not evidence that the visible slide failed.
4. Measure whitespace against visible content owners. For rich text that emits empty
   paragraphs, select the first nonempty paragraph, for example
   `[...host.querySelectorAll('p')].find(p => p.textContent.trim())`, before computing
   `next.getBoundingClientRect().top - paragraph.getBoundingClientRect().bottom`.
   Record both rectangles, wrapper padding and computed gaps at matched viewport/scroll
   states; an empty generated paragraph can manufacture the spacing diagnosis. Resolve
   fluid spacing tokens from current computed styles rather than assuming fixed lengths.

## The screenshot must be READ, not just captured

Capturing `screenshot --full` is not verification — the subagent's brief MUST instruct it to **read the PNG it saved and describe what it sees**: hero present? sections stacked vertically or side-by-side as planned? sidebar to the right? feed cards filled with data or empty skeletons? A captured-but-unread screenshot is how broken layouts shipped before. The subagent returns the description text alongside the layout-assertion JSON.

Before a target-specific capture, scroll the exact owner into view, wait for fonts/media,
then require consecutive stable target rectangles within a bounded retry budget. Re-center
when lazy layout shifts move it, and verify target identity in the saved image; a fixed
sleep and a target-named filename can still capture the preceding section.

Falsify screenshot-derived text or numbering anomalies against owner-scoped DOM text and
stored rows before changing content. Wait for stable carousel position, transitions and
image decode, then recapture the same view when the sources disagree; image interpretation
can misread small numerals, while DOM text alone cannot prove what was painted. Keep the
visual finding suspected until the discrepancy is resolved. For an apparently missing CTA,
inspect the exact control's foreground, background and inherited surface after dismissing
occluding consent UI through its native controls and waiting for settled paint. Nonzero
geometry, `visibility: visible`, opacity 1 and DOM text can all pass for white-on-white
text; require the label to be readable in the screenshot before accepting legibility.
Keep grouping, action behavior and contrast verdicts separate, and attribute a contrast
problem to the change only when matched before/after evidence establishes it.

For fail-closed contrast and pre/post-screenshot equality, use [computed paint and screenshot preservation](browser-evidence.md#computed-paint-and-screenshot-preservation).

Use the live CLI syntax exactly:
`agent-browser --session <s> screenshot --full /tmp/verify.png`. `--full-page` is not an
`agent-browser` flag and can be misread as the output path.

## A timeout is not a defect — separate the harness from the page

Two harness failures look exactly like broken pages and must be falsified before
either is reported:

- **Navigation timeout on a heavy page.** `agent-browser open` gives up on a
  budget that some image-dense pages exceed, printing `Operation timed out`.
  Re-probe with a plain `eval 'document.readyState'` after a longer wait: a page
  that answers `"complete"` with a sane `document.images.length` and no entries
  in `errors` loaded correctly and merely rendered slowly. Confirm against
  `curl -w '%{http_code} %{time_total}'`; a 200 in a fraction of a second means
  the origin is fine and only the browser budget was short.
- **One long async `eval` that never returns.** A single `eval --stdin` that
  scrolls the whole page and then measures can exceed the CLI's own budget and
  return nothing, which is indistinguishable from a page that failed. Split it:
  scroll with several short `eval` calls, then read counts with one-expression
  evals. Distrust any "no result" that a simpler call contradicts.

For a below-the-fold interactive widget in Chromium, bring the task-owned tab to the foreground (`Page.bringToFront` with CDP), scroll the real control into view, and wait for its runtime readiness marker before typing. A hidden tab can leave intersection-deferred widgets uninitialized even when their controls have nonzero viewport rectangles.

Reusing one `--session` across pages also fabricates errors: state from an
earlier page (a third-party widget such as reCAPTCHA, for example) surfaces in
the next page's `errors` buffer and gets attributed to a page that never loaded
it. Before believing any console/page error, reproduce it in a fresh session
that visited only that URL.

Before recording the checklist verdict, consult [delivery verification](browser-delivery.md) for edge, optimizer CSS and upload parity on deployed sites.

## Standard verification checklist (the subagent returns Pass/Fail per item)

```
[ ] HTTP 200 (get url resolved to a real permalink, not a 404/500 body)
[ ] Target selector found within timeout (wait succeeded — no missing-template-render)
[ ] No uncaught page errors (agent-browser errors is empty)
[ ] No JS console errors (agent-browser console — pre-existing warnings OK)
[ ] No failed network requests for the post's CSS (network requests --filter "**/elementor-post-*.css" shows 200, not 404)
[ ] Expected dynamic-tag values rendered (title non-empty, the author-line subtitle shows the type label, counts are numbers)
[ ] Expected feed/card cardinality rendered; first and last expected titles are present
[ ] First sibling after every loop still renders its heading/copy/form/CTA
[ ] No literal "@post(" / "@tags(" / "@author(" / "@site(" leakage in the rendered text (get text body)
[ ] Same-site generated LiteSpeed CSS URLs return HTTP 200 with non-empty bodies
[ ] Edge invalidated after the origin was already correct (purge output lists `cloudflare-edge`; plain-URL `age:` reset), and any surviving defect reproduced against a cache-busted origin fetch
[ ] DB attachment closure (`_wp_attached_file` + metadata `sizes`) has zero entries missing from production, and the deploy source is the tree proven to serve local HTTP
[ ] Lazy-loaded images were scrolled into view; every loaded image has `complete === true` and `naturalWidth > 0`
[ ] No unexpected visible fixed drawer/dialog; shared overlays compared against untouched source
[ ] LAYOUT ASSERTIONS (eval --stdin block above) all pass — width, grid tracks, inherited --ef-cols, hero tag
[ ] FULL-PAGE SCREENSHOT saved AND read — subagent describes hero/sections/sidebar/feed
```

Return: Pass/Fail per item, the console + errors output, the screenshot path, the description, AND the layout-assertion JSON object. **Pass** = every item passes on every example post. **Fail** = any item fails on any post → re-open the build, fix, re-run on the SAME URL set.

## Production-page baseline (migration-preservation) — also `agent-browser`

The migration-preservation criterion's content baseline is **what production actually renders to a visitor** — and `agent-browser` renders JS exactly like a visitor's browser, so it resolves Voxel dynamic tags the same way (a strictly better baseline than a static markdown fetch). Replaces the former crawl4ai dependency.

```bash
# Resolve the host: ./wpdev remote:list gives the live host; ?p=<id> 302-redirects to the canonical permalink for any post type.
agent-browser --session prod-<post_id> open "https://<prod_host>/?p=<post_id>"
agent-browser --session prod-<post_id> wait --load networkidle
agent-browser --session prod-<post_id> get text body > /tmp/prod-content-<post_id>-<url_hash>.txt   # rendered, visitor-visible text
# heading structure for information-unit decomposition:
agent-browser --session prod-<post_id> eval --stdin <<'EOF' >> /tmp/prod-content-<post_id>-<url_hash>.txt
"\n--- HEADINGS ---\n" + Array.from(document.querySelectorAll('h1,h2,h3')).map(h => h.tagName + ': ' + h.innerText.trim()).join('\n')
EOF
agent-browser --session prod-<post_id> close
```

The criterion decomposes the saved text into information units (claims / facts / offers / CTAs / features / services / prices / instructions / headings), drops the nav/footer (text before the first `h1` and after the last `h2`), and checks each unit against the §2d blueprint cells + Improvements log. See [`page-planning.md`](../../workflows/page-planning.md) §2e `migration-preservation` criterion and [`migrate.md`](../../workflows/migrate.md) §Iron Law.

## Before/after visual regression (optional, high-value on migrations)

`agent-browser diff screenshot --baseline <img>` compares the current render against a saved baseline. On a migration, screenshot the production page (or the pre-migration local render) as the baseline, then diff after the write — a fast visual confirmation that nothing the Iron Law meant to preserve visibly vanished. Pair it with, never replace, the information-unit check.

## Fallback protocol when the browser is unavailable (Gap closed)

If `agent-browser open` errors (Chrome missing, daemon stuck, sandbox), do **not** silently fall back to `curl` text-scraping and declare Phase 6 passed — that is exactly how broken layouts shipped. Instead, in order:

1. `agent-browser doctor --offline --quick` — read the diagnosis.
2. If it reports a fixable issue, run `agent-browser doctor --fix` once (reinstalls Chrome / purges stale daemons), then retry the `open`.
3. If the CLI remains unavailable, discover and try the real browser tools exposed by the current session, including available MCP browser automation or the repository's installed Playwright harness. Reproduce the same DOM, interaction, console and screenshot checks; use isolated sessions and preserve the original failure. Discover actual tool names rather than assuming a server exists.
4. If every available real-browser route is blocked, report the attempted routes and their observed blockers, leave the gate `render-unverified`, and request the specific missing access or setup. Lint-pass plus `curl` text is not a passing Phase 6; a failure in one browser harness alone is not a browser-wide blocker.

A `curl` HTML grep is allowed only as a *supplementary* signal alongside an explicit `render-unverified` flag — never as a substitute that lets the run report success.

## Anti-patterns (HARD)

- **Inventing browser tool names.** Use the primary CLI or a fallback discovered in the current tool catalog; a remembered MCP name does not establish availability.
- **Sharing one session across parallel subagents.** Locks the profile; degrades to text-scraping. One `--session vb-<post_id>-<n>` per subagent, always.
- **Declaring Phase 6 passed on text/`curl` checks alone.** Layout collapse and the `--ef-cols` inheritance bug are invisible to text. Run the `eval --stdin` layout block every time.
- **Capturing a screenshot without reading it.** The description is the verification; the file alone is not.
- **Skipping the fallback report.** A browser that won't launch means `render-unverified`, surfaced to the operator — not a quiet pass.

## Browser verification reference routes

Use the [family index](../README.md#curation-audit-and-verification) to choose a guide by topic, or follow a section link below.

### Persist complete acceptance evidence

For complete artifact capture, transport parsing and resume checks, see [acceptance evidence](browser-evidence.md#persist-complete-acceptance-evidence).

### Intended-behavior RED for native text repairs

For a complete BEFORE/AFTER matrix with the same assertions, see [intended-behavior RED](browser-evidence.md#intended-behavior-red-for-native-text-repairs).

### Confidential URL preservation comparisons

For a comparator that distinguishes full URLs without persisting them, see [confidential URL preservation](browser-evidence.md#confidential-url-preservation-comparisons).

### Rich-text conversion and stateful glossary linking

For anchor ownership outside converted rows, see [stateful glossary linking](browser-evidence.md#rich-text-conversion-and-stateful-glossary-linking).

### Concurrent runtime drift during browser audits

For source and served-asset pins and bounded reruns, see [concurrent runtime drift](browser-evidence.md#concurrent-runtime-drift-during-browser-audits).

### Sticky split-section acceptance

For sticky travel, release, collapsed flow and topic membership, see [sticky split-section acceptance](browser-layout-patterns.md#sticky-split-section-acceptance).

### Dynamic metadata card refinements

For scoped pill additions, copy preservation and card-level paint, see [dynamic metadata card refinements](browser-layout-patterns.md#dynamic-metadata-card-refinements).

### Navigation and conversion defect triage

For pointer and keyboard journeys, focus, dialogs, URL/history and route attribution, see [navigation and conversion defect triage](browser-navigation.md#navigation-and-conversion-defect-triage).

### Product And Managed-Legal Surface Checks

For product snapshots, downloads, legal landmarks and mobile anchors, see [product and managed-legal surface checks](browser-managed-surfaces.md#product-and-managed-legal-surface-checks).

### Managed navigation projections — preserve published documents

For hub-only regeneration and child identity, body and metadata preservation, see [managed navigation projections](browser-managed-surfaces.md#managed-navigation-projections--preserve-published-documents).

### External-media console and consent attribution

For playback, provider frames, CSP and consent-scoped request evidence, see [external-media and consent attribution](browser-media.md#external-media-console-and-consent-attribution).

### Responsive image selection history

For responsive candidates under cold and resized sessions, see [responsive image selection history](browser-media.md#responsive-image-selection-history).

### Card image fitting — source, frame, paint, and reachability

For source identity, carousel traversal and actual fitting, see [card image fitting](browser-media.md#card-image-fitting--source-frame-paint-and-reachability).

### Native image enlargement

For lightbox name, zoom/legibility and keyboard lifecycle, see [native image enlargement](browser-media.md#native-image-enlargement).

### Settled map verification

For tile readiness and pan/zoom controls, see [settled map verification](browser-media.md#settled-map-verification).

### Verify against the origin and the edge separately

For comparing stale CDN content with origin, see [origin and edge verification](browser-delivery.md#verify-against-the-origin-and-the-edge-separately).

### Generated stylesheet verification

For missing or expired optimizer CSS, see [generated stylesheet verification](browser-delivery.md#generated-stylesheet-verification).

### Upload parity verification

For served-tree ownership and production attachment closure, see [upload parity verification](browser-delivery.md#upload-parity-verification).
