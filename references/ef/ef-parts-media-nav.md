# EF Parts: Media Handlers, Navigation, And Catalog

## Media sub-handlers (6, under `parts/media/`)

All extend the abstract `EF\Parts\Media\Type` base. Each handler is auto-discovered by `ef_discover_handlers()` keyed by its `key()` return value. Per-handler files: `parts/media/image.php`, `parts/media/video.php`, `parts/media/icon.php`, `parts/media/svg.php`, `parts/media/map.php`, `parts/media/color.php`.

### EF_Part_Media_Image

- **Class hierarchy**: `EF\Parts\Media\Image extends EF\Parts\Media\Type`
- **File**: `parts/media/image.php`
- **`key()`**: `'image'`
- **Props contributed** (via `props($prefix)`): `{prefix}_image` (Lenient_Image envelope — `{src: {id, url}, size}`)
- **Controls**: `EF\Controls\Image` (the slim Image_Control form without Resolution dropdown)
- **Render**: emits `<img>` (or `<picture>` when source set is provided) with `loading="lazy"`, sizes, srcset
- **`supports_caption()`**: yes
- **`supports_fit()`**: yes
- **Used by**: every widget Media slot (card media/logo/inline, wrapper bg_media)
- **Gotchas**: ALWAYS emits both `src` AND `size` envelope cells (the resolver short-circuits on missing size). Lenient prop chain (Lenient_Image → Lenient_Image_Src → Lenient_Image_Attachment_Id + Lenient_Url) preserves dtag templates

### EF_Part_Media_Video

- **Class hierarchy**: `EF\Parts\Media\Video extends EF\Parts\Media\Type`
- **File**: `parts/media/video.php`
- **`key()`**: `'video'`
- **Props contributed**: `{prefix}_video_url` (Lenient_Url), `{prefix}_video_autoplay` (Boolean), `{prefix}_video_muted` (Boolean), `{prefix}_video_loop` (Boolean), `{prefix}_video_poster` (Lenient_Image)
- **Controls**: text + switches + image picker for poster
- **Render**: emits `<video>` for self-hosted, `<iframe>` for YouTube/Vimeo embeds (provider detection from URL pattern)
- **`supports_caption()`**: yes
- **`supports_fit()`**: yes (applied to underlying video / iframe)
- **Used by**: card media slot, wrapper bg_media
- **Gotchas**: muted autoplay required by browsers; the part doesn't enforce it but the default is `autoplay=false`

### EF_Part_Media_Icon

- **Class hierarchy**: `EF\Parts\Media\Icon extends EF\Parts\Media\Type` (DISTINCT from the `EF\Parts\Icon\Icon` static utility — same name, different file, different role)
- **File**: `parts/media/icon.php`
- **`key()`**: `'icon'`
- **Props contributed**: `{prefix}_icon` (String_Prop_Type — `library class` string) plus icon-color override
- **Controls**: `Vx_Icon` (icon picker + Voxel-tag bolt)
- **Render**: delegates to `EF\Parts\Icon\Icon::render_class()` for the actual emission
- **`supports_caption()`**: no
- **`supports_fit()`**: no
- **Used by**: card logo slot (often), anywhere an icon should occupy a Media slot
- **Gotchas**: the name clash with `EF\Parts\Icon\Icon` (static utility) is intentional — the Media handler IS-A "Type" that happens to render an icon, while `EF\Parts\Icon\Icon` is the icon-rendering primitive. The handler uses the primitive

### EF_Part_Media_Svg

- **Class hierarchy**: `EF\Parts\Media\Svg extends EF\Parts\Media\Type`
- **File**: `parts/media/svg.php`
- **`key()`**: `'svg'`
- **Props contributed**: `{prefix}_svg` (String_Prop_Type — inline SVG markup)
- **Controls**: `Vx_Svg` (SVG control + bolt)
- **Render**: emits SVG markup directly after `ef_sanitize_svg()` (via enshrined/svg-sanitize)
- **`supports_caption()`**: no
- **`supports_fit()`**: yes
- **Used by**: card media slot, wrapper bg_media (for vector backgrounds)
- **Gotchas**: SVG markup is sanitized at render — strips scripts, on* handlers, external refs

### EF_Part_Media_Map

- **Class hierarchy**: `EF\Parts\Media\Map extends EF\Parts\Media\Type`
- **File**: `parts/media/map.php`
- **`key()`**: `'map'`
- **Props contributed**: `{prefix}_map_*` — provider, center, zoom, marker config
- **Controls**: text/select for provider + center/zoom controls
- **Render**: emits `<div data-ef-map="...">` placeholder which the `ef-map` script (Leaflet or Google Maps based on `ef_map_providers()` config) initializes
- **`supports_caption()`**: yes
- **`supports_fit()`**: no (map fits its container by design)
- **Used by**: card media slot, wrapper bg_media (for "card with map" patterns)
- **Gotchas**: enqueues map assets via `ef_register_map_assets()` only when a Media slot's active type is `map` AND that handler is in the widget's `enabled_types`

