# Voxel Imported Reviews — Project Extension

## Scope

This reference covers `plugins/custom/voxel-addon/modules/ReviewsImport/`: collecting Google, Trustpilot, and Reviews.io reviews; persisting them as native Voxel `post_reviews` rows; maintaining provider identity and optional translation state; and adding explicit provenance to the native feed.

The canonical content row remains `${wpdb->prefix}voxel_timeline`. Companion tables coordinate identity and translation; they are not an alternate review-content store or aggregate engine. Recheck this source map against the installed implementation and the [pinned native review contract](voxel-timeline-reviews.md) before relying on specific seams.

## Registration and ownership

`ReviewsImport::register()`:

- runs schema migration on `admin_init`;
- registers provider-neutral custom review dynamic data;
- registers the Reviews Import source with the shared Imports module;
- registers request-scoped source-pill assets;
- loads WP-CLI integration when active;
- otherwise registers the feed decorator on `wp`.

The module owns collection, normalization, idempotent persistence, provenance, and optional translation. Voxel still owns native row querying, moderation visibility, sorting, stats, and initial timeline rendering.

## Providers and collection

Production supports Google from resolved organization CIDs, Trustpilot and Reviews.io from canonical `sameAs` profiles, and a local review provider where currently wired.

Persisted provider keys:

- `google`;
- `trustpilot`;
- `reviewsio`.

`TransactionalImporter`:

1. resolves organizations and sources;
2. fails blacklisted organizations closed;
3. collects provider reviews;
4. deduplicates by `<provider>:<review_id>`;
5. allows an explicit editorial override to win a duplicate;
6. persists one organization inside the identity transaction;
7. dispatches optional translation after persistence;
8. refreshes native review stats after success.

Runs report per-organization and total created, updated, unchanged, failed, and deleted counts. The ordinary path does not claim deletion.

## Identity table

`${wpdb->prefix}review_import_identities`

Identity tuple:

`(source, destination_post_id, external_review_id)`

Key columns: `native_status_id`, `state`, `claim_token`, `created_at`, and `updated_at`.

Indexes:

- unique `identity_unique` on the tuple;
- `native_status_id`;
- `state_updated`.

The InnoDB claim protocol prevents duplicate native rows under retries and concurrency while allowing the same external review on different destination posts.

## Translation table

`${wpdb->prefix}review_import_translations`

Identity:

`(native_status_id, target_language, policy_version)`

Output validity is also bound to `source_hash`. State, lease, attempts, recovery, failure code, and translated output live here.

The feed joins translation only when:

- target language is `en`;
- source hash equals `SHA2(timeline.content, 256)`;
- state is `completed`;
- policy version is `reviews-v1`.

Otherwise original provider text remains. Translation is optional presentation, not identity or canonical source content.

## Native row persistence

`Services/NativeReviewStore.php`

Insert fields:

- `user_id = NULL`;
- destination `post_id`;
- provider text as `content`;
- `feed = post_reviews`;
- JSON `details`;
- native `review_score`;
- moderation derived from Voxel settings;
- provider publication time as `created_at`;
- null `edited_at` and `_index`.

Provider ratings map exactly:

| Provider rating | Native score |
|---:|---:|
| 1 | -2 |
| 2 | -1 |
| 3 | 0 |
| 4 | 1 |
| 5 | 2 |

Details shape:

- `rating.score = <native score>`;
- `<provider> = <normalized provider review>`;
- optional versioned provider-neutral custom-field envelope.

The same integer is written to `review_score` and `details.rating.score`. No sensory values are invented.

## Updates and immutability

Existing identity updates lock and validate:

- same destination post;
- `feed = post_reviews`;
- same provider payload exists;
- immutable external ID matches.

Updates may change content, provider payload, native score, custom fields, source publication time, and `edited_at`. Google CID provenance is merged and sorted. Unchanged payload and score produce no write.

After persistence, `Voxel\cache_post_review_stats($org_id)` refreshes native aggregates.

## Direct-DML boundary

Imports use prepared direct DML for the native row inside the identity transaction. This preserves atomic identity-to-row creation but does not call `Status::create()` or `Status::update()`.

