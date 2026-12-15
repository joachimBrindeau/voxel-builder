# Voxel Template Resolution + Options Storage

How Voxel picks which template renders, where every config lives, and how revisions accumulate. Read before modifying a CPT or its templates so the change lands in the right option key and the right resolution slot.

## Where Voxel options live

All Voxel theme config is in `wp_options` under the `voxel:` prefix. Inspect with:

```bash
wpdev wp <site> option list --search='voxel:*' --fields=option_name --skip-plugins
wpdev wp <site> option get voxel:post_types --format=json --skip-plugins | jq .
```

| Option key | Stores | Mutated by |
|---|---|---|
| `voxel:post_types` | All CPTs: `<key>.{settings, fields, filters, search, templates, custom_templates}` | Voxel admin → Post Types; `wpdev voxel:create`, `wpdev voxel:cards`, `wpdev voxel:assign`; `\VoxelAddon\Modules\Templates\TemplateImporter::apply()` |
| `voxel:templates` | Global template assignments by role: `{header, footer, 404, auth, inbox, orders, checkout, current_plan, configure_plan, stripe_account, privacy_policy, terms, restricted, post_stats, kit_popups, kit_timeline}` → template post ID | Voxel admin → Settings → General; `wpdev voxel:assign --role <global_role>` |
| `voxel:settings` | Theme-wide settings (structure varies by Voxel version) | Voxel admin → Settings |
| `voxel:roles` | User role definitions | Voxel admin → Roles |
| `voxel:taxonomies` | Custom taxonomy definitions | Voxel admin → Taxonomies |
| `voxel:plans` | Membership plans | Voxel admin → Plans |
| `voxel:payments`, `voxel:product_settings`, `voxel:product_types` | Stripe / commerce config | Voxel admin → Payments / Products |
| `voxel:events` | Voxel event/webhook config | Voxel admin → Events |
| `voxel:versions`, `voxel:taxonomy-versions` | Migration version metadata | Voxel auto-updater |
| `voxel:license`, `voxel:onboarding` | License + first-run state | Voxel admin |
| `voxel:post-type-<key>:revisions` | **Voxel admin-config history** for one CPT (snapshots whenever fields / filters / search / templates change in admin) | Voxel admin save events. Accumulates indefinitely. |

For per-post Elementor data, see "Where Elementor data lives" below.

## Template resolution — single posts

Start with `wpdev voxel:templates <site>`, then trace the installed theme's selection code before asserting precedence. Keep these native configuration roles distinct:

- `templates.single`: the base single-post assignment.
- `custom_templates.single_post[]`: conditional single-post overrides; entries include `id`, `label`, `unique_key`, and `visibility_rules`.
- `custom_templates.single[]`: the editor's **Other** collection, not the conditional override collection.
- `_elementor_conditions`: Elementor Pro's separate theme-builder conditions. Inspect the installed integration before claiming it overrides a Voxel assignment.

Inspect archive and form selection independently; their base assignments do not establish a generic conditional-custom-template fallback.

### Editor discoverability versus registration

For requests to show main templates alongside additional templates:

1. Inspect the native CPT editor template component and custom-template controller. Map visible tabs to configuration owners: Preview cards → `custom_templates.card`, Single post → `custom_templates.single_post`, Other → `custom_templates.single`.
2. Separate display from registration. Prefer a derived editor view of existing `templates.*` assignments when only discoverability is requested; keep derived entries outside draggable/save models. Registering an ID as an additional template can trigger document-type/title synchronization, and conditional overrides participate in public template selection.
3. Preserve document roles when proposing cross-tab views: archive stays archive and the optional Create Post form stays a page. Additional `card` entries normalize to `card`; both additional `single` and `single_post` entries normalize to `single-post`. Adding an archive to Other is therefore not a harmless list operation.
4. Define duplicate-ID behavior before implementation: deduplicate presentation within the destination while preserving saved registrations, rules, order, and access to native management actions. Reuse native base-assignment controls rather than creating a second persistence path.
5. Test through the real CPT editor: tab visibility, native preview/edit/switch, immediate assignment updates, optional-form absence, and save/reload. Check stored configuration and representative frontend selection separately. Treat an editor adapter proposal as unimplemented until exercised.

**Adapter and native ownership.** Trace `plugins/custom/voxel-addon/modules/Templates/EditorAdapter.php` and `assets/js/editor.js` in that module. At `voxel/backend/post-types/screen:edit-type`, enqueue a synchronous footer adapter before native render (priority 30) and add it to `vx:post-type-editor.js` dependencies. Transform inert `post-type-templates-template` before Vue compilation, not mounted DOM or framework globals. Clone rows by their bindings; read `config.templates` reactively and retain native preview/edit/settings handlers and shared modal. Include visible action text (e.g. “Edit template”) in the accessible name. When adding `v-else`, remove any inherited `v-if` on that node (Vue error 30).

