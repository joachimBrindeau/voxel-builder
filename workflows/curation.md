# Curation workflow — Voxel entity data

Curate Voxel data (records, taxonomies, profiles, linked WordPress users, organizations,
locations, relationships) **without corrupting relations, authors, user links, or generated
display fields**. This is a Sequential-Pipeline: Discover → Plan → Execute → Verify, with a
mandatory **safety gate** before any merge or delete. Use this route for an entity
operation or an already-approved value delta. For new copy, use the editorial owner
in the [index](README.md); that caller may reuse the edit gates below without creating
another authoring pass. Changes to definitions belong to [CPT repair](cpt-repair.md) or
[field metadata](field-metadata.md), not this record workflow. Linked curation
checklists supply field, relation and editorial requirements; their shell
examples do not replace command-surface routing or the write-path gate below.

## Entry criteria

1. User request names the entity type, record(s), and intended curation action.
2. The [command surface](../references/core/command-surface.md#wpdev-mcp-vs-cli) resolves the exact site and authoritative reads for the target.
3. Merge/delete work has an evidence plan before mutation.
4. Profile/user operations include the profile↔user invariant check.

## Exit criteria

1. Discover evidence, planned mutation, executed command(s), and verification result are recorded.
2. Relationship targets, authors, generated display fields, and profile↔user links remain valid.
3. Merge/delete operations pass safety gate and preserve inbound references or document intentional removal.
4. Owner readback confirms final state for each affected ID; incomplete or unsupported steps are reported, not counted as applied.

## Essential principles

- Use [Content writes](../references/core/command-surface.md#content-writes) for
  record snapshots, native writers and guarded batch recovery. Match the owner to
  each field, core column, registered overlay, or relation.
- Keep patches narrow: set only changed fields, never re-write sampled whole-record blobs.
- Treat profile/user links as one invariant: profile `post_author` and user meta
  `voxel:profile_id` must agree.
- Delete last: merge/delete needs inbound-relation proof first (the safety gate).

## Phase 1 — Discover

**Entry:** site and target type/record intent known.

**Actions:**
1. Read [`../references/curation/cli-map.md`](../references/curation/cli-map.md).
2. Discover the available reads. Use `voxel_fields` and `voxel_post_data` for live
   definitions and shaped record values where exposed. Expand to the relevant
   corpus for inbound references; sampled records cannot prove zero references.
3. Collect: post-type/taxonomy slug, field keys, expected shapes, author/user/profile links,
   relation targets, duplicates, and index/cache state.
4. Before web research or `needs-source` for cross-record business/location/person/service claims,
   resolve all relevant published CPTs, not samples: live field catalogs, complete scoped
   corpus reads, and native record readback for selected hits. Search title/core
   content/excerpt, prose/repeater fields, aliases; traverse discovered and named relations inbound/
   outbound ≤2 hops cycle-safe. Record snapshot/retrieved_at, CPT/record/field counts, aliases,
   filters, pagination/truncation, hits, and zero-result proof. Ledger `D##` as
   `voxel:<site>:<post_type>:<post_id>:<field>[:row]` plus SHA-256, path, dates, classification,
   approval, redacted excerpt, confidence. Unknown is CONFIDENTIAL; redact before external models;
   author only PUBLIC or approved INTERNAL_PUBLISHABLE evidence. Set
   `dataset_resolution_state: PASS|BLOCKED`; self-contained transformations may use
   `NOT_APPLICABLE` with reason. Acquisition opens only after PASS and exhaustion/gap proof.
5. For broad duplicate/relation investigation across many records or types, dispatch the
   [`voxel-curator-agent`](../references/subagents/voxel-curator-agent.md) subagent — one
   entity per leaf, batched 5-10 homogeneous entity leaves per worker per the standard
   contract (read-only investigation; see
   [`../references/core/parallel-dispatch.md`](../references/core/parallel-dispatch.md) for
   the dispatch contract). If the host has no subagent facility, read the brief and perform
   its scoped investigation inline.

**Exit:** exact records, field schemas, relation targets, and risk areas identified.

## Phase 2 — Plan

**Entry:** discovery evidence available.

**Actions:**
1. Read [`../references/curation/field-semantics.md`](../references/curation/field-semantics.md)
   for profiles/users/relations.
2. Read [`../references/curation/lifecycle-checklists.md`](../references/curation/lifecycle-checklists.md)
   for the requested route (create / edit / merge / delete).
3. For merge/delete, read [`../references/curation/merge-delete-safety.md`](../references/curation/merge-delete-safety.md).
4. Write the action list: target records, exact field mutations, relation rewires,
   user/profile changes, delete/archive candidates, and the verification commands to run
   in Phase 4.

**Exit:** the plan identifies exact owner calls, before-state and recovery evidence,
and any unsupported steps. An unsupported prerequisite blocks dependent writes.

## Phase 3 — Execute route

**Entry:** plan is evidence-backed. For merge/delete, the safety gate below must pass.

### Destructive Gate 1 - Review Complete Plan

For merge/delete, present the canonical/target identity, full field snapshots, all inbound
references, profile/user/media dependencies, rewire plan, rollback, and items explicitly
kept. Require the user to select the proposed destructive action. Do not ask incrementally
before analysis is complete.

### Destructive Gate 2 - Confirm Exact Commands

After Gate 1 selection, show the exact rewire, trash/delete, reindex, recovery, and
verification operations in execution order. Require a second explicit confirmation. Silence,
vague approval, or changed evidence blocks execution.

### Create

Use the discovered native create/form owner for the exact CPT and permitted status;
verify its required fields, hooks and recovery before creating the record. Hold
publication until the required data reads back. Profile creation or repair must
preserve the profile’s `post_author`, the user’s `voxel:profile_id`, and derived
name fields as one invariant. A generic post create followed by user-meta edits is
not equivalent. If no owner path preserves both directions with guarded recovery,
report the missing capability and leave both records unchanged.

### Edit

Resolve actual field types: native `title` and `description` map to core columns;
a same-key custom field may not. `post_excerpt` is core. Keep unrelated values
unchanged and verify the owner’s accepted value shape, including explicit absence
for a removed registered overlay; blank text is not absence. See the [field
rules](../references/curation/cli-map.md#field-rules).

Respect live repeater constraints: short labels fit `maxlength`, while texteditor
siblings carry prose. Shorten safely or route definition changes to
[field metadata](field-metadata.md); curation does not change bounds mid-edit.

#### Write-path gate

1. Freeze the approved delta and baseline for every ID. Use the [Content writes
   contract](../references/core/command-surface.md#content-writes) for guarded apply
   and recovery. A local manifest’s rollback is conditional, not atomic; remote
   recovery is manual. A required guard without an owner implementation blocks the
   edit, including a one-record edit. Reconcile failed or ambiguous IDs before retry.
   For large rich-text manifests, preflight the full release and bound the payload
   by bytes as well as record count. If release gates allow splitting, use disjoint
   batches with the reviewed before-hashes and separate recovery bundles; splitting
   is not equivalent to a single guarded release when all-or-nothing is required.
2. Compare each owner readback against its preimage: the target changed as planned,
   unrelated fields stayed intact, and required indexing/cache effects completed.
   Verify every row, not a spot check.
3. Check editorial intent, not just presence. Author from source evidence using the
   owning spec; a truncated sibling field is not an excerpt or teaser. For glossary
   claims preserve source title, original URL, attributable author/publisher and
   dates where known, access date, language, supported claims and optional archive.
   Identify translations and preserve credible conflicts. Keep provenance out of
   schema unless the vocabulary has an equivalent property.

#### Date and status corrections

Read the approved schedule/end-date policy, including its time zone and boundary
rules, and locate the canonical stored status field consumed by templates and schema.
Derive the status for each affected record from its verified schedule (use the
approved new dates if dates also change). Missing or ambiguous inputs or policy
block that record; an editorial status does not imply a WordPress publication
transition. Apply only the approved source fields through the write-path gate.
Read back dates and canonical status for every affected ID, then verify affected
rendered labels, filters and JSON-LD against the same policy, including boundary
cases where applicable. A display-only computed field is not a stored correction.

#### Bulk rich-text reformat (many records)

Reformatting a bulky single-`<p>` `texteditor` field into rich text (intro `<p>` →
`<ul><li>` → closing `<p>`) across a whole CPT is a fan-out variant of this Edit route with a
**pre-write QA gate**. Follow [`../references/curation/bulk-rich-text.md`](../references/curation/bulk-rich-text.md):
learn the format from a sibling field, extract per-key+base64 (TSV silently drops rows),
batch-reformat with a strict no-invention prompt, run the machine QA gate (format + fidelity +
links + no-drop + grammar) **before** writing, then apply and reconcile the frozen
IDs through the write-path gate to catch skipped records. **Do not listify prose** (testimonials, short definitions, bios).

### Merge

**Do not delete the duplicate until inbound-relation proof exists.** Gate steps:

1. Freeze all inputs in owner readbacks.
2. Choose the canonical record by URL, user/profile link, inbound relations, and verified content.
3. Copy missing good fields into the canonical record.
4. Rewire inbound relations from the duplicate to the canonical record.
5. Reindex/cache if needed.
6. **Gate:** verify no live references to the duplicate remain (inbound-relation scan returns empty).
7. Only after that proof: trash/delete the duplicate.

### Delete

1. Confirm identity from owner readback.
2. **Gate:** confirm no inbound refs, no profile/user dependency, and no unique media/data dependency.
3. If any dependency remains uncertain, leave the record unchanged and report the missing proof.
4. Prefer an approved reversible trash/archive operation once the gate passes; permanent deletion requires explicit scope.

**Exit:** the intended mutation is done and before/after evidence is captured, or the unresolved owner/gate is recorded as blocked.

## Phase 4 — Verify

**Entry:** a route executed, or an audit-only route needs a report.

**Actions:**
1. Read every affected record through its owner. Verify index health separately
   from CPT inventory when indexing matters; absence of index evidence is not OK.
2. For profile/user work, verify: profile `post_author`, WP user identity, user meta
   `voxel:profile_id`, and the Voxel name/title/org/location fields.
3. For merge/delete, verify the duplicate no longer has inbound references.
4. Report exact owner operations, results, and any unverified or blocked IDs.

**Exit:** status healthy, or remaining warnings classified as pre-existing/unrelated.

## Mistake guards

- Never merge/delete without inbound relation scan and explicit safety gate.
- Never repair profile/user links without checking both WordPress user meta and Voxel record fields.
- Never trust generated display names; re-read stored fields after mutation.

## Success criteria

- [ ] Target records identified from owner evidence (not assumed).
- [ ] Field mutations are narrow and evidence-backed.
- [ ] Profile/user invariant verified when relevant.
- [ ] Merge/delete passed the safety gate with inbound-relation proof.
- [ ] Record and applicable index-health evidence included in the report.

## Reference index

| Need | File |
|---|---|
| Commands | [`../references/curation/cli-map.md`](../references/curation/cli-map.md) |
| Profile/user/relations semantics | [`../references/curation/field-semantics.md`](../references/curation/field-semantics.md) |
| Bulk rich-text reformat (texteditor fields, many records) | [`../references/curation/bulk-rich-text.md`](../references/curation/bulk-rich-text.md) |
| Create/edit/merge/delete checklist | [`../references/curation/lifecycle-checklists.md`](../references/curation/lifecycle-checklists.md) |
| Destructive safety gates | [`../references/curation/merge-delete-safety.md`](../references/curation/merge-delete-safety.md) |
| Broad investigation subagent | [`../references/subagents/voxel-curator-agent.md`](../references/subagents/voxel-curator-agent.md) |
