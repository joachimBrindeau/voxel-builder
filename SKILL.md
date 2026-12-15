---
name: voxel-builder
description: Use for Voxel and Elementor Framework site work.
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

Build, migrate, audit or repair Voxel/Elementor Framework V4 sites and their Voxel-specific runtime integrations: CPTs, templates, archives/search, records/relations, reviews, content and images, Lean SEO, performance and database state. This includes one-word Navigator naming and complete best-matcha.com Organization profiles (Foundation, Production, Contact and FAQ).

## When NOT to Use

Use the relevant domain workflow for generic WordPress, SEO without Voxel/EF implementation, or non-WordPress work.

## Intake And Routing

1. Resolve the site/workspace, exact target ID/URL, end state and authorization. For rendered defects, capture the element's `data-id` and nearest `data-elementor-id` on the public consumer. Treat the latter as a host lead: a loop or template include can render nodes from another document. Follow the host's template references and Voxel assignments until a published typed export contains the exact node; confirm staged state separately. If an inclusion already supplies a duplicate section, use [duplicate-section removal](references/core/elementor-mutation-tools.md#duplicate-section-removal); preserve the included host and its source separately.
2. For a node ID plus row ID, or “every header/card,” use [selected-row propagation](references/core/elementor-card-row-mutations.md#selected-row-propagation) to resolve the nested `_rid`, semantic owners and included consumers. For new wording in that one static row, follow [static row copy edits](references/core/elementor-card-row-mutations.md#static-row-copy-edits) instead of the propagation steps. Ask one focused question only if inspection cannot resolve ownership, intent or authorized scope.
3. Select one primary route per task, then load the [required contracts](#reference-index) and matching branches below. For complete-site setup, freeze [complete-site journeys](references/core/site-composition.md#complete-site-journeys) before section planning. For generated hubs, locale changes or navigation refresh, follow [managed navigation projections](references/verification/browser.md#managed-navigation-projections--preserve-published-documents); body preservation does not certify metadata or questionnaire state.

## Essential Principles

1. **One source owner, one authorized delta.** Write native Voxel config, record fields, EF data, Lean SEO settings, media or plugin source according to ownership. Field-definition provisioning, record backfill and public bindings are separate approvals. For schema-only additions across managed types, route to CPT repair and read [schema-only field provisioning](references/core/command-surface.md#schema-only-field-provisioning).
2. **MCP first; guarded writes.** Discover the writer as soon as the target and delta are known. Check that it binds the reviewed preimage at write time and leaves unrelated staged work alone. For requested local work, use the [standing wpdev CLI transport approval](references/core/command-surface.md#wpdev-mcp-vs-cli) when only the guarded CLI owner fits. Ask only for missing scope or authority, naming the affected consumers, exact edit and writer. Never bypass a refusal or infer production consent. Capture rollback evidence before mutation, centralize writes and read back the authoritative value. For tree edits, including intervening user work or failed write tails, follow [guarded recovery](references/core/elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs): distinguish persistence, lint, regeneration and purge; rebase only the approved delta with new CAS, never just refresh the expected hash. Merge/delete requires [two confirmation gates](workflows/curation.md#destructive-gate-1---review-complete-plan).
3. **Native, surface-matched output.** Use native settings, dynamic styles, tokens, layout props and source templates; no custom CSS, inline styles, ad-hoc classes, Elementor overrides or screenshot patches. Report capability gaps at the owning component/source. Verify stored state and affected runtime separately. A new/changed browser harness needs [real-entry smoke](references/verification/browser.md#harness-boundary-smoke); synthetic controls and harness errors are not public acceptance or behavioral RED.
4. **Eligibility before rendering.** For cross-site EF lint and cleanup, include only sites with Elementor Framework active. Check activation before content discovery; skip inactive sites without activating them, and report unknown activation separately. On eligible sites, include both classic and atomic owners. For scoped assignments, identity fallbacks or “every single template,” use [eligibility and active-owner inventory](references/voxel/template-eligibility.md). Separate active CPT replacements from legacy taxonomies, prove record linkage (names, images or post authors alone do not), and test populated and sparse controls.
5. **Preservation is its own gate.** For native Publish/Update, follow [native editor save preservation](references/core/elementor-mutation-tools.md#native-editor-save-preservation) for tree/core snapshots and guarded recovery; restoration does not pass the save gate. Recheck untouched-content fingerprints at handoff as well as after import. Keep the immediate verdict, itemize later drift by record/field, preserve non-task edits and attribute them only with evidence.

## Primary Route Ownership

| Exclusive primary intent / source owner | Distinctive request signals | Workflow |
|---|---|---|
| Read-only diagnosis of a rendered page/template | audit, review, inspect, what is wrong | `workflows/audit.md`; for one node’s ignored conditions, start with [loop filter diagnosis](references/voxel/voxel-loop-authoring.md#loop-filter-diagnosis). |
| Create a new Voxel CPT definition | create/new CPT, blueprint from scratch | `workflows/cpt-lifecycle.md` |
| Extend or repair an existing CPT definition/runtime, including renaming a CPT/taxonomy **key** | add field across managed types, field drift, missing CPT, template resolution, registration; rename CPT/taxonomy key, change post-type slug/key | `workflows/cpt-repair.md` |
| Converge CPT field-definition UX metadata recursively | description/placeholder/limits, repeater subfields, blueprint/live metadata alignment, self-documenting forms | `workflows/field-metadata.md` |
| Convert legacy Elementor data to EF V4 | migrate, V3 to V4, legacy containers/widgets | `workflows/migrate.md` |
| Name Elementor nodes only | Navigator/Structure labels, name every node, one-word names, site-wide page/template naming | `workflows/node-naming.md` |
| Create or change general EF `_elementor_data` | build template/page, wrapper, feed, loop, card tree; [move an existing button between cards](references/core/elementor-card-row-mutations.md#card-action-grouping) | `workflows/build.md` |
| Create or split CPT preview-card sizes | Register each requested size on the actual CPT and make large the default unless another default or a detached copy is requested; publishing the Elementor documents alone does not register them. | `workflows/preview-cards.md`; for an existing layout plus a historical variant, [fork from a revision](references/ef/card-scaffolding.md#fork-a-card-from-a-revision) instead of scaffolding |
| Port an artifact between sites or CPTs and adapt it | copy/clone page, template, section, widget; translate; replace a single from a donor; retarget CPT fields | `workflows/site-port.md` |
| Create or repair an archive/search page | archive, search root, `recherche/*` | `workflows/archive-search-pages.md` |
| Extract/refresh the reusable section store | save/extract/reuse section template | `workflows/section-templates.md` |
| Define only `ts_actions` / navbar action rows | create or change an action strip, not the placement of an existing `content_blocks` group | `workflows/card-actions.md` |
| Apply a documented defect-class repair | known bug, action-row loop, cascade signature | `workflows/fix-known.md` |
| Mutate Voxel records, fields, relations, users, or visible copy | create/edit/merge/delete entity, content surgery, excerpt batch, per-page/record `@post(icon)` | `workflows/curation.md`; for record icons, [assignment preflight](references/icons/material-symbols/lookup-and-repair.md#assign-icons-to-voxel-records) |
| Research, author, validate, and optionally apply a complete matcha brand Organization profile | organization profile, matcha brand profile, metadescription + tagline + history + production + contacts + FAQ | `workflows/organization-profile.md` |
| Complete imported Video records from source evidence | video backfill, transcript, presenter, service, FAQ, imported drafts | `workflows/video-content-backfill.md` |
| Author visible FAQ rows for existing content | FAQ questions/answers, improve FAQ | `workflows/faq-authoring.md` |
| Author the visible summary block above an article | key takeaways, TL;DR, in brief, summary box, takeaways field | `workflows/key-takeaways.md` |
| Research, populate, or audit entity-equivalence links | sameAs, Wikipedia/Wikidata identity, official profiles, knowledge-graph links | `workflows/identity-linking.md` |
| Author or revise CPT content; [publish locally by default](workflows/content-generation.md#delivery-mode) | glossary entries (single or batch), articles, definition, hook, excerpt, sources, h1, body copy | `workflows/content-generation.md` |
| Review/QA existing CPT field content against spec | audit/score/verify field content quality, prove backfill quality | `workflows/content-review.md` |
| Scan all Voxel records and registered taxonomy terms for resumable integrity evidence | database-wide integrity, resumable scan, checkpoint, orphan relations/media, duplicate bodies | `workflows/integrity-loop.md` |
| Derive canonical service into city child | geolocate service, city version, geo-child, page à `<ville>`, mirror service under city | `workflows/geolocation.md` + `references/voxel/seo-geolocation-pages.md` |
| Generate/optimize/attach content images | featured, hero, OG, unique image | `workflows/image-generation.md` |
| Configure or debug Lean SEO output | metadata, schema, markdown, sitemap membership, permalink, redirect, verification tag | `workflows/settings.md` |
| Create or align the WordPress admin menu | lean-admin, Content menu, standardized CPT submenu, missing CPT menu | `workflows/admin-menu.md` |
| Improve measured runtime performance | Lighthouse, CWV, N+1, payload, generated CSS, cache | `workflows/performance.md` |
| Audit or clean database state | database cleanup, orphan rows, dangling relationships, revisions, autoload, cron, plugin residue, optimize | `workflows/database-cleanup.md` |
| Audit and converge the Cloudflare edge (SSL/TLS, DNS, cache, Worker, crawlability) | cloudflare, edge, CDN, DNSSEC, CAA, cache rule, WAF, `a.<domain>` analytics proxy | `workflows/cloudflare.md` |
| Set/change the EF brand color palette | brand color, primary/accent green, brand purple, `--ef-color-*`, `_light` tint, match production colors | `workflows/design-tokens.md` |
| Replace legacy icons across owners | site-wide icon cleanup, broken icon cells, Voxel menu and post-type icons | [Icon repair](references/icons/material-symbols/lookup-and-repair.md#replace-legacy-icons-across-owners); load `elementor-framework-icon-system` for rendering and subset checks |
| Populate/repair taxonomy **term** icons (`voxel_icon` term meta) | term icon, taxonomy icon, tag icon, icons for all terms | [Term icons](references/icons/material-symbols/lookup-and-repair.md#populate-taxonomy-term-icons) |
| Lookup only; no mutation or full audit | schema shape, icon name, Voxel version/feature | `references/README.md` |

### Route Precedence

1. An explicit narrow artifact route (actions, archive, complete Organization profile, FAQ, image, geo, section store) wins over generic build/curation. Migration wins over build; new CPT creation wins over CPT repair. A directory of people resolves its record owner (role + `profile` vs dedicated CPT) before CPT creation applies.
2. Audit is read-only. For configured-field emptiness across CPTs, use `wordpress-content-operations` §Audit configured field usage for per-type, all-status and storage-owner evidence; `voxel:empty` is not a deletion verdict. A change request starts in the owning workflow's baseline phase, not audit.
3. Sequence composite tasks by source owner. Hand off a named artifact only after the previous route's exit gate passes.

## Voxel-specific branches

Select the branch that owns the requested change. For code-level changes, use the workspace's engineering and test rules; this skill does not authorize vendor edits or live writes.

| Request signal | Start here |
|---|---|
| Show Voxel Main templates in additional CPT editor tabs without registering them | [Native editor projection](references/voxel/template-resolution.md#editor-discoverability-versus-registration); this is adapter work, not an assignment change. |
| Give Voxel repeater rows independent editable icons; verify optional icon spacing or picker | [Repeater-row icon binding](references/icons/material-symbols/lookup-and-repair.md#bind-icons-per-voxel-repeater-row), then CPT repair → curation → build for the separately approved deltas. |
| Missing tooltip on a native Voxel claim button/pill; tooltip-only text row | [Native action tooltip ownership](references/ef/actions.md#native-action-tooltip-ownership); use Card actions for authored action rows, owning EF code for renderer defects. |
| Filter a service collection by the current region of its related companies | [Regional service filters](references/voxel/voxel-loop-authoring.md#regional-service-filters) under Build's guarded existing-data path. |
| Cap or rank sibling/related recommendations, or hide the section when no eligible links remain | [Bounded recommendations](references/voxel/voxel-loop-authoring.md#bounded-recommendations) under Build's guarded existing-data path. |
| Filter private account proposals by related request or exclude the current proposal | [Private owned relation constraints](references/voxel/voxel-loop-authoring.md#private-owned-relation-constraints); use the owning query code for capability changes, never a public index. |
| Trace native review submission, category rating profiles, imported reviews or upgrade drift | [Review architecture and verification](references/voxel/voxel-timeline-social.md#review-architecture-and-verification), read-only unless a separate change is authorized. |
| Allow a related buyer to update only the decision field through Voxel actions and forms | [Participant field writes](references/voxel/transactional-cpt-recipe.md#participant-field-writes). |
| Prove withdrawal of access to Voxel private proposal downloads | [Private attachment revocation](references/voxel/transactional-cpt-recipe.md#private-attachment-revocation). |
| Card limit, overflow template, directory registration wall or guest map access | Use **Feed → Card limit** and **Overflow template** on the immediate parent of a looped Template wrapper. Keep the repeated template on the child. For registration, select a designed sign-in card explicitly. See [guest gating](references/voxel/guest-gating.md) for cap behavior, map metering, SEO and staging checks. |

## Fallback Routing

If no row matches, ask for the target, source owner and intended change; do not invent a route.

## Reference Index

Always load [core rules](references/core/rules.md). Read the selected workflow and only the triggered references it or this router names. Load [criteria](references/core/criteria.md), [bounded dispatch](references/core/parallel-dispatch.md) and [named briefs](references/subagents/README.md) when the workflow calls for planning, criteria review or fan-out. Use the [workflow index](workflows/README.md) to check ownership and the [topic index](references/README.md) for post-routing lookup; lateral links are optional. Reusable section starts: [template store](templates/README.md) and [catalogue](templates/index.md); a starter tree is not the spec.

## Orchestrator Contract

Parallelize independent work by default. For multi-section layout reuse, run donor matching and target preservation checks concurrently against one published snapshot. After plan review, dispatch disjoint section builds in parallel while the coordinator prepares the merge checks and exercises the browser baseline.

The main agent owns routing, required reads, shared CLI context, snapshots, conflicts, gates, authoritative writes and final verification. Delegate only declared named briefs; otherwise run directly. [Bounded dispatch](references/core/parallel-dispatch.md) owns 5–10 homogeneous, independently rejectable leaves per worker, capped waves, non-overlapping ownership, parent-shell assembly and retries. If a declared specialist cannot run, execute the same scopes inline and record `subagent-runtime-unavailable`. An explicit one-worker-per-CPT request overrides batching for frozen read-only CPT scopes, not the wave cap; report actual dispatched/completed and pending counts separately.

- **Checkpoint and resume.** Record owners, artifact paths, completed gates, blockers and next action. Refresh only volatile inputs; reuse pending audits. If a prerequisite worker is still running, finish independent work, record the dependency and yield with a waiting status. Consume the delivered result before advancing. Preparation, preflight, applied/readback and browser acceptance are distinct states.
- **Bind complete, immutable evidence.** Use new paths for reruns, verify full parse and hashes independently of runtime freshness, and pin dependencies before/after capture and immediately before writes. [Reviewed-plan binding](references/core/elementor-mutation-tools.md#reviewed-plan-artifact-binding) owns pre-gate/final hashes and Blueprint correction; [concurrent reconciliation](references/core/elementor-mutation-tools.md#concurrent-renderer-and-schema-reconciliation) owns stale schema/renderer evidence and targeted reruns. Hold on drift; retain unaffected passes and coordinate a stable window if inputs move again. Equal fresh BEFORE output is not apply authorization or AFTER acceptance. [Browser evidence transport](references/verification/browser.md#persist-complete-acceptance-evidence) owns artifact capture and parsing. Propagate every combined shell failure; cleanup must not mask it.
- **Replay and assembly.** Inspect checker write effects before replay; an exclusive-create collision proves neither evidence failure nor a rerun. Verify the existing report independently and record the actual checker status. Check top-level shape and exact leaf IDs/count before aggregation (array vs envelope). Give content authors/reviewers scratch JSON paths; require absolute path, record count, SHA-256, exact IDs and reviewed values. Validate complete receipt-resolved trees, not empty parent shells. Field-definition UX → `voxel-field-metadata-author`; record content → `voxel-content-author`; unknown field support → read-only `voxel-schema-detective`.
- **Strict read-only scope.** `elementor:export` may write backups. For no-repo-write reviews use the [stdout-only metadata read](references/curation/content-surgery.md#workflow) or an inspected MCP export. Confirm side effects before delegation and keep evidence in assigned scratch.

## Editorial image runs

**Complete articles and glossary entries, even a one-record pilot:** use the same [editorial media contract](references/voxel/editorial-image-run-gates.md#editorial-media-contract). Require a topic-specific native Voxel icon and a distinct, approved WordPress featured image. Load `elementor-framework-icon-system`, `seo-image-gen` and `seo-images`. Pass new attachment titles and alt text through the mandatory n8n Humanizer and independent review before import. Verify both assignments on the record before publishing, then check their actual desktop and mobile consumers. A passing text or SEO review alone never completes the entry.

Keep field-only requests narrow. For a media repair, preserve approved copy and valid assets. For all image work, apply the [run gates](references/voxel/editorial-image-run-gates.md) before generation, QA or import.

`seo-image-gen` owns generic prompt craft (prose brief, camera-led composition, positive framing) and post-processing (WebP, byte budget); the voxel-builder references carry only site-specific deltas, so add a rule there only when `seo-image-gen` lacks it. Judge generated pixels against the [hard gates](references/voxel/image-generation.md#qa-acceptance) only: prompt-detail fidelity, character gender, approximate gesture, cut hair and crops the template hides are notes, not rejections. Over-strict fidelity QA burns generations on images a reader would accept.

## Homepage composition

For substantial homepage work or editorial guide hubs, use [homepage composition](references/core/site-composition.md#homepage-composition): preserve accepted identity and prioritize the visitor's first useful route over another token pass.

## Donor-based template replacement

Named donor or real command copy before adaptation → [site port](workflows/site-port.md) plus [donor-based single replacement](references/core/elementor-mutation-tools.md#donor-based-single-replacement), which owns detached command copies, immutable equality receipts, semantic rebinding, scoped retirement and acceptance. Template scope preserves records and unrelated archives/shared owners.

- For target navigation, use `@post(hierarchy-children)` on the repeated host with the appropriate target card per [loop source rules](references/voxel/voxel-loop-authoring.md#choose-the-loop-source). Reset cloned HTML IDs separately from node/row IDs. Verify nested [action handler payloads](references/ef/actions.md#common-patterns-by-use-case), including `scroll_to_section` → `action_payload.value.scroll_to`; resolve source-local IDs on the target. Verify actual anchor and parent/child clicks; parent badges are either verified parent-permalink actions or labels.
- For logo substitutions, inspect target image fields and relation membership; preserve empty records, suppress empty media and its shell, and distinguish zero-state from positive paint. No backfill in template-only scope.
- For stale filters/counts, first exercise editor-equivalent save with preservation checks. If exact tree readback still leaves a stale filter manifest, use the [manifest reconciliation route](references/core/command-surface.md#write--verify) with the reviewed preimage guard, then verify the manifest revision, purge, lint and recheck public filters/counts. No manual derived-meta edits or schema bypass. Reconcile all pagination pages to independent membership and title/destination inventories; repair an empty H1-backed card label through its native core-title fallback, not unrelated record backfill.

## Zero-count statistic cards

Hide a zero statistic without a layout gap → [zero-count card visibility](references/voxel/voxel-loop-authoring.md#zero-count-card-visibility).

## Glossary hubs

Keep MyProof’s full A–Z navigation and letter groups, including unused letters, even when the glossary is small. Match the published Klarc and Best Matcha layout: sticky desktop index beside a three-column term grid, index above the terms on mobile. Do not trade this structure for quicker access to a flat list of definitions. Follow [alphabetical glossary indexes](references/core/site-composition.md#alphabetical-glossary-indexes) for the nested loops and interaction checks.

## Card media placement

In alternating text/photo sections, place the CTA beneath its explanatory text, aligned with the copy, not beneath the photo. For “same for the following section,” find the next section in rendered order and follow its **text card**, even when the columns swap sides. Keep the image order and verify both sections together after the [native group move](references/core/elementor-card-row-mutations.md#card-action-grouping). Change only the requested sections.

Use native Main or Edge placement for standalone Card media, never Content Flow (`inline`). Set placement explicitly even for a URL-only video: a sparse row can validate but never render. Keep requested text-only section headers free of media and use default cover for module carousel images unless otherwise requested. For a record logo on a preview edge or post pills over main media, use [preview-card surfaces](references/core/elementor-card-surfaces.md#preview-card-surfaces); change the existing surface and binding, not the card family or global CSS. See [native text and media row capabilities](references/core/elementor-card-surfaces.md#native-text-and-media-row-capabilities) for other media rows.

## Stray empty-list placeholders

A visitor-facing "Aucun élément à afficher / This list is empty" box comes from an `ef-card`/`ef-wrapper` loop whose `empty_icon`/`empty_title`/`empty_subtitle` fall back to schema defaults when unset. Find the owning element via the box's nearest `[data-id]`, locate the document with a `_elementor_data LIKE '%<id>%'` lookup (often a shared `elementor_library` section), and read the loop's `behavior.loop` + `behavior.query.filters`: a loop that can never match on its consumers (e.g. siblings filtered to `page`/`post` on directory pages) is the cause. Fix at that element by setting all three keys to `{"$$type":"string","value":""}` (empty markup renders nothing) through `elementor:apply-data`: `--prepare` (its stdout has a text prefix; parse from the first `{` into the strict manifest) → `--yes --rollback=<new path>` → `./wpdev purge <site>`. Verify in the browser across several consumers that `.ef-loop-empty` count is 0 inside the section and sibling cards still render. Changing the plugin-wide default instead is a code change with tests.

### Count-source changes

Count badge in a navbar/mega-menu label ("like site X"): copy the exemplar header's label expression, not a hand-written number. The pattern is `<Label> @site(loop_<cpt key>.id).count().highlight()` on the root `ef-mega-row` label; `highlight()` is the Voxel Addon modifier that wraps the value in `<mark class="ef-highlight">`. Before writing, probe `\Voxel\render()` of the exact expression on the target site and compare it with the published count, then do one guarded header write (export preimage, validate, compare against that preimage at write time, read back, purge) and check that no raw `@site` text leaks into the desktop or mobile navbar.

“Site → Loop,” “Loops on page,” or post relations → [count-source selection](references/voxel/voxel-loop-authoring.md#count-source-selection) before codegen/pruning. Inspect the exemplar's binding, honor the named provider and leave ambiguous population scope pending. For second-hop counts or proposed providers, use [nested relation aggregation](references/voxel/voxel-loop-authoring.md#nested-relation-aggregation) to distinguish cursor scope from duplicate membership using an independent union.

## Section introductions and dynamic profile copy

Match a neighboring block or expose accordion content → [peer-matched field explanations](references/core/elementor-mutation-tools.md#peer-matched-field-explanations-and-reusable-sections). For a reader-facing H2 card, keep an adequate intro or add roughly three contextual sentences directly after it via [dynamic section-introduction rows](references/core/elementor-mutation-tools.md#dynamic-section-introduction-rows). Static emphasis/breaks need verified rich-text mode with a semantic paragraph; plain `p` may paint literal HTML. Preserve verified dynamic envelopes and resolve profile identity in public context, not just editor preview.

## Split introduction and topic cards

MyProof challenge/benefit sections: keep the left introduction sticky on desktop and first in normal flow when stacked. For **Avantages**, include a native top-edge icon, pill, H2 and short explanatory paragraph. Keep separate white topic cards on the right, with **Own height off** on the repeated `ef-card` so each grid row stretches evenly. Preserve repeater membership and existing conditional media. Check the [shared intro and grid](references/core/elementor-card-row-mutations.md#shared-benefit-grids), then [verify alignment and sticky travel](references/verification/browser-layout-patterns.md#sticky-split-section-acceptance).

MyProof **Horodatage** benefits: lead with **Paternité**, **Intégrité**, **Antériorité**, in that order. Ground each in the sector’s actual documents and decisions. Link authorship to signed drafts or exchanges, integrity to matching file fingerprints, and prior existence to a version timestamped before a named event. Keep a fourth card where present for a practical use such as an audit. A timestamp alone does not establish who wrote a file, when a transaction happened or whether it complied with regulations. Apply this [editorial test](references/voxel/claude-seo-authoring.md#sector-specific-proof-claims) only to timestamping records, not every consumer of the shared layout.

## Shared hierarchical navigation

Footer or directory matching a mega menu → [shared navigation projections](references/voxel/voxel-loop-authoring.md#shared-navigation-projections).

Footer with missing or desktop-only padding: inspect the footer document's root `ef-wrapper` `tag`. Automatic section padding (`--ef-section-footer` block padding, with inline padding aligned to the container) applies only to `tag: footer` (`ef-wrapper-tag--footer`) at every breakpoint. A ported `div` root that relies on the per-breakpoint `padding` switch stays unpadded wherever the switch is unset, usually mobile. Fix it by setting the root tag to `footer`, as on best-matcha, my-proof and fonds-publics; do not add padding values. Measure computed padding and the first-child left edge against the navbar logo at 1440, 900 and 390 px.

One link in a footer or nav loop rendering smaller than its siblings: read the nested `content_blocks` rows for a `style` such as `small` on a deeper `@children(post)` level. Donors style third-level article rows small; on a target where that level holds a single record, it reads as a defect. Remove the row's `style` key so it inherits the sibling size, rather than restyling it. Write with `elementor:apply-data` (`--prepare` → dry run → `--yes --rollback`), then read back and purge. Prove the result with the computed font size of every `.ef-icon-text__label` per breakpoint, not a screenshot alone.

Loop labels render but their links do not → [missing loop permalinks](references/voxel/voxel-loop-authoring.md#missing-loop-permalinks) before editing. Icon-only repair → [dynamic icons by hierarchy level](references/voxel/voxel-loop-authoring.md#dynamic-icons-in-hierarchical-navigation). For hook parity, compare the complete settled heading/card container, including sibling description spans; wait for opening animations before judging clipping.

## Computed Field states

Date-status or another computed label/variant → [one native Field row with matched precedence](references/core/elementor-mutation-tools.md#computed-field-states). Distinguish synthetic overlap/missing-input controls from published examples.

## French dynamic prepositions

For headings, captions or alt bindings, use native `.elision(de)` or supply the complete multiword prefix `.elision(autour de)`; remove the literal prefix, preserve fixed phrases such as `conditions de financement` and retain stored titles. For shared headings, compare current and parent titles; e.g. `Explorer les autres @post(post_type.plural).lowercase() @post(title).elision(autour de)` where natural. Keep sibling membership unchanged. Probe exact vowel/consonant and shared contexts, use observed apostrophes/casing, and follow [display modifier checks](references/core/elementor-mutation-tools.md#dynamic-label-modifiers) for inverse one-cell proof, readback/lint and settled desktop/mobile paint.

## Dynamic template references

Per-type template selection or shrinking `_elementor_data` → [dynamic template references](references/core/elementor-mutation-tools.md#dynamic-template-references): one `ef-wrapper` in `mode: template`, `template_id` bound by `<post type key>-<size>` (e.g. `@post(post_type.key)-large`). Reconcile changed and missing names against every eligible type; nonunique/unpublished names fail closed.

## Record-owned heading backfills

Use `workflows/content-generation.md` for H1 values. If the definition is missing, provision it then re-read retained metadata before counting gaps. Preserve existing valid headings, titles/slugs/body and historical availability context; flag article/description contradictions separately. Inventory actual H1 owners (legacy `heading` / `header_size: h1`, EF `tag.value: h1`) and repair only proven mismatched bindings, without migration. After guarded, independently reviewed apply and purge, require exact saved values and one visible main H1 per eligible canonical URL. Retain raw text and allow only proven typography differences, not wording normalization; inspect longest headings on mobile. Report registration, values, bindings and public coverage separately.

## Natural editorial writing

**Delivery:** Publish requested, fully accepted content on verified local `.test` sites by default, one record at a time as soon as its own text, image, alt and icon pass; never hold an accepted record for its siblings or ask again. Hold incomplete records. Honor explicit draft, preview or no-write instructions. Research alone authorizes no creation; remote publication and deployment need separate approval. See [delivery mode](workflows/content-generation.md#delivery-mode).

**Every route:** send all newly authored reader-facing copy, including short fields and translations, through the [mandatory n8n Humanizer](references/voxel/claude-seo-authoring.md#mandatory-n8n-humanizer) before independent review, delivery or any site write. The local skill is a drafting aid, not a substitute. Missing or stale evidence blocks the affected record.

For reader/SERP-facing authoring or review, including delegated briefs, load `creative/humanizer` and the [applicable SEO methodology](references/voxel/claude-seo-authoring.md#the-two-mandatory-moments). Write direct, specific prose with varied structure and natural keyword placement. In French, review standalone `pas` and `disting*` in context; separately review whole paragraphs for formulaic contrasts (`X, not Y`, `ce n’est pas X mais Y`, `X ; il ne … ni …`). State the actual rule, authority, scope or consequence; swapping in `ne`, `ni` or `sans` is not a repair. These are editing signals, not AI detection. Preserve legal meaning, eligibility, exclusions, figures, citations and URLs; record necessary negatives/exact quotes as reasoned exceptions and use the owning projector for managed text. Bind independent review to the final candidate hash and re-review corrected bytes; a proposed patch is not approval. After apply, verify native readback and rendered copy.

For corpus cleanup or a surviving counterexample, follow the [human prose gate](references/voxel/claude-seo-authoring.md#human-prose-gate--authoring-and-review). Reopen the exact public passage and same pattern across the native/URL inventory, including H1, introductions, excerpts/meta, FAQ, takeaways, shared copy, captions/alt/transcripts and visible diagram text. Report lexical counts, contextual coverage and exceptions separately; keep style/meaning verdicts distinct from factual validation. Report current survivors without assuming who introduced them.

### Call-to-action bodies

The paragraph between a CTA heading and its buttons says what the visitor gains and invites the action, in one or two sentences. Guidance on how to fill in the request (which plan to name, what to put in the message) is form or modal copy; in a CTA card the user rejects it as not CTA text. Read the card's pill, heading, button labels and destinations first so the body agrees with them, and reuse promises the site already makes: no instant access, trial, figure or guarantee the product pages do not state. A shared CTA template must stay true on every consumer type that includes it.

### Public copy never shows the verification work

Record copy (one-line, introduction, description, FAQ, excerpt, territory hooks and meta descriptions) is published for readers and search engines; the user's goal is SEO, so it must never look like an AI's working notes. Write only what is established, in the indicative. Never publish doubt or meta-talk: “reste à confirmer”, “n’est pas précisé”, “n’a pu être confirmé”, “semble”, “est répertoriée à”, “selon la liste”, “la fiche”, “cet annuaire”, “faites confirmer le lieu (exact)”. A missing fact is researched or left out silently; source conflicts and reservations belong in the author's flags/notes, not the text. Put this rule and its banned patterns in the author brief and the validator before the first wave, because source-cautious briefs (“no invented facts”) push authors to confess uncertainty in the copy; after each wave, scan the stored copy corpus-wide for the same patterns, reading each field from the column that actually stores it (a Voxel `description` lives in `post_content`, not in a `description` meta key — a scan of the meta key reports a clean corpus while every body still hedges). Completeness beats purity for practical fields: accept the establishment switchboard when no direct number exists, and outpatient-desk hours when the unit publishes none.

## Editorial identity and outbound-link scope

Author directory → About/editorial page in place: use [editorial trust pages](references/voxel/claude-seo-authoring.md#editorial-trust-pages) for publisher/director/contributor evidence and preserved profile eligibility. Remove links to a domain → [outbound-domain withdrawal](references/curation/content-surgery.md#outbound-domain-link-withdrawal), preserving mentions, biographies, email addresses and media sources.

## Directories of people

Directory/annuaire of practitioners, experts or members → read [directory of people](references/voxel/role-backed-directory.md) before routing to CPT creation. Ask two separate questions: who creates the listing (the people or the owner), and what the record is. When the site already has a listing type, default to a dedicated CPT modelled on it, self-submitted through a public form with native pending moderation; role plus native `profile` is the lighter alternative, not the default. State the reading of ambiguous audience words (e.g. "private") and confirm it.

## Advisory answers

For "how would you build X" questions, read the state at the requested scope first: site state for site work, plugin defaults and fallback paths for reusable capabilities. Route default GEO automation to `seo-geo` → WordPress plugin defaults; defer site-specific mappings until the baseline is identified. Answer in the user's language with one recommendation, the alternative it beats, and the questions that would change it. Label source-only findings as unverified at runtime. Before listing behaviour as work to build, check the native owner for existing support. Do not mutate anything.

## Enriching ingested records

“Complete/correct/improve every record” on a CPT fed by an importer (n8n, sheet, open-data feed) → [ingested-record enrichment](references/curation/ingested-record-enrichment.md) before building author packets: trace the pipeline and per-field provenance, reconcile upstream rows to records, probe writer support per field type, then pilot one batch through a scripted gate. With autonomy granted over the tooling, a writer that refuses a native field type is fixed at its owner (test first, committed) instead of parked as a gap. Each returned wave passes the scripted gate plus an orchestrator re-fetch of cited pages before a rollback-bundled apply and full readback. The list the user manages through the pipeline is the source of truth for every value it carries; websites only complete what it lacks, and a contradicting web value is flagged, never written. Doubtful cases are not parked for the user: flagged addresses, misfiled parents, dead sources and unresolved types get their own research pass and are corrected ([resolving flags](references/curation/ingested-record-enrichment.md#7-resolve-flags-and-doubtful-cases)); only merge/delete still waits for the destructive gates. Before telling the user a record has no list row, search every row and column by commune and establishment: satellite rows carry no registry identifier, and the user knows the list. After the copy waves, run a whole-corpus gap pass on practical fields (emptiness and implausible values) and only then write territory/listing pages, which must stay at least as rich as before and target the head term their title and H1 carry, with the generic pathway sourced from opened official pages ([gap pass](references/curation/ingested-record-enrichment.md#8-gap-pass-and-listing-pages)); confirm on a fetched page which stored field the emitted meta description comes from before rewriting it, because a Lean SEO override outranks the Voxel field. An SEO-skill improvement request fans out read-only audits and fixes only record-level findings directly ([SEO audit pass](references/curation/ingested-record-enrichment.md#9-seo-audit-pass)); a request to improve formatting (lists, tables, keywords) is a [format-only pass](references/curation/ingested-record-enrichment.md#format-only-seo-pass) whose gate rejects any new fact. The user wants records as complete as possible: a sourced rewrite must not end up shorter than the copy it replaces, so carry the old copy into packets and keep its confirmed facts ([volume floor](references/curation/ingested-record-enrichment.md#5-packets-brief-and-gate)). For speed on the local site, maximize concurrent workers and, when the user allows it, let them publish through one gated script ([worker self-publish](references/curation/ingested-record-enrichment.md#worker-self-publish-when-the-user-allows-writes-on-the-local-site)).

Which territory pages should exist is decided by search demand, not by structure count: measure real query volumes per locality before adding, deleting or merging commune pages, check the managed n8n tables before deleting one, and merge big-city arrondissement pages into one city page ([territory pages by search demand](references/curation/ingested-record-enrichment.md#which-territory-pages-exist-search-demand-not-structure-count), [arrondissement merge](references/curation/ingested-record-enrichment.md#merging-arrondissement-pages-into-one-city-page)). A suspect record (body, title and contacts describing different establishments, or contacts of another unit) is verified as a whole against official sources; with no service at that place, draft it and 301 it to the fiche that really provides the service.

## Current-first editorial reconciliation

When reviewed drafts and current content differ, export complete current records and ID → canonical URL map; retain prior drafts/evidence separately. Preserve identity, hierarchy, useful current copy, examples, tables, diagrams and FAQs; merge actual gains/corrections, prefer equivalent current wording and allow no change. Return changed fields only with exact fragments/reasons/evidence. Deduplicate sources by authoritative document identity (retain material versions), resolve editorial links by destination ID (redirect ≠ 404), preserve media URLs and deduplicate FAQ by intent. Do not pad unchanged introductions/FAQs. Bind independent review to merged bytes, baseline fingerprint and per-record verdict. Recheck preimages before manifests; re-author and re-review affected deltas on drift rather than reusing stale hashes/dry-runs. Apply via `workflows/content-generation.md`; check native content, metadata, Markdown and visitor journeys separately.

## Shared SEO presentation

For source citations, retain the publication date and format it in the site's language at the precision actually supplied. In a Voxel text binding, compare the raw value with its own `.date_format(Y-m-d)` before displaying `.date_format(j F Y)`; otherwise compare with `.date_format(Y-m)` before displaying `.date_format(F Y)`. Pass years and free text through unchanged. A parseable month is not evidence of a day. Keep consultation dates separate. Verify a month-only reference and a full date in the public table, not just the saved expression.

Breadcrumb casing/labels or matching a Voxel modifier → [shared label transformations](references/voxel/lean-seo-crawl-permalinks.md#shared-label-transformations), including custom home/icon markup, hierarchy fallbacks, HTML/JSON-LD parity and real ancestor navigation. Preserve stored identity/URLs.

Match another site's HTML sitemap → start in [site port](workflows/site-port.md) with the [HTML sitemap recipe](references/voxel/lean-seo-crawl-permalinks.md#html-sitemap-page-port). Change crawl settings only if the requested delta is discovery membership, not page presentation.

## Complete SEO setup

Default-parent or noindex only: use [per-CPT default parent](references/voxel/lean-seo-crawl-permalinks.md#per-cpt-default-parent) or [scoped CPT noindex](references/voxel/lean-seo-crawl-permalinks.md#scoped-cpt-noindex-configuration) over the broader settings workflow defaults. Freeze approved types; clarify ambiguity. Keep default config, [native parent backfill](references/voxel/lean-seo-crawl-permalinks.md#full-existing-record-parent-backfill) and canonical-URI backfill separately authorized. Complete independent mappings; a missing index blocks only its mapping and noindex instead of an index ends page creation.

Full-site: freeze editorial IDs and intended parent/URL map; local crawl blocking is independent of production indexing/publication. Use [settings verification](workflows/settings.md#phase-v--verify-every-route), [crawl URL-set contracts](references/voxel/lean-seo-crawl-permalinks.md#crawl-module--sitemap-robots-html-sitemap-noindex) and [schema acceptance](references/voxel/lean-seo-schema.md#explicit-subject-preview-acceptance). Verify metadata, canonical/legacy redirects, schema, social fallbacks and discovery separately; exercise parent/child navigation, republish the full LLM aggregate and reconcile its partitions with XML and public canonical sets. Custom author routes may need a separate console crawl. Keep sampled Lighthouse accessibility separate from author/template Axe and retain intentional local noindex.

Before a production domain switches to the local build, compare the two sitemaps with [local vs production sitemap parity](references/voxel/lean-seo-crawl-permalinks.md#local-vs-production-sitemap-parity). Check the trailing-slash policy first. After cutover, or for a full SEO audit of a migrated site, run the [post-cutover audit against the replaced site](references/voxel/lean-seo-crawl-permalinks.md#post-cutover-audit-against-the-replaced-site).

## Offer and allowance corrections

Before pricing edits, separate allowance quantity, recurrence, storage, expiry and billing unit; monthly quota proves neither rollover nor reset date. Inventory cards, comparisons, FAQs and runnable generators; require the new claim and absence of the old on readback and rendered output. Expand FAQs during acceptance.

## Saved-setting usage audits

“Do we use this setting anywhere?” or “Which settings are hardcoded to their defaults?” → [saved-setting inventory](references/core/saved-setting-inventory.md). Keep literal inventory, safe removal and runtime equivalence separate. For recurrence prevention, follow the [writer and reader audit](references/core/saved-setting-inventory.md#recurrence-audit) instead of repeating cleanup.

## Wrapper HTML semantics

Apply the [direct-main rule](references/core/rules.md#direct-main-wrapper-semantics) on every build or tag revision. For root “main,” follow [site-wide tag revisions](references/core/elementor-mutation-tools.md#site-wide-wrapper-tag-revisions) to distinguish Name, Navigator title and Tag and verify a no-op without rewriting or pruning correct documents.

## Continuous improvement cycles

“Richer/better-looking site” or open-ended continuation → [finite improvement cycles](references/core/site-composition.md#finite-improvement-cycles). Carry one frozen owner/delta through apply and desktop/mobile acceptance; audits and future scheduling are not delivery.

MyProof heading labels: use concise contextual native pills before section-introduction H2s, including shared-template headings. Reuse a suitable pill; omit redundant labels on compact self-explanatory service cards. Keep heading text/semantics, no new factual promises, and use the core dynamic-variant rule. This site direction overrides generic advice against eyebrows. Freeze owners per increment and report deferred shared owners; use [heading-adjacent label propagation](references/core/elementor-mutation-tools.md#heading-adjacent-label-propagation).

## Complete component configuration

“Configure every field” → inventory active schema branches and owners. Account for each setting as explicit, verified inherited/default, inapplicable or blocked, including labels/media, option sources and empty states. Keep missing-source provisioning/backfill separate and complete independent approved settings while scope questions remain pending. For EF filter labels/icons, use [complete filter configuration](references/core/elementor-mutation-tools.md#complete-filter-configuration-and-option-media); for date/amount bounds or sticky discoverability, use [interval filter acceptance](references/interval-filter-acceptance.md).

### Native card and label branches

- One-line/bounded dynamic label (`.truncate_lines(n)`) → [painted clamp and full-label tooltip](references/core/elementor-mutation-tools.md#dynamic-label-truncation). Looping Field visual line limits → [row overflow and hidden-item access](references/core/elementor-mutation-tools.md#looping-field-row-limits), not a query limit. Casing-only changes or all preview cards → [dynamic label modifiers](references/core/elementor-mutation-tools.md#dynamic-label-modifiers).
- Standalone label/value → native Field; metadata beside a parent badge → [inline Spread group with a peer-matched Field](references/core/elementor-card-row-mutations.md#header-metadata-grouping); fixed options against shared criteria → [native `ef-card` Table](references/core/elementor-mutation-tools.md#native-comparison-tables); post-backed comparison → Comparison row. Name each independent criterion, mark unconfirmed entitlements unspecified and retain values, notes and icons. Verify headers and real off-screen column access.
- Clipping/carousel fitting → [source, paint, legibility and reachability](references/verification/browser.md#card-image-fitting--source-frame-paint-and-reachability). Enlargement/lightbox → [native zoom and keyboard lifecycle](references/verification/browser.md#native-image-enlargement). Preserve accepted fitting; set explicit accessibility accept/reject thresholds before enabling interaction. Contract wording, source feasibility, implementation and public acceptance are separate gates.

## Archive sort verification

For authored archive default sorts, trace envelopes → normalization → actual manifest builder → typed rebinding → query runner; preserve order without importing unrelated membership/scope. Reject unsupported sources, missing/unknown directions and invalid compound modes, alone and mixed in both positions. Keep an invalid sentinel and positive controls for empty optional rows, defaults and supported special modes.

Test warmed valid unsorted cache → malformed authored query and the reverse. Reject before lookup or prove identities cannot collide. Require no results or native query/registration side effects for invalid input and valid cache reuse afterward. Verify fresh and persisted manifests separately, refresh through the native owner, and test a fresh anonymous browser: a working visitor option does not prove the authored default. Traverse all pages against current sort values plus deterministic ID ties, exact cardinality and uniqueness. Repeat with keywords, visitor overrides and clearing; check default labels/relevance, and capture ID → permalink mappings per traversal.

## Success Criteria

Each task has one route and approved source owner, with named handoff artifacts where needed. Writes have rollback and authoritative readback; checked runtime surfaces have fresh evidence and explicit blocked/failed gates. For a missing widget, test the exact reported URL and its own/ancestor predicates, not a parent/hub proxy. For tabs/accordions, capture settled rendered-copy baselines; retain a failed whole-page visibility comparison even if source/full DOM copy and the changed section's visible text pass separately. Fold reusable learning into the owning workflow/reference.
