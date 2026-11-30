# Voxel / Elementor Performance Workflow

Own the reproducible measurement, attribution, and (when authorized) repair of a
Voxel/EF runtime bottleneck: request time, Lighthouse/CWV, asset payload, layout work,
cache behavior, or query cost. A broad read-only page/template review goes to
[`audit.md`](audit.md); an incidental slow sample is a signal, not attribution.
A wrong result follows its source owner. When attribution identifies a delta already
owned by another route (for example an edge rule or template binding), pass that owner
one authorized write and resume here from its receipt for the comparable rerun.

## Entry Criteria

- Target site and URL/path are known.
- The performance symptom is measurable: slow load, Lighthouse/CWV finding, asset bloat, query count/time, generated CSS/JS issue, map/embed delay, or stale cache behavior.
- Set the mode: `report-only` or `repair`. Run Phases 1–2 in either mode. In
  `report-only`, proceed directly to the Phase 5 evidence/report gate: no source
  edits, regeneration, cache purge/warm operations, or runtime configuration changes.

## Phase 1 — Baseline

**Entry:** Target URL exists.

1. Capture same-state request timing: status, TTFB, total time, HTML size, cache headers.
2. Capture browser evidence when relevant: Lighthouse JSON, console/network resource inventory, LCP/CLS/TBT/main-thread breakdown, visual UX issue.
3. Read existing backend telemetry through its discovered owner: query count/time,
   duplicate query groups and PHP time in the same request/cache state. If telemetry
   is unavailable, report query attribution unproven; report-only does not enable
   tracing or mutate runtime config to obtain it.
4. Record cache state (`x-litespeed-cache`, generated CSS presence, object-cache status) so before/after comparisons use the same state.

**Exit:** Bottleneck has reproducible evidence and a baseline artifact or notes.

## Phase 2 — Classify Bottleneck

**Entry:** Baseline exists.

1. Select exactly one primary bottleneck class from the table; split independent classes
   into separate tasks so before/after attribution remains valid.

| Class | Examples | Preferred Fix Layer |
|---|---|---|
| Cache/generated asset ordering | stale HTML, CSS 404/MIME text/html after purge | workflow/config first, then generated asset regeneration |
| Frontend asset payload | icon fonts, global CSS/JS, third-party SDKs | shared plugin/framework enqueue/runtime |
| LCP/image loading | hero lazyloaded, multiple high-priority images, missing dimensions | image renderer or LiteSpeed buffer integration |
| CLS/hydration mismatch | carousel/pager/tabs rewrite DOM after paint | server-render final shell; JS reuses shell |
| JS layout thrash | card/tag grids with high TBT + Style/Layout | shared JS algorithm fix |
| Map/embed runtime | below-fold map SDK loaded early or fails after LSCache defer | dynamic provider script loader + renderability gate |
| Duplicate DB queries | attachment URL lookup, Voxel relation N+1 | request-local cache/batch priming/shared resolver |
| Backend TTFB | slow queries, remote HTTP, autoload/options | backend profiling and plugin/source fix |

**Exit:** Evidence identifies one bottleneck and its likely source per task, or
names what cannot be attributed. An unresolved hypothesis can be reported but cannot
open the repair gate.

## Phase 3 — Repair Durable Source

**Entry:** Bottleneck class selected and its exact source delta is authorized for repair.

1. Prefer shared plugin/framework fixes over page-specific edits.
2. For generated assets, fix source/config and regenerate; do not hand-edit generated output except for temporary live recovery.
3. For LiteSpeed interactions, distinguish native LSCache configuration from things framework code must own: DOM stability, dynamic SDK gating, query patterns, explicit skip signals.
4. For Elementor/EF runtime fixes, read live widget/source shape before patching assumptions into code.
5. For backend query fixes, prove the exact caller stack and add request-local caching or batch priming at the narrow shared resolver.

**Exit:** One source-level fix is applied and scoped to the selected bottleneck.

## Phase 4 — Purge, Regenerate, Warm

