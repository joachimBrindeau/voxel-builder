# Icon Selection And Repair Workflow

This workflow keeps context small while giving access to the full Material Symbols library installed by Elementor Framework (counts live in [manifest.json](manifest.json)). Hosted agents use `command_describe` for the canonical verbs: `elementor:icon-search` is eligible for `command_execute`; `elementor:icons` and `elementor:set-value` are CLI-only (`transport.allowed: false`) and require the connected device's shell and its approval gate.

## Pick the right icon

1. Name the visual job in plain words: action, object, status, place, commerce, document, navigation.
2. Prefer the CLI search for ranked results:

```bash
./wpdev elementor:icon-search "calendar booking schedule" --limit 12
./wpdev elementor:icon-search "external link new tab" --category "UI"
./wpdev elementor:icon-search "trust verified badge" --json
./wpdev elementor:icon-search --categories
```

The CLI expands common workspace intent words such as `reservation`, `trust`, `external`, `address`, and `seo`; use `--json` when you need score, matches, and reasons for each candidate.

3. Or search [search.tsv](search.tsv):

```bash
rg -i "calendar|event|schedule|booking" ../skills/voxel-builder/references/icons/material-symbols/search.tsv
```

4. Prefer literal Material names over cute metaphors. For example, use `calendar_month` for booking, `location_on` for address, `verified` for trust, `open_in_new` for external links.
5. Encode the verified glyph for its owner. For an EF string cell retain `{"$$type":"string","value":"ms:ms ms-list_alt"}`; for a classic icon picker update **both** halves of `{"library":"ms","value":"ms ms-list_alt"}` together. Keep the existing representation for dynamic tags, SVG attachments and remote images.

## Replace legacy icons across owners

