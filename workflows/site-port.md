# Site Port Workflow

Copy and adapt a named Elementor artifact across sites or CPTs (including within
one site), or replace a target with an actual donor copy. The donor is an input
contract, not a source of target-owned claims or IDs. Peer inspiration and catalog
starters for a general EF build belong to [`build.md`](build.md); in-place V3→V4
conversion belongs to [`migrate.md`](migrate.md). A narrow deliverable such as the
public archive/results surface keeps its own route, even with a sibling as input.

## Entry Criteria

- Source site and donor artifact resolve by post ID, URL, template role, saved section,
  or widget path. Target site, role and create/replace/merge mode are identifiable.
- The port or replacement is requested. Inspection alone uses the relevant read-only
  owner in the [index](README.md).
- Follow [MCP vs CLI](../references/core/command-surface.md#wpdev-mcp-vs-cli) and the
  [Elementor mutation](../references/core/elementor-mutation-tools.md) and
  [browser](../references/verification/browser.md) contracts. For a donor single or
  explicit command/saved-copy request, follow the full
  [donor replacement gate](../references/core/elementor-mutation-tools.md#donor-based-single-replacement).
  Prove equality of any required exact copy before adaptation; keep an unadapted
  saved copy detached. Record separate read-back, authorized retirement and runtime receipts.

## Phase 1 — Inventory Both Sites

**Entry:** source and target identifiers resolve.

1. Capture source and target language, purpose, brand, URLs, kit/tokens, active CPTs
   and template assignments. For same-site ports, read shared context once; compare
   differing roles, schemas, record values and dependencies.
2. Inspect source with `wpdev elementor:tree` and `wpdev elementor:dump`. Inspect target
   too when replacing or merging existing data.
3. Read `_voxel_page_settings` for both artifacts. Treat page settings as source-owned
   state even when empty-looking; copy only understood keys and map site-local values.
4. Run `wpdev voxel:templates`, `wpdev voxel:fields`, and `wpdev voxel:sample` for each
   source CPT used and each plausible target CPT.
5. Run `wpdev voxel:data` on representative source and target records. Never infer field
   availability or value shape from labels.
6. Inventory dependencies in one pass: dynamic tags, CPT and field keys, relations,
   template/card/post/taxonomy/media IDs, URLs, CSS IDs, global tokens, shortcodes,
   queries, filters, and custom widget types.
7. Recursively inspect every referenced Elementor template/card. Continue until the
   dependency graph closes; a clean page payload does not prove its referenced templates
   are portable.
8. Flag implicit loop context: `_vx_loop` using `@site(loop_post)` while
   `_ef_loop_query.post_type` is blank, plus visibility rules comparing
   `@site(loop_post.type.slug)` to a source CPT. These require explicit target mapping.

**Exit:** evidence bundle contains both site profiles, Elementor trees, CPT/field
inventories, representative data, and complete dependency inventory.

## Phase 2 — Build Adaptation Manifest

**Entry:** Phase 1 evidence complete.

1. Create one mapping row per dependency with source value, semantic purpose, target
   value, evidence, transformation, fallback, and status.
2. Map CPTs by purpose and behavior, not slug similarity. Map fields by meaning, Voxel
   field type, cardinality, storage shape, and representative values.
3. Classify every source element as `preserve`, `translate`, `adapt`, `rebind`, `replace`,
   or `omit`.
4. For missing target fields, choose exactly one disposition: map an equivalent live
   field, use a supported fallback, omit dependent UI with approval, or mark a schema
   dependency. For an existing or blueprint-managed target CPT use [CPT repair](cpt-repair.md);
   for an authorized genuinely new target type use [CPT lifecycle](cpt-lifecycle.md).
   Resume only from live schema/registration read-back; neither handoff authorizes
   record backfill. A field with a similar name alone is not a mapping.
5. Mark unresolved rows `blocked`. Do not write while any critical row is blocked.
6. Give each implicit loop an explicit target CPT whenever the target artifact is not
   guaranteed to run inside the same archive/search context. Remove source-CPT visibility
   gates when the explicit query already provides the required scope.
7. Decide whether referenced templates are preserved, recursively ported, replaced, or
   inlined. A numeric target ID without dependency-level evidence is not a valid mapping.

**Exit:** manifest accounts for every dependency and visible-content block; all critical
rows have evidence-backed target values.

## Phase 3 — Produce Target Blueprint

**Entry:** no critical manifest row blocked.

1. Convert source tree into a target blueprint using [Build's Plan gate](build.md#phase-2---plan)
   (non-trivial authoring) and current target schemas. Pass the frozen manifest and donor
   evidence into planning. If the port also converts legacy nodes, use migration mode and
   apply [migration's preservation and zero-legacy checks](migrate.md#the-iron-law).
   Freeze the donor's rendered information and any target-owned FAQ rows and
   visible FAQ bindings marked for retention. Site Port owns one target tree
   write; source JSON is not a write-ready payload.
2. Apply target language to headings, labels, buttons, forms, empty states,
   accessibility names, validation text, and SEO-facing copy.
3. Adapt narrative and CTAs to target audience, offering, geography, and conversion goal.
   Do not use word-for-word translation when site focus differs.
4. Rewrite every site-local reference from manifest. Preserve Elementor element IDs only
   when scoped CSS/JS requires them and they are collision-free.
5. Validate widgets and props against current target schemas. Remove unsupported source
   settings only when no required behavior or content is lost; otherwise map a supported
   replacement or block on an explicit omission decision.

**Exit:** blueprint contains no unresolved source IDs, URLs, CPT/field keys, media IDs,
or untranslated visible copy unless explicitly preserved.

## Phase 4 — Safety Gate And Write

**Entry:** blueprint and manifest pass review.

1. Present source, target, create/replace/merge mode, omissions, schema handoffs, and
   fallbacks. Get confirmation when replacement scope or lossy omission was not explicit.
2. Capture the target preimage and restore evidence under [core rule 6](../references/core/rules.md);
   preserve revision history.
3. Use the [guarded document owner](../references/core/command-surface.md#write--verify).
   Assemble and write the target tree once; leave the donor and its unapproved shared
   dependencies unchanged, including on a same-site port.
4. Read target data back immediately. Compare every critical mapping and retained
   target FAQ against the frozen evidence. For conversion, require zero unapproved
   legacy nodes in the converted region and prove donor state is unchanged.
5. Save reusable ports as library templates when requested. Keep the final page and each
   recursively ported dependency independently lintable and rollbackable.

**Exit:** target stores intended artifact, rollback exists, source remains unchanged, and
read-back matches critical mappings.

## Phase 5 — Static And Data Verification

**Entry:** write read-back passed.

1. Run `wpdev elementor:lint <target> --post <id>`. Resolve unknown widgets/props, type
   mismatches, malformed tags, and invalid referenced post IDs.
2. Re-run `wpdev voxel:data` for representative target records. Prove each dynamic binding
   resolves with correct target shape or declared fallback.
3. Search written data for source domain, source-only IDs, source CPT/field keys, leaked
   `@post(...)` text, untranslated strings, and Unicode corruption.
4. Run the same leak scan against every newly created referenced template, not only the
   target page.
5. Use the [document save and cache checks](../references/core/elementor-document-save.md)
   for required native save, CSS/assets and cache effects. Keep each verdict separate.

**Exit:** lint passes, dependency leak scan is clean, and data bindings resolve.

## Phase 6 — Render Verification And Handoff

**Entry:** Phase 5 passes.

1. Verify target at desktop and mobile widths with a unique browser session.
2. Check selectors, headings, language, focus, CTAs, dynamic values, forms/filters, links,
   media, responsive layout, console errors, page errors, and literal tag leakage.
3. Assert expected loop cardinality. Count rendered feed/card items and compare with the
   source behavior or manifest; one featured item does not prove the recent-feed loop ran.
4. Verify content after every loop. Check the next sibling section's heading, copy, form,
   and CTA because loop context leakage can silently empty later static cards.
5. For CPT templates, test representative target records including one sparse record to
   prove fallbacks and conditional visibility.
6. Detect visible fixed overlays/drawers and compare the untouched source before assigning
   ownership; shared header defects must be reported separately from the port verdict.
7. Capture and read screenshots. Compare with source only for intentionally preserved
   structure; target correctness outranks pixel identity.
8. Exercise every ported search row from its actual assigned public role, not just the donor or a page preview. A header-authorized search definition does not prove a library-based 404 definition is authorized. Keep public-role authorization explicit and test deassignment, draft/password protection, and unrelated private roles before expanding an allowlist. Treat expected main-document 404 status/console reports separately from script or subresource errors.
9. Report target IDs, manifest summary, omissions/fallbacks, donor preservation,
   verification receipts and named pending prerequisites from the manifest.

**Exit:** target renders in target language and focus, uses valid target CPT fields and
dependencies, passes runtime checks, and contains no accidental source-site residue.

## Failure Routing

- Missing target field/schema: keep the item blocked and follow Phase 2 step 4.
- Missing target values: [curation](curation.md) for supplied values; use the
  [editorial owner](README.md) for new copy. Keep values out of the port's tree write.
- Missing media: map verified target assets, or use [image generation](image-generation.md)
  if new assets were requested. Never reuse source attachment IDs across sites.
- Unknown widget/schema mismatch: verify the target schema and native runtime first;
  hand off a demonstrated plugin/source defect rather than scheduling a full page audit.
- Ambiguous language, brand voice, or target focus: ask one focused question before copy mutation.
