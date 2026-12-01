# Elementor Build Pipeline

Build or modify general Elementor Framework `_elementor_data`. A peer or reusable
catalog starter is an input, not a separate route. If the requested contract is an
actual named donor copy/adaptation across sites or CPTs, or a donor-based replacement,
use [`site-port.md`](site-port.md). For conversion in place of legacy V3, use
[`migrate.md`](migrate.md). Use the [ownership index](README.md) for narrow artifacts
(archive/search results, card families, action strips, section-store packages, and
known defect signatures). A binding-only edit does not authorize record backfill,
schema provisioning, or conversion of preserved legacy nodes.

## Entry Criteria

1. Site, role, render URL and intended change are known. Resolve the target
   post/template ID, or record the [new page shell prerequisite](#new-public-page-shell).
2. New EF builds have a Plan Document requirement decision: trivial single-widget edit or
   full `workflows/page-planning.md` pipeline.
3. Existing data has a rollback export and Behavior Contract before mutation.

### New public page shell

Build and page-backed Archive need a real WordPress `page`, not an
`elementor_library` template (`elementor_create` creates the latter). Read back
by parent and slug across statuses and check URL conflicts first. If no suitable
page exists, agree the intended parent, slug/title and publication policy; obtain
approval to create a draft through the discovered native WordPress page owner.
Verify the ID, `post_type=page`, draft status, parent and slug, or obtain that
receipt from an authorized operator. Block tree apply if the shell is missing.
Keep the draft unpublished until the tree passes pre-publication checks and
publication is authorized; then verify the actual public canonical URL.

## Phase 0 - Preflight And Strategy

**Entry:** Entry criteria are known; no tree mutation has occurred.

1. Run `wpdev elementor:codegen` and require `wpdev elementor:codegen --check` to pass.
2. Resolve the target ID, including the approved shell receipt if needed. For an
   existing target, capture the current stored tree, exact writer preimage and
   restore evidence under [core rule 6](../references/core/rules.md).
3. Inspect `templates/index.md` and choose exactly one strategy. For a full page or
   single/hub template, check the **Pages** table FIRST: when a non-legacy `scope: page`
   composition matches the target archetype, adopt it as the whole-page starting tree
   rather than synthesizing the composition from loose sections.
   - `adapt-template`: a matching saved template exists — a `scope: page` composition for
     a whole page/single/hub, else `scope: section` parts assembled into the page.
     Splice the stored tree, then replace its documented `__TOKEN__` slots and re-bind
     loop/source dtags to the target CPT (per each template's `source_note`);
   - `rebuild-greenfield`: no matching template and current structure is a thin/broken/legacy liability;
   - `revise`: current structure is sound and the change is local.
4. Compute the run fingerprint from fields, schema hash, sample ids, and plan body. An
   unchanged stored fingerprint is a verified no-op.

**Exit:** Schema is current; rollback exists when required; one strategy and fingerprint
are recorded.

## Phase 1 - Gather Authoritative Context

**Entry:** Phase 0 passes.

1. Use [command discovery](../references/core/command-surface.md#wpdev-mcp-vs-cli)
   to read the registered widget schema and the complete stored target tree.
   A flattened inspection dump is not a build preimage.
2. For Voxel CPT templates, use [CPT introspection](../references/core/command-surface.md#cpt-introspection)
   for live fields and representative complete/sparse/typical record values.
3. For loops/templates, read exact `ef-wrapper` loop/template props from committed SSOT.
4. The `archive` page template is a `legacy-page-archive` starter for an intentionally
   retained page-backed search surface only. Never select it for a native CPT archive;
   leave this workflow and use `workflows/archive-search-pages.md` instead.
5. Preserve existing `ts-*` nodes verbatim only when replacement is outside scope. Verify
   every referenced post/template id still exists.

**Exit:** Current tree, authoritative widget shapes, valid fields, sample values, and any
preserved legacy dependencies are captured.

## Phase 2 - Plan

**Entry:** Phase 1 evidence is complete.

1. For a trivial single-widget edit, record the target path, exact prop delta, expected DOM,
   and Behavior Contract assertions.
2. Otherwise execute `workflows/page-planning.md` exactly through its computed gate.
3. Require the Plan Document to validate against
   `references/core/page-plan-contract.md` and carry `GATE: green (auto)` or an explicit
   operator approval on the documented exception path.

**Exit:** Every planned widget has an approved Blueprint row or the trivial-edit contract;
no open Critical plan finding remains.

## Phase 3 - Produce Widget Leaves

**Entry:** Phase 2 gate is green.

1. Partition, dispatch and validate `voxel-widget-builder` widget leaves in build mode
   through [Bounded Atomic Dispatch Phases 1–3](../references/core/parallel-dispatch.md).
   Use stable IDs and non-overlapping insertion/replacement paths, with shell assembly
   where parent and child are both dispatched.
2. Require one envelope per widget with node JSON, schema source, insertion path,
   binding evidence, and validation result.

**Exit:** Manifest coverage is exact; every required widget leaf is valid or explicitly
blocked. Any required blocked leaf halts the build.

## Phase 4 - Assemble And Validate Offline

**Entry:** All required Phase 3 leaves validate.

1. Sort leaves by Plan section order and tree position.
2. Adapt saved subtrees or merge revised nodes without overlapping paths. Regenerate cloned
   node ids and preserve untouched siblings byte-for-byte.
3. Enforce one root `ef-wrapper` with `tag: main` for full pages/templates; a single atomic
   widget may remain unwrapped when that is the complete document.
4. Apply [core rule 5a](../references/core/rules.md) to the assembled tree and all
   transitively included templates in scope. Record any explicit user exception in the Plan.
5. Write `/tmp/built-<id>.json` once and validate it:
   ```bash
   wpdev elementor:validate --file /tmp/built-<id>.json
   ```

**Exit:** One deterministic, schema-valid tree exists and its scope manifest equals the
approved Plan.

## Phase 5 - Write And Read Back

**Entry:** Phase 4 passes; rollback and confirmation gates are satisfied.

1. Select the [guarded document owner](../references/core/command-surface.md#write--verify)
   for the assembled tree or approved surgical delta. Block if it cannot enforce
   the reviewed preimage or supply the required save and derived-state effects.
2. Read `_elementor_data` back, compare owned and retained paths with the
   approved candidate, and recheck core rule 5a on persisted rows.
3. Record [document save, live lint and cache evidence](../references/core/elementor-document-save.md#full-tree-import-and-save-verification)
   separately. Append these, the fingerprint, Plan gate, write and restore
   evidence to the build ledger.

**Exit:** Stored data matches every owned path, untouched paths remain unchanged, lint is
clean, CSS/save hooks ran, and caches are purged.

## Phase 6 - Browser Verification

**Entry:** Phase 5 read-back passes and representative URLs are known.

1. Select complete, sparse, and typical posts whose data exercises planned bindings.
2. Batch 5-10 URL/surface leaves for verification, with unique browser sessions per URL.
3. Require screenshot inspection, computed-style assertions, rendered text/tag checks,
   console/page errors, network failures, canonical URL, and expected item counts.
4. Compare existing-data DOM text with the Behavior Contract baseline.
5. For a new page, check the held draft before authorizing publication. Publish
   only under the approved policy through the native page owner; rerun the URL
   and render checks on the public canonical. Without publication approval,
   report the verified draft and leave public acceptance pending.
6. Route only failed scopes back to the owning repair task; keep passing scopes. Bound the
   verify-repair loop to the convergence rule in the dispatch contract.

**Exit:** Every required URL/surface passes, or residual failures are reported as failures.

## Route-Specific References

| Need | Read |
|---|---|
| Existing-data tools/rollback/Behavior Contract | `references/core/elementor-mutation-tools.md` |
| Page/Blueprint schema and examples | `references/core/page-plan-contract.md` |
| Archetype and heading vocabulary | `references/core/page-plan-archetypes.md` |
| Preview-card sizes | `references/ef/card-scaffolding.md` |
| Runtime symptom recovery | `references/core/build-troubleshooting.md` |
| Browser commands/assertions | `references/verification/browser.md` |

## Rationalizations To Reject

- "The schema probably has not changed": Phase 0 codegen/check is mandatory.
- "Worker-per-widget fan-out is more atomic": batch workers; keep leaf envelopes atomic.
- "The import succeeded, so the page is correct": stored, lint, and browser evidence are
  separate gates.
- "A missing value is a wiring bug": compare source data first; genuine empty values pass.
- "A worker can import its subtree": all shared-state writes stay centralized.

## Success Criteria

- [ ] Exactly one build strategy and primary route owned the task.
- [ ] Rollback, plan/trivial contract, and schema evidence exist.
- [ ] Widget manifest coverage is exact with bounded batches.
- [ ] One authoritative write was read back and linted.
- [ ] Every pill/button row uses the absent-or-`dynamic` schema-default variant unless an explicit user exception is documented.
- [ ] Browser and Behavior Contract assertions pass on representative data.
