# Command surface

Shell examples in this skill identify operations, not the default transport or permission to execute them. Apply the routing below to every site operation, including reads and delegated work.

## wpdev MCP vs CLI

1. **Discover both surfaces.** List connected servers and inspect their tool schemas in this session. On workspace `wpdev` MCP, use `config_show` to confirm the workspace, `site_list` for local sites (or `remote_list` for configured remotes), and `site_capabilities` for a local site's live REST routes and registered abilities. On the matching site's Lean Bridge MCP, inspect its advertised tools and abilities; use `mcp-adapter-discover-abilities` and `mcp-adapter-get-ability-info` where exposed. Match the exact site, environment and authorized identity before choosing a tool. A workspace catalog, generated surface, truncated listing or another session's connection does not prove what the target site exposes or permits. If discovery fails, distinguish a connection problem from missing capability, permission denial or application failure; reconnect and rediscover when appropriate.
2. **Choose the native owner.** Prefer a discovered structured MCP tool on either surface that preserves the operation's semantics and safeguards. For local REST, discover the route with `site_capabilities` before using `site_rest_call`: native WordPress permissions and argument validation still apply. Writes require an explicit authorized `userId > 0` and `confirmed: true`. For an audited command without a matching structured tool, use `command_search` → `command_describe` → `command_execute` only if `transport.allowed: true`, with the described typed arguments. For example, `elementor:icon-search` is an eligible catalog lookup. A catalog entry is not execution permission.
3. **Keep the gates when repeating MCP calls.** Freeze target IDs and reviewed deltas. Before each mutation capture owner preimages and guarded recovery evidence; for risky local work also use `local_db_backup` where exposed. Preserve preview/validation, stale-edit checks at the writer, approvals, native side effects, and batch-wide preflight or recovery when required. Repeat supported single-target calls only with those gates: verify each owner's readback before advancing and track completed, failed and pending IDs. Lack of a bulk tool alone is not a CLI exception; repetition cannot supply atomicity or a missing write-time guard. On a refusal or ambiguous result, stop affected writes and reconcile through the owner before retrying or recovering. A confirmation flag or headless auto-approval is not operator authorization. Do not use headless runs to satisfy a human approval gate. Log the server, site, tool, target and observed result without credentials.
4. **Name the gap.** If neither surface nor a safeguarded sequence can complete a step, state the missing capability and propose a typed tool at the owning API, or leave the step blocked. An audited CLI-only operation is a separate, scoped exception requiring explicit user approval before execution, including reads; retain its original gates. A denied command stays denied in MCP. Keep policy, permissions and validation intact: raw WP/PHP, direct SQL or meta writes, another server's generic query tool, and browser eval are not substitutes. Switching surfaces must not bypass a refusal or an approval gate.

Connection, protected identities and missing-tool repair: the WordPress workspace's `docs/agents/mcp-workflow.md`. The skill's [coverage map](wpdev-coverage.md) tracks documented CLI verbs, not live MCP availability; add a row there when wiring a new verb.

## CPT introspection