1. Apply the active-site gate in `SKILL.md`. Capture full `./wpdev elementor:lint <site> --json` output before repair. Check `./wpdev elementor:lint --help` for supported categories; when available, use `./wpdev elementor:lint <site> --only=legacy-icon,invalid-icon,duplicate-row-id,stale-action-payload,node-shape --json` to isolate the target findings. Run `./wpdev lint <site>` for the native Voxel owners too. Keep exit status, scan count and probe errors with the results; missing categories or failed probes do not count as zero.
2. Inventory current documents and templates using [site usage](#verify-site-usage). Reconcile scanned IDs with eligible nonempty documents, including private and draft owners within scope. Exclude trash, revisions, historical snapshots and generated copies. Count one replacement per icon control, not per `value` and `library` leaf. Restrict changes to actual icon slots; editor preset metadata, prose and arbitrary class strings are not icon assignments.
3. Resolve each static replacement from the action, label or taxonomy meaning and [installed catalog](#pick-the-pack-per-taxonomy). For dynamic bindings, trace the native source instead of hardcoding the preview glyph. Back up each affected site and freeze owner, path, exact before/after values and rollback before writes. An icon-only request does not authorize action cleanup; for a combined brief use [action payload and identity checks](../../ef/actions.md#stored-action-repair).
4. Use the matching writer below. Recheck each preimage and site identity before applying. Stop on drift; never replay a stale whole document or registry.

| Owner | Guarded operation |
|---|---|
| Elementor page or template | Use [document mutation](../../core/elementor-mutation-tools.md#choosing-the-mutation-tool). For mixed classic/EF repairs through `elementor:mutate`, use the canonical `wpdev_write_elementor_document($id, $document, $expected_raw, true)` where its fourth parameter is `preserve_markers`. Verify `_elementor_edit_mode` and `_ef_has_ef_widget` unchanged, including absence: icon repair must not change who renders the document. |
| Voxel menu item | Confirm `nav_menu_item`, then `./wpdev wp <site> post meta get <id> _voxel_item_icon --format=json`. Use `post meta update <id> _voxel_item_icon '<qualified-icon>'` through the same wrapper and read it back. |
| Registered taxonomy | Follow [term icons](#populate-taxonomy-term-icons). Report unregistered taxonomies separately; leave their historical metadata untouched. |
| Voxel post-type registry | Inspect `settings.icon`, `quick_search.thumbnail.default_icon`, `map.markers.type_icon.default` and review-category icons under the actual CPT paths. Use `./wpdev voxel:settings <site> get <path> --json`, then `set <path> --value='"ms:ms ms-person"' --json` with the reviewed glyph. Check the dry run before adding `--yes`. Compare the complete decoded registry after each change, retaining array/object distinctions. |

5. Pilot one representative owner, then serialize each site's writes. Verify every complete candidate, purge once per site if batching, and rerun both diagnostics. Compare unrelated findings by owner, path and category, not just totals. Reconcile replacements, skipped owners and outstanding failures separately. Verify real desktop and mobile consumers using `elementor-framework-icon-system`; a stored value, a lint pass and a painted glyph are different results.

## Verify site usage

Use the document scanner before and after icon work:

```bash
./wpdev elementor:icons <site> --unique
./wpdev elementor:icons <site> --json
./wpdev elementor:icons <site> --library ms --unique
```

The scanner reads stored `_elementor_data` for pages and templates, including `header`, `footer`, `single-post`, `archive`, `card`, and regular pages.

## Fix a wrong icon

Use the scanner's `postId`, `nodeId`, and `keyPath`. Scanner paths include the `settings.` prefix and use bracket array indexes; `elementor:set-value` wants a path relative to `settings` with dotted array indexes. Convert before writing:

```bash
key_path='settings.ts_actions.value[0].value.icon.value'
set_path=$(printf '%s' "$key_path" | sed 's/^settings\.//; s/\[\([0-9][0-9]*\)\]/.\1/g')

./wpdev elementor:set-value <site> --post <post_id> --node <node_id> --path "$set_path" --value 'ms:ms ms-<name>' --yes
```

For scalar batches, use a private map of `post`, `node`, dotted `path` and `value` through `./wpdev elementor:set-value <site> --map <reviewed-map> --yes` only when the writer enforces the reviewed preimage. Use a locked document mutation for library/value pairs; separate scalar writes can leave a mismatched icon.

Then verify:

```bash
./wpdev elementor:icons <site> --post <post_id> --json
./wpdev elementor:lint <site> --post <post_id>
```

For non-scalar icon cells or broad structural edits, prefer a small mutator or `elementor:mutate` over forcing `set-value`.

## Assign icons to Voxel records

1. **Freeze the population.** Enumerate records through the discovered WordPress or
   Voxel read owner. On hierarchical types, use the requested level's actual parent
   anchor and discriminator where available; the CPT key alone also matches descendants.
   For WordPress REST inventories, page through the scoped collection and reconcile
   unique IDs to `X-WP-Total`. Keep ID, type, status, slug and canonical URL in the plan.
2. **Check the field owner.** Compare WordPress type registration with Voxel's managed
   registry (`voxel_status` → `managedByVoxel`), then read field keys and types with
   `voxel_fields`. A native `page` can exist without a managed Voxel definition; a
   field upsert does not enroll it. If enrollment is required, route the existing
   type to [CPT repair](../../../workflows/cpt-repair.md) with separate approval and
   baseline its URLs, supports, REST exposure and template resolution. For a managed
   type missing the key, use [schema-only provisioning](../../core/command-surface.md#schema-only-field-provisioning);
   a locked upsert alone does not enforce the reviewed absence of the key.
   Before backfilling WordPress Pages or Articles, follow the
   [native enrollment and index checks](../../voxel/cpt-lifecycle-operations.md#native-wordpress-enrollment).
3. **Plan only missing values.** Distinguish the record field from post-type icons,
   term icons and thumbnails. Preserve valid values, including an existing profile
   `avatar_icon` where it is the intended source. Re-read native values after any
   provisioning: an unexposed field is not evidence that stored data is absent.
   [Pick glyphs](#pick-the-right-icon), match the candidate IDs to the frozen gaps,
   and verify each glyph in the installed catalog and CSS. Confirm the native field's
   accepted write shape; an EF icon-cell string or bare glyph name is not proof of it.
   Keep record icons unique **within each CPT** by default. Reserve retained glyphs before assigning the rest. Reuse across types is allowed unless the user requests site-wide uniqueness. For an explicit deduplication pass keep the best semantic match for each existing glyph and reassign only the collisions. Under a missing-only brief, report existing collisions without overwriting them. Compare installed codepoints and actual glyph outlines as well as names, since aliases can paint identically; check the delivered CSS and font after invalidation. Resolve the actual font URL from the served stylesheet: a WOFF2 source can yield a .woff subset. Do not change unrelated CPTs or shared presentation templates on a record-only request.
   Treat legacy media-ID conversion as a separate value migration (`ensure-field`
   has `--migrate-image-ids`); do not bundle it into a schema-only change.
4. **Apply only through the [curation write gate](../../../workflows/curation.md#write-path-gate).**
   Read back every ID through the plugin-loaded native field owner (for example,
   `get_field(<verified-key>)->get_value()`), and compare exact stored values and
   unrelated fields against the baseline. `voxel:data` can omit custom fields if
   its bootstrap skips their plugin; `elementor:icons` scans document cells, not
   record values. Leave apply blocked if the discovered writer lacks the required guard.
5. **Verify resolution separately from paint.** Resolve `@post(icon)` against the
   explicit target post, not the template preview's ambient post. Check the native
   picker and any requested public consumer separately. Export the active document
   and inspect the row's media enablement, icon mode and current post or loop-item
   context: a saved tag in disabled media cannot paint. Report absent or disabled
   bindings separately; data-only scope is not permission to change templates.
   When no public binding exists, use EF's authenticated `/ef/v1/render-batch`
   for an **unsaved** native rendering check. Reuse an exported `ef-card` icon row
   with media enabled (`icon` mode), actions off, and `media_icon` set to
   `{"$$type":"vx","value":"@post(icon)"}`. For the site's Lean Bridge
   `rest-api-write`, send `POST` with `params: {template_id, items}` and each item
   with `widget_id` (not `id`), `widget_type: "ef-card"`, and typed `settings`.
   Require a successful entry in `data.results[widget_id]` before checking HTML;
   HTTP 200 can contain an item error.

   Use each Elementor-editable page's own ID as `template_id`. For other records,
   use a real editable document with a query-backed loop restricted to the frozen
   subjects; a template's ambient preview can choose a different record of the same
   type. Assert each subject's exact icon class; for repeated rows pair the class
   with the rendered post ID and exclude empty-state markup. This proves tag
   resolution and markup, not public paint. Compare affected public URLs and
   rendered document IDs against the pre-write browser baseline when the brief
   requires them to stay unchanged.

## Bind icons per Voxel repeater row

1. Resolve the real shared template, CPT, repeater and row-title binding. A nearby anchor may name a separate static panel. Freeze affected published record IDs, row titles/order/count, source preimages and rollback evidence.
2. If Voxel Addon's native `icon` type is registered, add an optional child to the existing repeater. Verify row-scope export and native sanitization preserve existing rows. In the actual loop, use a typed `media_icon`: `{"$$type":"vx","value":"@post(repeater.child_icon)"}` with real keys. Pick [catalog values](#pick-the-right-icon) such as `ms:ms ms-shield_lock`, not SVG/HTML, arbitrary classes or text/select substitutes. Workers return catalog keys and exact row titles only; the parent checks membership and intended variation and owns writes.
3. Follow [schema-only provisioning](../../core/command-surface.md#schema-only-field-provisioning), the [curation write gate](../../../workflows/curation.md#write-path-gate), and [guarded tree mutation](../../core/elementor-mutation-tools.md#choosing-the-mutation-tool). Preflight each authorized delta using exact preimages and rollback bundles; provision schema first, populate values second, then switch the shared template so it never renders a new empty binding mid-change. Read back each owner and purge. Use CLI (`voxel:field-schema`, `voxel:apply-content`, `elementor:apply-data`) only under the documented [MCP/CLI boundary](../../core/command-surface.md#wpdev-mcp-vs-cli).
4. Verify row-specific glyphs, loaded font/pseudo-element, preserved copy/links, overflow and errors on desktop/mobile, plus the real authenticated picker. In Gutenberg, open “Boîtes méta”; if the form is in an iframe, inspect it in the existing authenticated session without printing its nonce. Expand repeater rows one at a time.
5. For a read-only optional-icon audit, inventory native records first. If none are blank, copy the real nodes and bindings to a disposable instance; compare omitted and explicitly cleared inputs with populated peers on desktop/mobile. Record sanitization and readback separately: Voxel may prune both to an absent key, so a stored empty string is a separate scratch-only legacy control. Blank rows must have no media markup, generated fallback or extra heading inset; headings/descriptions stay unchanged, and decorative populated glyphs stay out of the accessibility tree. Never clear a live field to fabricate a control.

## Diagnose misleading dynamic-tag labels

When selecting “Icon” inserts a different field tag, trace label and field identity
before changing plugin code:

1. Read the affected CPT's fresh field definitions and the editor's exported dynamic-data
   entries. Compare each entry's display label, field key and exported path; duplicate
   labels can make a correctly mapped numeric/order field look like the icon field.
2. Reproduce by clicking the actual entries and inspect the inserted expression. When
   export paths match their keys, route the repair to CPT configuration rather than
   changing the plugin resolver or renaming stored keys/values.
3. Capture the complete CPT preimage and dry-run a label-only patch on the confirmed key:
   `./wpdev voxel:field-schema <site> --cpts=<cpt> --key=<mislabelled-key> --patch='{"label":"<correct localized label>"}' --no-insert-if-missing --dry-run`.
   Apply without `--dry-run` only after the preview shows the intended existing field.
   Prove complete configuration equality after restoring just that label in the
   comparison copy; preserve field types, keys, values and other CPTs.
4. Purge through the supported site command, reload the editor, and click both entries
   again. Assert their exact inserted tags independently, such as `@post(icon)` and
   `@post(order)`; an export readback alone does not prove picker behavior.

For correct field values but absent public navigation icons, follow
[Dynamic icons in hierarchical navigation](../../voxel/voxel-loop-authoring.md#dynamic-icons-in-hierarchical-navigation).

## Populate taxonomy term icons

Term icons are a **different source owner** from Elementor icon cells: they live in the
`voxel_icon` **term meta**, read by `\Voxel\Term::get_icon()`
(`themes/vendor/voxel/app/term.php`) and rendered through `\Voxel\get_icon_markup()`.
Use native WP-CLI `term meta` through `./wpdev wp` with a read-back gate. Keep the taxonomy owner loaded during registration checks and term reads; skipping the theme can hide a Voxel taxonomy. A WordPress error or failed lookup is not an empty icon.

Trace a rendered glyph back through the owning widget before choosing this route. A
classic icon cell can contain `@post(<taxonomy-field>.icon)` rather than a static
library value. In the current Voxel field API, a taxonomy field's `get_value()` returns
`Voxel\Term` objects, not necessarily integer IDs. Use their `get_id()` and `get_icon()`
accessors to identify the real term-meta owner. Preserve the dynamic Elementor binding
instead of replacing it with a fixed icon that only matches one sample record.

Confirm taxonomy registration before classifying term values. Preserve read failures separately from empty values; shell substitution inside `printf` can hide the reader's exit code.

```bash
set -eo pipefail
./wpdev wp "$site" taxonomy list --fields=name,public,object_type
./wpdev wp "$site" term list "$taxonomy" --fields=term_id,slug --format=json \
  | jq -r '.[].term_id' | while read -r tid; do
      icon=$(./wpdev wp "$site" term meta get "$tid" voxel_icon --format=json) || exit 1
      printf '%s\t%s\n' "$tid" "$icon"
    done
```

### Pick the pack per taxonomy

Check `ef_icon_pack_specs()` for the installed registry. Match the pack to the term's real-world identity instead of forcing Material Symbols everywhere:

| Pack | Prefix | Storage string | Use for |
|---|---|---|---|
| Material Symbols | `ms` | `ms:ms ms-<name>` | General concepts, the default |
| Simple Icons | `esi` | `esi:esi esi-<slug>` | Named brands and social networks; verify the exact slug |
| Phosphor | `ph` | `ph:ph ph-<name>` | Alternate pictograms and logos, e.g. `ph:ph ph-trademark` |
| EF Brands | `efb` | `efb:efb efb-<name>` | EF-owned brand glyphs Phosphor lacks (`trustpilot`, `reviews-io`) |
| Flags | `eff` | `eff:eff eff-<cc>` | Country terms — `eff-jp`, `eff-cn` beat a generic globe |
| Numbers | `efn` | `efn:efn efn-<n>` | Ordered/graded terms |
| Initials | `efi` | `efi:efi efi-<A>` | Last-resort per-letter fallback |

Availability per pack is the shipped JSON, not memory — validate every candidate against
`plugins/custom/elementor-framework/assets/icons/{phosphor,simple-icons,brands,flags,numbers,initials}.json` and Material Symbols against
`plugins/custom/elementor-framework/assets/icons/material-symbols/material-symbols.codepoints.json` **before** writing.

### Uniqueness and glyph gates

Repeating one icon across a taxonomy destroys the visual signal it exists for. Gate on both:

1. **Uniqueness** — the `term_id<TAB>icon` listing above must have no repeated icon value
   (`cut -f2 | sort | uniq -d` prints nothing).
2. **Glyph exists** — a name in the pack JSON still needs a rule in the pack CSS. Grep
   `assets/icons/<pack>.css` for `.<class>` (Material Symbols/Phosphor use
   `::before{content:"\eXXX"}`; `efb`/`eff`/`esi` use SVG `mask-image`). A missing rule renders
   an invisible box that no DB check catches.

### Apply with read-back, then verify rendering

Capture the current values first (the listing above is the rollback), then write one
term at a time and read it back:

```bash
./wpdev wp <site> term meta update <term_id> voxel_icon 'eff:eff eff-jp'
[ "$(./wpdev wp <site> term meta get <term_id> voxel_icon)" = 'eff:eff eff-jp' ] || exit 1
```

Prove the runtime surface, not just the column: load a page that renders the term
through `\Voxel\get_icon_markup()` (a card or taxonomy archive) and inspect the icon
markup. Empty markup means the library prefix or glyph is wrong even though the meta
value stored fine.

Nonempty markup is still not a painted-glyph pass. In the real browser, inspect the
resolved icon class, computed font family, pseudo-element content and nonzero glyph
geometry, then read a screenshot. If exact term-meta read-back succeeds but the clean
page still emits old icon classes, invalidate the affected site's cached renders with
the supported `wpdev purge <site>` command and revisit the same URL. Do not rewrite the
dynamic template or inject CSS to conceal stale cached output. Keep existing working
icons and unrelated term data unchanged unless the selected scope explicitly includes
them.

## Anti-patterns

- Do not invent `ms-*` class names. Search [search.tsv](search.tsv).
- Do not use Font Awesome / Line Awesome as the default for new EF work; prefer Material Symbols unless preserving existing visual parity.
- Do not store bare `ms ms-foo`; EF icon cells should store `ms:ms ms-foo`.
- Do not fill icons casually. `ms-fill` changes visual weight and should be a design choice.
- Do not write term icons with `elementor:set-value`; the owner is `voxel_icon` term meta.
- Do not reuse one icon across a taxonomy, and do not assign icons to unregistered taxonomies.
