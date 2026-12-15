# Voxel Review Verification Matrix

## Verification stance

Use current-checkout source and tests together. Recheck paths and spec reachability from the working tree; this matrix was captured against the [pinned native review snapshot](voxel-timeline-reviews.md). Static evidence identifies ownership; a passing test proves only executed contracts. In a shared dirty checkout, pre-patch or interrupted results are stale.

Run commands through the `terminal` tool. Start narrow, then run the owning suite. Browser acceptance requires real browser behavior through the canonical runner; HTTP success or a synthetic DOM alone is insufficient for a site-flow claim.

## Canonical commands

- `./wpdev --help`
- `./wpdev test voxel-addon --suite=unit`
- `./wpdev test voxel-addon --suite=js`
- `./wpdev test voxel-addon --suite=browser`
- `./wpdev quality voxel-addon`
- `bun run check`

Use `./wpdev test`, not invented raw PHPUnit, wp-env, Docker, or WordPress commands. Browser `run.sh` owns runtime and Playwright selection.

## Native Voxel source-contract proof

Primary source-contract test:

`tests/plugins/voxel-addon/Unit/ReviewsImport/NativeVoxelReviewSourceContractTest.php`

It freezes:

- vendor repository writes and stats side effects;
- native timeline writable columns and JSON serialization;
- nullable author behavior;
- moderation and approved-only stats;
- native creation event and mention-notification locations;
- provider 1–5 to Voxel `-2..2` mapping;
- direct-DML transaction architecture.

Vendor root defaults to `sites/klarc/wp-content/themes/voxel` and can be overridden with `VOXEL_THEME_PATH`. A missing-source skip is not proof.

Runtime probe:

`tests/plugins/voxel-addon/fixtures/probes/native-review-contract.php`

Frozen architecture includes:

- fixture creation before `START TRANSACTION`;
- prepared identity plus native timeline DML only inside the transaction;
- `Voxel\cache_post_review_stats($post_id)` after commit;
- injected failure and rollback of both rows;
- suppressed event and notification side effects for direct DML.

## Category profile unit matrix

Directory: `tests/plugins/voxel-addon/Unit/Modules/ReviewRatingProfiles/`

| Contract | Primary test |
|---|---|
| stable keys/scores and complete fallback | `RatingSystemRegistryTest.php` |
| post-type config decoration | `TimelineConfigAdapterTest.php` |
| inline/root config markup | `FrontendConfigMarkupTest.php` |
| feed and publish/edit response fields | `ReviewFeedDecoratorTest.php` |
| Vue seams, interactions, criteria markup | `FrontendTemplateMarkupTest.php` |
| editor data, dependencies, lock warnings | `EditorAdapterTest.php` |
| historic keys and additive persistence | `ProfileStoreTest.php` |
| canonical criteria and idempotency | `BestMatchaProductProfileTest.php` |
| by-category average interpretation | `ReviewStatsMarkupTest.php` |
| hook and buffer boundaries | `ReviewRatingProfilesTest.php` |
| frontend asset registration | `FrontendAssetsTest.php` |

Required assertions:

- scores remain `[-2,-1,0,1,2]`;
- partial profiles never partially override native levels;
- native numeric fields remain in feed JSON;
- explicit `rating.score` remains separate from `review.score`;
- only submitted non-score criteria render;
- imported rows receive no fabricated criteria;
- locked keys survive direct POST tampering;
- malformed input returns original output.

## Imported-review unit matrix

Directory: `tests/plugins/voxel-addon/Unit/Modules/ReviewsImport/`

| Contract | Primary test |
|---|---|
| score mapping and provider details | `NativeReviewStoreProviderTest.php` |
| idempotent writes and moderation | `TransactionalImporterTest.php` |
| identity uniqueness and rollback | `IdentityRepositoryTest.php` |
| InnoDB schema and indexes | `TableSchemaTest.php` |
| provenance, translation, exact link | `ImportedReviewFeedDecoratorTest.php` |
| scope, URL validation, avatar | `ImportedReviewPublisherMapperTest.php` |
| frontend hooks | `ReviewsImportFrontendWiringTest.php` |
| translation digest/state/lease | `TranslationRepositoryTest.php`, `ReviewsImportTranslationTest.php` |
| provider URL/profile hardening | `TrustpilotClientTest.php`, `ReviewsIoProfileTest.php`, `ReviewsIoPublicProviderTest.php` |
| source lifecycle and purge | `ReviewsImportSourceContractTest.php`, `ReviewsImportSourcePurgeTest.php` |

Required assertions:

- identity includes provider, destination, and external ID;
- retries/concurrency create at most one native row;
- provider rating maps by subtracting 3;
- `details.rating.score` equals `review_score`;
- imported sensory keys are absent;
- updates validate native identity and immutable external ID;
- only exact provider review URLs pass;
- content mismatch leaves the row undecorated;
- stale translation leaves original content;
- load/decode failures return untouched JSON;
- source badge replacement preserves unrelated badges;
- remote reviewer photos are not rendered.

## JavaScript proof

Primary file: `tests/plugins/voxel-addon/Js/review-source-pills.test.mjs`

It covers trusted provider links, malformed keys, unsafe URL variants, removal of unavailable-source badges, idempotency, startup modes, timeline init events, mutation-subtree processing, and operation without `MutationObserver`.

PHP source tests cannot replace this browser-DOM proof.

## Browser proof

Primary specs:

- `tests/plugins/voxel-addon/Browser/review-rating-profiles-editor.spec.ts`
- `tests/plugins/voxel-addon/Browser/review-source-pill.spec.ts`

Runner: `tests/plugins/voxel-addon/Browser/run.sh`

Profile editor acceptance:

- controls integrate into native Voxel rows;
- values persist after save/reload;
- only one profile expands;
- locked keys are guarded;
- unlocked rename migrates values without duplicates;
- keyboard focus and accessible names work;
- no unexpected console/page errors.

Timeline acceptance:

- `post_reviews` loads one source asset pair;
- `post_wall` and `user_feed` omit it;
- raw metadata badges remain hidden;
- initial and AJAX reviews receive one exact source pill;
- imported rows disclose scope, date, verification, and absent category ratings;
- native rows use the explicit reserved overall when it differs from the mean;
- criteria start collapsed and expand accessibly;
- definitions and meters expose semantics;
- unsupported imported reply/repost behavior is absent;
- runtime errors are empty.

Synthetic `page.setContent()` proves component semantics, not native WordPress integration. Retain a real WordPress timeline/editor flow.

## Upgrade drift checklist

After updating Voxel, compare:

1. installed version and PHP requirement;
2. category, level, icon, and timeline config shapes;
3. publish/edit actions and response envelope;
4. rating sanitization;
5. status review, publisher, badges, and permissions payload;
6. feed `data` and `meta.review_config`;
7. timeline template strings rewritten by the addon;
8. Review Stats markup structure;
9. repository writable columns and cache calls;
10. stats query, meta key, and JSON extraction;
11. DDL columns and indexes;
12. widget names and settings used for asset gating.

If source changes but tests pass through an unreachable path, classify it as test-infrastructure failure, not compatibility proof.

## Completion record

A review-architecture verification states:

- exact Voxel version and source root;
- exact checkout state or task-owned diff;
- native source-contract result;
- profile unit result;
- import unit result;
- JS result;
- browser result or explicit external blocker;
- console/network evidence;
- skipped tests and why they do not count;
- whether plugin-disable native fallback was exercised.

Never combine results from different code states into one green verdict.
