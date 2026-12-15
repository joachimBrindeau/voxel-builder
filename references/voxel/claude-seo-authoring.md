# Route all SEO writing through claude-seo upstream (mandatory)

Any time this skill **authors or refactors reader-facing / SERP-facing copy** on a Voxel
site — a geo-child uniqueness set, a CPT single's `h1`/`hook`/`description`/`faq`/
`conversion-*`, bulk `post_excerpt` / meta descriptions, or content-surgery rewrites — the
research and the writing MUST go through the **claude-seo upstream skills**, not ad-hoc
prose. claude-seo is the maintained SEO source of truth; re-deriving SEO judgement inline
produces weaker, drifting copy and silently skips the anti-doorway / E-E-A-T / meta-length
gates. This reference is the portable recipe; the per-surface gates live in
[`../core/criteria.md`](../core/criteria.md) (`claude-seo-baseline`, `content-methodology`).

## Resolve the upstream SEO capability

1. Prefer the host's installed `seo-local`, `seo-content-brief`, `seo-content`,
   `seo-page`, `seo-schema`, or `seo-image-gen` skill by name.
2. If native invocation is unavailable, inspect the host's advertised skill catalog
   or configured skill roots, locate the routed skill's `SKILL.md`, read it, and follow
   it inline. Do not assume a Claude cache, Codex home, or fixed filesystem path.
3. If neither the routed skill nor its source file is available, stop the authoring
   route and report the missing upstream capability. Do not silently replace it with
   ad-hoc SEO prose.

Never claim an upstream skill ran when its methodology was only read and applied inline.
Record `applied <skill> methodology via read fallback`, including the resolved source path.

## Surface → claude-seo skill routing

| You are authoring… | Resolve this capability |
|---|---|
| Local / geolocated page (geo-child), local schema, NAP, doorway/swap-test judgement | `seo-local` |
| The page copy itself — outline, per-section word counts, keyword placement, meta length, **information gain**, E-E-A-T | `seo-content-brief` |
| Content-quality / E-E-A-T audit of an existing page | `seo-content` |
| Single-page on-page audit (title/H1/meta/schema/images) | `seo-page` |
| JSON-LD structured-data shape/validation | `seo-schema` |
| Featured/OG/hero image generation | `seo-image-gen` |

## The two mandatory moments

### 1. BASELINE before you write (research)
Before authoring a derived/geo page, run the claude-seo **baseline** on the LIVE **source**
page (e.g. the canonical service) via the routed skill (usually `seo-local` + optionally
`seo-page`/`seo-schema`). It is **READ-ONLY** (fetches the URL, writes a `.md` report). Capture
its **gap list** — the areaServed/doorway/uniqueness/title-signal issues your write must close.
Write the report to `/tmp/BASELINE-<slug>.md`. **Gate:** no authoring starts until the baseline
gap list exists (`claude-seo-baseline` criterion).

### 2. METHODOLOGY while you write (authoring)
Author every uniqueness / body / meta field against the claude-seo content rules — concretely:
- **Keyword placement:** place the primary topic naturally in the title, H1 and opening explanation; follow the current upstream methodology without imposing a keyword-density percentage. Preserve useful entities and terminology while avoiding unnatural repetition.
- **Meta length** (`seo-content-brief` §Meta Tag Rules): the field that feeds
  `<meta name="description">` (per site, often the Voxel `hook`/`excerpt`) authored to the
  claude-seo range, **bounded by lean-seo's `LEAN_SEO_DESC_LIMIT = 155`** (target 120–152).
- **Information gain** (`seo-content-brief` §Information Gain, non-negotiable): state exactly what
  new value the derived page adds that the source does not — for a geo page this is the genuine
  local specifics (real local programmes/ecosystem), never "more detail".
- **Swap test + ≥500-word / >60 %-unique** location-page bar (`seo-local` §Local On-Page SEO):
  replacing the city name MUST break coherence, or it is a doorway page.
- **E-E-A-T** (`seo-content-brief` §E-E-A-T): named author, cited sources/dates; critical for
  YMYL (finance/health/legal).

**Gate:** every authored field passes the above (`content-methodology` criterion). Factual
accuracy is absolute — **MUST NOT invent programmes or statistics** to manufacture local uniqueness.

