# lean-seo markdown generator — Voxel-aware LLM `.md` companion

The `lean-seo` plugin emits a per-post markdown twin (the "Version markdown pour agents" link on every single) so LLM crawlers get a clean, structured copy of what a human sees. For **missing visible content**, trace the active body owner before editing: `modules/llms/inc/markdown.php` and `lean_seo_markdown_field_maps` govern structured resolution, while `modules/llms/inc/output.php` owns shared HTML-to-text conversion. A correct rendered HTML body can still lose editorial headers, asides or table structure during conversion; adding another field map would conceal that shared defect. This file owns the resolution and parity workflow, so route a thinner `.md` here instead of rebuilding the page.

## Where content comes from (resolution order)

`lean_seo_generate_markdown( WP_Post )` builds output in layers:

1. **Header** — title, meta description, source URL.
2. **Structured body** (`lean_seo_voxel_to_markdown`) — driven by the CPT's entry in `lean_seo_markdown_field_maps`. Map shapes:
   - `text_fields` → `array<string>` of Voxel field keys, rendered inline.
   - `sections` → `array<{heading, body}>` where `body` is a Voxel field key.
   - `repeaters` → `array<field_key, section_label>` — each repeater row expanded.
   - `dtag_fields` → `array<{label, body}>` — free-text dynamic-tag rows; `body` is a dynamic-tag expression (`@post(key)`, `@author(tag)`) or static text, resolved server-side through Voxel's renderer. Label empty = no heading.
   - `relations` → `array<relation_field_key, section_label>` — Voxel `post-relation` fields rendered as a linked-title list.
3. **Rendered body** (`lean_seo_rendered_markdown_for_post`) — the sole body owner when the CPT has no configured structured fields. It converts the rendered page HTML to Markdown automatically; there is no setting or fallback toggle.

## Ownership rule

Markdown has exactly one body owner per CPT:

- If at least one structured field is configured, the field map owns the body.
- If no structured field is configured — including an absent map, an empty map, or a legacy flag-only map — rendered HTML-to-Markdown owns the body automatically.

"Rendered" means the **public frontend response**, not `post_content`. `lean_seo_rendered_body_for_post()` is the single owner of that resolution: it fetches the live permalink and falls back to the post's own stored/builder HTML only when the loopback fails. This matters because a Voxel CPT or template-driven page renders a full page while its own `post_content` is empty — resolving against stored HTML alone yields a body-less `.md` twin that `regenerate-md` still reports as generated. When auditing markdown coverage, count discoverable posts whose stored `_lean_seo_md` is under the thin threshold; a per-type "N/N regenerated" line does not prove the bodies have content.

For native WordPress article content exposed by Voxel's `description` field, prefer a `dtag_fields` entry with an empty label and `body: "@post(content)"`. The metadata-backed `text_fields` resolver can return empty for that field even when `get_field('description')->get_value()` contains the full article. Probe the actual generator and compare every native body heading; do not infer completeness from the live field catalog or a successful option write.

Saving the first structured field intentionally switches ownership. A Voxel/Elementor single template is not stored in `post_content`, so the configured map must cover all reader-facing content it owns. Use **`@post(lean_seo:rendered_html)`** in `dtag_fields` when rendered template content must be part of that structured map.

Do not append rendered output to a structured body as a second path. Fix the owning map or explicitly map `lean_seo:rendered_html`.

## Regex gotcha for native `@post()` keys

The native-tag resolver's key pattern must allow underscores and colons — `post_content`, `lean_seo:rendered_html`. Use `[\w|:-]+`, not `[\w-]+`. A too-narrow class silently drops these keys and the section renders empty.

## Editing the maps

The maps are a **DB option**, not code — site-instance data, correctly kept out of the plugin (which stays agnostic). Read/write:

```bash
# read
wp option get lean_seo_markdown_field_maps
# write (edit JSON, then)
wp option update lean_seo_markdown_field_maps "$(python3 -c 'import json; print(json.dumps(json.load(open("/tmp/maps.json")), ensure_ascii=False))')"
```

The admin UI (`modules/llms/settings.php` + `modules/llms/assets/markdown-fields.js` in `plugins/custom/lean-seo`) exposes `text_fields`, `sections`, `repeaters`, `dtag_fields`, and `relations` tables; the AJAX save (`includes/settings-ajax.php`) sanitizes each. Adding a new map shape = touch all four (PHP renderer, admin UI, JS serializer, AJAX sanitizer).

The option is a **JSON string**, not a serialized PHP array — a manual `update_option` with an array breaks `lean_seo_get_md_field_maps()` (it `json_decode`s; legacy arrays tolerated on read only), so always encode. There are no baked per-CPT maps: every CPT with no configured fields uses rendered HTML-to-Markdown uniformly.

## Verifying parity

1. Use the browser protocol in [`../verification/browser.md`](../verification/browser.md) to capture the actual canonical page. Compare semantic content inside `main`, not global chrome, with generated Markdown. Check headings, examples, references, disclaimers and table captions/ordered cells as well as token leakage; heading parity alone misses lost content and flattened tables.
2. Trace the first divergent boundary: rendered public HTML → resolved body HTML → `lean_seo_html_to_text()` → generated Markdown → persisted `_lean_seo_md` → served companion. When rendered and resolved HTML contain the missing material but the converter drops it, repair the existing shared converter rather than creating a second extractor or site-specific map.
3. Before changing conversion, add narrow failing regressions for the missing semantic structures and retained surrounding prose. Distinguish editorial `header`/`aside` inside `main` from global navigation/footer. For tables, preserve captions, row/cell ordering and inline links, and escape literal pipes rather than flattening cells into prose.
4. Bind test and parity results to the exact implementation/test hashes. If a delayed worker result describes older bytes, classify the current delta and rerun affected tests and public parity before accepting it; do not launch a competing implementation or reuse the older green result.
5. Regenerate persisted companions and durable LLM aggregates through their native owners, then verify generated, stored, served and aggregate entry bodies separately. Include negotiated Markdown when enabled. Compare expected semantic units rather than output byte counts, and keep storage/projection checks separate from real-browser acceptance.
6. Classify apparent missing blocks before counting defects: a paragraph nested in a list item duplicates the same reader unit; generated titles, byline presentation and TOC labels can be alternative projections; inline-anchor whitespace can produce false mismatches. For an actually unmapped repeater with a sole `value` subfield, inspect its live definition and use the native explicit `columns` projection rather than a second rendered-body path. Preserve the existing full map and record native ordering limitations.
7. Use `wpdev wp <site> lean-seo regenerate-md --post_type=<type>` (or its supported `--all`) and `wpdev wp <site> lean-seo llms-full rebuild`; bare command help can exit zero, so require a real regeneration/publication receipt. Served companions may add YAML front matter and trailing schema JSON around the generated/stored body. Compare those layers separately, and follow `/llms-full.txt` partition links to the owning `/llms-full-<type>.txt` instead of expecting the manifest itself to contain article prose.
