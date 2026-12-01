# WordPress Database Cleanup Workflow

Clean a Voxel + Elementor Framework WordPress database without treating unknown data as
garbage. This workflow owns inventory, retention cleanup, proven structural orphans,
abandoned plugin data, autoload/cron review, Voxel/Elementor regeneration, and database
maintenance. Use [Command surface](../references/core/command-surface.md#wpdev-mcp-vs-cli)
for execution and [`database-cleanup.md`](../references/voxel/database-cleanup.md) for
owner evidence. API names and diagnostic queries in that reference are not permission
to invoke PHP or mutate tables directly.

## Entry Criteria

- Target site, environment, database prefix, single-site/multisite scope, and maintenance
  window are known.
- Discovered owner reads cover the required WordPress and database evidence.
- Before cleanup mutations, a current database backup exists and its restore command/path is recorded.
- Cleanup intent is explicit: report-only, conservative cleanup, or approved full cleanup.
  A broad Voxel record/term integrity scan without a retention/storage deliverable goes
  to [integrity loop](integrity-loop.md). An identified live record merge/delete goes
  to [curation](curation.md), not structural-orphan cleanup.

## Phase 1 — Baseline And Restore Gate

**Entry:** Target and cleanup intent are known.

1. Discover the target and read capabilities through the command surface. Mark missing evidence explicitly.
2. Capture active, inactive, MU, network-active plugins, theme, WordPress version,
   multisite state, table prefix, object-cache backend, cron runner, and write traffic.
3. For authorized preparation, capture a backup through the discovered backup
   owner and record the exact restore path. Report-only skips backup and steps 6–8;
   leave background writers running.
4. Capture table row counts/sizes, engine/collation, total/autoload option bytes, revision,
   trash, transient, cron, session, and structural-orphan counts.
5. Capture behavior baselines: home, admin, REST, login, representative Voxel single,
   archive/search, Elementor template, forms/checkout, cron, and error log.
6. Stop every background writer that can re-create what you are about to remove, and
   prove it stopped. On a Voxel Addon site the product importer is such a writer:
   the `voxel:imports halt`/`verify` owner contract proves a stop by attempting to
   arm both events with plugins loaded. The verification attempt is not report-only.
   Without a supported stop and proof, block cleanup that can race this writer.
7. Never treat an emptied cron slot as proof a writer stopped. `ImportWorker` re-arms its
   maintenance event on every `init`, so deleting the event is undone by the next HTTP
   request within seconds. Persistent state gates execution; the cron array only reflects
   it. The same shape applies to any scheduler that self-heals: stop the *source*, then
   re-read after real traffic.
8. Hard-stop when backup, ownership scope, or restore path is missing.

**Exit:** Immutable before-state evidence; for mutation preparation, also a usable
rollback artifact and proof background writers halted.

## Phase 2 — Parallel Ownership Audit

**Entry:** Baseline exists, with backup and halted writers for mutation preparation.

1. Fan out read-only scopes in bounded batches: core rows, metadata/orphans, options and
   autoload, cron/sessions/transients, custom tables, Voxel indexes, Elementor data,
   media references, and inactive-plugin residue.
2. Give every candidate an owner: WordPress core, active plugin/theme, inactive plugin,
   removed plugin, Voxel, Elementor/EF, site custom code, or unknown.
3. Classify proof as `api-owned`, `structural-orphan`, `owner-abandoned`,
   `retention-candidate`, or `unknown`. Unknown means no deletion.
4. Treat `term_relationships.object_id NOT IN wp_posts` as a candidate only. Taxonomies
   may relate non-post objects; prove taxonomy object ownership before deletion.
5. When deletion turns on what a record *is* rather than whether it is orphaned, verify
   the deciding signal before trusting it, and expect the obvious one to be wrong. On a
   real Voxel product catalog the taxonomy labeled hoodies, whisks, and books as
   "Matcha"; the Voxel `product.product_type` meta was the same literal string on every
   row; and the Shopify `product_type` was empty on more than half and multilingual on
   the rest. Corroborate at least two independent signals, keep an explicit `ambiguous`
   bucket, and never let a record be destroyed by a signal you have not spot-checked
   against the actual titles.
6. Confirm the stored post type key through an owner inventory rather
   than inferring it from the plugin or the UI label. Voxel product CPTs register as
   `products`, and a query for `product` silently returns zero rows, which reads exactly
   like "nothing to clean".
7. Produce a cleanup manifest with candidate query/API, count, owner, proof, risk,
   rollback unit, batch size, expected side effects, and verification.
8. For Voxel-managed records and all registered taxonomy terms, run or consume the
   read-only [`integrity-loop.md`](integrity-loop.md) report. Only confirmed
   structural `orphan-relation`, `orphan-media`, and explicit owner contradictions
   may enter the cleanup candidate manifest. Content findings, suspected findings,
   custom/unsupported shapes, and term-meta unknowns route elsewhere or remain
   blocked. The integrity report is evidence, never mutation approval.

**Exit:** Every proposed deletion has an owner and proof; unknowns remain excluded.
For report-only, deliver this manifest, counts, ownership gaps and follow-up plan
without executing Phases 3–10 or claiming deletions. Note observations affected by
active writers; the report does not approve either confirmation gate.

## Phase 3 — Confirmation Gate One

**Entry:** Cleanup manifest exists.

1. Present before counts, exact categories, retained exceptions, backup path, maintenance
   impact, and operations that log users out, delete recoverable revisions, or rebuild
   indexes/tables.
2. Require explicit approval for manifest scope. Approval of “cleanup” does not approve
   unknown tables/options, all sessions, all revisions, media deletion, or DB repair.
3. Freeze the approved manifest. New candidates require a new audit and approval.

**Exit:** Operator-approved, immutable mutation manifest exists.

## Phase 4 — API-First Retention Cleanup

**Entry:** Gate one approved.

1. Map each approved candidate to a discovered operation that reaches its native owner.
2. Apply only the supported categories within their approved scope. Verify each
   category’s readback before continuing. The table names owners, not transports:

| Candidate | Required owner behavior |
|---|---|
| Expired transients | WordPress transient owner, with external object-cache semantics accounted for. Preserve unexpired entries. |
| Revisions/autosaves | WordPress revision retention for exact approved IDs/depth; preserve current autosaves and required rollback history. An all-revisions prune is not partial retention. |
| Aged trash/auto-drafts | WordPress post/comment deletion with hooks, relationships, child handling and cache invalidation. |
| Stale cron | Scheduler and its producer; prove no re-arm. Removing an occurrence does not stop an active producer. |
| Sessions | WordPress session owner; approve logout impact independently. |
| Abandoned options and autoload | WordPress option owner (site/network scope verified); preserve serialized state outside the exact delta. |
| Plugin residue | Plugin uninstall/retention owner; re-audit residue afterward. |

**Exit:** Record per-category readback. A missing owner operation leaves the category
untouched and blocked, even with manifest approval.

## Phase 5 — Confirmation Gate Two

**Entry:** Reconcile Phase 4 outcomes against the frozen manifest and recount the
remaining high-risk candidates using current owner evidence.

1. Present remaining exact IDs/counts, owner proof, transaction limits, batch size,
   lock impact, restore evidence and the proposed owner operation.
2. Require separate approval for custom-table deletion, media deletion, Voxel
   index recreation, session destruction, or lock-taking database maintenance.
   Re-approve any changed scope, proof or operation.

**Exit:** Operator approval covers exact supported operations. Unsupported candidates
remain in the report, not in an executable list.

## Phase 6 — Proven Structural Orphans

**Entry:** Gate two approved the exact owner operation and candidate set.

1. Re-read each candidate with the owner; exclude recreated or already-removed rows.
2. WordPress metadata owns per-row metadata deletion (source API:
   `delete_metadata_by_mid()`); taxonomy ownership must be proven before touching
   relationships or terms. Use only an exposed, audited operation preserving these
   semantics. If no owner operation exists, leave rows intact and propose a typed
   owner capability; approval does not authorize ad-hoc SQL or PHP writes.
3. Verify owner readback and expected counts for every batch. On drift, stop and
   reconcile recovery before proceeding; never infer rollback from a failed result.

**Exit:** Each supported batch is verified; report blocked and concurrent residue
separately from removed rows.

## Phase 7 — Voxel, Elementor, And Plugin-Owned Data

**Entry:** Core structural cleanup passes.

1. Inventory every non-core table and map it to current source/uninstall ownership. Table
   name resemblance or inactive status alone is insufficient deletion proof.
2. Preserve Voxel JSON-string options `voxel:post_types` and `voxel:templates`; use
   the native Voxel config/repair owner, not raw option edits.
3. Preserve Voxel index tables for registered CPTs. Recreate through
   the [index schema owner](../references/core/command-surface.md#cpt-introspection)
   only when schema drift is proven; verify columns and membership. A row reindex
   does not recreate columns.
4. Preserve Voxel relations, fields, timeline/messages, hierarchy jobs, import state, and
   cron queues unless their owning workflow proves abandonment.
5. Preserve `voxel-addon` logs/errors, review/product-import identity and event tables,
   custom-field votes, lifecycle options, and shared indexes until module ownership proves
   their retention/deletion contract. Deactivation does not drop persistent module data.
6. Preserve live `_elementor_data`, kits, library templates, Voxel template assignments,
   EF tokens/fonts, form submissions, and rollback revisions required by current work.
7. After Elementor/EF cleanup, regenerate through repository workflows and flush CSS;
   never delete generated assets without regeneration and MIME/status verification.
8. Run media-unused audit separately. Use WordPress’s attachment-delete owner only
   after excluding references in Elementor JSON, Voxel fields, options, usermeta, CSS
   and custom tables, and accounting for file deletion and recovery.
9. For Action Scheduler/WooCommerce or other queue tables, use owner commands/APIs and
   retention policies; never generic age-based SQL against pending/failed jobs.

**Exit:** Plugin-owned cleanup preserves live source owners and rebuilds derived state.

## Phase 8 — Options, Counts, Cache, And Regeneration

**Entry:** Data deletion phases complete.

1. Re-measure autoload bytes. Remove confirmed abandoned rows first; disable autoload only
   for large infrequently needed options after proving request-path ownership.
2. Recount affected comments and taxonomies with WordPress APIs; do not trust stale stored
   term counts after direct relationship cleanup.
3. Clear targeted owner caches first; use the discovered cache owner for approved
   broad invalidation. Record the shared-cache or multisite scope.
4. Regenerate Voxel indexes, Elementor CSS/assets, rewrite rules, and plugin caches only
   when their source data changed.

**Exit:** Derived counts, indexes, generated assets, and caches match cleaned source data.

## Phase 9 — Database Maintenance

**Entry:** Application-level verification passes after cleanup.

1. Use an audited database maintenance operation for the exact scope. Confirm table
   engines and separate read-only integrity checks from statistics refresh, optimize,
   and repair. If an operation is unsupported, leave it blocked.
2. Only perform approved lock-taking maintenance in the maintenance window. An
   InnoDB rebuild needs temporary disk and metadata locks; it does not guarantee
   proportional space savings. Repair only confirmed corruption on a supported engine.
3. Keep maintenance statements outside cleanup transactions: they can implicitly
   commit. Transaction rollback protects InnoDB DML, not nontransactional tables.

**Exit:** Database check passes; optional maintenance completed without application drift.

## Phase 10 — Verification, Rollback, And Report

**Entry:** Approved operations have completed or been explicitly recorded as blocked.

1. Re-run every baseline count/query and produce before/deleted/after totals per manifest
   item. Zero is required only where the manifest says zero is valid.
2. Verify repeated cold/warm WordPress boots, front end, admin, REST, login, Voxel single,
   archive/search, Elementor templates, forms/checkout, cron, queues, and logs.
3. Verify retained plugin behavior by function, hook, option, index, rendered content, or
   owner-specific health check—not plugin activation status alone.
4. Compare logical rows removed separately from physical storage reclaimed.
5. Roll back when behavior, ownership, counts, generated assets, queues, or logs diverge.
6. Record excluded unknowns, concurrent residue, backup/restore command, commands run,
   verification evidence, final counts, and follow-up owner work.

**Exit:** Verified operations have complete evidence and a proved recovery path. Report
unsupported categories as incomplete; do not count them as cleaned.

## Production Database Push Safety

When database cleanup is followed by `wpdev remote:sync:push --db`, treat the push as a
separate mutation gate rather than a transport detail:

1. Prove every local base table has a primary key before export. WordPress serialized-safe
   all-table search/replace may refuse keyless tables; repair an owned schema at its source,
   or preserve an owner-abandoned backup table only after proving its candidate key is unique
   and non-null. Never bypass the all-table convergence gate.
2. Stage a complete local export before opening the remote import stream. Export with
   `--single-transaction --hex-blob`, compress to a temporary artifact, validate it with
   `gzip -t`, then atomically promote it. A failed or changing local export must leave the
   remote database untouched.
3. After import, run serialized-safe replacement across every table for the full local URL,
   HTTP variant, and bare local domain. Require exact remote `siteurl`/`home` values and an
   all-table dry-run leftover count of zero.
4. Re-run production hardening as separately scoped owner operations after import.
   For development accounts and profiles use [curation](curation.md), including
   linkage, dependency and deletion gates. Missing owner support blocks release.
5. Record the last pre-import safety backup, database check, zero-leftover result, canonical
   URLs, deleted-user read-backs, cache purge, and browser smoke evidence in the handoff.

## Non-Negotiable Stops

- No current backup or restore command.
- Unknown owner, multisite scope, or object domain.
- No audited owner operation preserves the approved scope, validation and recovery.
- Candidate count changes between approval and mutation without re-approval.
- Active writes, imports, queues, or cron can race cleanup.
- Verification proves only row counts, not Voxel/Elementor/application behavior.
