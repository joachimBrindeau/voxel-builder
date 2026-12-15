# Voxel / Joachim image-generation specifics

This reference carries the site-specific and operator-specific rules. Use it with
[`../../workflows/image-generation.md`](../../workflows/image-generation.md). For global
model/tool behavior, resolve the installed `seo-image-gen` capability through the host's
skill catalog or configured-root read fallback.

## Model and backend preference

- Treat NanoBanana Pro as a default for applicable Klarc-quality work only. Preserve explicit model, resolution and async approvals across resume; do not silently upgrade or switch backends.
- Check availability without spending. Use the first approved target as the real-file pilot and reuse valid receipts on resume. Follow the [editorial image run gates](editorial-image-run-gates.md) for spend, independent review and delivery.
- If the NanoBanana tools do not surface in `tool_search` but `hermes mcp list` shows the server enabled, drive it directly: a small stdio JSON-RPC client that reads the server's command/args from the Hermes config, runs `initialize` → `notifications/initialized` → `tools/call` (`set_model pro`, then `gemini_generate_image` / `gemini_edit_image` with absolute `output_path`), and skips non-JSON stdout lines. Resolve the API key in-process from the Hermes dotenv when the config entry is a placeholder (`***`, `${VAR}`); never print it. A `400 API key not valid` means the placeholder was passed through, not that the backend is down.
- If NanoBanana is genuinely absent, do not silently switch to a lower-quality/generic backend for production images. Report the block and options.
- Use the site's approved medium and palette. Where supplied originals govern the style, compare existing images for composition collisions, not as substitute references. Vary the viewpoint, action and setting.
- Laptops attract brand logos; prompt "closed unbranded laptop" or remove the mark with one `gemini_edit_image` pass, then re-QA.

## Art direction

- Images must be topic-specific real scenes with varied concrete items, humans, and context.
- Avoid generic law imagery and abstract-object-only still lifes.
- Brand colors are accents only: teal, pale rose, cream, brass. Do not make the palette an object prison.
- Rotate shot types: wide establishing, mid/over-shoulder, high three-quarter/overhead, and limited macro.
- Each prompt needs a named idea, not just props: WHO / WHERE / ACTION / TOPIC ANCHORS / COMPOSITION / LIGHT / CAMERA.

## Text and logo control

Readable text, pseudo-text, numbers, brand names, maker marks, silkscreen, engraved lettering, and logo-like emblems are hard failures unless explicitly allowed.

Text magnets and swaps:

- Leather folders leak embossing: use completely blank covers or face-down folders.
- Circuit/dev boards leak silkscreen: use a matte featureless black module, blank green PCB rectangle with traces only, optical disc, USB/microSD cue, or abstract software handoff cue.
- Calculators leak digits: use blank displays or replace with scale/curve cards.
- Ledgers/technical drawings leak figures: use blurred grey rows or line-art without characters.
- Angular marks drift into letters: use soft organic emblems, blobs, rings, or petal clusters.

If an object leaks text across two edits, swap object class instead of editing again.

## Klarc topic cue families

Use these as starting motifs, then vary scene/action per item so pixels stay unique.

- Brevets: machined prototype, exploded component, sealed invention dossier, registry slot, prototype inspection.
- Marques: one large soft-organic emblem, comparison of two emblems, protective glass, registry filing, brand-use handoff.
- Logiciels: featureless black module, blank data disc, dark non-readable UI blocks only if user allows, code escrow as sealed media, handover of software asset.
- Financement / CIR-CII: dossier sequencing, blurred grey rows under loupe, lab prototype beside funding file, blank calendar/timeline blocks, investor table without readable deck text.
- Savoir-faire: strongbox, sealed dossier, brass key, protected glass, blank method cards, wrapped prototype.
- Valorisation / R&D / PI strategy: prototype plinth, valuation curve card without figures, multi-asset table, portfolio review scene, due-diligence room.

## Batch discipline

- Large batches use block-and-approve by default. If user explicitly chooses full autonomous, continue but keep family progress and QA logs.
- Separate prompt authors from independent prompt and pixel reviewers. Workers return bounded artifacts and verdicts; only the coordinator submits paid jobs and imports accepted files.
- Verify prompt file count and IDs before generation.

## WordPress and Voxel upload specifics

- For Klarc service/post heroes, use 1600×900 unless changed.
- Import through the audited `wpdev` surface described in `../core/command-surface.md`. Where its supported WP-CLI path returns `--porcelain`, require exactly one numeric attachment-ID line amid notices or hook output.
- Verify the native attachment/featured mapping by authoritative readback, not only CLI output.
- Distinct attachment IDs do not prove uniqueness. Hash the actual files on disk.
- Use LSCache/WP/Elementor purge paths after upload.
- Keep Voxel source-of-truth boundaries: media changes belong to attachments/post meta; do not mutate Elementor/Voxel templates unless the image surface is template-owned.
- For a mounted-path import, use a task-owned staging directory under `wp-content/uploads/` that the site process can traverse. Apply file permissions to the staged file, not to the directory: `0664` lacks directory search permission. Supply reviewed `--title --alt --porcelain`, retain the receipt and reconcile the attachment before removing only task-owned staging files.

## Placing images in an EF page tree

- Copy the media row shape from a live export (`ef-content-block-row` with `kind: media`, `media_type: image`, `media_image.src` as `image-src` → `image-attachment-id`, `size: large`, `media_image_alt_mode: custom`, `media_position` responsive `top-main`); never hand-invent it.
- In a two-column hero, put the image in the secondary column card, not above the H1: an image over the H1 pushes the title/CTA below the fold and reads as a caption, and leaves the other column short. Mark only the first image `eager` (it gets `fetchpriority=high`); the rest `lazy`.
- Accept in the browser at desktop and mobile: every `main img` loaded with alt, no horizontal overflow, then a full-page vision pass for crops, glued headings and column voids.

## QA acceptance

- Minimum score follows user floor; for the Klarc unique post/service run, floor is 8/10.
- Hard gates (reject): legible text or pseudo-text; screen, logo or interface; a clearly off-palette colour; eyes cut by the rendered hero crop; wrong anatomy; collage, panels or photographic blur; copy of a reference; a misleading reading (money handover, firing, violence); an off-topic scene. Also required dimensions/format and honest provenance; metadata stripping is not proof of authentic photography.
- Notes only, never a rejection: prompt-detail fidelity, character gender, approximate gesture, cut hair, crops the template hides (for example a title card over the mobile hero).
- Vision-QA topic ambiguity can be advisory when page heading disambiguates, but under-floor images must be regenerated or edited.

## Image metadata and provenance

Follow the SKILL.md editorial-image gates and `seo-image-gen` post-processing reference. Keep metadata factual and identify illustrative AI imagery honestly; never fabricate camera, lens or photographer provenance. Removing optional technical metadata does not remove pixel-domain SynthID. Preserve originals and bind final delivery approval to the actual reviewed bytes.
