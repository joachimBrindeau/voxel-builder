# Voxel Category Rating Profiles — Project Extension

## Scope

This source map covers `plugins/custom/voxel-addon/modules/ReviewRatingProfiles/` against the [pinned native review snapshot](voxel-timeline-reviews.md). Recheck the installed integration before relying on source paths or hooks. The extension changes presentation and editor configuration while retaining Voxel’s native request, row, score, moderation, cache, feed, sorting, and indexing contracts.

It is not a weighting engine, custom numeric scale, alternate review store, or non-evaluative questionnaire model. Descriptive intensity criteria still use Voxel’s ordered `-2..2` values, but labels and definitions must not imply that larger values are universally better.

## Module entrypoint and seams

`ReviewRatingProfiles::register()` owns:

- `init` priority 6 → additive Best Matcha product-profile provisioning;
- `voxel/backend/post-types/screen:edit-type` priority 20 → editor adapter;
- `admin_post_voxel_save_post_type_settings` priority 0 → server-side historic-key guard;
- `elementor/widget/render_content` priority 25 → timeline and Review Stats decoration;
- `wp_enqueue_scripts` priority 20 → frontend assets;
- feed and publish/edit AJAX hooks priority 2 → JSON response buffers.

Widget targets:

- timeline: `ts-timeline`;
- stats: `ts-review-stats` only when `stat_mode = by_category`.

AJAX targets:

- `voxel_ajax_timeline/v2/get_feed`;
- `voxel_ajax_nopriv_timeline/v2/get_feed`;
- `voxel_ajax_timeline/v2/status.publish`;
- `voxel_ajax_timeline/v2/status.edit`.

When buffered JSON changes, the module removes `Content-Length`.

## Storage contract

`ProfileStore::profilesForPostType()` reads `settings.reviews.category_rating_systems` inside Voxel’s managed post-type configuration. Profiles are keyed by category key. Unrelated settings and profile keys must survive writes.

A complete profile contains an optional category presentation label and definition plus exactly five keyed levels. Each level supplies a non-empty label and valid color.

| Level key | Native score |
|---|---:|
| `poor` | -2 |
| `fair` | -1 |
| `good` | 0 |
| `very_good` | 1 |
| `excellent` | 2 |

`RatingSystemRegistry` validates complete profiles. Missing, partial, malformed, or invalid-color profiles fall back as a whole to Voxel’s global levels. Scores never change.

## Editor integration

`EditorAdapter` enqueues after `vx:post-type-editor.js` and hydrates stored profiles, locked keys, stable level keys, labels, help text, and key warnings.

`assets/js/editor.js` integrates controls into Voxel’s native category rows rather than creating a detached duplicate list.

Behavioral contract:

- every ordinary category can expose an expandable five-level profile action;
- only one profile is expanded at a time;
- new categories receive complete default profiles;
- edits remain in Voxel’s existing post-type config payload;
- creation and reordering preserve unrelated state;
- an unlocked rename migrates the complete edited profile, removes the old keyed profile, and renders exactly one new row;
- locked keys warn and are restored server-side if removed or renamed;
- controls are keyboard-focusable and category-specific.

## Historic-key locking

Category keys are persisted in `details.rating` and used literally by aggregate SQL. `ProfileStore::historicReviewKeys()` queries `voxel_timeline.details` for `post_reviews` joined to posts of the target post type.

Fail-closed rules:

- no database object → all configured keys locked;
- query error or malformed result → all configured keys locked;
- any review with missing or malformed rating details → all configured keys locked;
- otherwise only configured keys observed in historic rating objects are locked.

`preserveHistoricCategoryKeys()` appends omitted historic definitions from stored config to the submitted list.

The priority-0 save guard verifies the `voxel_save_post_type_settings` nonce, `manage_options`, and that the submitted post-type key matches the editor route. Canonical Best Matcha definitions and required `score` category are restored while unrelated submitted categories and profiles remain additive.

## Timeline config decoration

`TimelineConfigAdapter` adds category-local `rating_levels` by resolving each category through `RatingSystemRegistry`.

It preserves the native flat global fallback, category keys/labels/required flags, input mode, icons, and native scores.