**Same-ID management.** Preserve the additional item-slot root, collection, index and key. Hide duplicate document presentation, label registration controls, and keep native rules, reorder, settings inspection and safe reassignment reachable. Native custom-record deletion deletes its document; native Other details-save can reclassify a Main archive as `single-post`/`single`. Guard matching Main deletion and incompatible details saves in the inert modal, delegate safe saves unchanged, and report any conflict with requested unrestricted management. Match native `absint` for existing registrations and assignments (absolute truncation of numeric IDs); reject nonpositive, fractional or unsafe-integer submissions before native save. Test negative, decimal and scientific input and a native Base switch that leaves a noncanonical client ID. These editor guards are not global server authorization.

**Owning browser proof.** Seed native CPT index tables, hierarchy and document location/type/taxonomy before the baseline. Parse all fixture JSON; for first-seed shutdown deprecations, follow `diagnosing-bugs` (first-run setup) and verify the read-only `Elementor\Api::get_upgrade_notice()` warmup in a fresh environment. Compare full CPT config and document status, type/location metadata, content and Elementor data before/after same-ID management, not just assignments. Wait for native save responses (e.g. `pte.update_custom_template_rules`) before reload. Scroll real drag destinations into view before measuring. Exercise protected removal and ordinary deletion of a disposable non-main document; verify default/conditional frontend selection with an explicitly empty guest storage state. Use `PRODUCTS_IMPORT_E2E_MODE=deterministic ./wpdev test voxel-addon --suite=browser -- <spec>.spec.ts`; the default `all` also captures live inputs. Keep the spec in the explicit `testMatch` allowlist, restore any temporarily deactivated fixture plugin, and hash the production/test inventories before setup and after teardown, including additions/deletions.

### An assigned archive template can still be INERT

`archive.php` resolves the CPT and calls `Post_Type::has_archive_page()`, which requires the
assigned document to pass `is_built_with_elementor()`. A template that is assigned but EMPTY
(0-byte `_elementor_data`) fails that check, so Voxel silently falls through to
`templates/defaults/archive.php`. Auditing "is a template id assigned?" is therefore not
enough — always check the stored BYTE LENGTH of `_elementor_data` for the resolved id, and
re-read `has_archive_page()` after writing to prove the gate flipped.

`print_archive_template()` renders the document standalone via
`get_builder_content_for_display()` and NEVER runs the WordPress loop. A Voxel archive template
is a page layout, not a loop template: the main query still runs, but nothing in the template
reads it. Listing posts is entirely the loop/feed widget’s job, which is why an archive with a
layout but no configured loop renders an empty shell rather than a default post list.

## Template resolution — preview cards

When a post is rendered as a card inside `ts-post-feed` / `ts-term-feed`:

1. **Feed-level override**: the feed widget's `ts_card_template__<post_type>` (or `ts_manual_card_template__<post_type>` for manual mode) — if set, this card template wins for items of that post type in this feed.
2. **Explicit additional-card selection**:
   `voxel:post_types[<key>].custom_templates.card[]` supplies registered alternatives such as small/large/avatar cards. Trace the consuming widget's selection; registration alone does not establish visibility-rule selection or first-match precedence.
3. **CPT default card**:
   `voxel:post_types[<key>].templates.card`.

`wpdev voxel:cards <site>` adds entries at level 2 (`custom_templates.card[]`). `wpdev voxel:assign --role card --type <key> --template <id>` sets level 3.

## Template resolution — global parts

For header / footer / 404 / auth / orders / checkout / etc., Voxel reads from `voxel:templates` (the global option, not the per-CPT one). Elementor Pro theme builder (via `_elementor_conditions`) can also place a header/footer at the document level — when both are configured, Elementor's location-based system typically wins for the matched URL. Use `wpdev voxel:templates <site>` to see both sources side-by-side.

If hosted `voxel_templates` fails before listing global roles, retry the same typed reader through the documented session-local workspace MCP. Cross-check an apparently unassigned 404 in Voxel **Design → General** (`/wp-admin/admin.php?page=voxel-templates&tab=general`): the **404 Not Found** row shows **Create**, rather than **Edit template**, when `template.id` is falsy. Observe without clicking: Create changes state. Verify the deliberate missing URL separately; an unrelated dialog can still supply a hidden `#main`, which does not mean a 404 template is assigned.

## Where Elementor data lives

Per-template / per-post Elementor data is in `wp_postmeta`:

