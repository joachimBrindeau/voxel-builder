# Article delivery

Use with [Content Generation](../../workflows/content-generation.md#complete-articles).
A topic and a count trigger the full sequence. Research precedes drafts. Stop
at candidates unless the user authorized writes for this site and status.

## Before drafting

1. Record site, language, audience, product evidence, market, conversion goal,
   existing URLs, topic boundaries and exclusions. Snapshot native records,
   field definitions, Single and card bindings, SEO resolver and approved art.
   Compare an actual article with the template. Missing fields or bindings go to
   [CPT repair](../../workflows/cpt-repair.md) or the owning template workflow,
   not a substitute section in the body. For requested donor parity, compare
   complete typed definitions, not field counts. Map templates by verified local
   role. Preserve records, relations and sibling types. Never force a refused port.
2. Load requested skills in full, including applicable subskills, references,
   scripts, prerequisites and gates. Record versions, paths and probe results.
   Check installed files if a loader misses Claude Blog. Inventory MCP servers,
   aliases, provider and capability names, generic schemas (DataForSEO may use
   `api_request`) and local adapters before declaring absence. Probe read-only.
   Separate missing, unauthorized, quota, transport and truncation. Fetch full
   results before scoring. No unapproved spend, installs or substitutions.
3. Run `seo`, `seo-plan`, `seo-dataforseo`, `seo-cluster` and
   `seo-competitor-pages` with applicable dependencies. Save dated queries,
   locale, measured volumes and provider; unknown is not zero. Do not sum
   overlapping variants. Inspect real ranked URLs, intent and competitors,
   compare pairwise SERP overlap under the skill threshold and check existing
   pages for cannibalization. Merge, split or retarget before writing. Retain
   matrix, competitor gaps, strategy, architecture, calendar and roadmap.
4. Use `seo-content-brief` per URL: unique primary intent, variants, slug,
   pillar or satellite, outline, evidence, examples, unanswered questions,
   CTA and internal anchors in both directions. Check inbound links, orphans
   and competing targets. For MyProof use 2,500+ words per pillar and 1,500+
   per satellite without padding. Never substitute editorial intuition for data.

## Author and review

- Use a swarm for independent packets. Select and verify the requested model
  (MyProof: `gpt-6.3-astra`) from returned metadata. Record scope IDs, source
  hashes, author, independent reviewer and verdict. Reject gaps and duplicates.
- Apply `seo-content`, [SEO writing](claude-seo-authoring.md) and Claude Blog.
  Answer directly, ground claims in inspected primary sources, distinguish
  evidence from guarantees and retain useful examples, tables, links and
  qualifications. Require specialist review where needed. Never invent bylines.
- Use the user's n8n Humanizer. Load `using-n8n-skills-official` and applicable
  workflow skills. Verify the configured queue and agent, pilot one fingerprinted
  section, then process HTML and FAQ in bounded chunks. Reconcile execution IDs,
  terminal status and outputs. Reject changes to facts, numbers, links, structure
  or meaning. On failure retain originals, report the blocker before publication,
  never edit the shared workflow or swap models. Retry only from current bytes.

## Native delivery checklist per ID

| Owner | Acceptance |
|---|---|
| WordPress | Intent-specific title, stable slug, approved status, clean post_content. Voxel h1 supplies exactly one visible H1. Preserve existing identity and out-of-scope fields. |
| WordPress post_excerpt | Write and deliver each meta description with slug and character count. Apply seo-content-brief and [excerpt review](lean-seo-excerpt-meta-descriptions.md) with the stricter article band: 130-150 characters, one specific plain sentence. Verify exact public meta description. |
| Voxel sources | Distinct verified documents in native rows: source-title, source-url, source-author, source-publisher, source-date. Omit unknown optional cells, never invent them. |
| Voxel faq | [FAQ](../../workflows/faq-authoring.md): useful, supported question and answer pairs, tested in the visible accordion. |
| Voxel takeaways | [Key takeaways](../../workflows/key-takeaways.md): 3-5 independently useful conclusions with evidence, one texteditor value per row, e.g. {"value":"<p>…</p>"}. Check actual storage first. |
| Voxel icon | Distinct, relevant, supported icon per article. Verify native storage and rendering. If REST rejects the type, use only an authorized typed content manifest with prepare, dry run, fingerprints and rollback. |
| Featured media | Use seo-image-gen and seo-images with [image generation](image-generation.md) and [run gates](editorial-image-run-gates.md). Read the site's brand guide and inspect approved references; supply them to the generator. Review a pilot before batching and independently inspect every crop. Reject style drift, generic symbols, stray text and duplicates. Import optimized assets, attach by ID and verify descriptive alt. |

Keep the three repeaters separate. Never mirror them in HTML. When migrating,
remove only the matched legacy block (e.g. “À retenir”) in the same reviewed
record delta. Compare all remaining bytes. Do not imply schema authorization.

For MyProof read the workspace's myproof-illustration-guidelines.md and
myproof-brand-guidelines.pdf plus both approved originals. Use NanoBanana Pro
2K, professionals in action, technical engraving and risograph grain, #002234,
#FFEEEB and sparse #C44536. No 3D. Export 1600 × 900 WebP under 200 KB.
Use the approved risographie series, not rejected illustrations.

## Release evidence

Run Claude Blog strict preflight for each final package: Capability Discovery,
Format Completeness, Visual Verification, Content Review, Asset + Link Integrity.
Retain reports, previews and independent reviews. Fix and rerun after changes.
Do not treat an old score, a PDF or a blocked gate as live acceptance.

Back up, recheck preimages, use the parent workflow's guarded apply and recovery,
verify index and purge once. Read back every ID, including unchanged controls.
On desktop and mobile visit every public canonical URL, compare metadata,
H1, image and alt, visible summaries exactly once, sources, FAQ interactions,
internal navigation, tables, overflow and console. Check cards and archive.
Report counts, per-URL evidence, corrections, unresolved gates and local versus
production status separately. Never deploy from this workflow.