```bash
wpdev voxel:fields <site> <cpt_key>            # field list — valid @post(<key>) tags
wpdev voxel:field-schema <site> --key=<field> --cpts=<cpt_key> --no-insert-if-missing --patch='<json>' --dry-run # top-level field-definition merge; drop --dry-run to apply
wpdev voxel:sample <site> <cpt_key>            # export the MOST-COMPLETE posts (ranked) to a temp folder
wpdev voxel:data   <site> --id <example_id>    # rendered field VALUES on a real post
wpdev voxel:templates <site>                   # all template assignments (single, card, archive, …)
wpdev voxel:status <site>                      # Voxel index health for all post types — non-OK = silent failure ahead
wpdev voxel:page   <site> --path <url_path>    # which Voxel templates render a given URL path
wpdev voxel:empty  <site>                      # blueprint fields with no data across published posts
wpdev voxel:filters <site> [<cpt_key>] [--audit] [--mode baseline|derive] [--prune] [-y] # audit/upsert search filters; changed filters recreate+reindex by default
wpdev voxel:sorting <site> [<cpt_key>] [--audit] [--replace] [-y] # audit/upsert the standard search-order set; changed orders reindex by default
wpdev rebuild <site> --only reindex [--recreate] # reindex all Voxel CPTs in one pass (--recreate rebuilds column sets; mandatory after a blueprint changes filters)
wpdev voxel:cache  <site> clear                # invalidate Voxel's cached blueprint copy
wpdev voxel:backfill-authors <site>            # restore stale or missing post_author values
wpdev voxel:settings <site> ensure-field --type <cpt_key> --fieldKey icon --fieldType icon --label Icon --dry  # provision/check a CPT icon field
wpdev voxel:settings <site> list --json                  # inventory Voxel-managed CPT keys
wpdev voxel:settings <site> get <path> --json             # explicit CPT or dot/slash path required, e.g. "<cpt>/fields"
wpdev voxel:settings <site> set "<cpt>/<nested-field-path>/<attribute>" --value='<json-scalar>' --dry # nested scalar; replace --dry with --yes to apply
wpdev voxel:settings <site> delete <path>                # remove a path
```

Use `voxel_status` for native post-type inventory (filter by `managedByVoxel`), `voxel_fields` for field definitions, `voxel_post_data` for record values and `voxel_templates` for template assignments. Inventory is not the index-health report from `voxel:status`. The `voxel_reindex` tool rebuilds index rows for one type or all managed types using the existing tables; it does not recreate the column set after a filter-schema change. `voxel_assign` changes template roles, not record fields.

`voxel:config` is a read/preview-only CLI exception for exact configuration and
validated CRUD intentions. Its `--apply` is closed, and generic MCP execution is
denied; it is not a fallback writer.

`voxel:field-schema` owns top-level field merges: for metadata edits, scope one CPT/key, keep update-only mode, and never include nested `fields`/`subfields` arrays. For authorized additions across managed types, use §Schema-only field provisioning below. `voxel:settings set` owns nested scalar attributes; `<nested-field-path>` repeats `fields/<resolved-index>` for every repeater depth. Resolve each index from live keys before dry-run and apply. Validate identifiers, pass argv-safe JSON scalars (never `eval`/concatenate candidate commands), and abort on concurrent option drift. Both writers safely re-encode `voxel:post_types`; back up first and use the owning writer. Metadata workflow: [`field-metadata.md`](../../workflows/field-metadata.md).

## Exact field replacement

Use a typed writer that replaces one existing field and compares the reviewed
field preimage at write time. A merge retains removed keys; a whole-CPT upsert
can overwrite unrelated concurrent edits and is not a substitute.

If discovery finds no matching MCP writer, the scoped CLI exception (approval
required) is `wpdev voxel:field-schema <site> --key=<field> --cpts=<one-cpt>
--replace --expected=<sha256> --patch='<complete-definition-json>' --dry-run`.
The definition must include the matching `key`. Hash the current typed field
using the writer's encoding (`wp_json_encode` with unescaped Unicode/slashes,
original key order); do not hash a pretty-printed, sorted or associative export.
Require the exact preimage, approved replacement and rollback candidate before
preview. Apply by dropping only `--dry-run`; a stale hash blocks the write.

The CLI passes the replacement as JSON text and decodes non-associatively.
Qualify the real transport on an authorized disposable fixture with empty
objects, empty lists and numeric-key maps before relying on shape preservation.
Read back the complete typed CPT, compare against only the approved field delta,
and verify native field sanitization. For a separately authorized rollback use
the original field as replacement with the observed candidate field hash;
never restore the whole CPT over unrelated edits. Block if any guard is missing.

## Schema-only field provisioning