| Meta key | Scope | Purpose |
|---|---|---|
| `_elementor_data` | Any post (`page`, `elementor_library`, CPT instance) | The widget tree as JSON. The actual content. |
| `_elementor_template_type` | `elementor_library` posts only | One of: `wp-page`, `single-page`, `theme_part`, `header`, `footer`, `popup`, etc. — drives the editor's UI affordances. |
| `_elementor_conditions` | `elementor_library` posts (theme builder) | Elementor Pro's display conditions array — drives where this template renders. |
| `_elementor_css` | Any post with `_elementor_data` | Cached compiled CSS. Regenerated on editor save or `wpdev rebuild <site> --only purge`. |
| `_elementor_page_settings` | Any post | Page-level settings (custom CSS, layout). |
| `_elementor_version` | Any post | Editor version that last saved. |
| `_elementor_edit_mode` | Any post | `builder` if Elementor is active on this post. |

To dump everything for a post: `wpdev elementor:dump <site> all --post <id> --json`.

### A new page needs activation flags, not just `_elementor_data`

`_elementor_data` alone does **not** make Elementor render a post. Without
`_elementor_edit_mode`, the theme ignores the tree and the post falls through to
the generic single template, so a freshly created page renders as an unstyled
shell (no `h1`, bare `WebPage` schema) while its stored tree is perfectly valid.

`elementor:import --save` writes the tree but **not** these flags, so a page
created outside the editor must have them set explicitly:

| Meta key | Value |
|---|---|
| `_elementor_edit_mode` | `builder` |
| `_elementor_template_type` | `wp-page` (for a `page`) |
| `_elementor_version` | the site's current Elementor version |
| `_wp_page_template` | `default` |

Copy the values from an existing working page of the same post type rather than
assuming; `wpdev voxel:page <site> <id>` shows which template actually resolves,
which is how this class of failure is distinguished from a broken tree.

To list all `elementor_library` templates with their type + role + Voxel/Elementor binding:
```bash
wpdev elementor:templates <site>     # Elementor-only view
wpdev voxel:templates <site>         # Voxel + Elementor merged view
```

## Revisions — two distinct systems

This is the canonical reference cited by [`rules.md`](../core/rules.md) Rule 6 and [`build.md`](../../workflows/build.md) §Phase 0.

| Axis | WP post revisions | Voxel admin-config revisions |
|---|---|---|
| Post type / storage | `wp_posts` rows with `post_type='revision'`, `post_parent=<original_id>`; each clones `_elementor_data` postmeta | JSON array inside one `wp_options` row per CPT, key `voxel:post-type-<key>:revisions` |
| Created by | Every Elementor editor save (often multiple per session) | Voxel admin saves on the CPT config screen (fields / filters / search / templates) |
| Bloat profile | Fast — `_elementor_data` × revision count × 2 (revisions + autosaves) on heavily-edited templates | Slow but unbounded — Voxel ships no auto-prune |
| Retention | Separate [database cleanup](../../workflows/database-cleanup.md) task; preserve required revisions and autosaves | Not touched by WordPress revision tools. If no discovered native retention owner exists, leave the Voxel option unchanged. |
| Inspect | Read-only revision inventory scoped to original document ID | Read-only config revision inventory scoped to CPT key |

For edits, use the [current-document snapshot rule](../core/rules.md); the two
revision stores are not substitutes for a writer preimage or restore evidence.

## Quick lookups

```bash
# Which template renders for a single post of CPT <key>?
wpdev wp <site> option get voxel:post_types --format=json --skip-plugins | jq '.<key>.templates.single, .<key>.custom_templates.single_post'

# Which global header template is active?
wpdev wp <site> option get voxel:templates --format=json --skip-plugins | jq '.header'

# Full template assignment view (Voxel + Elementor)
wpdev voxel:templates <site>

# Elementor instance dump for ANY post (including elementor_library template posts)
wpdev elementor:dump <site> all --post <template_post_id> --json

# Count WP revisions for a template
wpdev wp <site> post list --post_type=revision --post_parent=<id> --format=count --skip-plugins

# Count Voxel admin-config revisions for a CPT
wpdev wp <site> option get 'voxel:post-type-<key>:revisions' --format=json --skip-plugins | jq 'length'
```

## Mutation safety

- **Modifying `voxel:post_types`** — always `wp_json_encode($pts, JSON_UNESCAPED_UNICODE)` when writing back, never default `json_encode`. Voxel's importer (`TemplateImporter::apply`) preserves site-specific keys (`templates`, `custom_templates`, `settings.singular`, `settings.plural`, `settings.permalinks`) — use it for blueprint-driven mutations.
- **Modifying `_elementor_data` directly** — write via `update_post_meta` with `wp_slash(wp_json_encode(...))`. Reading back: `json_decode(get_post_meta(...))` should work without `wp_unslash`. If it requires unslashing, the value is double-escaped — fix before continuing.
- **Modifying `voxel:templates`** — same JSON-encoding rules.
- **After any change to `voxel:post_types` or `voxel:templates`**: flush rewrite rules (`wpdev wp <site> rewrite flush`) and clear Elementor's CSS cache (`wpdev rebuild <site> --only purge`).
