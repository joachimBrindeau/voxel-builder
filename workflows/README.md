# Workflow Ownership Index

Use this index to resolve boundaries in the [`SKILL.md`](../SKILL.md) routing table.
Choose one primary owner for each independently verifiable end state. A symptom, tool,
field name, or acceptance check is not another task.

## Resolve Ownership

1. Name the deliverable and source owner before matching a route. Diagnose the reported
   surface read-only when the owner is unclear. Ask only if that cannot resolve the scope
   or authority. A request to fix a known target takes its owning workflow's baseline;
   open a separate audit only when an independent diagnosis is itself requested.
2. Apply these tie-breakers:
   - **CPT definition:** Register a genuinely new type with lifecycle. For a configured or
     blueprint-managed type that is missing at runtime, or an existing type needing a field,
     filter, order, index, key change, or assignment repair, use repair. For changes limited
     to descriptions, placeholders or supported bounds, use field metadata. A new record
     of an existing type is not a new CPT. The public archive/results surface has its own
     owner; inspect registry and index there, and hand off a separately needed definition
     repair rather than re-registering the type.
   - **Editorial:** “Rédige des articles”, “seed le blog”, or a full article rewrite
     starts with [the article contract](content-generation.md#complete-articles) even
     when the user gives only a topic and count. For [glossary entries](content-generation.md#glossary-entries),
     use the definition workflow even for a batch. A–Z layout changes belong to Build.
     Visible FAQ writing or FAQ-only review goes to FAQ; JSON-LD goes
     to settings. Multi-field quality reports (including FAQ rows) go to content review.
     General new field copy goes to content generation; body and requested FAQ rows
     are separate authoring tasks. Exception: complete Organization profiles, imported
     Video completion, and geo-child derivation own their embedded editorial lanes.
     Apply already approved values through curation without another authoring pass.
   - **Elementor:** Match the end state in order: a narrow native artifact (archive/result
     surface, sized card family, action strip alone, section-store package) goes to its
     owner, even with donor input. Otherwise use site port for a required named donor
     copy across sites/CPTs or a donor-based replacement; if converting the donor too,
     reuse migration-preservation checks. Conversion of the target in place goes to
     migrate. An exact catalog defect alone goes to known-fix. Other EF trees go to
     build, including when inspired by a peer or built from a catalog starter.
   - **Evidence:** Audit owns read-only structure/behavior; incidental timings are signals.
     Performance owns measurable speed, payload, cache efficiency and query attribution,
     even report-only. Wrong or stale output follows its source owner, as do edge policy
     and database retention/storage. Performance resumes from the owning route's receipt
     when attribution leads to a separately authorized write.
3. Record each task's target, scoped delta/report, owner, acceptance checks and
   dependencies. A **prerequisite task** has an independently verifiable end state
   (e.g. live field registration) and needs authorization to write. A **shared subflow**
   returns evidence, a Plan or candidate data, or provides a procedure for the caller's
   write. It does not compete at intake. Hand off exact IDs/paths, the approved delta or
   report and its fingerprint, required read-back, and the next gate. Resume the caller
   from that artifact. Assign every write once.

## Primary Workflows

| Workflow | Exclusive owner | Exit artifact/evidence |
|---|---|---|
| [`audit.md`](audit.md) | Read-only page/template diagnosis | Tiered evidence report + one owner per handoff |
| [`cpt-lifecycle.md`](cpt-lifecycle.md) | New Voxel CPT definition/registration | Registered, indexed, configured, verified CPT |
| [`cpt-repair.md`](cpt-repair.md) | Existing CPT definition/registration, filter/order/index, key or native assignment repair | Source-owner repair + all affected surfaces verified |
| [`field-metadata.md`](field-metadata.md) | Recursive CPT field-definition UX metadata | Validated recursive manifest + depth-specific safe writes + read-back/diff/record-safety evidence |
| [`migrate.md`](migrate.md) | Legacy Elementor V3 to EF V4 conversion | Preserved-information EF tree + browser proof |
| [`node-naming.md`](node-naming.md) | Complete concise one-word Elementor Navigator naming | Full node map + reversible name-only writes + editor and anchor verification |
| [`build.md`](build.md) | General EF `_elementor_data` creation/modification | Read-back-equal, linted, browser-verified tree |
| [`preview-cards.md`](preview-cards.md) | Complete CPT small/medium/large/link card family | Command-pushed registry + LLM-mutated cards + large main + runtime proof |
| [`site-port.md`](site-port.md) | Named donor copy/adaptation across sites or CPTs, including same-site replacement | Adaptation manifest + target-native lint/read-back/browser proof |
| [`archive-search-pages.md`](archive-search-pages.md) | Public archive/search URL and result surface | Canonical searchable page + index/browser proof |
| [`section-templates.md`](section-templates.md) | Reusable section-store extraction/refresh | Sanitized, indexed, linted template package |
| [`card-actions.md`](card-actions.md) | `ts_actions` / navbar action-row strip | Schema-valid actions with runtime destinations |
| [`fix-known.md`](fix-known.md) | Exact known defect signatures | Two-gate mechanical repair + verification/rollback |
| [`curation.md`](curation.md) | Entity operations and approved record/field/relation/user deltas | Per-record read-back + invariant verification |
| [`organization-profile.md`](organization-profile.md) | Complete best-matcha.com matcha brand Organization profile across four independent lanes | Deterministically merged valid profile + optional gated Voxel apply/runtime proof |
| [`video-content-backfill.md`](video-content-backfill.md) | Imported Video drafts missing editorial/source-supported content | Evidence-complete Video records + publish/read-back/browser proof |
| [`faq-authoring.md`](faq-authoring.md) | Visible Q&A-only authoring/review | Supported rows or per-row review; when applying, native read-back + public accordion proof |
| [`key-takeaways.md`](key-takeaways.md) | Visible summary block (key takeaways and TL;DR) above existing content | Supported takeaway rows with evidence, or verified curation handoff with placement proof |
| [`identity-linking.md`](identity-linking.md) | CPT-agnostic `sameAs` identity research and record population | Reviewed identity manifest + reversible Voxel apply + settings handoff |
| [`content-generation.md`](content-generation.md) | Write, seed or rewrite articles; CPT field generation/backfill | Reviewed SEO package, native fields and images, or per-record gated apply + rendered proof |
| [`content-review.md`](content-review.md) | QA of existing CPT field content against field-scoped spec | Per-field verdict report + routed fix list (read-only) |
| [`integrity-loop.md`](integrity-loop.md) | Database-wide read-only Voxel record and taxonomy integrity | Resumable checkpoint + complete evidence report + exclusive owner handoffs |
| [`geolocation.md`](geolocation.md) | Canonical service to city-child derivation | Gated city-unique geo-child + Route M/S/C + browser evidence |
| [`image-generation.md`](image-generation.md) | New content image assets and attachment (not Lean SEO OG profiles) | Unique optimized attachments + rendered proof |
| [`settings.md`](settings.md) | Lean SEO output configuration/debugging | Read-only gap evidence or read-back-equal settings + live validation |
| [`admin-menu.md`](admin-menu.md) | WordPress Lean Admin menu creation/alignment | `lean_admin_metamenu`-owned menu verified against Voxel CPTs |
| [`performance.md`](performance.md) | Measured runtime bottleneck attribution/repair | Reproducible read-only report, or same-state delta + behavior proof |
| [`database-cleanup.md`](database-cleanup.md) | WordPress retention/storage audit or cleanup | Ownership manifest; if applying, approved reversible cleanup + behavior proof |
| [`cloudflare.md`](cloudflare.md) | Cloudflare edge audit/convergence for the site zone | Read-only gap report or edge/API read-back + staged manual/risky plan |
| [`design-tokens.md`](design-tokens.md) | EF brand color palette (`--ef-color-*` SSOT + `_light`) | Read-back-equal cascade + tint/base browser proof |

## Supporting Sub-Pipeline

| Workflow | Called by | Contract |
|---|---|---|
| [`page-planning.md`](page-planning.md) | build, migrate, site-port, archive/search, geolocation; lifecycle via its template owner | Gated Plan Document matching the Blueprint contract |
| [`local-page-justification.md`](local-page-justification.md) | geolocation | Evidence-resolved local justification, readiness states, blueprint inputs, mutation gate, and neutralization candidates for one service/location pair |

Shared procedure reuse does not change this table: Video may call FAQ through candidate
QA and write once through Video. Organization uses the FAQ standard without starting
an FAQ run. Build and preview cards can use action payload rules without invoking an
independent strip write.

## Routing Examples

Read arrows as gated handoffs, not blanket permission. “Blocked” applies to the
named dependency only; complete independent authorized work.

| Request | Expected owners, handoff and stop |
|---|---|
| “Restore blueprint-managed Events, which is missing from the registry. Its archive also repeats page-one cards on page two.” | CPT repair → archive/search. Hand off registry/index read-back and the URL. Verify pagination; change the tree only if the restored type still reproduces the defect. |
| “Register an `event` CPT, then add a searchable page and four preview-card sizes.” | CPT lifecycle owns new registration; preview cards owns the family; archive/search owns the public result page. Pass live definition/index and assigned card IDs into the archive Plan; accept only after rendered result checks. Keep the Lean SEO parent URL separate from any explicitly authorized native archive. No general build for either narrow artifact. |
| “Add the same FAQ repeater to all managed CPTs; leave past articles alone.” | CPT repair only. Verify full definitions and admin panels. No FAQ authoring, metadata-only convergence, record fill or binding. |
| “Add descriptions and placeholders to existing FAQ subfields, but don't touch any Q&A.” | Field metadata only. Verify recursive metadata and record preservation. |
| “On existing service records, fill a new `h1` field and display it; keep their old layout.” | CPT repair (authorized field registration) → content generation (re-read and fill) → build (only a demonstrated binding change), then public H1 coverage. No migration. |
| “Rewrite this article, add useful FAQs, and expose those rows in JSON-LD.” | Resolve body ownership: Content Generation for record fields, the applicable tree workflow for static Elementor copy. Pass the accepted body to FAQ, then stored fields/rows to Settings Route S if schema is authorized and valid for the consumer. |
| “Give me a separate per-row FAQ evidence report for 20 published Videos, plus an excerpt-quality summary.” | FAQ review-only owns Q&A verdicts; content review owns the separately requested excerpt verdicts. If requested as a single per-record multi-field scorecard instead, content review owns the report and uses the FAQ standard. No write or publish. |
| “Finish the imported Video drafts with transcripts, presenter and FAQs; publish only supported ones.” | Video completion. FAQ QA returns transcript-backed rows to Video; Video has the only writer/publication gate. Report duplicate IDs; route a separately authorized merge to curation. |
| “Complete the whole best-matcha Brand profile, including FAQs, as JSON only.” | Organization profile; FAQ QA is a shared standard for the FAQ lane. No curation/apply, orchestration outside the fixed lane budget, or schema. |
| “Create the Toulouse service child with city FAQ and search metadata; retain the original.” | Geolocation owns the geo-child; local justification and page planning return required artifacts as shared subflows; the caller uses record and Route M/S/C mechanics for verified writes. No lifecycle: it is a new record, not a type. |
| “Actually copy the Services single into Locations, mapping fields and retaining Locations' FAQ; don't edit the donor.” | Site port: prove the requested donor copy, target field mappings and preserved FAQ. Missing target definition → CPT repair if approved. No competing build write or FAQ rewrite. |
| “Build a new EF page inspired by the Services layout from the catalog.” | Build; page-planning is a subflow. Require the [authorized draft page shell](build.md#new-public-page-shell) and a separate publication gate. No source/donor mapping task. |
| “Convert this legacy page to EF V4, including its CTA strip, with no lost offers or links.” | Migrate; use action-row rules as input. No independent strip write, port, or build; protect approved native replacements with the preservation gate. |
| “Audit the service template for broken controls and say whether its unusually high TTFB comes from queries; no changes.” | Audit (structure/controls) and report-only performance (TTFB attribution) share the captured URL/state, not each other's verdict. No purge or fix. |
| “Improve LCP without changing behavior, and tell me whether Cloudflare caches sitemap XML.” | Performance owns measured repair and behavior evidence. Cloudflare dry-run owns the edge policy report; no edge write. |
| “Set the default parent for Events and show me what a reparenting would change; do not move existing posts.” | Settings, with its native default-parent gate and scoped read-only impact preview. No URI or hierarchy backfill. |
| “Review rendered event details for broken links and scan every Voxel record for orphaned relations; don't remove anything.” | Audit owns the rendered links; integrity loop owns the resumable scan. No cleanup apply. |
| “Copy the old Events single into Locations and convert it to EF V4 there while keeping the current Locations FAQ.” | Site port; migration-mode Plan tests donor information coverage and zero legacy in the converted region. Preserve target FAQ and leave the source alone. No separate migrate write. |
| “Find orphaned records and tell me what's safe to remove, without stopping imports.” | Database cleanup report-only owns the retention/ownership manifest and may consume integrity-loop evidence. No writer halt or deletion. |
| “Change the card's CTA destination and check that it clicks through; it looks fine otherwise.” | Card actions owns the strip only. Browser click-through is acceptance, not an audit. |

## Supporting Contracts

| Contract | Purpose |
|---|---|
| [`../references/core/parallel-dispatch.md`](../references/core/parallel-dispatch.md) | Bounded 5-10-leaf batches, waves, envelopes, retries, centralized writes |
| [`../references/core/page-plan-contract.md`](../references/core/page-plan-contract.md) | Plan/Blueprint output schema |
| [`../references/verification/behavior-contract.md`](../references/verification/behavior-contract.md) | Existing-data semantic boundary |
| [`../references/verification/browser.md`](../references/verification/browser.md) | Runtime verification commands/assertions |

## Adding A Workflow

Add a primary route only when no existing owner can accept the source state and exit
artifact without overlap. Every workflow must have numbered phases, explicit Entry/Exit,
numbered actions, final verification, and one row here. Update the primary route table in
`SKILL.md` in the same change.