Use with CPT repair when adding a field to existing managed types. Keep
record backfill and template bindings separate from the definition change.
For a requested repeater matching another managed type, copy its complete live
field definition (including children and row labels). An already-present field
must equal the intended definition exactly or block the batch; a subset match
in a merge preview is not proof. Verify live child sanitization and both owning
configuration panels without saving unrelated UI state.

Freeze the managed type set, not every result from `\Voxel\Post_Type::get_all()`:
the latter includes detected WordPress and internal types. The CLI examples below
identify the managed registry operations; discover matching MCP coverage first.
If an approved CLI export is large, redirect its output directly to scratch:
piped subprocess stdout can truncate near 8 KiB despite exit zero. Incomplete
JSON is a failed export, not a baseline.

1. Back up the database, inventory the managed keys (`voxel:settings list --json`)
   and export each full target (`voxel:settings get <cpt> --json`). Report unmanaged
   pages separately; adding fields does not enroll them. Inspect key collisions,
   ordering and step access before writing.
2. For an optional plain-text hook, use native `text`, not `texteditor`. A minimal
   French patch is `{"type":"text","label":"Accroche","required":false}` for key
   `hook`; add length constraints only when the content contract requires them.
3. Preview the frozen set and require exact CPT coverage and zero conflicts before
   any write. CLI preview (approved exception only): `wpdev voxel:field-schema
   <site> --key=hook --patch='<definition>' --cpts=<frozen-comma-separated-keys>
   --refuse-conflict --dry-run`. Review field order and UI step access; the default
   insert is after the first UI step. For batch apply require a writer that checks
   the reviewed target preimages and refuses the entire batch before persisting
   any target on conflict. The current CLI can persist non-conflicting targets
   before reporting a conflict, even with `--refuse-conflict`; never drop
   `--dry-run` on that batch. A separately approved single-CPT insertion may use
   `--refuse-conflict` only if its shape, scope and write-time safeguards meet the
   reviewed requirement; otherwise block. A single-target loop is not batch safety.
4. Compare complete typed readbacks against baseline plus only the approved delta.
   Itemize extra drift by exact path and preserve it; do not claim whole-config
   equality or attribute drift to another actor without evidence. Instantiate each
   new field through live Voxel and exercise its sanitizer without persisting probe
   content: plain text must turn `<b>Accroche</b>` into `Accroche`. Repeat the
   dry-run and require zero inserts or updates.
5. Purge through the discovered `cache_purge` tool if it matches the authorized
   scope, then follow each actual “Edit with Voxel” link from the managed-types
   screen in an isolated authenticated browser. Preserve
   all query parameters: profile configuration can require `post_type=profile`
   alongside `page=edit-post-type-profile`; guessed routes can deny access. Open
   Fields and confirm label, type and key. If a locator opens the wrong row, inspect
   the exact `.field-name` and current rectangle before another click, then verify
   the panel's disabled key before touching controls. Avoid unrelated saves during QA.

Completion: every frozen target has exactly one runtime-compatible field, the next
dry-run is a no-op, and each owning configuration UI displays it. Report target
names/counts, verification, unrelated drift and whether values remain unpopulated;
schema-only acceptance does not require inventing public text or saving articles.

## Voxel Index_Table — PHP API

`wpdev rebuild <site> --only reindex --recreate` rebuilds column sets from the current filter graph before reindexing. The underlying `\Voxel\Post_Types\Index_Table` API below is for tracing or implementing the typed owner, not a manual execution route. Source: `wp-content/themes/voxel/app/post-types/index-table.php` (line numbers below).

Access pattern: `$pt = \Voxel\Post_Type::get( '<key>' ); $pt->index_table->...`