`FrontendConfigMarkup` decorates inline Elementor/Voxel config. `ReviewFeedDecorator` decorates feed `meta.review_config`; publish/edit response decoration reconstructs the relevant post-type config from `Voxel\Post_Type` when needed.

Malformed JSON or unexpected shapes return the original body unchanged.

## Review response semantics

`ReviewFeedDecorator` adds presentation fields without replacing native numeric data:

- `rating_profiles[category_key]`;
- `rating_levels[category_key]`;
- `submitted_categories` containing configured, submitted non-`score` criteria only;
- `submitted_category_count`;
- `overall_label`;
- `overall_score`;
- `overall_formatted_score`;
- `overall_level`.

Overall rule:

1. Numeric `review.rating.score` is the explicit reviewer overall rating and uses the reserved score profile.
2. Otherwise Voxel’s native `review.score` is the fallback, labeled `Average submitted rating`.

The explicit score is never replaced by Voxel’s unweighted aggregate mean. Native `review.score` remains for sorting, aggregates, dynamic data, and compatibility.

Imported rows receive `Overall rating`; native product rows resolve the configured reserved label, canonically `Reviewer overall rating`.

## Template and browser presentation

`FrontendTemplateMarkup` rewrites shipped Vue templates at render time. Exact-string seams are isolated and contract-tested because they are vendor-version coupled.

Native row additions:

- explicit overall label, score, and interpreted level;
- only submitted sensory categories;
- criterion label, interpreted value, definition control, and five-position meter;
- criteria collapsed under `View N rated criteria`;
- two-column desktop and single-column mobile layout;
- category-specific accessible names;
- meters with minimum `-2`, maximum `2`, numeric value, and interpreted accessible text.

Imported row additions:

- scope, original publication date, and verification label when available;
- `Overall rating`;
- visible disclosure that category ratings were not collected;
- exact-source `View original` action when safe;
- reply, replies display, and repost actions hidden as unsupported.

`assets/js/frontend.js` hydrates definitions, accessibility, collapsed criteria, imported aggregate copy, and dynamically inserted rows while preserving native values/actions for native reviews.

## Review Stats decoration

`ReviewStatsResolver` reads the current Voxel post, configured categories, global levels, and `voxel:review_stats.by_category`.

`ReviewStatsMarkup` replaces only by-category markup:

- one row per configured category with a numeric cached average;
- category-specific interpreted level and color;
- native average converted to 1–5 by adding 3;
- definition marker when configured;
- Best Matcha disclosure where applicable.

It does not recompute aggregates or alter overall mode.

## Best Matcha canonical product profile

Provisioning runs only on `best-matcha.test`, `best-matcha.com`, and `www.best-matcha.com` for post type `products`.

Exactly nine optional criteria:

1. `color_vibrancy` — Color Vibrancy;
2. `umami` — Umami;
3. `natural_sweetness` — Natural Sweetness;
4. `bitterness` — Bitterness;
5. `astringency` — Astringency;
6. `body` — Body;
7. `smoothness` — Smoothness;
8. `frothability` — Frothability;
9. `finish` — Finish.

Reserved category:

- key `score`;
- label `Reviewer overall rating`;
- required `true`;
- kept last.

Provisioning is idempotent and additive. It adds missing criteria, preserves existing rows and unrelated settings, and merges canonical profiles with stored edits. Definitions distinguish intensity/characteristic measures from quality judgments.

Disclosure:

`Best Matcha has not tested this product. This profile summarizes product-specific consumer reviews published by third parties.`

## Preserved native contracts

- native endpoint and `rating[category_key]` payload;
- `-2..2` score set;
- required/optional sanitization;
- `details.rating` persistence;
- unweighted `review_score`;
- moderation, permissions, and ordinary frontend review events;
- native cache values, ordering, and indexes;
- plugin-disable native fallback;
- no vendor edits or review migration.

## Out of scope

- weighting;
- custom ranges;
- category-specific modes or icons;
- fabricated criteria for imported reviews;
- changing historic values merely to relabel presentation;
- treating every ordinal or bipolar response as a quality score.