**Entry:** Source change is applied.

1. Purge the correct cache layer. `wpdev purge` may not clear LiteSpeed full-page cache; use LiteSpeed purge when present.
2. Regenerate Elementor CSS/assets if purge or code changes require it.
3. Copy any newly generated `uploads/` assets into the materialized runtime. HTTP is served from the runtime tree, while generators write into the worktree, so a manifest can read back correctly while the files are missing where the request lands. Resolvers that validate their manifest then fail closed and silently serve the unoptimized original.
4. Confirm linked generated CSS/JS URLs return the right status and MIME type before browser verification.
5. Warm once after a real miss when comparing cached HTML behavior.

**Exit:** The page is served from the intended cache state and generated assets are valid.

## Phase 5 — Verify and Report

**Entry:** Fresh render state is available after Phase 4, or report-only evidence exists
from Phases 1–2.

**Report-only:** Reproduce comparable observations without changing cache or runtime
configuration. Deliver URL/device/cache state, raw metrics, caller/resource evidence,
confirmed attribution or unresolved hypotheses, and the proposed owner and acceptance
check. Stop here; no applied fix or before/after improvement is claimed.

**Repair:**

1. Re-run the exact baseline probes after the authorized repair.
2. Compare only same-state measurements; do not mix cache-hit and cache-miss numbers without labeling them.
3. For frontend changes, verify browser console/network and visible behavior.
4. For query fixes, verify duplicate query groups/caller stacks shrink or disappear.
5. If canonical test suites are blocked by unrelated environment issues, create a temporary `verify-*` ad-hoc assertion and delete it after running. Report it as ad-hoc verification, not suite green.

**Exit:** A report-only run has reproducible attribution (or explicit limits) and no
mutations; a repair run has a same-state delta plus behavior proof, or a named failure
or blocker. A score improvement alone does not prove unchanged behavior.

## High-Impact Patterns

- **Generated CSS after purge:** purge -> regenerate -> verify `200 text/css`; do not run Lighthouse against transient 404s.
- **Generated uploads vs materialized runtime:** an option/manifest read-back proves the database write, not the delivered bytes. After running any asset generator, verify the URL the page actually requests and its transferred size; a stale runtime copy plus a fail-closed resolver presents as "the tool did nothing."
- **Oversized icon fonts:** subset before hand-optimizing anything else. Instancing a variable icon font to its used axes and glyphs is usually the single largest win and is fully derived from existing usage, so it needs no content decisions.
- **Attachment URL lookup N+1:** build a request-local upload-path map, normalize derivative filenames, and avoid repeated `attachment_url_to_postid()` when explicit alt/dimensions are already available.
- **Voxel relation N+1:** compute the loop window, prime relation/post/attachment caches, set relation frontier before rendering clones, restore state in `finally`.
- **Map/embed SDKs:** do not hard-depend on Leaflet/Google Maps in the local widget runtime; dynamically load provider scripts when the widget is near viewport and has non-zero layout.
- **Card/tag layout thrash:** avoid hide-one/read-layout loops; use a bounded fitting algorithm and preserve overflow order.
- **LCP lazyload under LiteSpeed:** LiteSpeed can ignore `loading=eager` and `fetchpriority=high`; add an explicit skip signal (`data-no-lazy`) before LiteSpeed lazyload runs, keyed to WP/core or author-explicit LCP hints.
- **Competing high-priority images:** only the true LCP should be high priority; demote site chrome/logo fetch priority where framework code hardcodes it.

## Measurement Rules

- Use multiple comparable Lighthouse samples before trusting TBT/Style/Layout deltas
  on a loaded dev box. In report-only mode, observe the available cache states; do not
  force a cold/warm state or enable profiling to get a missing measurement.
- Cross-check headless results with real browser navigation timing when possible.
- Do not debug PHP hooks against stale full-page cached HTML.
- Do not compute the exact LCP image server-side from intrinsic size or render order; rendered viewport size is browser knowledge.
