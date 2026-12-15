# Voxel Native Reviews — Installed 1.7.8.6

## Scope and source roots

- Pinned source snapshot: Voxel `1.7.8.6` (PHP 8.1+). Read `themes/vendor/voxel/style.css` and recheck this contract against the installed version before relying on any hook, route or source path.
- Site-local `sites/klarc/wp-content/themes/voxel` resolves to the shared vendor root.
- This reference covers native post reviews, not wall posts, post timelines, comments, or imported-provider persistence.
- Voxel remains authoritative for submission, edit, moderation, storage, aggregation, ordering, dynamic data, feed shape, and native review rows.

## Native configuration owner

`themes/vendor/voxel/app/post-types/post-type-reviews.php`

- `Post_Type_Reviews::get_categories()` reads `settings.reviews.categories`.
- It drops duplicate keys and entries without a key or label.
- Exposed fields: `key`, `label`, `icon`, and boolean `required`.
- Reserved key `score` is synthesized when absent with label `Rating` and `required = true`.
- `get_input_mode()` accepts `numeric` or `stars`, defaulting to `numeric`.
- Active and inactive icons are post-type-wide.
- One post-type-wide rating system serves every category.

Stable native levels:

| Key | Stored score | Display position |
|---|---:|---:|
| `poor` | -2 | 1/5 |
| `fair` | -1 | 2/5 |
| `good` | 0 | 3/5 |
| `very_good` | 1 | 4/5 |
| `excellent` | 2 | 5/5 |

`get_timeline_config()` exports `post_type`, input mode, icons, flat categories, and one flat `rating_levels` list shared by all categories.

## Submission route and payload

`themes/vendor/voxel/app/controllers/frontend/timeline/status-controller.php`

AJAX actions:

- `voxel_ajax_timeline/v2/status.publish`
- `voxel_ajax_timeline/v2/status.edit`

The browser submits:

`rating[category_key] = -2|-1|0|1|2`

`_sanitize_rating()`:

1. Iterates configured categories, not arbitrary request keys.
2. Throws when a required category is missing.
3. Omits a missing optional category.
4. Casts the submitted value to integer.
5. Accepts only `-2`, `-1`, `0`, `1`, or `2`.
6. Returns an associative map keyed by stable category key.

A required score of `0` is valid and persists. Missing optional categories remain absent rather than receiving invented zeroes.

## Publish flow

For `feed = post_reviews`:

1. `can_review_post()` authorizes the destination post.
2. `has_reviewed_post()` prevents a second native review by the same user.
3. `_sanitize_rating()` validates submitted categories.
4. `review_score = array_sum($rating) / count($rating)`.
5. `details = ['rating' => $rating]`, plus optional files.
6. `Status::create()` writes the native row, current user, destination, content, details, unweighted score, and moderation.
7. Moderators may auto-approve their own row.
8. `Post_Reviews_Status_Created_Event` is dispatched.
9. Mention notifications run only when approved.
10. The response returns native `status->get_frontend_config()`.

Link preview can be disabled through `voxel/timeline/reviews/enable_link_preview`; this does not alter rating persistence.

## Edit flow

For an existing `post_reviews` row:

- editability and global timeline edit settings are checked;
- current post-type categories are re-sanitized;
- `review_score` is recomputed as the unweighted mean;
- `details.rating` is replaced while unrelated details keys remain;
- files are replaced or removed;
- content, details, score, and `edited_at` are updated;
- the response returns refreshed native frontend config.

Editing updates native category aggregates through the status repository’s stats-cache side effect.

## Native table and model

DDL owner: `themes/vendor/voxel/app/controllers/db-controller.php`.

Table: `${wpdb->prefix}voxel_timeline`.

Review-relevant columns:

- `id bigint unsigned` primary key;
- nullable `user_id`, `published_as`, and `post_id`;
- `feed`, with reviews identified by `post_reviews`;
- `content text`;
- `details text` JSON;
- indexed `review_score decimal(3,2)`;
- `moderation tinyint`;
- `created_at`, `edited_at`;
- interaction and repost columns shared with timeline statuses.

`themes/vendor/voxel/app/timeline/status/status-repository-trait.php`:

- serializes array details with `wp_json_encode()`;
- rounds `review_score` to two decimals;
- create/update/delete call the native review-stats cache boundary;
- repository methods do not dispatch the controller’s creation event or mention notifications.