### EF_Part_Media_Color

- **Class hierarchy**: `EF\Parts\Media\Color extends EF\Parts\Media\Type`
- **File**: `parts/media/color.php`
- **`key()`**: `'color'`
- **`default_enabled()`**: `false` — opt-in only; absent from a widget's enabled types unless explicitly added
- **Render**: emits no media layer (`has_content()` is always `false`) — the slot's colour is applied instead via the wrapper's atomic dynamic style, so a "media" slot can resolve to a flat brand colour with no `<img>`/`<svg>`
- **`supports_caption()`**: no
- **`supports_fit()`**: no
- **Used by**: wrapper `bg_media` (solid-colour backgrounds), card media slot (colour-block cards)

---
## Nav helper traits (2, under `parts/nav/`)

These are stateless trait classes (PHP traits) composed into `Nav_Item` to factor its row-resolution pipeline into named phases. Each trait owns one phase.

### Trait: Nav_Item_Roots

- **File**: `parts/nav/roots.php`
- **Used by**: `Nav_Item`
- **API**:
  - `flush_root($buffered_root): array` — closes the currently-open root, returning the resolved root entry with its accumulated sections / cols / links
- **Phase**: root grouping — runs after row expansion, before mega resolution
- **Gotchas**: stateless — caller maintains the buffer; trait just provides the flush operation

### Trait: Nav_Item_Mega

- **File**: `parts/nav/mega.php`
- **Used by**: `Nav_Item`
- **API**: resolves buffered rows into sections / cols / links per mega-panel layout. Each `root` row's buffered children become a mega panel (a 2D structure: sections × columns × links)
- **Phase**: mega resolution — runs after root grouping; emits the final per-root mega panel structure consumed by Twig
- **Gotchas**: indent map (`root/tree=0, section=1, heading=2, link=3`) is enforced here — out-of-order rows are coerced

---
## Part catalog (generated)

The table below is generated from `plugins/custom/elementor-framework/schemas/parts/*.schema.json` and the widget manifests' `parts:` arrays. Each row enumerates one Part schema with its owned props, configurable options, sub-parts it composes, and the widgets that compose it (direct includes plus transitive composition via sub-parts). The conceptual prose ABOVE — class hierarchy, contracts (`Renderable_Part` / `Context_Part`), render semantics, gotchas, and Media sub-handler / Nav-trait details — remains the source-of-truth for material the JSON SSOT cannot recover.

<!-- AUTO-GENERATED:ef-parts-index START — edit schemas, run `wpdev elementor:docs:gen`, do not hand-edit -->

