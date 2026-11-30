# FAQ Authoring Workflow

Write or improve visible FAQ question-and-answer rows for one specific content
source: article, service page, glossary term, local page, event page, product
page, or Voxel CPT record. This workflow produces reader-facing FAQ content; it
does not produce schema.

## Route boundary

Use this route when the requested deliverable is visible Q&A copy or a review of that
Q&A alone, including a bulk FAQ-only request. A `faq` field is not a routing signal by
itself:

- For a multi-field quality report, use [`content-review.md`](content-review.md) and
  apply the FAQ standard only to its FAQ fields. For a coordinated profile, imported
  Video completion, or geo-child, the parent workflow owns its embedded FAQ lane.
- For repairing only how approved rows render, use the owning template route from the
  [index](README.md). For JSON-LD only (`FAQPage`, `QAPage`), use
  [`settings.md`](settings.md). Neither asks for new Q&A.
- If the body cannot support useful follow-up questions, hold FAQ authoring and hand off
  a separately requested body task to [`content-generation.md`](content-generation.md).

## Entry Criteria

1. A content source is available: live URL, post ID/site/CPT, rendered HTML,
   Voxel data packet, or pasted source text.
2. The target content type is known or inferable (`article`, `service`,
   `glossary`, `local`, `event`, `product`, `other`).
3. The target language and whether this is a standalone FAQ page vs embedded FAQ
   section are known or inferable.

If the source content is missing, ask for it before Phase 0.

## Phase 0 - Resolve Source and Owner

**Entry:** Entry criteria met.

**Actions:**

1. Resolve the evidence source and destination separately: WordPress body, Voxel
   repeater, Elementor static rows, or pasted text. For a requested Voxel apply to
   an absent repeater, hold the write pending [field-definition repair](cpt-repair.md).
   Re-read stored values after provisioning before preparing the FAQ delta.
2. Fetch the full source content. For Voxel records, use `wpdev voxel:fields` and
   `wpdev voxel:data`; for live pages, capture rendered text/HTML as needed. Freeze
   the requested mode: review existing rows, author candidates, or author and apply.
3. Capture existing FAQ rows, if present, without overwriting them.
4. Write a compact source packet in memory or `/tmp/faq-source-<slug>.md` with:
   title/H1, content type, target audience, source sections/fields, existing FAQ,
   local/place facts, claims that must not be invented, and target output count.

**Exit:** The owner and frozen source packet are known. Authoring requires enough
source evidence for useful rows; review may proceed with limited evidence and mark
unsupported claims `needs-source` or `reject`. Existing rows remain unchanged.

## Phase 1 - Load Standards and SEO Methodology

**Entry:** Phase 0 packet exists.

**Actions:**

1. Read [`../references/voxel/faq-authoring.md`](../references/voxel/faq-authoring.md).
2. Apply [`../references/voxel/claude-seo-authoring.md`](../references/voxel/claude-seo-authoring.md)
   because FAQ rows are reader/SERP-facing copy. Use Read-fallback for upstream
   claude-seo methodology; do not claim a tool ran when it did not.
3. Treat `docs/seo-checklist.db` as the checklist source. Use the writing-only
   rules from the reference; do not add schema or rich-result requirements.

**Exit:** writing gates are loaded: clear Q&A pairs, natural-language questions,
answer-first, self-contained answers, source evidence, page-type specificity, and
length targets.

## Phase 2 - Question Plan

**Entry:** Phase 1 standards loaded.

**Actions:**

For review-only, inventory all existing rows by intent and pass them unchanged to
Phase 4. For authoring:

1. Classify page type and intent:
   - article: informational follow-up
   - service: eligibility/process/cost/duration/risk/next step
   - glossary: optional genuine follow-up only
   - local: service-area-specific follow-up
   - event: attend/register/location/replay/speaker
   - product: use-case/fit/constraint/support
2. Build 5-10 candidate questions from source gaps, related entities, and user
   follow-up intent.
3. Reject candidates that:
   - duplicate the lead/definition/body without adding follow-up value;
   - require unsupported facts;
   - exist only for schema/rich-result purposes;
   - are boilerplate across many pages;
   - would make a glossary term page look template-farmed.
