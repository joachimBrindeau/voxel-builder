# EF Card Scaffolding


For the action footer on `ef-card` (call, email, get_directions, show_post_on_map, etc.) see [`actions.md`](./actions.md). For the tag overlay (pill stack + corner ribbons + `+N` overflow popover) see [`widgets.md`](./widgets.md).

Use the canonical card scaffold. These CLI forms identify operations; follow
[MCP-first routing](../core/command-surface.md#wpdev-mcp-vs-cli) and the
[preview-card workflow](../../workflows/preview-cards.md) for apply:

```bash
wpdev voxel:cards <site>                                   # all CPTs, all four sizes (small + medium + large + link)
wpdev voxel:cards <site> --type <cpt_key>                  # one CPT
wpdev voxel:cards <site> --sizes small,medium,large,link   # explicit size list (this is also the default)
wpdev voxel:cards <site> --sizes link                      # one size only
wpdev voxel:cards <site> --replace                         # rebuild existing
wpdev voxel:cards <site> --type <cpt_key> --audit          # verify posts + Voxel custom_templates.card[] registry
```

The command supports four preview-card sizes. Size is a scaffold recipe in
`cli/src/utils/voxel/card-bindings.ts`, not an `ef-card` setting. Card surface
styling belongs in Elementor atomic dynamic styles.

| Size | Shape | Use case |
|---|---|---|
| `small` | Real logo + linked title + `heading`/`span` summary (`@post(hook)` when the CPT has a hook field, else native `@post(excerpt)`); never rich text | Compact grid items, search results |
| `medium` | Horizontal logo + linked title + `heading`/`span` summary (hook-or-excerpt) + author line; never rich text | Mid-density list rows |
| `large` | Vertical cover + logo + linked title + `heading`/`span` excerpt + author line + gated hierarchy pills | Hero feeds, archive top-of-fold |
| `link` | One transparent linked `heading`/`span` title with icon; no excerpt or secondary row | Related-post lists, hierarchy/breadcrumb references |

**Logo rule.** The logo binds to a real logo field only — a field labelled "logo", else a `profile-avatar` field (profile CPTs). If the CPT has neither, the card carries NO logo. The featured image is NEVER used as a logo; it is only the `large` card's cover/media slot. So a CPT like `video` (no logo field) renders logo-less cards, with the featured image appearing solely as the large-card cover.

The author line is one `kind: heading` row — `text: @author(display_name)`, `subtitle: @post(date)`, `inline_type: image` + `inline_image: @author(avatar)` (avatar is the bare attachment id, no `.id`; `@post(author.*)` resolves EMPTY). Set `tag: span`: the heading kind defaults to `h3`, and an author name is not an outline entry. Because cards render in same-parent loops, only `hierarchy-children` differs per card, so it is the only hierarchy field bound on a card body — see [`../voxel/voxel-field-inventory.md`](../voxel/voxel-field-inventory.md) §Always-present fields. No size ships a default `ts_actions` strip; add meaningful actions with [`card-actions.md`](../../workflows/card-actions.md).

The command:
- Creates `{key}-small` / `{key}-medium` / `{key}-large` / `{key}-link` Elementor templates.
- Injects an unwrapped `ef-card` widget with the right envelope per size.
- Registers as `voxel:post_types[<key>].custom_templates.card[]` with `{Singular} - small / - medium / - large / - link` labels.

**Main-card rule.** The command assigns the generated `large` template as the CPT's
base/main `templates.card` value in the same Voxel config write. Voxel's `main` selector
resolves this base assignment; custom-card array order does not define the main card.

**Summary-tag rule.** `@post(excerpt)` is a native Voxel property (`get_excerpt()`) that
resolves on every CPT; `@post(hook)` resolves only when the CPT defines a `hook` field.
Never bind a field-scoped tag on a CPT that lacks that field — it renders empty silently.
Verify each secondary/summary binding against `wpdev voxel:fields` before mutation.

## Clean Replacement Protocol

When the user asks to delete every existing preview card and rebuild cleanly:

1. Run `wpdev voxel:cards <site> --type <key> --audit` and list every extra, duplicate,
   stale, or legacy card registered for that CPT.
2. Also enumerate actual `elementor_library` posts in taxonomy
   `elementor_library_type=card`. The Voxel registry can omit abandoned templates,
   and those orphan posts retain command slugs even after config entries disappear.
   For an all-CPT rebuild, this taxonomy query—not registry IDs—is the deletion set.
3. Capture exact trees, assignment preimages, dependency impact and restorable
   state. Require a reviewed replacement and recovery path before retiring anything.
4. Use the discovered template-retirement owner for only the approved IDs. If
   slug reuse requires permanent deletion, authorize and verify it separately;
   trash alone may retain the slug. Preserve single, archive, form and unrelated
   templates. Block if the retirement or replacement safeguards are unavailable.
5. Apply the approved four-card scaffold through the guarded owner. Read back its
   updated `custom_templates.card[]` and check that no stale registrations remain.
6. Run `wpdev voxel:templates <site> --type <key>` and prove the base `card` row and
   `custom_card` large row both point to the generated large ID.
7. Run the audit again. Completion requires exactly four `present` rows and zero
   label drift, duplicates, stale entries, or missing slots.
8. Run `wpdev elementor:lint <site> --post <id>` for all four returned IDs and inspect
   each with `wpdev elementor:tree`. A created post without config read-back is not done.

If different card content is needed, run `voxel:cards` first to register the templates, then modify the resulting template via this pipeline (Phase 0 to capture, Phase 1-5 to mutate).

### Shared-card substitution checks

- Preserve a consumer's fragment ID on an ordinary native wrapper around the template reference. Template-mode wrappers are transparent tree splices and do not emit their own wrapper attributes; putting the fragment only on the reference loses the target.
- Put explicit selected-record context on the template reference itself, not only its outer wrapper. Verify every distinct title and permalink after substitution: template context boundaries can restore page context and make every card display the host title.
- Inspect the current row-behavior schema before authoring optional metadata gates. When it exposes `query.filters`, use a `scope: render` predicate there rather than an obsolete `behavior.visibility` cell. Test a populated and an empty record; a title-only check misses orphan labels such as Developer.
- Isolate mutually exclusive editorial branches with repeated public fragment names in separate saved templates. Elementor native Save deduplicates `_cssid` across the whole editor document even when server visibility makes the public DOM unique. Prove original fragment inventories again after native Save/reload; normalization and pre-save public checks cannot establish persistence.
- Register isolated body templates under native `custom_templates.single` with stable `unique_key` to enable owning-product preview; setting `voxel_preview_post` alone is ineffective for an unregistered library. Do not register them under `single_post`, which can intercept public routing. Select the product and Save/reload each body plus shell through native UI before cutover; compare post-Save fragments and public FAQ answers, not only stored pre-Save trees.
- Neutralize both a product's `_elementor_edit_mode` and `_wp_page_template` when transferring its presentation to a Voxel managed single. Elementor Full Width can bypass the theme route without builder mode; capture and restore both exact metadata values if acceptance fails.

## Authoring `content_blocks`

`ef-card` is one composite widget. Headings, prose, separators, accordions,
tags, data rows, tag groups, calendars, and tables of contents are **content rows** in
ordered `settings.content_blocks`; they are not separate widgets. Current row kinds:

| `kind` | Use | Core cells to inspect in schema | Verify |
|---|---|---|---|
| `heading` | Semantic heading, text line, or two-line block with inline media (absorbed the former `byline`) | `text`, `subtitle`, `tag`, `style`, `inline_*`; optional row action | Heading level matches page outline; `tag` set explicitly (defaults to `h3`) |
| `rich_text` | Formatted body | `body` | Prose renders, no invented heading widget |
| `separator` | Decorative divider | `separator_spacing`, `separator_color` | Divider has no content/action role |
| `accordion` | Collapsible heading + body | `text`, `tag`, `style`, `body`, `accordion_open` | Summary toggles; appearance comes from the owning card's dynamic styles |
| `tag` | One pill tag | `text`, `icon`, `group`; optional row action | Group name matches a `group` row when grouped; appearance comes from the owning card's dynamic styles |
| `datafield` | Label/value detail row | `datafield_label`, `datafield_value`, `icon`; optional row action | Label and dynamic value both render |
| `group` | Rules for matching pill rows | `group_name`, `group_over_media`, visible/overflow cells | Matching `kind: tag` rows cluster correctly |
| `calendar` | Cal.com embed | `calendar_url`, `layout`, `theme`, `brand_color`, mobile/detail switches | Booking URL and embed load |
| `toc` | Links to page headings | `text`, `toc_scope`, `toc_max_heading` | Scope ID exists; links target rendered headings; appearance comes from the owning card's dynamic styles |

### Three different `tag` meanings

| Surface | Meaning | Allowed/current values |
|---|---|---|
| Card outer `settings.tag` | Card root HTML element | `div`, `section`, `article`, `aside`, `li`, `header` |
| Content-row `value.tag` | Semantic element for `heading` or `accordion` title | `h1`–`h6`, `p`, `span`, `address` |
| Content-row `value.kind: tag` | Pill-tag content component | Uses `text`/`icon`/`group`; it is not an HTML tag selector |

`settings.ts_actions` stays a separate action repeater/footer. Never place it inside
`content_blocks`, and never classify it as a content-block kind. Row-level optional
actions on actionable content rows do not replace the separate footer action strip.

### Representative shapes, not a generated-schema copy

```jsonc
{
  "elType": "ef-card",
  "settings": {
    "tag": { "$$type": "string", "value": "article" },
    "content_blocks": {
      "$$type": "ef-content-block-rows",
      "value": [
        { "$$type": "ef-content-block-row", "value": {
          "kind": { "$$type": "string", "value": "heading" },
          "text": { "$$type": "string", "value": "Card title" },
          "tag": { "$$type": "string", "value": "h3" },
          "style": { "$$type": "string", "value": "" }
        } },
        { "$$type": "ef-content-block-row", "value": {
          "kind": { "$$type": "string", "value": "tag" },
          "text": { "$$type": "string", "value": "Featured" },
          "group": { "$$type": "string", "value": "Status" }
        } },
        { "$$type": "ef-content-block-row", "value": {
          "kind": { "$$type": "string", "value": "group" },
          "group_name": { "$$type": "string", "value": "Status" },
          "group_over_media": { "$$type": "boolean", "value": false }
        } }
      ]
    },
    "ts_actions": { "$$type": "ef-action-rows", "value": [] }
  },
  "elements": []
}
```

Envelope names and injected row cells are volatile. Before authoring, query the target
site instead of copying this sketch:

```bash
wpdev elementor:schema <site> ef-card --prop content_blocks
wpdev elementor:schema <site> ef-card --prop ts_actions
```

Then run `wpdev elementor:lint <site> --post <id>` and inspect every kind on the
rendered card. Committed authority is
`schemas/parts/rows/content-block-row.schema.json` plus `schemas/widgets/card.schema.json`;
the generated atomic envelope catalog explains runtime-injected row cells.
