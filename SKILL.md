---
name: voxel-builder
description: Build and verify Voxel sites with Elementor Framework.
version: 1.0.0
author: Joachim Brindeau (joachimBrindeau), Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [WordPress, Voxel, Elementor, Automation]
    related_skills: [wp-plugin-development, wp-qa-dogfood]
---

# Voxel Builder

## When to Use

Build, migrate, audit or repair Voxel/Elementor Framework V4 sites: CPTs, templates, archives/search, records/relations, content and images, Lean SEO, performance and database state. This includes one-word Navigator naming and complete best-matcha.com Organization profiles (Foundation, Production, Contact and FAQ).

## When NOT to Use

Use the relevant domain workflow for generic WordPress, SEO without Voxel/EF implementation, or non-WordPress work.

## Intake And Routing

1. Resolve the site/workspace, exact target ID/URL, end state and authorization. Trace the actual source owner. For screenshot-led changes, match the visible heading to its `data-id` and Elementor document ancestor on the public consumer. If an inclusion already supplies a duplicate section, use [duplicate-section removal](references/core/elementor-mutation-tools.md#duplicate-section-removal); preserve the included host and its source separately.
2. For a node ID plus row ID, or “every header/card,” use [selected-row propagation](references/core/elementor-mutation-tools.md#selected-row-propagation) to resolve the nested `_rid`, semantic owners and included consumers. Ask one focused question only if inspection cannot resolve ownership, intent or authorized scope.
3. Select one primary route per task, then load the [required contracts](#reference-index) and matching branches below. For complete-site setup, freeze [complete-site journeys](references/core/site-composition.md#complete-site-journeys) before section planning. For generated hubs, locale changes or navigation refresh, follow [managed navigation projections](references/verification/browser.md#managed-navigation-projections--preserve-published-documents); body preservation does not certify metadata or questionnaire state.

## Essential Principles

1. **One source owner, one authorized delta.** Write native Voxel config, record fields, EF data, Lean SEO settings, media or plugin source according to ownership. Field-definition provisioning, record backfill and public bindings are separate approvals. For schema-only additions across managed types, route to CPT repair and read [schema-only field provisioning](references/core/command-surface.md#schema-only-field-provisioning).
2. **MCP first; guarded writes.** Discover supported tools on the intended site/workspace. Preserve safeguards in multi-tool sequences; report missing capability and use audited CLI only with explicit authorization per [MCP vs CLI](references/core/command-surface.md#wpdev-mcp-vs-cli). Capture rollback evidence before mutation, centralize writes and read back the authoritative value. For tree edits, including intervening user work or failed write tails, follow [guarded recovery](references/core/elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs): distinguish persistence, lint, regeneration and purge; rebase only the approved delta with new CAS, never just refresh the expected hash. Merge/delete requires [two confirmation gates](workflows/curation.md#destructive-gate-1---review-complete-plan).
3. **Native, surface-matched output.** Use native settings, dynamic styles, tokens, layout props and source templates; no custom CSS, inline styles, ad-hoc classes, Elementor overrides or screenshot patches. Report capability gaps at the owning component/source. Verify stored state and affected runtime separately. A new/changed browser harness needs [real-entry smoke](references/verification/browser.md#harness-boundary-smoke); synthetic controls and harness errors are not public acceptance or behavioral RED.
4. **Eligibility before rendering.** For scoped assignments, identity fallbacks or “every single template,” use [eligibility and active-owner inventory](references/voxel/template-eligibility.md). Separate active CPT replacements from legacy taxonomies, prove record linkage (names, images or post authors alone do not), and test populated and sparse controls. For showing main templates in additional editor tabs, read [discoverability vs registration](references/voxel/template-resolution.md#editor-discoverability-versus-registration) before proposing cross-tab inclusion.
5. **Preservation is its own gate.** For native Publish/Update, follow [native editor save preservation](references/core/elementor-mutation-tools.md#native-editor-save-preservation) for tree/core snapshots and guarded recovery; restoration does not pass the save gate. Recheck untouched-content fingerprints at handoff as well as after import. Keep the immediate verdict, itemize later drift by record/field, preserve non-task edits and attribute them only with evidence.

## Primary Route Ownership

| Exclusive primary intent / source owner | Distinctive request signals | Workflow |
|---|---|---|
| Read-only diagnosis of a rendered page/template | audit, review, inspect, what is wrong | `workflows/audit.md` |
| Create a new Voxel CPT definition | create/new CPT, blueprint from scratch | `workflows/cpt-lifecycle.md` |
| Extend or repair an existing CPT definition/runtime, including renaming a CPT/taxonomy **key** | add field across managed types, field drift, missing CPT, template resolution, registration; rename CPT/taxonomy key, change post-type slug/key | `workflows/cpt-repair.md` |
| Converge CPT field-definition UX metadata recursively | description/placeholder/limits, repeater subfields, blueprint/live metadata alignment, self-documenting forms | `workflows/field-metadata.md` |
| Convert legacy Elementor data to EF V4 | migrate, V3 to V4, legacy containers/widgets | `workflows/migrate.md` |
| Name Elementor nodes only | Navigator/Structure labels, name every node, one-word names, site-wide page/template naming | `workflows/node-naming.md` |
| Create or change general EF `_elementor_data` | build template/page, wrapper, feed, loop, card tree | `workflows/build.md` |
| Create or rebuild complete CPT preview cards | preview cards, small/medium/large/link cards, main card | `workflows/preview-cards.md` |
| Port an artifact between sites or CPTs and adapt it | copy/clone page, template, section, widget; translate; replace a single from a donor; retarget CPT fields | `workflows/site-port.md` |
| Create or repair an archive/search page | archive, search root, `recherche/*` | `workflows/archive-search-pages.md` |
| Extract/refresh the reusable section store | save/extract/reuse section template | `workflows/section-templates.md` |
| Define only `ts_actions` / navbar action rows | action button, CTA row, `ts_actions` | `workflows/card-actions.md` |
| Apply a documented defect-class repair | known bug, action-row loop, cascade signature | `workflows/fix-known.md` |
| Mutate Voxel records, fields, relations, users, or visible copy | create/edit/merge/delete entity, content surgery, excerpt batch | `workflows/curation.md` |
| Research, author, validate, and optionally apply a complete matcha brand Organization profile | organization profile, matcha brand profile, metadescription + tagline + history + production + contacts + FAQ | `workflows/organization-profile.md` |
| Complete imported Video records from source evidence | video backfill, transcript, presenter, service, FAQ, imported drafts | `workflows/video-content-backfill.md` |
| Author visible FAQ rows for existing content | FAQ questions/answers, improve FAQ | `workflows/faq-authoring.md` |
| Author the visible summary block above an article | key takeaways, TL;DR, in brief, summary box, takeaways field | `workflows/key-takeaways.md` |
| Research, populate, or audit entity-equivalence links | sameAs, Wikipedia/Wikidata identity, official profiles, knowledge-graph links | `workflows/identity-linking.md` |
| Generate/backfill/improve CPT field content and apply it | write/backfill/regenerate definition, hook, excerpt, sources, h1, body copy; bulk field authoring | `workflows/content-generation.md` |
| Review/QA existing CPT field content against spec | audit/score/verify field content quality, prove backfill quality | `workflows/content-review.md` |
| Scan all Voxel records and registered taxonomy terms for resumable integrity evidence | database-wide integrity, resumable scan, checkpoint, orphan relations/media, duplicate bodies | `workflows/integrity-loop.md` |
| Derive canonical service into city child | geolocate service, city version, geo-child, page à `<ville>`, mirror service under city | `workflows/geolocation.md` + `references/voxel/seo-geolocation-pages.md` |
| Generate/optimize/attach content images | featured, hero, OG, unique image | `workflows/image-generation.md` |
| Configure or debug lean-seo output | metadata, schema, markdown, sitemap, permalink, redirect, verification tag | `workflows/settings.md` |
| Create or align the WordPress admin menu | lean-admin, Content menu, standardized CPT submenu, missing CPT menu | `workflows/admin-menu.md` |
| Improve measured runtime performance | Lighthouse, CWV, N+1, payload, generated CSS, cache | `workflows/performance.md` |
| Audit or clean database state | database cleanup, orphan rows, dangling relationships, revisions, autoload, cron, plugin residue, optimize | `workflows/database-cleanup.md` |
| Audit and converge the Cloudflare edge (SSL/TLS, DNS, cache, Worker, crawlability) | cloudflare, edge, CDN, DNSSEC, CAA, cache rule, WAF, `a.<domain>` analytics proxy | `workflows/cloudflare.md` |
| Set/change the EF brand color palette | brand color, primary/accent green, brand purple, `--ef-color-*`, `_light` tint, match production colors | `workflows/design-tokens.md` |
| Populate/repair taxonomy **term** icons (`voxel_icon` term meta) | term icon, taxonomy icon, tag icon, icons for all terms | `references/icons/material-symbols/lookup-and-repair.md` |
| Lookup only; no mutation or full audit | schema shape, icon name, Voxel version/feature | `references/README.md` |

### Route Precedence

1. An explicit narrow artifact route (actions, archive, complete Organization profile, FAQ, image, geo, section store) wins over generic build/curation. Migration wins over build; new CPT creation wins over CPT repair.
2. Audit is read-only. For configured-field emptiness across CPTs, use `wordpress-content-operations` §Audit configured field usage for per-type, all-status and storage-owner evidence; `voxel:empty` is not a deletion verdict. A change request starts in the owning workflow's baseline phase, not audit.
3. Sequence composite tasks by source owner. Hand off a named artifact only after the previous route's exit gate passes.

## Fallback Routing

If no row matches, ask for the target, source owner and intended change; do not invent a route.

## Reference Index

Always load [core rules](references/core/rules.md). Read the selected workflow and only the triggered references it or this router names. Load [criteria](references/core/criteria.md), [bounded dispatch](references/core/parallel-dispatch.md) and [named briefs](references/subagents/README.md) when the workflow calls for planning, criteria review or fan-out. Use the [workflow index](workflows/README.md) to check ownership and the [topic index](references/README.md) for post-routing lookup; lateral links are optional. Reusable section starts: [template store](templates/README.md) and [catalogue](templates/index.md); a starter tree is not the spec.

## Orchestrator Contract

The main agent owns routing, required reads, shared CLI context, snapshots, conflicts, gates, authoritative writes and final verification. Delegate only declared named briefs; otherwise run directly. [Bounded dispatch](references/core/parallel-dispatch.md) owns 5–10 homogeneous, independently rejectable leaves per worker, capped waves, non-overlapping ownership, parent-shell assembly and retries. If a declared specialist cannot run, execute the same scopes inline and record `subagent-runtime-unavailable`. An explicit one-worker-per-CPT request overrides batching for frozen read-only CPT scopes, not the wave cap; report actual dispatched/completed and pending counts separately.

- **Checkpoint and resume.** Record owners, artifact paths, completed gates, blockers and next action. Refresh only volatile inputs; reuse pending audits. If a prerequisite worker is still running, finish independent work, record the dependency and yield with a waiting status. Consume the delivered result before advancing. Preparation, preflight, applied/readback and browser acceptance are distinct states.
- **Bind complete, immutable evidence.** Use new paths for reruns, verify full parse and hashes independently of runtime freshness, and pin dependencies before/after capture and immediately before writes. [Reviewed-plan binding](references/core/elementor-mutation-tools.md#reviewed-plan-artifact-binding) owns pre-gate/final hashes and Blueprint correction; [concurrent reconciliation](references/core/elementor-mutation-tools.md#concurrent-renderer-and-schema-reconciliation) owns stale schema/renderer evidence and targeted reruns. Hold on drift; retain unaffected passes and coordinate a stable window if inputs move again. Equal fresh BEFORE output is not apply authorization or AFTER acceptance. [Browser evidence transport](references/verification/browser.md#persist-complete-acceptance-evidence) owns artifact capture and parsing. Propagate every combined shell failure; cleanup must not mask it.
- **Replay and assembly.** Inspect checker write effects before replay; an exclusive-create collision proves neither evidence failure nor a rerun. Verify the existing report independently and record the actual checker status. Check top-level shape and exact leaf IDs/count before aggregation (array vs envelope). Give content authors/reviewers scratch JSON paths; require absolute path, record count, SHA-256, exact IDs and reviewed values. Validate complete receipt-resolved trees, not empty parent shells. Field-definition UX → `voxel-field-metadata-author`; record content → `voxel-content-author`; unknown field support → read-only `voxel-schema-detective`.
- **Strict read-only scope.** `elementor:export` may write backups. For no-repo-write reviews use the [stdout-only metadata read](references/curation/content-surgery.md#workflow) or an inspected MCP export. Confirm side effects before delegation and keep evidence in assigned scratch.

## Editorial image runs

For the image-generation workflow (featured, hero, OG/social, schema and CPT thumbnails), apply [editorial image run overrides](references/voxel/editorial-image-run-gates.md) before paid smoke, batching, QA, provenance or import. They govern resume, paid ownership, whole-wave review, crop/byte acceptance and per-stage progress.

## Homepage composition

For substantial homepage work or editorial guide hubs, use [homepage composition](references/core/site-composition.md#homepage-composition): preserve accepted identity and prioritize the visitor's first useful route over another token pass.

## Donor-based template replacement

Named donor or real command copy before adaptation → [site port](workflows/site-port.md) plus [donor-based single replacement](references/core/elementor-mutation-tools.md#donor-based-single-replacement), which owns detached command copies, immutable equality receipts, semantic rebinding, scoped retirement and acceptance. Template scope preserves records and unrelated archives/shared owners.

- For target navigation, use `@post(hierarchy-children)` on the repeated host with the appropriate target card per [loop source rules](references/voxel/voxel-loop-authoring.md#choose-the-loop-source). Reset cloned HTML IDs separately from node/row IDs. Verify nested [action handler payloads](references/ef/actions.md#common-patterns-by-use-case), including `scroll_to_section` → `action_payload.value.scroll_to`; resolve source-local IDs on the target. Verify actual anchor and parent/child clicks; parent badges are either verified parent-permalink actions or labels.
- For logo substitutions, inspect target image fields and relation membership; preserve empty records, suppress empty media and its shell, and distinguish zero-state from positive paint. No backfill in template-only scope.
- For stale filters/counts, first exercise editor-equivalent save with preservation checks. If an exact CLI tree readback still leaves a stale filter manifest, reimport the unchanged reviewed tree through structured `elementor_import`; verify manifest revision, then purge, lint and recheck public filters/counts. No manual derived-meta edits or schema bypass. Reconcile all pagination pages to independent membership and title/destination inventories; repair an empty H1-backed card label through its native core-title fallback, not unrelated record backfill.

## Zero-count statistic cards

Hide a zero statistic without a layout gap → [zero-count card visibility](references/voxel/voxel-loop-authoring.md#zero-count-card-visibility).

### Count-source changes

“Site → Loop,” “Loops on page,” or post relations → [count-source selection](references/voxel/voxel-loop-authoring.md#count-source-selection) before codegen/pruning. Inspect the exemplar's binding, honor the named provider and leave ambiguous population scope pending. For second-hop counts or proposed providers, use [nested relation aggregation](references/voxel/voxel-loop-authoring.md#nested-relation-aggregation) to distinguish cursor scope from duplicate membership using an independent union.

## Section introductions and dynamic profile copy

Match a neighboring block or expose accordion content → [peer-matched field explanations](references/core/elementor-mutation-tools.md#peer-matched-field-explanations-and-reusable-sections). For a reader-facing H2 card, keep an adequate intro or add roughly three contextual sentences directly after it via [dynamic section-introduction rows](references/core/elementor-mutation-tools.md#dynamic-section-introduction-rows). Static emphasis/breaks need verified rich-text mode with a semantic paragraph; plain `p` may paint literal HTML. Preserve verified dynamic envelopes and resolve profile identity in public context, not just editor preview.

## Split introduction and topic cards

MyProof challenge/benefit sections: desktop-sticky left intro, separate white right topic cards, intro first in normal flow when collapsed. Preserve native repeater membership; pick distinct meaningful icons in actual shared consumer contexts. Conditional expressions are unproven until tested; use [sticky travel and release checks](references/verification/browser.md#sticky-split-section-acceptance).

## Shared hierarchical navigation

Footer or directory matching a mega menu → [shared navigation projections](references/voxel/voxel-loop-authoring.md#shared-navigation-projections); icon-only repair → [dynamic icons by hierarchy level](references/voxel/voxel-loop-authoring.md#dynamic-icons-in-hierarchical-navigation). For hook parity, compare the complete settled heading/card container, including sibling description spans; wait for opening animations before judging clipping.

## Computed Field states

Date-status or another computed label/variant → [one native Field row with matched precedence](references/core/elementor-mutation-tools.md#computed-field-states). Distinguish synthetic overlap/missing-input controls from published examples.

## French dynamic prepositions

For headings, captions or alt bindings, use native `.elision(de)` or supply the complete multiword prefix `.elision(autour de)`; remove the literal prefix, preserve fixed phrases such as `conditions de financement` and retain stored titles. For shared headings, compare current and parent titles; e.g. `Explorer les autres @post(post_type.plural).lowercase() @post(title).elision(autour de)` where natural. Keep sibling membership unchanged. Probe exact vowel/consonant and shared contexts, use observed apostrophes/casing, and follow [display modifier checks](references/core/elementor-mutation-tools.md#dynamic-label-modifiers) for inverse one-cell proof, readback/lint and settled desktop/mobile paint.

## Dynamic template references

Per-type template selection or shrinking `_elementor_data` → [dynamic template references](references/core/elementor-mutation-tools.md#dynamic-template-references): one `ef-wrapper` in `mode: template`, `template_id` bound by `<post type key>-<size>` (e.g. `@post(post_type.key)-large`). Reconcile changed and missing names against every eligible type; nonunique/unpublished names fail closed.

## Record-owned heading backfills

Use `workflows/content-generation.md` for H1 values. If the definition is missing, provision it then re-read retained metadata before counting gaps. Preserve existing valid headings, titles/slugs/body and historical availability context; flag article/description contradictions separately. Inventory actual H1 owners (legacy `heading` / `header_size: h1`, EF `tag.value: h1`) and repair only proven mismatched bindings, without migration. After guarded, independently reviewed apply and purge, require exact saved values and one visible main H1 per eligible canonical URL. Retain raw text and allow only proven typography differences, not wording normalization; inspect longest headings on mobile. Report registration, values, bindings and public coverage separately.

## Natural editorial writing

For reader/SERP-facing authoring or review, including delegated briefs, load `creative/humanizer` and the [applicable SEO methodology](references/voxel/claude-seo-authoring.md#the-two-mandatory-moments). Write direct, specific prose with varied structure and natural keyword placement. In French, review standalone `pas` and `disting*` in context; separately review whole paragraphs for formulaic contrasts (`X, not Y`, `ce n’est pas X mais Y`, `X ; il ne … ni …`). State the actual rule, authority, scope or consequence; swapping in `ne`, `ni` or `sans` is not a repair. These are editing signals, not AI detection. Preserve legal meaning, eligibility, exclusions, figures, citations and URLs; record necessary negatives/exact quotes as reasoned exceptions and use the owning projector for managed text. Bind independent review to the final candidate hash and re-review corrected bytes; a proposed patch is not approval. After apply, verify native readback and rendered copy.

For corpus cleanup or a surviving counterexample, follow the [human prose gate](references/voxel/claude-seo-authoring.md#human-prose-gate--authoring-and-review). Reopen the exact public passage and same pattern across the native/URL inventory, including H1, introductions, excerpts/meta, FAQ, takeaways, shared copy, captions/alt/transcripts and visible diagram text. Report lexical counts, contextual coverage and exceptions separately; keep style/meaning verdicts distinct from factual validation. Report current survivors without assuming who introduced them.

## Editorial identity and outbound-link scope

Author directory → About/editorial page in place: use [editorial trust pages](references/voxel/claude-seo-authoring.md#editorial-trust-pages) for publisher/director/contributor evidence and preserved profile eligibility. Remove links to a domain → [outbound-domain withdrawal](references/curation/content-surgery.md#outbound-domain-link-withdrawal), preserving mentions, biographies, email addresses and media sources.

## Current-first editorial reconciliation

When reviewed drafts and current content differ, export complete current records and ID → canonical URL map; retain prior drafts/evidence separately. Preserve identity, hierarchy, useful current copy, examples, tables, diagrams and FAQs; merge actual gains/corrections, prefer equivalent current wording and allow no change. Return changed fields only with exact fragments/reasons/evidence. Deduplicate sources by authoritative document identity (retain material versions), resolve editorial links by destination ID (redirect ≠ 404), preserve media URLs and deduplicate FAQ by intent. Do not pad unchanged introductions/FAQs. Bind independent review to merged bytes, baseline fingerprint and per-record verdict. Recheck preimages before manifests; re-author and re-review affected deltas on drift rather than reusing stale hashes/dry-runs. Apply via `workflows/content-generation.md`; check native content, metadata, Markdown and visitor journeys separately.

## Shared SEO presentation

Breadcrumb casing/labels or matching a Voxel modifier → [shared label transformations](references/voxel/lean-seo-crawl-permalinks.md#shared-label-transformations), including custom home/icon markup, hierarchy fallbacks, HTML/JSON-LD parity and real ancestor navigation. Preserve stored identity/URLs.

## Complete SEO setup

Default-parent or noindex only: use [per-CPT default parent](references/voxel/lean-seo-crawl-permalinks.md#per-cpt-default-parent) or [scoped CPT noindex](references/voxel/lean-seo-crawl-permalinks.md#scoped-cpt-noindex-configuration) over the broader settings workflow defaults. Freeze approved types; clarify ambiguity. Keep default config, [native parent backfill](references/voxel/lean-seo-crawl-permalinks.md#full-existing-record-parent-backfill) and canonical-URI backfill separately authorized. Complete independent mappings; a missing index blocks only its mapping and noindex instead of an index ends page creation.

Full-site: freeze editorial IDs and intended parent/URL map; local crawl blocking is independent of production indexing/publication. Use [settings verification](workflows/settings.md#phase-v--verify-every-route), [crawl URL-set contracts](references/voxel/lean-seo-crawl-permalinks.md#crawl-module--sitemap-robots-html-sitemap-noindex) and [schema acceptance](references/voxel/lean-seo-schema.md#explicit-subject-preview-acceptance). Verify metadata, canonical/legacy redirects, schema, social fallbacks and discovery separately; exercise parent/child navigation, republish the full LLM aggregate and reconcile its partitions with XML and public canonical sets. Custom author routes may need a separate console crawl. Keep sampled Lighthouse accessibility separate from author/template Axe and retain intentional local noindex.

## Offer and allowance corrections

Before pricing edits, separate allowance quantity, recurrence, storage, expiry and billing unit; monthly quota proves neither rollover nor reset date. Inventory cards, comparisons, FAQs and runnable generators; require the new claim and absence of the old on readback and rendered output. Expand FAQs during acceptance.

## Saved-setting usage audits

“Do we use this setting anywhere?” → [saved-setting inventory](references/core/saved-setting-inventory.md): read-only V3 `widgetType`/V4 `elType` and typed/responsive decoding, no visual fan-out or mutation. Separate stored uses from production/rendered use.

## Wrapper HTML semantics

Apply the [direct-main rule](references/core/rules.md#direct-main-wrapper-semantics) on every build or tag revision. For root “main,” follow [site-wide tag revisions](references/core/elementor-mutation-tools.md#site-wide-wrapper-tag-revisions) to distinguish Name, Navigator title and Tag and verify a no-op without rewriting or pruning correct documents.

## Continuous improvement cycles

“Richer/better-looking site” or open-ended continuation → [finite improvement cycles](references/core/site-composition.md#finite-improvement-cycles). Carry one frozen owner/delta through apply and desktop/mobile acceptance; audits and future scheduling are not delivery.

MyProof heading labels: use concise contextual native pills before section-introduction H2s, including shared-template headings. Reuse a suitable pill; omit redundant labels on compact self-explanatory service cards. Keep heading text/semantics, no new factual promises, and use the core dynamic-variant rule. This site direction overrides generic advice against eyebrows. Freeze owners per increment and report deferred shared owners; use [heading-adjacent label propagation](references/core/elementor-mutation-tools.md#heading-adjacent-label-propagation).

## Complete component configuration

“Configure every field” → inventory active schema branches and owners. Account for each setting as explicit, verified inherited/default, inapplicable or blocked, including labels/media, option sources and empty states. Keep missing-source provisioning/backfill separate and complete independent approved settings while scope questions remain pending. For EF filter labels/icons, use [complete filter configuration](references/core/elementor-mutation-tools.md#complete-filter-configuration-and-option-media); for date/amount bounds or sticky discoverability, use [interval filter acceptance](references/interval-filter-acceptance.md).

### Native card and label branches

- One-line/bounded dynamic label (`.truncate_lines(n)`) → [painted clamp and full-label tooltip](references/core/elementor-mutation-tools.md#dynamic-label-truncation). Looping Field visual line limits → [row overflow and hidden-item access](references/core/elementor-mutation-tools.md#looping-field-row-limits), not a query limit. Casing-only changes or all preview cards → [dynamic label modifiers](references/core/elementor-mutation-tools.md#dynamic-label-modifiers).
- Standalone label/value → native Field; related rows → native group; fixed options against shared criteria → [native `ef-card` Table](references/core/elementor-mutation-tools.md#native-comparison-tables); post-backed comparison → Comparison row. Name each independent criterion, mark unconfirmed entitlements unspecified and retain values, notes and icons. Verify headers and real off-screen column access.
- Clipping/carousel fitting → [source, paint, legibility and reachability](references/verification/browser.md#card-image-fitting--source-frame-paint-and-reachability). Enlargement/lightbox → [native zoom and keyboard lifecycle](references/verification/browser.md#native-image-enlargement). Preserve accepted fitting; set explicit accessibility accept/reject thresholds before enabling interaction. Contract wording, source feasibility, implementation and public acceptance are separate gates.

## Archive sort verification

For authored archive default sorts, trace envelopes → normalization → actual manifest builder → typed rebinding → query runner; preserve order without importing unrelated membership/scope. Reject unsupported sources, missing/unknown directions and invalid compound modes, alone and mixed in both positions. Keep an invalid sentinel and positive controls for empty optional rows, defaults and supported special modes.

Test warmed valid unsorted cache → malformed authored query and the reverse. Reject before lookup or prove identities cannot collide. Require no results or native query/registration side effects for invalid input and valid cache reuse afterward. Verify fresh and persisted manifests separately, refresh through the native owner, and test a fresh anonymous browser: a working visitor option does not prove the authored default. Traverse all pages against current sort values plus deterministic ID ties, exact cardinality and uniqueness. Repeat with keywords, visitor overrides and clearing; check default labels/relevance, and capture ID → permalink mappings per traversal.

## Success Criteria

Each task has one route and approved source owner, with named handoff artifacts where needed. Writes have rollback and authoritative readback; checked runtime surfaces have fresh evidence and explicit blocked/failed gates. For a missing widget, test the exact reported URL and its own/ancestor predicates, not a parent/hub proxy. For tabs/accordions, capture settled rendered-copy baselines; retain a failed whole-page visibility comparison even if source/full DOM copy and the changed section's visible text pass separately. Fold reusable learning into the owning workflow/reference.
