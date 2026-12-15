# Native-template eligibility and active owners

Use before site-wide template propagation or with CPT repair when only part of a CPT
may receive a template. This procedure establishes scope and eligibility; it does not
replace the build, mutation, or browser-acceptance gates.

## Active-owner inventory before site-wide propagation

1. Refresh assignments with `./wpdev voxel:templates <site>` and inspect the current
   command help before adding output flags. Record each candidate's source kind, configured
   role, template ID and tree state. Treat assignments and widget-reference counts as
   configuration evidence, not proof of frontend use: resolver-owned singles can have no
   widget references, while obsolete custom templates can remain assigned. Capture the assignment
   baseline before visiting Voxel's native Edit post type screen: its render handler provisions
   missing single/card/archive documents and saves their IDs even on navigation. For a strict
   read-only audit, do not open that screen. If an empty slot was provisioned during an authorized
   repair, distinguish the generated document from an authored layout and independently check the
   registered `has_archive` flag before proposing any public route or cleanup.
2. Reconcile similarly named taxonomies and CPTs using read-only native probes through
   `./wpdev wp <site> eval-file <probe.php>`. Inspect taxonomy object types, published
   record counts, live Voxel field definitions and their actual taxonomy/relation targets.
   For taxonomy usage, compare `wp_count_terms()` with and without `hide_empty`; then
   confirm relevant relationships directly with a read-only join of term relationships,
   term taxonomy and posts, filtered to the intended post types/statuses. Cached zero
   term counts alone do not establish unused data. Expand to drafts or other consumers
   before making a retirement decision.
3. Resolve a representative term and corresponding replacement record to their native
   permalinks and actual template owners. Check public navigation and resolver behavior
   when deciding whether an old route is still required; a replacement's existence does
   not establish a completed migration or redirect policy.
4. Classify each owner as active, legacy candidate, empty-but-required, or unresolved,
   with evidence and an explicit scope decision. Keep suspected legacy taxonomy templates
   outside automatic propagation pending reconciliation. Report evidence such as zero
   published relationships narrowly; do not turn it into a safe-to-delete verdict.
5. Only after active ownership is established, investigate missing dynamic capabilities
   or request approval for new layouts/providers. An obsolete term template must not
   drive a new term-siblings implementation when the active surface uses post hierarchy.
   Preserve excluded owners and list unresolved scope separately from completed consumers.

Completion: a reconciled owner manifest linking configured assignments, data usage,
canonical routes and inclusion/exclusion reasons; no scope expansion inferred from an
empty template or a legacy-looking name.

## Deploy reusable sections across active singles

1. For each assigned single, inspect its tree and capture a representative public H1, body and existing section count. Distinguish an empty assigned document from an empty public page: the theme fallback may already render a complete article. Identify Elementor-authored records that render their own document and bypass the single.
2. Reference each shared section with an `ef-wrapper` in template mode; preserve its required `classes`, `col_span` and `row_span` props. Replace an existing inline FAQ at its original position rather than appending a second one. Put the nonempty-repeater condition on the shared section so its heading also disappears on sparse records.
3. For an empty single, preserve the native body with a verified `@post(:content)` binding and check whether it already contains the H1. Use the supported initial document save rather than manufacturing a preimage for an existing-document repair. For sibling loops, verify the assigned card has a renderable tree for each eligible CPT; a published but empty preview template is not a fallback. Use a linked sibling title when no usable card exists and verify its destination.
4. Open an actual URL per affected type: compare H1 and body to baseline, count the FAQ once, and exercise a real sibling link. Check populated and empty sections separately. If no record has sources, report only the empty-state result, not positive rendering. Report self-authored pages as exclusions, not silently updated singles.

## 1. Establish value provenance and record linkage

Inventory every potentially affected record. Separate core values, own custom fields,
shared-user provider values, and inbound user-to-profile links. Resolve actual tags on
an eligible populated record, a populated unlinked record, and a sparse unlinked record.

On profiles, `@post(title)` can resolve a shared user's display name despite an empty
stored title. Verify raw values and resolver output independently before approving a
fallback; successful resolution does not establish record-owned identity. Prefer proven
own fields for a narrow repair. Preserve native profile routes rather than substituting
an author route whose resolver may create a profile.

Completion: explicit eligible IDs, excluded IDs, and provenance for each displayed value.

## 2. Prove the native predicate before persistence

Inspect the installed single-template resolver, custom-template normalizer, and visibility
rule registry. For `template:is_single_post`, verify the current implementation: exact
record matching uses `post_type: ':custom'` with `post_id: '<eligible-id>'`; a normal CPT
key selects the post type rather than narrowing it to the supplied ID.

A native `custom_templates.single_post` entry uses explicit `label`, numeric template
`id`, stable unique `unique_key`, and `visibility_rules: [[{...rule...}]]`. Preserve the
default single assignment when global eligibility is not approved.

Run a read-only native probe before writing:

1. Assert the predicate exists in `Voxel\Dynamic_Data\Config::get_visibility_rules()`;
   unknown predicates can be skipped by evaluation rather than fail closed.
2. Evaluate each inventoried record through `Voxel\evaluate_visibility_rules($rules,
   ['template' => ['is_singular' => true, 'post_id' => $id, 'post_type' => $cpt]])`.
3. Assert the exact eligible-ID set, not just one positive result.
4. Exercise representative real `WP_Query` contexts to cover the native `is_single()`
   branch as well as injected visibility contexts.

Completion: registered predicate and exact positive/negative results. Label these checks
synthetic; they do not prove assigned resolution or browser behavior.

## 3. Preserve the assignment boundary

Capture anonymous negative-control text and template baselines before mutation. Hand off
a missing template to the build workflow rather than constructing it through config edits.
Before any authorized assignment, refresh the complete config preimage and inspect the
supported writer's concurrency contract. An internal registry lock does not turn a caller's
earlier read into an atomic expected-hash check; disclose that boundary instead of calling
a separate freshness read CAS. Preserve collection types and unrelated configuration.

Completion: approved template artifact, complete preimage, bounded intended config delta,
and reviewed recovery through the supported owner. A probe is not authorization to write.

## 4. Verify resolution and rendering separately

After an authorized assignment, read back the full config and run the actual template
resolver across the inventory. Require the new template only for approved IDs and unchanged
resolution for every excluded ID. Exercise the repaired incoming-link journey and public
negative-control URLs in real browsers, comparing their saved baselines.

Completion: separate evidence for eligibility, binding provenance, config preservation,
actual resolver results, and browser behavior. Keep native editor-save preservation separate
from raw import, config readback, and public rendering.
