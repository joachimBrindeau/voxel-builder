# Article delivery

Use with [Content Generation](../../workflows/content-generation.md#complete-articles).
A topic and a count trigger the full sequence. Research precedes drafts.
Follow [delivery mode](../../workflows/content-generation.md#delivery-mode) for local publication and explicit overrides.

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
   and competing targets. Put a link to every already published post that
   overlaps the new intent (usually the site's existing pillar) into the brief
   itself, near the top of the body: drafts written without it each come back
   from independent review as a cannibalisation repair and cost a Humanizer
   round per article. For MyProof use 2,500+ words per pillar and 1,500+
   per satellite without padding. Never substitute editorial intuition for data.

## Author and review

- Use a swarm for independent packets. Select and verify the requested model
  (MyProof: `gpt-6.3-astra`) from returned metadata. Record scope IDs, source
  hashes, author, independent reviewer and verdict. Reject gaps and duplicates.
  Legal citations need paragraph-level checks against the cached consolidated
  text (article *and* paragraph number, which authority grants a status and
  where it is published, e.g. eIDAS qualified status on the trusted lists):
  drafts confidently mis-number paragraphs and the Humanizer never catches it.
- Apply `seo-content`, [SEO writing](claude-seo-authoring.md) and Claude Blog.
  Answer directly, ground claims in inspected primary sources, distinguish
  evidence from guarantees and retain useful examples, tables, links and
  qualifications. Require specialist review where needed. Never invent bylines.
- Run the [mandatory n8n Humanizer](claude-seo-authoring.md#mandatory-n8n-humanizer)
  on every authored field before independent review, including titles, metadata,
  takeaways, HTML, FAQ and image text. Recheck receipts before delivery.
- Brief each independent reviewer with the packet hash, receipt, draft, brief and
  cached sources, and require: a packet-versus-draft diff judging every Humanizer
  change for meaning drift (validated rows can strengthen a hedged claim); a
  fact-check against the cached primary sources and their usage rules; the SEO field
  limits; and cannibalisation against every published post. A new article that
  overlaps an existing published post must link to it (one sentence near the top):
  the reviewer returns exact old/new strings, applied as a Humanizer edit row.
  Run reviews for independent articles in parallel.

## Native delivery checklist per ID

| Owner | Acceptance |
|---|---|
| WordPress | Intent-specific title, stable slug, approved status, clean post_content. Voxel h1 supplies exactly one visible H1. Preserve existing identity and out-of-scope fields. Before creating a record, check that no post of any type (including attachments) owns the slug: WordPress would silently add `-2`/`-3`. Pick a distinct slug and map the internal links that point to it when the packet is built, without editing the humanized sources. |
| WordPress post_excerpt | Write and deliver each meta description with slug and character count. Apply seo-content-brief and [excerpt review](lean-seo-excerpt-meta-descriptions.md) with the stricter article band: 130-150 characters, one specific plain sentence. Verify exact public meta description. |
| Voxel sources | Distinct verified documents in native rows: source-title, source-url, source-author, source-publisher, source-date. Omit unknown optional cells, never invent them. |
| Voxel faq | [FAQ](../../workflows/faq-authoring.md): useful, supported question and answer pairs, tested in the visible accordion. |
| Voxel takeaways | [Key takeaways](../../workflows/key-takeaways.md): 3-5 independently useful conclusions with evidence, one texteditor value per row, e.g. {"value":"<p>…</p>"}. Check actual storage first. |
| Voxel icon + featured media | [Editorial media contract](editorial-image-run-gates.md#editorial-media-contract): one native icon and one distinct approved featured image with reviewed alt per article. |

Keep the three repeaters separate. Never mirror them in HTML. When migrating,
remove only the matched legacy block (e.g. “À retenir”) in the same reviewed
record delta. Compare all remaining bytes. Do not imply schema authorization.

## Release evidence

Publishing recipe (the timing rule lives in SKILL.md → Natural editorial writing):

1. Import the approved WebP with `wp media import <absolute path> --title --alt --porcelain`
   from a task-owned staging directory under the site's uploads; a path relative to the
   site root is resolved elsewhere and fails as "File doesn't exist". Read back hash,
   title and alt on the attachment.
2. Unwrap links to siblings that do not answer 200 yet (keep the anchor text), record
   them, and restore them when each target publishes: a live page never links to a 404.
   Restore through `voxel:apply-content` on `post_content`, `faq` and `takeaways` together:
   `--prepare` for the strict hash, diff that only `<a>` wrappers change, then
   `--yes --rollback=<file>` (`--yes` alone is refused). Fold the applied bytes back into
   the publish payload so the next relink starts from the live text.
3. Create in one native `POST /wp/v2/posts` with `status: publish`, `featured_media`
   and `voxel_fields` (h1, icon, faq, takeaways, sources). A `rest_invalid_voxel_fields`
   `unsupported_target` means the voxel-addon field-mutation registry lacks an adapter
   for that field type: fix the registry test-first instead of writing meta directly.
4. Read back every field against the packet, then verify in the browser. On MyProof the
   Single's title card covers most of the mobile hero, so judge hero crops on desktop.
   The record icon paints on preview cards (blog listing, related cards), not on the
   Single itself: verify it there.
5. Keep one coordinator state per batch: a `published.json` slug → ID map, the
   `pending-links.json` unwrap log and the per-article payload files. After every
   publication, rerun the relink step for all published records and read every one back
   (not just the new one): a relink rewrites earlier records.

Media text for a new image is its own Humanizer plan (title + alt bound to the WebP
hash); queue it as soon as the image passes pixel QA so it is ready when the text review
lands, instead of after it.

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
