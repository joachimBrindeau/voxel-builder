# Image generation workflow for Voxel / Elementor WordPress sites

Use this for new image assets and their authorized featured, hero, social, schema,
or thumbnail assignment. The requested artifact is a media file/attachment. Configure
Lean SEO generated OG profiles, dynamic slots, and fallback selection through
[settings](settings.md#route-o--og-images); if that profile needs a new source image,
this workflow supplies the accepted attachment ID, not the profile write.

Apply the [editorial image run gates](../references/voxel/editorial-image-run-gates.md) first, including for one record. This workflow owns media wiring, not publication. Use `seo-image-gen` for generation and `seo-images` for delivery checks.

## Entry criteria

- Target is a Voxel/Elementor WordPress site or a Klarc-like site managed through the Voxel Builder workflow.
- Deliverable attaches images to WordPress content, not only local files.
- User wants unique, topic-specific, production assets.

## Phase 0 — backend smoke test

**Entry:** Entry criteria are met and no prompt batch has been authored.

1. Resolve `seo-image-gen` through the host's advertised skill catalog and invoke it
   natively when supported. Otherwise locate its `SKILL.md` through configured skill
   roots and follow it inline. Record the resolved source; if neither form is available,
   stop instead of substituting ad-hoc image-generation guidance.
2. Verify the actual generation backend is live in this session.
   - Preferred: NanoBanana MCP, Pro model (`gemini-3-pro-image-preview`) for Joachim/Klarc-quality work.
   - Check that generation tools are available before authoring a large batch.
   - If MCP absent, try the skill's direct fallback only if the required configured environment is present.
   - Do not assume a backend from a prior session is still attached.
3. Check backend access without spending. Use the first approved target as the paid pilot in Phase 4; reuse matching receipts on resume.
4. If no backend is live, stop and report exact unblock options: reconnect MCP, set required API key/env, or add credits.

**Exit:** Backend and required model capabilities verified, or blocked.

## Phase 1 — discover WordPress targets

**Entry:** Phase 0 passed.

1. Use project wrapper first when present, else `wp --path=/path/to/site`.
2. Confirm site with `wp core is-installed` and `wp option get siteurl`.
3. Resolve the native field owners. Before creation, bind work to the planned slug; require a verified record ID before assignment.
4. Collect `ID`, `post_type`, `post_title`, `post_name`, status, `_thumbnail_id`, attachment URL, alt text, file path.
5. For uniqueness, hash actual files on disk. Distinct attachment IDs are not enough.

**Exit:** Worklist has every target and a `needs_new` flag based on file hash, not DB ID.

## Phase 2 — concept and approval gate

**Entry:** Phase 1 target worklist is complete.

1. Use scene-first art direction, not prop shuffling.
2. Commit to a concept per image: who, where, action, topic anchors, composition, light, camera.
3. For batches over about 10 images, generate one family/core block first and build a labeled contact sheet unless user explicitly authorizes autonomous full run.
4. Brand colors are accents only, never an object prison.
5. Avoid generic law imagery and repeated oak-table / teal-folder / brass-token still lifes.

**Exit:** User approved direction, or explicitly chose autonomous full run.

## Phase 3 — prompt authoring

**Entry:** Phase 2 direction gate is approved.

1. Use `seo-image-gen` for global prompt-engineering structure.
2. Use the Voxel-specific reference `../references/voxel/image-generation.md` for Joachim/Klarc constraints.
3. For large sets, parallelize prompt authoring with subagents only. Leaf subagents write family JSON prompt files; they do not generate or QA.
4. Verify every prompt file exists, parses as JSON, and count/IDs match input before generation.
5. Match the approved site medium (illustration or photography) and references. Require concrete action, varied framing and no stray text, logos or courtroom clichés.

**Exit:** Validated per-item prompt file(s), one prompt per target.

## Phase 4 — generate and QA

**Entry:** Phase 3 prompt manifest parses and covers every target exactly once.

1. Generate family-by-family with the live backend.
2. Use Pro/NanoBanana for important Joachim/Klarc work unless explicitly overridden.
3. QA every image with vision: topic read, no readable text, no logos, no malformed hands/faces, no forbidden clichés, score.
4. Minimum acceptance is the user-specified floor (for Klarc services/posts: 8/10 unless changed).
5. If the same defect survives two edits, swap object class instead of looping.
6. If no-text constraints create a hard concept ceiling, say so and request a narrow constraint relaxation rather than fabricating quality.

**Exit:** Accepted image per target, score at or above floor.

## Phase 5 — optimize before upload

**Entry:** Phase 4 images meet the quality floor.

1. Convert to WebP before upload.
2. Use target hero dimensions appropriate to the site; Klarc service/post heroes use 1600×900 unless changed.
3. Follow [image metadata and provenance](../references/voxel/image-generation.md#image-metadata-and-provenance). Check final bytes, decoded pixels and required crops after optimization.

**Exit:** Approved WebP with verified dimensions, byte budget and factual provenance.

## Phase 6 — batch upload and attach

**Entry:** Phase 5 optimized files and target manifest are complete.

Import each accepted block, including a single image. Respect draft-only, no-write and spend restrictions.

1. Finish QA acceptance for the current family/block first.
2. Before import, route newly written titles and descriptive alt text in the site language through the [mandatory n8n Humanizer](../references/voxel/claude-seo-authoring.md#mandatory-n8n-humanizer) and independent review.
3. Bind post ID, type, slug, WebP path and hash, title and alt in the reviewed manifest.
4. Import through the [audited media path](../references/voxel/image-generation.md#wordpress-and-voxel-upload-specifics).
5. Assign the featured attachment by ID through the native owner and verify readback.
6. Preserve Voxel/Elementor source-of-truth boundaries; do not edit templates when only media attachment is needed.

**Exit:** Every target in the batch has correct new thumbnail attachment.

## Phase 7 — verify and purge

**Entry:** Phase 6 attachment read-back passes.

1. DB verify `_thumbnail_id`, attachment mime type, URL, alt text.
2. Verify actual file format, dimensions, size and provenance.
3. Hash all target files and prove every required target has distinct pixels.
4. Coordinate one cache purge with the owning workflow after assignment and release.
5. Check browser decoding, crop and alt on desktop and mobile on the single and any image-bearing listing. Report missing template bindings separately.

**Exit:** Report per-ID acceptance, unique hashes, dimensions, missing files, provenance and cache results.

## Failure rules

- Do not claim generation happened without a generated file and QA result.
- Do not claim uniqueness from distinct attachment IDs.
- Do not upload raw PNGs when WebP-first was required.
- Do not continue a large generation run when the visual direction is rejected unless user explicitly says full autonomous.
- Do not use generic `image_generate` if the task specifically requires claude-seo/NanoBanana Pro and that backend is unavailable; report the backend block instead.