## Sector-specific proof claims

For [MyProof timestamping benefits](../../SKILL.md#split-introduction-and-topic-cards), give the author the exact use case, affected document, parties, decision point and evidence available to each party. Keep the shared intro about the mechanism; let the record’s heading and cards explain what the reader can check. Swap the document and sector with a sibling’s: if the example still works unchanged, make it more specific.

For example, after a client amends a stock order, attribute the amendment through the signed instruction and message, compare the file’s fingerprint with the timestamped one, then compare the timestamp with the execution notice. The broker’s acknowledgment documents receipt. An auditor needs both versions and the broker’s records. Label invented quantities or times as illustrative, never as client testimony. In a research case, use signed lab notes, the original dataset and a presentation or submission instead. State the supporting evidence directly rather than repeating the same disclaimer on every card.

Check the existing hero, process steps, related previews and meta description for contradictory promises. Trace each hit to its owner before editing: a recommendation can render another record’s excerpt. Review the intended section and whole-page residuals separately. Check the actual Markdown body as well as front matter; a fresh description can accompany stale cards. Use the [human prose gate](#human-prose-gate--authoring-and-review) for projection refresh and verification.

## Editorial trust pages

Use this sequence for an About page, publisher presentation or enriched author directory; completeness means answering trust questions, not meeting a generic article word count.

1. Export the requested page, its native profile collection and included preview template. Capture URL, parent, status, loop source/filter, template ID and ordered eligible profile IDs. Retain the existing directory as the identity owner instead of creating a competing About page or hard-coded author cards.
2. Build a claim/source ledger before drafting. Separate legal entity identity, publication responsibility, professional registration and individual article authorship. Prefer company registers and professional directories for credentials; label employer-only biography facts accordingly. Keep company addresses and identifiers attached to the company, and preserve existing article attribution rather than assigning content to a newly added professional profile.
3. Draft around reader questions: what the site explains, who publishes it, who directs publication, who contributes, which primary sources readers can consult, the limits of general information, and how to contact the site or request a correction. State an editorial review/correction process only when confirmed; a professional director alone does not prove personal review of every article. Link the existing profiles and managed legal pages instead of duplicating their entire contents.
4. Plan heading hierarchy across page and template consumers together. If author cards move under a new H2, enumerate all consumers before changing their shared heading level. Preserve native loop context, eligibility and profile destinations; inspect repeated cards for fixed DOM IDs as well as headings. A valid page tree cannot establish shared-template compatibility.
5. Resolve the installed SEO title/description owner from its definitions and usages before choosing override keys; a guessed option accessor returning null is not evidence of missing configuration. Keep navigation labels separate from the visible H1 and SERP title, allowing richer copy without changing the established route.
6. Apply only after the owning build/content gates pass. Read back page and shared-template data, compare the profile ID/URL set and untouched attributions, then verify desktop/mobile headings, real profile/contact/legal navigation, metadata and rendered copy. Report a prepared candidate separately from an applied and browser-accepted page.

## Mandatory n8n Humanizer

This gate applies across all workflows to newly written, rewritten or translated
reader-facing text, including drafts, single-field fixes and delegated work.
Inventory the actual proposed changes: articles, glossary and other CPT fields,
FAQs, takeaways, pages, Elementor rows and templates, metadata, headings, labels,
CTAs, captions, alt text and accessibility copy. **No minimum length.** Exclude
only unmodified material and non-editorial data. Protect identifiers, dynamic
tags, URLs, markup, quotations and verbatim source titles; process the authored
copy around them. Review-only tasks do not enqueue existing text.

1. The orchestrator loads `using-n8n-skills-official`, `n8n-klarc-cli`,
   `n8n-data-tables-official`, `n8n-agents-official` and `site-content-humanizer`
   with its pipeline reference. Use the new-copy procedure, not the bulk extractor
   or automatic WordPress apply script. Verify the live project, Humanizer queue,
   runner, agent binding, check and save nodes. Respect authorization, privacy,
   language and spend limits. Never change the shared runner, schedule or model.
2. Before enqueueing, freeze an independent plan from the authoring diff. Use one
   fresh `itemKey` per run, site, owner (real ID or planned slug), field path and
   chunk. Record the exact queue bindings `itemKey`, `site`, `field`, `contentType`,
   `registre` (language and tone), `keywords` (JSON string), `format` (`texte`,
   `html` or `faq_json`), `postId` when assigned, and `sourceHash` (SHA-256 of the
   exact UTF-8 source). Preserve the original and the plan digest. Reconcile all
   requested keys, including short fields. Never derive the plan from returned rows.
3. Follow “Scoped pilots and shared runs” in the `site-content-humanizer` pipeline
   reference. Check the pending selection against the authorized processing scope;
   limit WordPress writes to the requested records. Retain the pilot receipt alongside later
   batches. Resolve flags against primary sources and resubmit corrected fields.
4. Project the intended delivery bytes back to the same keys, without trimming or
   normalizing. Compare all fields to the frozen plan and live queue before review
   and again before delivery or apply. Use the `terminal` tool with the absolute
   path of [humanizer.py](../../scripts/humanizer.py). Set `PYTHONPATH` to the
   trusted `n8n-klarc-cli` scripts directory containing `n8n_mcp.py`. Arguments:
   `project queue plan candidate` (verified IDs, private JSON array of bindings,
   private JSON object mapping keys to exact output strings). Use batches of 1–100.
   Retain the returned row IDs, run IDs and hashes. Verify the union against the
   original inventory; the checker cannot discover fields omitted from both files.
   For a new record, keep the frozen planned key and absent `postId` in the plan.
   Bind the real ID separately for the writer; changing the plan after creation
   would invalidate a correct receipt.
5. Rerun the same field checks used for drafting on the assembled n8n output,
   plus checks the runner's invariants do not cover: FAQ questions still read
   as questions (the agent can turn one into an infinitive heading and still
   pass), title/H1 length, and the excerpt's one-sentence band.
   Recompute worked examples from exact inputs, including encoding, Unicode
   normalization and line endings where relevant: preserving digits alone does
   not verify a calculation. Give the independent reviewer the complete artifact,
   source packet, field constraints and receipts for a factual and editorial check.
   Bind approval to the final artifact hash. Any later copy edit invalidates its
   receipt and approval: requeue changed text and review the new complete result.
   Recheck native preimages separately. A failed check, unavailable agent, stale
   row or unsupported format blocks the affected item, never a fallback to raw
   copy. Report blocked fields; only the owning workflow may write verified items.

## Human prose gate — authoring and review

The standing prose rules live in [SKILL.md §Natural editorial writing](../../SKILL.md#natural-editorial-writing). For a corpus cleanup or a reported surviving passage:

1. Capture the exact public URL and rendered paragraph, then resolve its native record/field or builder owner. Save complete native preimages and the canonical ID → URL set before drafting.
2. Use public Markdown partitions such as `llms-full-post.txt` for discovery only. Parse complete entries, deduplicate canonical URLs, and reconcile their set with the native inventory; an article partition excludes shared builder and legal surfaces. Label counts by source layer and snapshot, because a stored aggregate may lag current native content.
3. Have each reviewer return per-record exact old/new fragments, reasons and retained exceptions. Check unique matches and overlapping edits in code. Markdown fragments are review material, not native write preimages: re-author against the fresh native field when serialization, markup or content differs.
4. Compare both propositions of each contrast. For a historical report versus current eligibility, identify what the report explains and which supported authority governs eligibility; state those facts directly. Check that the rewrite preserves the original limitation without inventing a broader legal rule.
5. Assemble the complete expected-after record before independent review. Synchronize verified aliases in the review artifact, such as Voxel `description` and `core.post_content`, while emitting only the single native owner in the write manifest; leaving an alias at its before-value creates a contradictory candidate and invalidates its hash-bound verdict. Apply reviewer corrections centrally, recompute hashes, and obtain verdicts for the corrected bytes.
6. Apply through the owning guarded workflow, then compare complete native readback against the reviewed expected-after records. Preserve raw differences and permit only demonstrated field-specific sanitization, such as `R&D` becoming `R&amp;D`; keep wording, HTML structure, URL inventories and repeater order strict rather than broadly normalizing away drift.
7. Refresh derived content through its owners: purge the site, run `./wpdev wp <site> lean-seo regenerate-md --all`, then `./wpdev wp <site> lean-seo llms-full rebuild`. Regeneration alone does not republish the durable aggregate. Reconcile the aggregate’s canonical entry set and native body paragraphs, comparing entry bodies separately from individual Markdown endpoint envelopes.
8. Verify each changed field on its real consumer: article body/H1, opened FAQ or transcript, navigation hook, or meta description. A hook absent from the article can belong to the mega-menu; resolve its binding before treating it as missing or changing templates. Compare meta descriptions through their DOM attributes, not visible article text.
9. Capture exclusive disclosures one at a time: scroll each summary into view with instant scrolling, activate the real browser control, wait for that specific `details.open`, and save its visible answer immediately. Aggregate per-item observations; opening the next member of a shared `details[name]` group closes the previous one, so a final page-wide text snapshot misses earlier answers. For mega-menu category tabs, distinguish hover selection from click navigation; use the observed selection interaction and wait for the target panel before checking hooks.
10. Report surviving hits and projection mismatches explicitly, scoped to the verified article/native-field inventory. Keep shared builder copy, legal pages, attachment metadata and image pixels as separate coverage gates; article acceptance does not certify them. Zero lexical hits alone never passes contextual review.

## Delegated territory pages (city/commune) — packet, gate, humanizer, fact-check

For several territory pages authored in parallel, this sequence produced publish-ready copy on the first apply:

1. **Packet per page** (JSON): every attached record with exact URL, type, address, phone, email and fiche intro/description/FAQ (the only allowed facts); real keyword volumes (DataForSEO) and SERP PAA/top titles; current parent text and the text of any merged pages as legacy copy; one existing sibling page as the shape exemplar. Name the official sources allowed for the generic pathway (exact URLs) and forbid web research on records, rankings ("meilleur…" is answered by explaining how to choose by need), and invented numbers.
2. **Brief** with fields and bounds: `h1`/`seo_title` = head query + city, `seo_description` 120–152 chars with the count, plain `hook` ≤ 320 chars, `post_content` excerpt ≤ 155 chars, `regions_centres` HTML (first H2 with the head term, a direct counted answer, a table of ALL records with link/arrondissement/type/phone, H3 by need built only from fiche facts), `regions_specialistes` HTML (who the specialist is, when to consult, an `<ol>` pathway, ≥ 2 local links, an official-sources line), and 5–7 PAA-driven FAQ entries of 40–110 words each.
3. **Deterministic gate script** that each writer must pass before returning: required fields and length bounds; every record linked; hrefs limited to packet, territory and official URLs (stale sub-commune URLs rejected); phones, emails and numbers present in the packet (or computed counts); a banned-phrase list (em dash, filler, verification leaks such as "reste à vérifier"/"semble", superlatives, cure promises). Prove the gate rejects a deliberately bad fixture before dispatching.
4. Run the [mandatory n8n Humanizer](#mandatory-n8n-humanizer) on every field before fact-checking.
5. **Sentence-level fact-check:** have an independent reviewer compare the outputs with the packets and official sources. Reject fixes that contradict verified records. After corrections, requeue the edited fields, rerun the deterministic checks and renew independent approval of the merged bytes.
6. Recheck live receipts and follow [Content writes](../core/command-surface.md#content-writes). Resolve the actual SEO title and description owners before writing overrides; native H1 and excerpt may already supply both. Verify the rendered result in a browser.

## The post-build re-audit is DEFERRED, not skipped
The claude-seo **re-audit as acceptance gate** (re-run `seo-local`/`seo-schema` on the NEW live
URL, compare to baseline) **cannot run until the page exists**. On a live execution, run it in the
verify phase; on a docs-only pass, record it as `DEFERRED (live-only)` — never as "done".

## Related
- [`seo-geolocation-pages.md`](seo-geolocation-pages.md) — geo derivation knowledge (Phase 0 baseline, areaServed, swap test)
- [`lean-seo-excerpt-meta-descriptions.md`](lean-seo-excerpt-meta-descriptions.md) — the description resolver + `LEAN_SEO_DESC_LIMIT`
- [`../curation/content-surgery.md`](../curation/content-surgery.md) — copy-repair surface (also routes writing through claude-seo)
- [`../core/criteria.md`](../core/criteria.md) — the `claude-seo-baseline` + `content-methodology` gated criteria