```php
$pt->index_table->recreate()             // DROP + CREATE — safe re-run after blueprint changes (line 326)
$pt->index_table->create()               // CREATE TABLE IF NOT EXISTS — no-op if a stale table exists; prefer recreate() (line 181)
$pt->index_table->drop()                 // DROP TABLE IF EXISTS (also drops the price index table) (line 320)
$pt->index_table->truncate()             // empty rows, keep schema (line 315)
$pt->index_table->exists(): bool         // table-existence check + sanity on `post_status` / `priority` columns (line 331)

$pt->index_table->index( $post_ids, $filters = null )  // INSERT … ON DUPLICATE KEY UPDATE for the given IDs (line 190)
                                                       //   $filters: optional array of filter keys to limit which columns are written
$pt->index_table->unindex( $post_ids )   // DELETE rows for the given post IDs (line 303)

$pt->index_table->get_name()                  // raw table name `wp_voxel_index_<key>` (line 32)
$pt->index_table->get_escaped_name()          // esc_sql() version, safe for string interpolation (line 36)
$pt->index_table->get_price_index_escaped_name()  // sibling price-index table name (line 40)

$pt->index_table->get_sql()                   // CREATE TABLE statement that create() will run (line 121)
$pt->index_table->get_price_index_sql()       // CREATE TABLE for the price index sibling (line 145)
$pt->index_table->has_price_index_table(): bool   // true if CPT has a `product`-type field (line 168)

// SQL-fragment builders — used by Voxel filter classes during get_sql() composition.
// Rarely needed directly unless you're authoring a custom Voxel filter.
$pt->index_table->add_column( $sql )                  // (line 44)
$pt->index_table->add_key( $sql )                     // (line 56)
$pt->index_table->add_foreign_key( $sql )             // (line 68)
$pt->index_table->add_price_index_column( $sql )      // (line 50)
$pt->index_table->add_price_index_key( $sql )         // (line 62)
$pt->index_table->add_price_index_foreign_key( $sql ) // (line 74)
```

**No `delete()` method exists** — destructive verbs are `drop()` and `recreate()`. See [`cpt-lifecycle.md`](../../workflows/cpt-lifecycle.md) §"Common failures" for the symptom catalogue.

## Widget / data introspection

```bash
wpdev elementor:schema <site>                                # EF V4 atomic widget catalog + reserved keys
wpdev elementor:schema <site> <widget>                       # one widget's full prop schema
wpdev elementor:schema <site> <widget> --prop <key>          # one prop's $$type envelope, default, enum
wpdev elementor:dump   <site> <filter> --post <id> --json    # headless/raw DB instance JSON (ts-* widgets, corpus sweeps)
wpdev elementor:tree   <site> <post_id>                      # headless/raw DB widget-tree summary
wpdev elementor:templates <site>                             # saved Elementor templates (companion to voxel:templates)
wpdev elementor:widgets <site>                               # widget usage frequency across all pages
wpdev elementor:widgets <site> --migrate                     # legacy-widget pages needing migration
wpdev elementor:icon-search "external link" [--category "UI actions"] [--limit 12] # ranked Material Symbols lookup from generated metadata
wpdev elementor:icons <site> [--unique] [--library ms] [--json] # icon values across all stored Elementor data, including templates
```

For saved data, discover `elementor_pages` or `elementor_templates` for inventory, `elementor_tree` for summaries and `elementor_export` for the complete parsed stored tree. The export does not return editor drafts or exact raw storage bytes for compare-and-swap (CAS). For a widget snapshot, locate its subtree in the complete export; a flat inspection dump is not an import candidate.

## Build-time scaffolds

```bash
wpdev voxel:cards    <site> [--type <key>] [--sizes small,large,link] [--replace] [-y]   # preview-card scaffold (default emits all requested sizes)
wpdev voxel:create   <site> <key> [--label <Label>]                                     # CPT + 4 blank templates
wpdev voxel:assign   <site> --role <role> [--type <key>] --template <id> [--unset] [-y] # assign (or --unset) template to role
```

## Revisions

Capture the current document and guarded restore evidence for edits under
[core rule 6](rules.md). Retention pruning belongs to separately authorized
[database cleanup](../../workflows/database-cleanup.md). Its CLI preview is
`wpdev elementor:revisions:prune <site> --post <id> --dry`; apply deletes that
document's revisions and autosaves, so it cannot satisfy selective retention.
`elementor:revisions:restore` writes a selected snapshot to the current document,
not back into WordPress revision history; apply only through guarded recovery.