4. Select the final target set, normally 3-6 rows for an embedded section or
   enough rows to satisfy the standard for a standalone FAQ page.

**Exit:** Review inventory covers every current row, or the authoring plan lists selected and rejected questions with reasons.

## Phase 3 - Author FAQ Rows

**Entry:** Phase 2 question plan complete and authoring was requested. Review-only runs
skip this phase and take existing rows to Phase 4.

**Actions:**

1. Partition 5-10 homogeneous content items per `voxel-faq-author` batch and run
   bounded waves through `references/core/parallel-dispatch.md`.
2. Pass each item a stable scope id, source packet, question plan, target language,
   content type, output count, and FAQ writing standard.
3. Require one leaf envelope per content item using the authoring standard’s
   [output shape](../references/voxel/faq-authoring.md#output-shape):
   `question`, `answer`, `intent`, `evidence`, `word_count`, `confidence`.

**Exit:** candidate FAQ rows exist with evidence and word counts.

## Phase 4 - QA and Revision Gate

**Entry:** Phase 3 candidates returned or Phase 2 identified the full set of existing rows.

1. Apply the standard's [QA gate](../references/voxel/faq-authoring.md#qa-gate), including
   its [answer length and standalone minimum](../references/voxel/faq-authoring.md#checklist-derived-rules)
   and [explicit exclusions and rich-text checks](../references/voxel/faq-authoring.md#explicit-lexical-exclusions-and-rich-text).
   Check glossary rows are after the main body; reject unsupported service/product/YMYL
   guarantees, prices, outcomes, or advice.
2. For authoring, revise or reject `needs-source` or `reject` rows. For review-only,
   record evidence and a verdict for each row without rewriting it.

**Exit:** Final candidates are supported, non-duplicative, self-contained and page-type
appropriate, or every reviewed row has an evidence-backed verdict. Review findings do
not authorize apply.

## Phase 5 - Output or Apply

**Entry:** Phase 4 produced approved candidates or review-only verdicts.

1. Deliver the FAQ table and, when useful, repeater-ready `question`/`answer` JSON
   mapped to the live row keys. Review-only ends with verdicts and findings, not new rows.
2. When the authorized apply targets record values, use [curation's edit gates](curation.md#edit).
   If using `voxel:apply-content`, follow the [FAQ-only preservation gate](../references/voxel/faq-authoring.md#faq-only-apply-preservation)
   for the fresh excerpt, prepared hash and non-FAQ before/after proof. Pass approved
   rows and their fingerprint to the coordinator; it writes once. A caller using FAQ as
   a shared subflow takes approved rows from Phase 4 and keeps its own write gate.
3. An existing correct dynamic binding needs no template edit. For a static-row
   destination, perform only the template handoff; do not create a parallel repeater.
   An authorized static-row update or new/defective binding goes to the
   [template owner](README.md) with approved rows, exact node path and expected render.

**Exit:** Rows or verdicts are delivered; any authorized write has an evidence-backed
receipt or an explicit pending/blocked handoff. An apply request is not satisfied by a handoff alone.

## Phase 6 - Verification

**Entry:** FAQ rows delivered or written.

**Actions:**

1. Static verification: re-run the Phase 4 QA gate on the final rows, or verify complete
   review-only row coverage and evidence for each verdict.
2. If written to WordPress/Voxel, read back the stored field and confirm equality.
3. If rendered on a page, use the [browser verification checklist](../references/verification/browser.md#standard-verification-checklist-the-subagent-returns-passfail-per-item).
   Expand each accordion to verify full text and actual paragraph/emphasis/list elements.
   This is FAQ acceptance, not a separate page audit.
4. Record deferred verification when the page is not live yet; do not mark it done.

**Exit:** Review coverage is complete, draft rows are statically validated, or the
requested apply has exact native read-back and live verification (or is reported blocked).

## Output Contract

Return:

1. Source: page/post/content item and owner.
2. FAQ rows: question, answer, intent, evidence, word count.
3. Rejected questions: question and reason.
4. QA result: pass/fail against writing standard.
5. Apply status: not requested, deferred, or verified write/read-back.