`themes/vendor/voxel/app/timeline/status.php`:

- decodes details JSON to an array;
- exposes nullable author and publisher paths;
- `get_review_rating()` returns `details.rating` only when score and rating exist;
- `get_review_score_for_display()` clamps `-2..2`, adds `3`, rounds to one decimal, and localizes the number.

## Aggregate cache

`themes/vendor/voxel/app/utils/post-utils.php:735-816`

`Voxel\cache_post_review_stats($post_id)` reads approved rows only:

`WHERE feed = 'post_reviews' AND post_id = %d AND moderation = 1`

It computes:

- `total` approved rows;
- `average` from `AVG(review_score)`;
- `by_score` from rounded score buckets;
- `latest` approved row identity/time;
- `by_category` averages using `JSON_EXTRACT(details, '$.rating."<category_key>"')` for every currently configured category.

It writes JSON to post meta `voxel:review_stats` and fires `voxel/post/review-stats-updated`.

Consequences:

- optional omitted categories use their own denominator;
- category keys are durable persisted identifiers;
- renaming a key disconnects historic JSON from the new aggregate expression;
- imported rows with only `rating.score` affect the reserved score aggregate, not absent sensory criteria.

## Feed query and ordering

`themes/vendor/voxel/app/controllers/frontend/timeline/status-feed-controller.php`

Public and authenticated feed actions:

- `voxel_ajax_timeline/v2/get_feed`
- `voxel_ajax_nopriv_timeline/v2/get_feed`

Review mode scopes to `post_reviews`, destination post, moderation/visibility rules, and no repost substitution. Ordering includes latest, earliest, liked, discussed, popular, plus:

- `best_rated` → `statuses.review_score DESC`;
- `worst_rated` → `statuses.review_score ASC`.

The response contains `success`, `data`, `has_more`, and `meta.review_config` keyed by post type. Review config is emitted once per encountered post type unless the client reports it already loaded.

## Frontend serialization

`Status::get_frontend_config()` emits curated identity, dates, content, feed, files, link, moderation, interactions, permissions, publisher, destination, badges, and a review object containing:

- `post_type`;
- native mean `score`;
- 1–5 `formatted_score`;
- submitted `rating` map.

Arbitrary provider metadata in `details.google`, `details.trustpilot`, or `details.reviewsio` is not included. Persisting metadata is insufficient for rendering; a separate payload seam is required.

## Native templates and JavaScript contract

Owners:

- `themes/vendor/voxel/templates/widgets/timeline/status-composer/_review-score.php`
- `themes/vendor/voxel/templates/widgets/timeline/status-composer/status-composer.php`
- `themes/vendor/voxel/templates/widgets/timeline/status/status.php`
- `themes/vendor/voxel/templates/widgets/timeline/status/_quoted-status.php`
- `themes/vendor/voxel/assets/dist/timeline-main.js`

Composer behavior:

- loops configured categories;
- loops the global `config.rating_levels` list;
- supports stars and numeric modes;
- writes unchanged native values into `data.rating`.

Status behavior:

- presents overall score from `review.score` and the global level;
- category details render only when the native runtime exposes at least two categories;
- category bars compare scores on the fixed `-2..2` scale.

## Review Stats widget

Owners:

- `themes/vendor/voxel/app/widgets/review-stats.php`
- `themes/vendor/voxel/templates/widgets/review-stats.php`

Modes:

- `overall`: percentages based on rounded overall score buckets;
- `by_category`: one row per configured category with a cached average.

Native by-category rendering resolves every average through the same global rating levels. It converts `average + 3` to a `/5` score and bar width.

## Dynamic data and indexing

Native dynamic data exposes the overall score as 1–5 by adding `3` to `review_score`. Native ordering and listing indexes remain based on Voxel’s score and aggregate paths. A presentation extension must not replace them with an alternate store or incompatible values.

## Native extension seam summary

Observed hooks include:

- `voxel/timeline/reviews/enable_link_preview`;
- `voxel/timeline/status-files-field`;
- `voxel/timeline/status/time-for-display`;
- `voxel/timeline/status/edit-time-for-display`;
- `voxel/post/review-stats-updated`.

No narrow filter exists in the audited path for category config serialization, rating sanitization, overall-score calculation, final review payload, final feed JSON, or the shipped Vue review templates. Integration therefore requires isolated, compatibility-tested adapters rather than vendor edits or an imaginary universal hook.
