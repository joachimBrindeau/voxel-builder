# Page Planning Pipeline — section-by-section, adversarially-reviewed, SSOT-driven

Return a gated Plan to the workflow that owns the EF tree or geo-child. This is a
shared sub-pipeline, never the primary owner or a writer. Use build mode for EF design
and migration mode for legacy conversion (including the preservation criterion). The
caller keeps its own acceptance gate and hands in the source and target scope; the
orchestrator alone owns Plan edits and gates.

## Entry criteria

The caller supplies Phase 1 evidence, collected through [Command surface](../references/core/command-surface.md#wpdev-mcp-vs-cli):

- The full stored Elementor tree and source document identity when modifying an existing document. Use the discovered `elementor_export` for parsed data; it does not prove exact storage bytes for a guarded write.
- Live CPT field definitions and values from multiple representative real records: complete, typical and sparse. Use the discovered `voxel_fields` and `voxel_post_data` where available. A ranked sample can guide selection but cannot stand in for target-site reads or a representative range.
- Checked EF schema artifact (`cli/src/generated/widget-schemas.json`) and freshness evidence. Offline codegen/check is an artifact operation, not site discovery. Require the artifact and its check before choosing widgets.
- The **rebuild-vs-revise** decision from [Build Phase 0](build.md#phase-0---preflight-and-strategy), with source preservation scope.
- **Migration only:** 1–3 verified production visitor URLs for corresponding content. Resolve the production identity through MCP remote inventory and the caller’s source evidence, then verify each canonical permalink and document identity. Never assume local and remote IDs match. Use the [rendered production baseline](../references/verification/browser.md) for preservation review.

If any input is missing, halt — do not enter Phase 2.

**Stale-plan guard (check before composing §2a).** A Plan Document may already exist at `/tmp/plan-<post_id>.md` from a prior session (the orchestrator may have been re-invoked after a context reset). Do NOT blind-`Write` over it — that errors `File has not been read yet` and, worse, can silently discard an already-`APPROVED` plan. `ls /tmp/plan-<post_id>.md` first; if present, `Read` it and present the operator three choices: **continue** (already `APPROVED` → skip to Phase 3 fan-out), **revise** (re-enter §2c–§2f with their notes), or **discard** (delete, start §2a fresh). An existing `APPROVED` line is a prior operator decision — never overwrite it without that explicit choice.

## Exit criteria

The pipeline exits successfully ONLY when:

1. The Plan Document at `/tmp/plan-<post_id>.md` exists and validates against the schema in this file (§Plan Document structure).
2. The relevant adversarial reviewers — defaulting to the full panel, narrowed only with a stated reason — have run in parallel; their findings are aggregated at `/tmp/plan-review-<post_id>.md`.
3. Every Critical / Improvement finding is **addressed** in the Plan Document (either resolved by revising the plan, or annotated with a per-finding `override: <reason>` line — never silently ignored).
4. The §2g gate is green — `GATE: green (auto)` (computed) OR an escalated operator `APPROVED` at the bottom of the Plan Document.

Only then does Phase 3 (widget fan-out) start. Lack of any of the four is a hard halt.

## Phase 2a — Field Inventory

**Entry:** Shared fields and representative post data from the caller are available.

**Goal:** enumerate every CPT field with data on real posts, classify it, and bind each to a target section (or mark `omit` with a reason).

**Steps:**

1. Read the caller’s native field-definition evidence. List every field (key, type, label) and every traversable-relation expression (`@post(<relation>.<target_field>)`).
   - **Resolve each field's correct accessor up front from the field-type → accessor table in [`../references/voxel/voxel-tags.md`](../references/voxel/voxel-tags.md) §Object fields — do NOT ad-hoc probe with `\Voxel\render`.** The recurring traps: `select`/`multiselect` render empty unless you use `.label` (display) / `.value` (compare); a field key that collides with a built-in property (`status`, `url`, `title`, `date`, `author`, `id`, `content`, `excerpt`, `slug`) needs the **`field:` disambiguator** (`@post(field:status.label)` → "Open", not the WP post status "Published"); dates use `.date_format(j F Y)` (there is no `.format()`); relation/multiselect joins use `.list( • )` (the tokenizer splits args on `,`, so a comma separator is inaccessible); switchers use `@post(<key>).is_checked().then(X).else(Y)`. Record the resolved accessor in the inventory's Settings/affordance notes, then confirm from the captured per-record values; use a targeted owner read only for missing evidence.
2. For each sampled post, record per-field `nonempty: yes|no` from its owner readback.
3. Compute a **Field Inventory Table** in the Plan Document (markdown table, no prose):

   | Key | Type | Label | Post A | Post B | Post C | Class | Target section |
   |---|---|---|---|---|---|---|---|
   | title | title | a title-class field | ✓ | ✓ | ✓ | must | hero |
   | description | texteditor | a long-form body field | ✓ | ✓ | ✓ | must | overview |
   | <relation-field> | post-relation | a relation field | ✓ | ✓ | empty | should | specs-grid + sidebar |
   | <switcher-field> | switcher | a switcher field | ✓ | ✓ | ✓ | may | subtitle-conditional |
   | <multiselect-field> | multiselect | a multiselect field | ✓ | empty | ✓ | should | specs-grid |
   | ... | | | | | | | |

4. **Classification rule (defended to the coverage reviewer — not a count rule):**
   - `must`: reliably carries data across the sample AND is user-facing (not a UI-step / admin-workflow field).
   - `should`: carries data on part of the sample AND is user-facing.
   - `may`: sometimes present AND value adds editorial signal (e.g. a switcher field).
   - `omit:<reason>`: never surface. The reason is a free-text string — the adversary will challenge it.
5. **Traversable relations are mandatory.** Every `single → <type>` relation that has data on at least one post in the sample becomes its own row in the table (e.g. `<relation-field>.title`, `<relation-field>.description`, `<relation-field>._thumbnail_id`). Surface them at minimum as an inline list, ideally as an EF `ef-wrapper` loop/template section filtered to the relation's posts. Do not plan a new Voxel `ts-post-feed`.

**Exit:** the Field Inventory Table is complete; no field is unclassified.

## Phase 2b — SSOT Read (widgets + envelopes)

**Entry:** Phase 2a inventory is complete and codegen/check passed.

**Goal:** ground every widget pick and every prop binding in the committed SSOT — no widget names, no prop shapes from memory.

**Steps:**

1. Read `cli/src/generated/widget-schemas.json`. Build a Widget Catalog table in the Plan Document:

   | Widget | Source | Props count | Row surfaces | Use case (from this plan) |
   |---|---|---|---|---|
   | ef-card | widget-schemas.json | 59 | action-row, heading-row, tag-row | hero, specs-grid, FAQ, sidebar |
   | ef-wrapper | element registration (not in widget-schemas) | reserved-keys + tag | — | section containers |
   | ef-form | widget-schemas.json | 5 | field-row | (none on this plan) |
   | ef-navbar | widget-schemas.json | 22 | action-row, mega-row | (header only — global template) |
   | ef-toc | widget-schemas.json | 2 | — | (consider for long single posts) |
   | ef-cal | widget-schemas.json | 6 | — | (consider for target-date field) |
   | ef-wrapper | schema + reserved keys | loop/template props | template/loop wrapper | repeated sections, related posts, relation surfaces |

2. The plan MUST NOT name new Voxel `ts-*` widgets. If an existing template already contains a `ts-*` node, list it under "legacy preserved nodes" with the source document and node ID and mark it `preserve verbatim`; do not use it as a new section archetype.
3. For every prop the plan binds (heading text, image source, action link, loop source, visibility rule, template id), record the prop's `$$type` envelope shape from the SSOT. The data-wiring adversary will check shape correctness against the live schema.

**Exit:** every new widget in the plan exists in the EF SSOT; every prop has its envelope shape recorded. Any `ts-*` mention is preservation-only and has a verbatim stored-tree source, not a rebuild/customization plan.

## Phase 2c - Select Archetypes And Vocabulary

**Entry:** Field Inventory and Widget Catalog are complete.

1. Read `references/core/page-plan-archetypes.md`.
2. Assign each required information group to one archetype and section id.
3. Dispatch heading-curator plan leaves and layout-architect section leaves through the
   bounded batch contract; do not create one worker per section.
4. For a full page/single/hub, first check the **Pages** table in `templates/index.md`: when a non-legacy `scope: page` template matches the target archetype, bind the whole page to it (its section set/order come pre-composed) and record the page template id. The `legacy-page-archive` row is eligible only when the requested artifact is explicitly an existing page-backed search/archive surface; native CPT archives route to `workflows/archive-search-pages.md`. Otherwise assign per-section archetypes/templates.
5. Record deliberate field exclusions and saved-template bindings (page-scope and section-scope).

**Exit:** Every public field/relation is assigned or excluded; section order, archetypes,
and phrasing inputs are complete.

## Phase 2d - Compose Section Blueprints

**Entry:** Phase 2c assignments and layout/phrasing leaves validate.

1. Read `references/core/page-plan-contract.md`.
2. Compose every section and widget row using the required Blueprint columns.
3. Resolve all dynamic bindings on representative complete, sparse, and typical posts.
4. Prove root/landmark/heading order and layout occupancy.
5. Write the Plan Document once, then validate it against the contract before review.

**Exit:** The Plan Document is schema-complete, every Blueprint row is attributable to a
field/archetype, and all bindings have evidence.

## Phase 2e - Adversarial Review

**Entry:** The Plan Document validates against the contract and all Phase 2d bindings have
evidence.

1. Select every applicable plan/both criterion from `references/core/criteria.md`.
2. Partition 5-10 criteria per `voxel-plan-reviewer` batch. Run bounded waves through
   `references/core/parallel-dispatch.md`; do not create one worker per criterion.
3. Require one leaf envelope per criterion with positive pass evidence or scoped findings.
4. Reject cross-criterion findings and missing evidence. Retry rejected criteria at most
   twice.
5. Merge valid findings into `/tmp/findings-<post_id>.jsonl` and render
   `/tmp/plan-review-<post_id>.md` sorted by criterion, severity, and finding id.

**Exit:** Returned criterion ids equal the selected set; all findings have evidence and no
required criterion is silently missing.

## Phase 2f - Reconcile Findings

**Entry:** Phase 2e findings bus and human-readable review exist.

1. Assign every finding exactly one outcome: `resolved`,
   `override: <concrete evidence-backed reason>`, or `deferred: <tracked item>`.
2. Reject generic/evidence-free overrides and keep their Critical finding open.
3. Revise the Plan for resolved findings and rerun only affected criterion leaves through
   bounded batches.
4. Track the open-Critical fingerprint. Continue only when the set strictly shrinks; if it
   stalls, halt and escalate the residual instead of retrying indefinitely.
5. Keep the JSONL bus authoritative and render the Markdown review from it.

**Exit:** Every finding has a valid outcome; the Plan matches resolutions; open Criticals
are empty or explicitly escalated.

## Phase 2g — Gate (autonomous by default, human on exception)

**Entry:** Phase 2f outcomes are complete and the Plan contract validates.

**The gate is computed, not approved by default (#4).** Phase 3 fan-out proceeds automatically when ALL of:

1. `open_C == ∅` — every Critical criterion is `pass` or carries a *valid* override (per §2f override-validity).
2. Every Improvement (`I`) finding has an `outcome` on the bus (no silent ignores).
3. **Plan structural validation (#13):** the Plan Document contains every required section (§2a Field Inventory, §2b Widget Catalog, §2c Archetype Selection, §2d Blueprints + Layout maps, §2e findings, §2f reconciliation) per §Plan Document structure — a missing/empty required section fails the gate before fan-out — and `wpdev elementor:codegen --check` passed at entry (drift gate, rule 1).

When the computed gate is green the orchestrator writes `GATE: green (auto)` to the Plan Document and proceeds — **no human approval is required for a green gate.** Autonomy is safe here precisely because every clause above is a predicate, not a judgment.

**Human is the exception path, not the keystone.** The orchestrator escalates to the operator ONLY when the gate cannot go green on its own:
- a Critical finding the auto-repair loop could not resolve (`open_C ≠ ∅` after the convergence guard halts),
- an `override` whose validity is genuinely a judgment call the predicate can't settle,
- or a run the caller explicitly flagged `--require-approval` (high-stakes templates, global header/footer).

On escalation the operator records `APPROVED` (accept the named residual planning judgments; log the author and reasons), `REVISE: <instructions>` (re-enter §2c–§2f), or `REJECT: <reason>` (halt). Approval cannot replace missing evidence, structural validation, schema validation, or writer safeguards. An unanswered escalation blocks.

**Exit:** the Plan Document carries `GATE: green (auto)` or an operator `APPROVED`; control returns to the caller pipeline (Phase 3 — widget fan-out).

## Plan Document Contract

The required document structure, Blueprint schema, examples, and gate block live in
`references/core/page-plan-contract.md`. Treat that file as the output schema; do not
invent alternate headings or columns.

## Caller-specific inputs

- [Build](build.md) and [site port](site-port.md): supply the frozen target tree and
  revision/build strategy; port also supplies the adaptation manifest. If the port
  converts legacy nodes, use the donor's rendered information in migration mode.
- [Migrate](migrate.md): supply the Phase 0 rendered information manifest and Phase 1
  skeleton; include `migration-preservation` in §2e. Only omit that criterion when no
  legacy conversion is in scope.
- [Archive/search](archive-search-pages.md): supply the chosen URL/query owner,
  sibling pattern, live filter/order keys, and result-card IDs. Lifecycle requires
  the Plan from the owning template route for non-trivial builds.
- [Geolocation](geolocation.md): supply the resolved justification report and approved
  locale/field scope; it does not replace the Plan gate.

Return the gated Plan path/hash and exact reviewed Blueprint to the caller before
widget fan-out. A green Plan does not authorize a write on its own.

## Mistake guards

- Never skip §2e adversarial review for non-trivial builds/migrations.
- Never let a reviewer rewrite the plan; reviewers return findings only.
- Never advance past §2g while any required criterion is red or unresolved.

## Anti-patterns (HARD)

- **Skipping §2a Field Inventory.** "I know what fields this CPT has" is the failure mode that produced a data-rich CPT rendered as a near-empty single-`ef-card` template. Every plan uses live field definitions and representative record values.
- **Picking widgets from memory in §2b.** The committed SSOT exists for a reason — every widget pick comes from `cli/src/generated/widget-schemas.json`. If the artifact is stale, regenerate via `wpdev elementor:codegen`.
- **Inventing archetypes in §2c.** Reuse from the §2c catalog. If a new archetype is genuinely needed, dispatch the pattern-reuse adversary explicitly and ask it to find a peer template — silently inventing a one-off shape is the failure mode that produces site-wide visual inconsistency.
- **Single-pass §2e.** Whenever the plan has materially changed, re-run the adversaries — they review the revised plan, not the original.
- **Writing before the §2g gate is green.** A green gate is computed (`GATE: green (auto)` — every Critical criterion `pass`/valid-override) or, on escalation, an operator `APPROVED`. "Looks good" / "go ahead" are never the gate.
- **Inline-only blueprint.** Phase 3 (fan-out) reads the blueprint tables as the per-widget brief; if blueprints are missing rows, the widget builders fill the gaps from memory — which is what this whole pipeline exists to prevent.
- **Treating `must` and `should` as advisory.** They aren't priorities; they're classifications that bind the coverage adversary. A `should`-class field that the plan doesn't surface is a finding the coverage adversary emits — same as `must` — just with severity `I` instead of `C`.

## When to use this pipeline

- Building a single / archive / page template for a data-rich CPT.
- Migrating any V3 page off legacy widgets onto EF V4 atomics.
- Adding a new section to an existing template (mini-version: pipeline scoped to the new section only; the operator approves the section-level blueprint, not the whole-page rewrite).

## When NOT to use this pipeline

- Complete preview-card families use [`preview-cards.md`](preview-cards.md) and its
  own card Blueprint gates.
- Surgical single-widget edits use the caller's narrow contract (see
  [Build Phase 2](build.md#phase-2---plan)). A global template is not exempt from
  planning when the requested edit is non-trivial.
- Schema-detective queries (the schema introspection flow (dispatch the `voxel-schema-detective` subagent — `references/subagents/voxel-schema-detective.md`)) — they're read-only introspection.