## Audit (read-only)

```bash
wpdev elementor:lint      <site> [--post <id>] [--widget <type>] [--only <cats>] [--json]   # schema validation against live EF V4 atomic
wpdev elementor:structure <site> [--type <post_type>] [--all] [-v]   # <main>/<header>/<section|aside> semantic compliance
wpdev elementor:semantic  <site> <url_or_post_id> [--headings]       # single-post structural + heading-hierarchy analysis
wpdev audit               <site> [--scope technical|a11y|wordpress|db-content|elementor|density|performance] [--live <url>]
                                                                     #   workspace-level audit (broader than per-post)
wpdev voxel:status        <site>                                     # CPT index health
```

## Content writes

Use `voxel_fields` to resolve field definitions and `voxel_post_data` for one known record's shaped Voxel values and `core` title, excerpt and content. Relation and taxonomy values can be expanded for reading; use the discovered write schema, not the readback object, to construct mutations. Registered post-meta overlays need their own presence/value evidence; the Voxel record read is not an arbitrary meta export.

Discover a writer that owns the exact field, relation, overlay or core column. A generic REST post update is not equivalent to a Voxel field writer: prove native validation, stale-edit protection, per-record readback and required reindex/cache effects before substituting it. Repeat supported MCP edits when the release gates allow it. If the required before-hash, field semantics or recovery is unavailable, report that gap as above; do not split a guarded release into unguarded writes.

| Operation (CLI form only after explicit exception approval) | Owner contract |
|---|---|
| `wpdev voxel:set-field <site> --id=<id> --set='<json>' --yes` | Narrow single-record edit through the Voxel field API, registered post-meta schema or explicit `post_title`, `post_content`, `post_excerpt`. Native `title`/`description` fields map to core columns; same-key custom fields need not. Indexes by default, but has no expected-before input. `--yes` suppresses the prompt; it does not authorize the write. Confirm `Updated #<id>` and verify owner readback. |
| `wpdev voxel:apply-content <site> --manifest <file> --rollback <new-private-path>` (preflight); add `--yes` to apply | Each row contains `id`, `expectedBeforeSha256`, `post_excerpt` and `fields`. Preserve the current excerpt when it is out of scope. Preflight all rows, then apply the exact reviewed manifest with a rollback bundle and per-record hash checks, readback and default indexing. `--prepare` derives current hashes without writing; use only with a candidate already reconciled to its current preimage. Recovery is guarded and non-atomic: local default attempts rollback only for observed candidate-state rows; remote recovery is manual. Reconcile unrecovered or ambiguous rows before retrying. |

