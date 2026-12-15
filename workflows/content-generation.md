# Content Generation Workflow

Generate reader-facing / SERP-facing field content for one or many Voxel CPT
records — `definition`, `h1`, `hook`, `post_excerpt`, `sources`,
or a body/`description` field — from source evidence, authored to the **field-scoped
spec** and applied through the sanctioned gated write path. This workflow produces
content values; it never invents schema and never writes raw meta/SQL.

## Complete articles

“Rédige un article”, “seed le blog”, a topic batch or an end-to-end rewrite
activates the [article delivery contract](../references/voxel/article-delivery.md)
**before research or writing**, even without the words SEO, FAQ, excerpt, image
or icon. It coordinates the phases below and their specialist handoffs. A named
field-only change stays narrow. A brief, content draft and live article are
different delivery states.

## When to Use

- A CPT single's field is empty, thin, or off-spec across one or many records
  (e.g. glossary `definition`/`hook`/`excerpt`/`sources` backfill).
- The user asks for new or improved field copy. Choose candidate-only or apply at
  intake; bulk work stays per-record verifiable in either mode.

## When NOT to Use

- Standalone visible FAQ rows, even a bulk apply: use [`faq-authoring.md`](faq-authoring.md).
  For body plus separately requested FAQ, author the body first, then give FAQ the
  approved body and current rows; assign each field once. A standalone summary block
  goes to [key takeaways](key-takeaways.md). Full Organization profiles, imported
  Video completion and geo-children keep all their editorial lanes with their owner.
- Quality report only: use [`content-review.md`](content-review.md). To apply already
  approved exact values without authoring, use [`curation.md`](curation.md).