34 Part schemas under `schemas/parts/` (sourced from `plugins/custom/elementor-framework/schemas/parts/*.schema.json`). See [EF schema ownership](ef-authoring-ssot.md#schema-ownership) for ownership. This table enumerates the JSON SSOT's owned props, options, sub-parts and widget composers.

| Part | Title | Prefix | Owned props | Options | Sub-parts | Composed by |
|---|---|---|---|---|---|---|
| `action-slot` | Action slot | yes | 1 (`action_type`) | — | — | `ef-navbar` (via sub-part); `ef-wrapper` (prefix=`floating`) |
| `banner` | Banner | yes | 5 (`background`, `compact_mobile`, `dismiss_label`, `dismissible`, `message`) | — | `action-slot`, `button-presentation` | `ef-navbar` (prefix=`banner`) |
| `button-presentation` | Button presentation | yes | 4 (`icon`, `label`, `tooltip`, `variant`) | `capabilities`, `label_default`, `label_dynamic`, `variant_default` | — | `ef-form`; `ef-navbar` (via sub-part) |
| `card-settings` | Card settings | no | 1 (`own_height`) | — | — | `ef-card` |
| `content-block-accordion` | Content block accordion payload | no | 1 (`open`) | — | — | — |
| `content-block-auth` | Content block auth payload | no | 5 (`auth_redirect`, `mode`, `sign_in_method`, `social_label`, `submit_label`) | — | — | — |
| `content-block-calendar` | Content block calendar payload | no | 6 (`brand_color`, `hide_details`, `layout`, `mobile_slots_first`, `theme`, `url`) | — | — | — |
| `content-block-filter` | Content block filter payload | no | 4 (`filter_require_login`, `filters`, `sorts`, `target`) | — | — | — |
| `content-block-group` | Content block group payload | no | 3 (`inline`, `placement`, `position`) | — | — | — |
| `content-block-overflow` | Content row overflow | no | 3 (`limit`, `redirect`, `redirect_url`) | — | — | — |
| `content-block-reviews` | Content block reviews payload | no | 4 (`reviews_category`, `reviews_icon`, `reviews_presentation`, `reviews_star_color`) | — | — | — |
| `content-block-search` | Content block search payload | no | 3 (`search_archive`, `search_placeholder`, `search_sources`) | — | — | — |
| `content-block-table` | Content block table payload | no | 7 (`table_caption`, `table_columns`, `table_description`, `table_empty_value`, `table_no_results`, `table_row_heading`, `table_rows`) | — | — | — |
| `content-block-text` | Content block text payload | no | 2 (`description`, `expand`) | — | — | — |
| `content-block-toc` | Content block toc payload | no | 2 (`max_heading`, `scope`) | — | — | — |
| `content-row-field` | Content row field label | no | 3 (`field_enabled`, `label_media_caption`, `label_text`) | — | — | — |
| `form-fields` | Form fields | no | 1 (`fields`) | — | `field-row` | `ef-form` |
| `form-honeypot` | Form honeypot | no | 1 (`honeypot`) | — | — | `ef-form` |
| `form-notification` | Form notification | no | 2 (`notification_message`, `notification_subject`) | — | — | `ef-form` |
| `form-recipients` | Form recipients | no | 1 (`recipients`) | — | `recipient-row` | `ef-form` |
| `form-results` | Form results | no | 2 (`results`, `tie_policy`) | — | `result-content-row`, `result-row` | `ef-form` |
| `form-success-message` | Form submit behavior | no | 3 (`redirect_destination`, `submit_action`, `success_message`) | — | — | `ef-form` |
| `headings` | Headings | yes | 1 (`content_blocks`) | — | `filter-item-row` | `ef-card`; `ef-navbar` |
| `layout` | Layout | no | 1 (`layout`) | `default_layout`, `layouts` | — | — |
| `loop-empty-state` | Loop empty state | no | 3 (`empty_icon`, `empty_subtitle`, `empty_title`) | — | — | `ef-card`; `ef-wrapper` |
| `media` | Media slot | yes | 16 (`avatar_enabled`, `caption`, `color`, `contain_enabled`, `icon`, `image`, `image_alt`, `image_alt_mode`, `image_loading`, `lightbox_enabled`, `map_pins`, `map_zoom`, `overlay_enabled`, `type`, `video_loading`, `video_url`) | `default_type`, `enabled_types`, `include_avatar`, `include_behaviors`, `include_caption`, `type_control_label`, `type_labels` | — | `ef-wrapper` (prefix=`bg_media`) |
| `nav-item` | Nav item | no | — | — | — | — |
| `navbar-nav-items` | Navbar nav items | no | 1 (`nav_items`) | — | `mega-row` | `ef-navbar` |
| `navbar-settings` | Navbar settings | no | 3 (`breadcrumb`, `mega_columns`, `reading_progress`) | — | — | `ef-navbar` |
| `overflow-clamp` | Overflow clamp | no | 3 (`overflow_limit`, `overflow_suffix`, `overflow_suffix_plural`) | `default_limit`, `limit_label`, `min_limit` | — | — |
| `sticky` | Sticky | no | 1 (`sticky`) | — | — | `ef-card`; `ef-form`; `ef-navbar`; `ef-wrapper` |
| `tag` | HTML tag | no | 1 (`tag`) | `allowed_tags`, `default_tag` | — | `ef-card`; `ef-wrapper` |
| `variant` | Variant | no | 1 (`variant`) | `default_variant`, `variants` | — | `ef-card`; `ef-navbar` |
| `wrapper-settings` | Wrapper settings | no | 13 (`auto_cols`, `cols`, `floating_kind`, `floating_position`, `guest_limit`, `guest_template`, `mode`, `padding`, `page_size`, `reversed`, `tabs_appearance`, `tabs_color`, `template_id`) | — | — | `ef-wrapper` |

<!-- AUTO-GENERATED:ef-parts-index END -->

Notes:
- `ef-cal` and `ef-toc` are retired standalone widgets; their behavior lives in `ef-card.content_blocks` rows (`kind: calendar` / `kind: toc`).
- `ef-card` is the most part-heavy widget (Media×3 via `media`/`logo` + `inline` injected through Headings, plus Headings + Tags + Actions). A content-block row's action is not an Action_Slot — it lives on that row's own action suite.
- `ef-wrapper` is not in the table (registered as an *element*, not a widget) — it composes Media (`bg_media`) + Action_Slot (root action) directly in PHP
- `ef-navbar` is the only consumer of `nav-item` / `banner`; its Nav_Item traits (Roots / Mega) are PHP-only and have no schema row
- `ef-form` is the only consumer of `field` (via `form-fields`); it does NOT compose `actions` (submit button is widget-owned via `form-button`)

---