`voxel:set-field` can refuse a repeater subclass such as `ExtendedRepeaterField` because its check uses a class-name suffix. After a refusal, verify the record state and use a supported guarded repeater writer; the `voxel:apply-content` contract covers that subclass even for one row. Use [curation's field rules](../curation/cli-map.md#field-rules) for value shapes. Reconcile the whole batch before the authorized cache purge and rendered verification.

## Write + verify

The workspace `elementor_import` tool overwrites a stored node array, reconciles and checks the filter-manifest revision, then flushes CSS. It does not run the CLI pre-write lint or the editor-equivalent save, take the CLI snapshot, or accept an expected baseline from the caller. Its storage-level compare checks the value at write time, not the preimage used to review the candidate. If the workflow requires review-bound CAS, a fresh export before importing is not a substitute.

For an existing eligible local draft, discover `instruction_catalog` and `instruction_read` and follow `site-editor` if the server exposes the guarded draft branch. Keep the reviewed hash and request ID for status checks, and the server-issued receipt and after-fingerprint for separately approved restore. Otherwise name the missing guard or save effect. Use [`elementor-mutation-tools.md`](elementor-mutation-tools.md) for document validation and recovery details.

Freeze the target document, owned paths and reviewed preimage. Select a discovered
writer that checks that preimage at write time, preserves unrelated data and supplies
required save effects and guarded recovery. If it cannot, leave apply blocked.
See [MCP-first routing](#wpdev-mcp-vs-cli) before considering any CLI exception.

Discover `cache_purge` for an authorized local site-wide purge, including Elementor CSS. Inspect its `flushed` layers for partial results. Track persistence, save, lint, derived manifests, cache effects and browser acceptance separately. A failure after persistence requires readback before retry or recovery.

```bash
wpdev elementor:import <site> <id> <file>            # write _elementor_data from JSON (auto-snapshots first)
wpdev elementor:import <site> <id> <file> --save     # ALSO run the editor-equivalent save (document migrations + CSS regen) — single-post FULL save path
wpdev rebuild          <site> --only css             # site-wide: regenerate EVERY Elementor post's CSS file (css-only/bulk)
wpdev elementor:lint   <site> --post <id>            # validates against the live schema
wpdev rebuild          <site> --only purge           # flush all caches (object cache, transients, Elementor CSS, page cache, Voxel)
```

**Editor-equivalent save is a separate effect.** It runs document migrations and
per-post CSS regeneration; a raw import or CSS flush does not exercise it.
The CLI `elementor:import --save` also lacks a caller preimage; approval does
not make it suitable for a guarded edit. On an explicitly authorized disposable
fixture that needs no guarded replacement, inspect the save result as well as
exit code: import can persist, print `Save reported an error`, and exit zero.
Require exact readback and a successful save when needed. Use native enveloped
`key`/`value` cells for `attributes` → `key-value` rows; repair native schema
rejections at the owner without dropping labels or weakening validation.

**Keep MCP update jobs in one server session.** `update_apply` job IDs are in-process state. A short-lived stdio client that closes immediately after apply loses the job and may interrupt work; preview, apply and bounded status polling must share the same live client/server. A new server returning `Unknown update job` is not evidence of successful completion.

## Fix-loop mutations (snapshot first)

```bash
wpdev elementor:strip:wrappers      <site> --fix --yes                                # redundant wrapper containers (any depth, incl. root) around ef-* widgets
wpdev elementor:strip:styles        <site> [--post <id>] [--widget-type <t>] --fix -y # per-node style overrides → globals
wpdev db:encoding                   <site> --fix -y                                   # double-encoded UTF-8 (mojibake); scans every site when <site> is omitted

wpdev elementor:styles              <site> [--post <id>] --fix --dry                  # preview style normalization; drop --dry to apply
wpdev elementor:styles              <site> --sync-voxel                               # sync Voxel shade tokens into Elementor kit globals
wpdev elementor:styles              <site> --fix --only buttons,shadowed,voxel,units,colors,typography,headings,bloat  # scoped fixers
wpdev elementor:migrate:loop-index  <site> [--post <id>] --fix [--dry] -y             # @grp(path.index) → @grp(path.title).loop_index()
wpdev elementor:migrate:main        <site> [--post <id>] --fix [--dry] -y             # root <main> container → clean ef-wrapper(tag=main)
wpdev elementor:migrate:containers  <site> [--post <id>] --fix [--dry] -y             # legacy container → ef-wrapper (tag from html_tag; cols=N×1fr when horizontal)
wpdev elementor:loop-filter         <site> --post <id> --loop "@site(loop_<key>)" [--post-type <key>] [--filters '{…}'] [--order <sort>] -y  # apply EF query-backed loop filter; --map for batch
wpdev elementor:mutate              <site> <id> <mutator.php> [--fetch <url>] -y      # audited CLI wrapper: mutate → lint → CSS regen → purge → optional HTTP fetch
wpdev voxel:repair-options          <site> [--pattern "voxel:%"] --fix -y             # audit/repair double-slashed JSON in voxel:* wp_options (restores CPT registration when one or more CPTs silently vanish)
```

The `migrate:main` / `migrate:containers` pair identifies the operations in structural Phase 1 of [`migrate.md`](../../workflows/migrate.md), before content consolidation. In the CLI forms, `--fix --dry` previews; omitting `--fix` gives a read-only diagnostic.

For scripted single-post repairs, preserve the guarded write, lint, CSS regeneration and purge tail described in [`elementor-mutation-tools.md`](elementor-mutation-tools.md#choosing-the-mutation-tool). An approved `elementor:mutate` CLI exception is not a transaction; later failures can follow persistence.

## Anchor + scalar repair (consumes `elementor:anchors` output)

```bash
wpdev elementor:anchors  <site>                                                 # read-only: list broken in-page anchors
wpdev elementor:set-cssid <site> --post <id> --node <node_id> --cssid <slug> -y # write a _cssid (single)
wpdev elementor:set-cssid <site> --map /tmp/cssid-map.json -y                   # batch from JSON map
wpdev elementor:set-value <site> --post <id> --node <node_id> --path <dotted> --value <value> -y  # repoint scalar
wpdev elementor:set-value <site> --map /tmp/value-map.json -y                   # batch from JSON map
```

For icon-specific lookup/repair, use [`../icons/material-symbols/lookup-and-repair.md`](../icons/material-symbols/lookup-and-repair.md). It covers `elementor:icon-search` for ranked candidate selection, `elementor:icons` output paths, and the `settings.`/array-index conversion required by `elementor:set-value`.

The `--map` JSON shape:
- `set-cssid`: `[{"post": <post_id>, "node": "<node_id>", "cssid": "<slug>"}, …]`
- `set-value`: `[{"post": <post_id>, "node": "<node_id>", "path": "ts_actions.value.2.value.link.value.destination.value", "value": "<value>"}, …]`

## EF plugin CLI surfaces (`elementor:ef:*`)

```bash
wpdev elementor:ef:migrate <site> status                # show pending EF data-migration steps
wpdev elementor:ef:migrate <site> [run] [--from N] -y   # execute pending steps (run is default)
wpdev elementor:ef:migrate <site> release-lock          # clear a stuck migration lock
wpdev rebuild              <site> --only tokens         # sync EF design tokens → Elementor kit, clear CSS, purge cache (re-fire kit-color chain)
# For token overrides, use the owning EF token settings surface before token sync.
wpdev elementor:ef:submissions <site> list              # enumerate form submissions with decoded fields
wpdev elementor:ef:tool    <site> list                  # enumerate registered ops tools
wpdev elementor:ef:tool    <site> run <slug>            # invoke one tool from migrations/tools/
```

## Codegen + CI gates (EF V4 SSOT artifacts)

These regenerate or verify the committed artifacts the skill reads (`cli/src/generated/widget-schemas.json` + sibling token/control fixtures). Run after EF widget-registration changes; `--check` is the CI drift gate.

```bash
wpdev elementor:codegen [--check] [--out <dir>]                  # regenerate widget-schemas.json + widgets.ts from the JSON SSOT
wpdev elementor:codegen:tokens   <site>                          # regenerate utils/elementor/generated/widget-tokens.ts from the live registry
wpdev elementor:codegen:verify   <site> [--widget <type>]        # cross-check PHP runtime registration vs TS codegen (live-site gate)
wpdev elementor:schema:check     <site> [--widget <type>] [--write]   # diff live widget schemas vs golden fixtures (regression gate)
wpdev elementor:controls:check   <site> [--widget <type>] [--write]   # diff live widget control trees vs golden fixtures
wpdev elementor:docs:gen [--check]                               # regenerate AUTO-GENERATED tables in voxel-builder reference .md files
wpdev elementor:fetch-flags [--tag v7.5.0] [--check]             # refresh flag-icons assets from lipis/flag-icons
```

## Schema (lean-seo)

Discover `schema_catalog` and `schema_get`, then `schema_preview` for the exact target and a verified published subject (find candidates with `published_subjects`). Preview does not save. For a matching authorized write, `schema_set` validates and reads back one target, requires `confirmed: true`, and has no force override. Preserve unrelated properties and verify with `schema_get` and rendered JSON-LD. Use the workspace workflow above for contextual targets and verified isolated QA support.

```bash
wpdev schema:get          <site> [<target>] --json      # read Schema Builder config(s); no config means no emitted fallback schema
wpdev schema:set          <site> <target> @<file.json>  # write explicit @type or @graph config (validates before persisting)
wpdev schema:validate     <site>                        # static validation across all configured targets
wpdev schema:validate-live <site>                       # live JSON-LD validation against rendered pages
                                                        #   gating step for CPT-lifecycle Phase 4
```

Lean SEO schema is config-only. Do not assume hardcoded Organization/WebSite/WebPage/Article/FAQ/Breadcrumb nodes. For hierarchy-aware Voxel CPTs, author explicit `@graph` configs with `hierarchy:trail`, `hierarchy:ancestors`, and `hierarchy:children`; pin fragments in `@each` refs when needed, e.g. `{"@each":"hierarchy:children","@ref":"service"}`.

### Schema config DSL

A config value is a string source, or an object using one of the structural keys below. Source strings are `prefix:key|transform1|transform2`.

| Token | Resolves to |
|---|---|
| `post:<field>` | Native post value — `title`, `permalink`, `date`, `modified`, `excerpt`, `thumbnail_url`, or any `WP_Post` property |
| `meta:<key>` | Post meta (reads Voxel fields directly; repeater fields resolve to a row array) |
| `seo:<key>` | lean-seo computed value — `title`, `desc`, `image` (already SERP-processed) |
| `var:<key>` | Site variable — `site_url`, `site_language`, `org_name`, etc. |
| `row:<subfield>` | Sub-field of the current `@each` row (dot notation: `row:hours.0.from`) |
| `hierarchy:trail` / `:ancestors` / `:children` | Hierarchy projections (parent/child relations) |
| `query:<cpt>_ids` | Published post IDs for a CPT (e.g. `query:org_ids`); add a case in `sources/query.php` for a new CPT |
| `@value:<literal>` | Static literal string |
| `concat:a,,b` | Concatenate sources/literals (`,,` separates parts) |

| Structural key | Behavior |
|---|---|
| `@type` / `@id` | Node type + id. `@id` accepts `@ref:self#frag` (`{permalink}#frag`) or `@ref:site#frag` (`{site_url}#frag`) |
| `@each` + `@type`/props | Iterate a source (repeater rows or ID list), render an object per item |
| `@each` + `@ref` | Each item → `{"@id": "…#fragment"}` reference array |
| `@each` + `@map` | Each item resolves one scalar source (e.g. `row:url`) → **flat, de-duplicated value array** (for `sameAs` etc.). Requires current lean-seo |
| `@list` | Resolve each source, drop nulls, return a flat array |
| `@filter` | Row filter (`"field=value"`) inside `@each` |
| `\|strip_tags` | Transform: strip HTML (use on texteditor fields feeding schema text). Other transforms: `strip_tags`, `int`, `float`, `date`, `phone`, `email`, `decode`, `url_encode` |

Empty/null children are pruned (no empty strings emitted); a node with only static `@value:` children and no dynamic data is dropped.

**For a glossary / dictionary / defined-term CPT** (DefinedTerm + DefinedTermSet + `sameAs`, the field↔SERP-surface model, the answer-block rule, and the no-FAQPage constraint), use the worked recipe in [`../voxel/seo-defined-terms.md`](../voxel/seo-defined-terms.md).

## No generic fallbacks

See [`wpdev-ops.md`](wpdev-ops.md) for site, remote, database and backup operations; the [MCP-first routing above](#wpdev-mcp-vs-cli) applies there too.