- Static Elementor body: resolve the owning tree and hand off the approved copy/delta to [its workflow](README.md#resolve-ownership). Resume the separately requested FAQ or schema work from the accepted body and stored FAQ rows, not guessed record fields.
- Schema-only / meta-resolver config with no copy authored - use
  [`settings.md`](settings.md).
- Entity-equivalence research or `sameAs` population - use
  [`identity-linking.md`](identity-linking.md).

## Entry Criteria

1. Site, target CPT, target fields and record set (IDs, query or planned
   articles with unique intent and slug) are known.
2. `wpdev voxel:fields` + `wpdev voxel:data` can read the CPT and a real sample.
3. The 9router endpoint is reachable (`curl $NINEROUTER_URL/api/health`) or an
   equivalent authoring model is available.

If the field set or record scope is ambiguous, ask one focused question before Phase 0.

## Phase 0 - Resolve Field Scope, Owner, and Source Packet

**Entry:** Entry criteria met.

**Actions:**

1. Read each target's field-scoped standard from the table below. If a required
   definition is absent, stop that field and hand off its approved definition to
   [CPT repair](cpt-repair.md). Resume from live definition read-back and re-read
   existing values before counting gaps (stored metadata may become visible again).
   Apply neither definition nor public binding under a record-only approval.
2. Resolve each field's native owner and actual core/field mapping through
   [Content writes](../references/core/command-surface.md#content-writes).
   Record repeater subfield shapes and `maxlength`.
   For a definitional CPT, also load and enforce the identity contract from
   `seo-defined-terms.md`: exact-term `post_title`, slugified-term `post_name`, and
   individually LLM-authored term-first `h1` (maximum 70 characters).
3. Before web research or `needs-source`, resolve cross-record business/location/person/service
   claims across all relevant published CPTs: live `voxel:fields`, Voxel-aware corpus reads,
   selected `./wpdev voxel:data <site> --id=<id>` confirmation, aliases, and cycle-safe
   inbound/outbound relations through two hops. Emit `dataset_resolution_state: PASS|BLOCKED`,
   scope/counts/filters/pagination/zero-result proof, and `D##` locator/SHA-256/relation-path/
   classification/approval/redacted-excerpt/confidence rows. Unknown is CONFIDENTIAL; redact
   before external models. Author only from PUBLIC or approved INTERNAL_PUBLISHABLE evidence.
   Self-contained transformations may record `dataset_resolution_state: NOT_APPLICABLE` with reason.
4. Build per-record source packet (`/tmp/gen-<cpt>-<id>.json`) from resolved evidence; capture
   existing values with `wpdev voxel:data --id=<id>` as rollback evidence.

### Field standards (also used by content review)

| Target field | Field-scoped reference |
|---|---|
| `definition` (answer block) + `h1` + `hook` + `sources` on a definitional CPT | [`../references/voxel/seo-defined-terms.md`](../references/voxel/seo-defined-terms.md) |
| `faq` repeater (standard for review or an embedded authoring lane; standalone FAQ routes separately) | [`../references/voxel/faq-authoring.md`](../references/voxel/faq-authoring.md) |
| `post_excerpt` / meta-description field (incl. `hook` used as meta) | [`../references/voxel/lean-seo-excerpt-meta-descriptions.md`](../references/voxel/lean-seo-excerpt-meta-descriptions.md) |
| any reader/SERP copy (methodology + gates) | [`../references/voxel/claude-seo-authoring.md`](../references/voxel/claude-seo-authoring.md) |
| bulk mechanics (9router concurrent generate + validate-retry) | [`../references/voxel/lean-seo-ninerouter-concurrent-generation.md`](../references/voxel/lean-seo-ninerouter-concurrent-generation.md) |

**Exit:** every target field has scoped spec, write owner, dataset gate, and source packet.

## Phase 1 - Load Standards and Methodology

**Entry:** Phase 0 packets exist.

**Actions:**

1. Apply [`../references/voxel/claude-seo-authoring.md`](../references/voxel/claude-seo-authoring.md):
   resolve the upstream SEO capability (or read-fallback its methodology; record
   which). Reader/SERP copy never ships as ad-hoc prose.
2. Load the field-scoped length/structure/grammar gates from the Phase 0
   reference into an explicit per-field acceptance spec used verbatim by both the
   author prompt and the Phase 3 QA gate.
3. Treat `docs/seo-checklist.db` (glossary/definition branch) as the checklist
   source for definitional fields.

**Exit:** a written per-field acceptance spec exists (length band, opening form,
prose rules, source/citation rule, forbidden transforms).

## Phase 2 - Partition and Dispatch Authors

**Entry:** acceptance spec ready.

**Actions:**

1. Enumerate leaves as `entity:<cpt>:<id>` and partition 5-10 homogeneous records
   per batch, waves ≤ host concurrency cap (see
   [`../references/core/parallel-dispatch.md`](../references/core/parallel-dispatch.md)).
2. Dispatch the [`../references/subagents/voxel-content-author.md`](../references/subagents/voxel-content-author.md)
   brief (build mode) for each batch, passing the source packet, the per-field
   acceptance spec, allowed research (e.g. a verifiable Wikipedia/Wikidata fetch
   for `sources`), and the return schema. Use the dispatch contract’s inline fallback
   if needed, retaining the concurrent-generation mechanics for authoring.
3. Require one envelope per record+field: `value`, `evidence`, `word_count`/`char_count`,
   `sources` (verified only), `confidence` (`supported` / `needs-source` / `reject`).
   A subagent never writes to WordPress.

**Exit:** candidate values with evidence exist for every record; no author wrote to the site.

## Phase 3 - QA Gate

**Entry:** candidate values returned.

**Actions:**

1. Validate every value against the Phase 1 acceptance spec: length band,
   term-as-subject / answer-first form, neutral prose, no truncation markers, no
   leaked tags/tokens, meta fields under the resolver limit.
2. Reject any value that is a mechanical transform of a sibling field, any
    fabricated or unverifiable `sources` row (drop it; empty beats invented), and
    any `needs-source`/`reject` envelope. Regenerate rejected leaves once. Every review
    verdict records candidate input SHA-256; reject it if current SHA differs. Fresh review
    session follows substantive rewrite unless exact SHA proves unchanged.

3. Confirm unrelated fields are untouched in the candidate set (the author only
   returned the targeted fields).

**Exit:** Every accepted candidate is `supported` and on-spec; blocked fields retain
reason and evidence. Candidate-only runs deliver these values, field keys, verdicts
and packet fingerprints here. Do not enter apply or claim live verification.

## Phase 4 - Apply Through the Gated Write Path

**Entry:** Phase 3 passed for the approved candidates and the exact record delta is authorized.

**Actions:**

1. Use [Content writes](../references/core/command-surface.md#content-writes) for
   discovery, batch preflight, write-time guards and recovery. If an approved CLI
   exception uses a manifest, preserve out-of-scope excerpt and use the owner's
   canonical sanitized values (empty optional repeater cells may be omitted).
2. Compare each applied record with the approved delta and retained values. Skip
   proven no-ops; report `APPLIED/ALREADY/FAILED/BLOCKED`. Reconcile ambiguous or
   unrecovered rows before retrying; a manifest is not an atomic transaction.
3. Verify affected record indexes; purge the authorized cache scope once after
   reconciling the batch rather than purging per row.

**Exit:** Every applied record passed the exact readback and derived-state gates;
failed or blocked rows retain their evidence and recovery status.

## Phase 5 - Verify

**Entry:** apply complete.

**Actions:**

1. Re-read every article (for other backfills, a representative sample: complete,
   sparse and typical) through the native owner and
   assert stored value equals generated value; report fill counts per field and
   length min/median/max within band.
2. Verify the downstream surface: the meta-description resolver, `DefinedTerm`
   JSON-LD, TermIndex/tooltip, or card/loop render actually serves the new copy
   (curl/browser, not DB alone).
   - When a record still carries an intentional editorial noindex flag, first
     confirm the rendered robots directive and confirm that Lean SEO emits no
     JSON-LD for that exact URL. Treat the absence as the expected noindex state,
     not as a schema defect. Record schema verification as deferred until the
     guarded release removes noindex.
   - Do not use a post-type-wide `schema:validate-live` PASS as proof for a
     touched record: that command resolves one representative published URL and
     may select a different, indexable record. Capture the sampled URL, then
     inspect each touched canonical URL directly after noindex removal.
   - After the one required purge, compare the plain canonical URL with a unique
     cache-busted fetch. They must serve the same final content and metadata;
     differing responses are unresolved cache state, not a completed verify.
3. Report per-field coverage (`filled/total`), off-spec count (target 0), and any
   records left `needs-source` for human sourcing.

**Exit:** target fields are on-spec and rendered; residual `needs-source` records
are explicitly reported, not silently filled.
