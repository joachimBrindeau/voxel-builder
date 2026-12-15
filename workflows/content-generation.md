# Content Generation Workflow

Generate reader-facing / SERP-facing field content for one or many Voxel CPT
records — `definition`, `h1`, `hook`, `post_excerpt`, `sources`,
or a body/`description` field — from source evidence, authored to the **field-scoped
spec** and applied through the sanctioned gated write path. This workflow produces
content values; it never invents schema and never writes raw meta/SQL.

## Delivery mode

For requested content on a verified local workspace `.test` site, the standing
instruction is to **publish**. Set WordPress status `publish` for every accepted
entry, including glossary terms and articles. Proceed through Phases 4–5 without
asking again or stopping at a draft. Hold failed or unreviewed entries.

An explicit draft-only, preview or no-write request overrides this default.
Research, suggestions and audits do not authorize creation. Do not release
unrelated drafts or change indexing. This authorization never covers production,
remote sites or deployments. Verify the writer’s site and origin before applying.

## Glossary entries

Drafting or rewriting complete glossary entries, even a single term or a list
without IDs, activates the glossary steps below instead of the article contract.
Keep field-only edits narrow; a glossary hub layout belongs to Build.
A complete entry requires the same icon and featured image as a complete
article: apply the [editorial media contract](../references/voxel/editorial-image-run-gates.md#editorial-media-contract).

Invoke the named skills in phase order. On a skill-loading host, load each skill
and execute its procedure on the supplied inputs. Record skill, scope, input
fingerprint, output artifact and verdict. Reading instructions alone does not
count. Unlike the general methodology fallback, a missing skill, unapproved
spend or absent required result is `BLOCKED` for affected terms. Continue
independent terms. Only the orchestrator may spend or write to the site.

## Complete articles

“Rédige un article”, “seed le blog”, a blog topic batch or an end-to-end article rewrite
activates the [article delivery contract](../references/voxel/article-delivery.md)
**before research or writing**, even without the words SEO, FAQ, excerpt, image
or icon. It coordinates the phases below and their specialist handoffs. A named
field-only change stays narrow. A brief, content draft and live article are
different delivery states.

## When to Use

- A CPT single's field is empty, thin, or off-spec across one or many records
  (e.g. glossary `definition`/`hook`/`excerpt`/`sources` backfill).
- The user asks for new or improved field copy. Resolve [delivery mode](#delivery-mode)
  at intake; verify every record independently.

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

1. Site, target CPT, target fields and record set (IDs, query or proposed terms
   or articles) are known. Pin the target language, country and requested status.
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
4. Build a private source packet per record. Capture existing values with
   `wpdev voxel:data --id=<id>` for rollback. For new terms check titles, aliases
   and slugs across statuses; use `planned:<cpt>:<slug>` until an authorized
   creation returns a real ID. Never pass a planned key to a writer.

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

1. Apply [SEO authoring](../references/voxel/claude-seo-authoring.md). For complete
   glossary entries the orchestrator runs these skills **before** splitting batches:
   - `seo-dataforseo`: discover the provider and endpoint schemas (including
     `api_request`). Reuse matching dated results; run the skill’s cost checks
     before any new calls and account for spend afterwards. Collect volume,
     organic difficulty, intent and ranked organic URLs per query and locale.
     Reconcile returned keywords against inputs. Recover truncated responses;
     keep unavailable metrics null, never zero. Send only public queries.
   - `seo-cluster` (planning only): compare SERP overlap across the whole list,
     aliases and existing glossary, article and service targets. Retain the matrix
     and a decision per seed: new term, improve existing, alias or hold. Resolve
     flagged pairs before drafting; hold inconclusive conflicts. One definition
     per distinct intent. Never merge records or manufacture terms to fill letters.
   - `seo-content-brief`: run new or improve mode for each retained target. Save
     its primary query, audience, competitor gaps, distinctive example, outline,
     primary sources and links to the hub and relevant live pages. Adapt the brief
     to the [defined-term standard](../references/voxel/seo-defined-terms.md) and
     verified native field limits, not blog word counts or sales CTAs. Verify
     claims against the actual sources; search results alone are not evidence.
2. Load the field-scoped length/structure/grammar gates from the Phase 0
   reference into an explicit per-field acceptance spec used verbatim by both the
   author prompt and the Phase 3 QA gate.
3. Treat `docs/seo-checklist.db` (glossary/definition branch) as the checklist
   source for definitional fields.

**Exit:** a written per-field acceptance spec exists (length band, opening form,
prose rules, source/citation rule, forbidden transforms). For complete glossary
entries, reconcile every seed to a decision. Dispatch only retained targets with
verified evidence, a brief and the required skill results.

## Phase 2 - Partition and Dispatch Authors

**Entry:** acceptance spec ready.

**Actions:**

1. Use `entity:<cpt>:<id>` or the planned key from Phase 0. Partition 5-10 homogeneous records
   per batch, waves ≤ host concurrency cap (see
   [`../references/core/parallel-dispatch.md`](../references/core/parallel-dispatch.md)).
2. Dispatch the [`../references/subagents/voxel-content-author.md`](../references/subagents/voxel-content-author.md)
   brief (build mode) for each batch, passing the source packet, per-field
   acceptance spec, allowed research and return schema. For glossary entries
   include the accepted term decision and individual brief. Use the dispatch
   contract’s inline fallback if needed; retain the same evidence requirements.
3. Require one envelope per record+field: `value`, `evidence`, `word_count`/`char_count`,
   `sources` (verified only), `confidence` (`supported` / `needs-source` / `reject`).
   A subagent never writes to WordPress.
4. Use `creative/humanizer` while drafting. The orchestrator must then run the
   [mandatory n8n Humanizer](../references/voxel/claude-seo-authoring.md#mandatory-n8n-humanizer)
   on every newly authored reader-facing field, including short text. Require
   full coverage before independent fact-checking and review. For glossary entries
   preserve canonical terms, neutral definitions, factual qualifiers and citations.

**Exit:** candidate values with evidence exist for every record; no author wrote to the site.

## Phase 3 - QA Gate

**Entry:** candidate values returned with verified receipts for every authored field.

**Actions:**

1. Validate every value against the Phase 1 acceptance spec: length band,
   term-as-subject / answer-first form, neutral prose, no truncation markers, no
   leaked tags/tokens, meta fields under the resolver limit.
2. Reject any value that is a mechanical transform of a sibling field, any
    fabricated or unverifiable `sources` row (drop it; empty beats invented), and
    any `needs-source`/`reject` envelope. Regenerate rejected leaves once. Every review
    verdict records candidate input SHA-256; reject it if current SHA differs. Fresh review
    session follows substantive rewrite unless exact SHA proves unchanged.

3. Require an independent fact-check and editorial review of the processed copy.
   For each glossary batch dispatch a fresh `voxel-content-author` in review
   mode to run `seo-content` on the exact humanized drafts, briefs and evidence.
   Check intent, usefulness, originality, factual support and E-E-A-T per term.
   Require an independent verdict and matching SHA-256 for each complete draft.
   Re-run humanization and independent review after edits; self-review cannot
   substitute. Report omitted, blocked and unresolved terms alongside drafts.
4. Confirm unrelated fields are untouched in the candidate set (the author only
   returned the targeted fields).

**Exit:** Every accepted candidate is `supported` and on-spec; blocked fields retain
reason and evidence. Candidate-only runs deliver these values, field keys, verdicts
and packet fingerprints here. Do not enter apply or claim live verification.

## Phase 4 - Apply Through the Gated Write Path

**Entry:** Phase 3 passed for the approved candidates and the exact record delta is authorized.
Recheck the [n8n Humanizer receipts](../references/voxel/claude-seo-authoring.md#mandatory-n8n-humanizer)
against the final write payload. Block missing, edited or unreviewed fields.
For complete articles and glossary entries, hold publication until the
[editorial media contract](../references/voxel/editorial-image-run-gates.md#editorial-media-contract)
release evidence exists for that topic's icon and featured image.

**Actions:**

1. Use [Content writes](../references/core/command-surface.md#content-writes) for
   discovery, batch preflight, write-time guards and recovery. If an approved CLI
   exception uses a manifest, preserve out-of-scope excerpt and use the owner's
   canonical sanitized values (empty optional repeater cells may be omitted).
2. For local publication, recheck identity and slug before creating a record.
   Bind the returned ID to the reviewed entry. Use the native status owner to
   set `publish` only with the complete reviewed content. A temporary draft is
   not delivery. Read back the ID, status and canonical URL on the target site;
   if the transition fails, report it and reconcile before retrying.
3. Compare each applied record with the approved delta and retained values. Skip
   proven no-ops; report `APPLIED/ALREADY/FAILED/BLOCKED`. Reconcile ambiguous or
   unrecovered rows before retrying; a manifest is not an atomic transaction.
4. Verify affected record indexes; purge the authorized cache scope once after
   reconciling the batch rather than purging per row.

**Exit:** Every applied record passed the exact readback and derived-state gates;
failed or blocked rows retain their evidence and recovery status.

## Phase 5 - Verify

**Entry:** apply complete.

**Actions:**

1. Re-read every article and glossary entry (for other backfills, a representative sample: complete,
   sparse and typical) through the native owner and
   assert stored value equals generated value; report fill counts per field and
   length min/median/max within band.
2. For each published glossary URL run `seo-page` and `seo-schema` read-only.
   Verify the exact canonical, title, H1, meta description, sources, related
   links and [defined-term graph](../references/voxel/seo-defined-terms-schema.md)
   against the approved fields. Follow the A–Z link to the term and its breadcrumb
   back in a browser. For explicitly requested drafts stop after native readback and
   mark live checks deferred; never publish or change indexing to run them.
3. Verify the downstream surface: the meta-description resolver, `DefinedTerm`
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
   - For complete articles and glossary entries, verify the icon and featured
     image with alt on the single, listing and menu, desktop and mobile, per the
     [editorial media contract](../references/voxel/editorial-image-run-gates.md#editorial-media-contract).
4. Report per-field coverage (`filled/total`), off-spec count (target 0), and any
   records left `needs-source` for human sourcing.

**Exit:** target fields are on-spec and rendered; residual `needs-source` records
are explicitly reported, not silently filled.