Consequences:

- controller creation events are not dispatched;
- mention notifications are not sent;
- repository convenience side effects are not relied upon inside the transaction;
- native stats refresh is explicit after commit;
- source-contract tests freeze columns, encoding, moderation, transaction body, and rollback.

Direct DML is a narrower import boundary, not full side-effect equivalence with frontend publishing.

## Feed decoration

`Frontend/ImportedReviewFeedDecorator.php` buffers Voxel feed AJAX actions and skips explicitly unrelated modes. It returns original JSON on malformed input, database failure, shape mismatch, or decoration error.

Candidates have a numeric status ID and absent native publisher. Details are bulk-loaded for candidates constrained to `feed = post_reviews`.

A row is decorated only when:

- details contain supported provider review and author data;
- native publisher is absent;
- native content exactly matches provider original text using `hash_equals()`.

The equality guard prevents attaching provider identity or translation to a row that no longer matches the source payload.

Added fields:

- synthetic `publisher`;
- `original_content`;
- exact `source_url` or null;
- `imported_review` metadata;
- provider-neutral `custom_fields`;
- optional translated content and `translation_language = en`;
- one canonical source badge when an exact URL is safe.

Feed order and native numeric fields remain unchanged.

## Publisher presentation

The synthetic publisher:

- has `exists = true`;
- uses type `user`, ID `0`, no username;
- displays provider author name or `<Provider> reviewer`;
- uses a local company logo when available;
- otherwise uses generated local initials or WordPress fallback;
- links only to the exact source review URL.

Remote reviewer photos are not rendered outside the shared media workflow. This publisher is presentation identity, not a WordPress user or new Voxel author row.

## Provenance and scope

`imported_review` includes provider, scope, original date, verification when supplied, and `category_ratings = false`.

Current scope derivation:

- `products` → `product` / `Product review`;
- another known post type → `brand` / `Brand review`;
- absent post type → `unknown` / `Third-party review`.

Unknown scope fails closed to generic disclosure. Do not attribute it to a specific product. The UI states category ratings were not collected; company/service ratings are not product sensory evidence.

## Exact source URL validation

Links require trimmed valid HTTPS, no user info/password/port/query, exact provider host, and an exact review path containing the immutable ID.

Allowed shapes:

- Google review paths on `google.com`, `www.google.com`, or `maps.google.com`, including canonical Maps data paths;
- `www.trustpilot.com/reviews/<id>`;
- Reviews.io/Reviews.co.uk company-review paths ending in the exact ID.

Unsafe, spoofed, profile-level, timeline-level, malformed, or missing URLs become null. The UI removes the raw provider badge rather than inventing a fallback link.

## Source pill assets

`ReviewSourcePillAssets` registers CSS and JS under handle `voxel-addon-review-source-pills`.

Assets activate for `ts-timeline` with `ts_mode = post_reviews`. They are omitted for `author_timeline`, `global_feed`, `post_timeline`, `post_wall`, and `user_feed`.

JavaScript converts:

`imported-review-<provider>--<rawurlencoded exact URL>`

into one keyboard-focusable anchor pill with provider icon/label, `_blank`, `noopener nofollow external`, and accessible name `Imported from <Provider>; view original review`.

It observes Voxel timeline roots and added mutation subtrees, supporting initial and AJAX rows without whole-document rescans.

## Interaction limits

Imported reviews hide reply, replies display, and repost actions. The exact source action provides a supported `View original` path. Helpful/like behavior remains native where permitted.

## Aggregate boundaries

Imported rows participate in native overall and reserved `score` aggregates because they store `review_score` and `details.rating.score`. They do not participate in absent sensory criteria.

Product-category and imported company/brand aggregates remain separated by destination, scope, and denominator. Never fabricate category ratings.

## Failure behavior

Fail open to untouched native feed JSON when decoration cannot be proven safe. Fail closed on source URL, scope attribution, identity mismatch, provider mismatch, and database shape.

Preserve original source text, provider identity, publication date, exact validated link, evidence-backed verification, absence of category ratings, and native moderation/aggregate behavior.
