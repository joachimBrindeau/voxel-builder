# EF Actions Reference

Resolve the action host from the actual typed document. For native EF card buttons start at `settings.content_blocks.value`, descending into `children.value`. Inspect the row's `type` and `action_payload`, not a guessed `ts_actions` path. Treat classic Voxel rows and prefixed widget controls as separate shapes. Check `includes/catalogs/action-types.php` for per-type metadata and `includes/actions/resolver.php` for what the runtime consumes.

For exact prop envelopes, read the committed SSOT first, fall back to live introspection:

```bash
# Offline SSOT (preferred, CI-gated against drift)
jq '.widgets[] | select(.name=="ef-card") | .props.content_blocks, .rows."content-block-row".props.action_payload.control' \
  cli/src/generated/widget-schemas.json

# Live fallback
./wpdev elementor:schema <site> ef-card --prop content_blocks
```

## Stored action repair

1. Match the document and owning card in the published export, a fresh Elementor model and the public DOM. In the editor inspect `elementor.getContainer('<node>').settings.get('content_blocks').value` and the preview iframe. Resolve the requested `_rid` recursively. If the stored row and model agree, inspect the matched CSS before diagnosing an override: sibling Dynamic actions in a footer can intentionally render filled then transparent. Preserve that hierarchy during icon and data cleanup.
2. For each `ef-action-payload`, resolve the selector through the host control’s `typeKey` (including `banner_action_type` and `floating_action_type`). Compare each stored key with `control.fields[].types` for a known literal selector. Skip unresolved dynamic selectors and unrelated payloads such as form-field `payload`. Treat an incompatible key as a review candidate, not an automatic deletion: hidden values can be retained intentionally and the resolver may still consume feedback overrides.
3. For an authorized repair, preserve the selected action's typed destination and context. Remove a copied `link` from an `open_modal` payload without touching `modal_id` or a sibling `action_link`. Preserve meaningful share confirmation text in `toast_message` when converting confirmed stale feedback and no authored toast exists. Keep native empty versus absent semantics. For copied rows, check [repeater identity scope](../core/elementor-card-row-mutations.md#selected-row-propagation). Require an exact full-tree diff before applying.
4. Exercise each action independently on desktop and phone. Check the settled destination URL and heading for links; for modal actions verify the specific open dialog and close it with Escape. Reload the clean consumer between flows when an embedded dialog can keep navigation pending. Verify both visible glyphs and behavior after reopening Elementor.

## Action type catalog

The action-type catalog below is generated from `cli/src/generated/ef-catalogs.json` (extracted from `EF_ACTION_*` constants + `ef_action_types()` in `action-types.php`). `Required fields` come from `ef_action_field_specs()`. The per-action behavioural notes (Voxel-runtime caveats, URL wrapping, etc.) live in the prose sections below — only the enumerative catalog is generated.

<!-- AUTO-GENERATED:actions START — edit schemas, run `wpdev elementor:docs:gen`, do not hand-edit -->

53 action types from `ef_action_types()` (see `includes/catalogs/action-types.php`).

Action types are shared by default; entries with a host restriction list the only supported hosts below.

| Action ID | Label | Hosts | Required fields |
|---|---|---|---|
| `''` (None) | None | all action hosts | — |
| `access_markdown` | Access Markdown | all action hosts | — |
| `action_follow` | Follow post author | all action hosts | `icon_active`, `label_active`, `tooltip_active` |
| `action_follow_post` | Follow post | all action hosts | `icon_active`, `label_active`, `tooltip_active` |
| `action_gcal` | Add to Google Calendar | all action hosts | `cal_start_date`, `cal_end_date`, `cal_title`, `cal_desc`, `cal_location` |
| `action_ical` | Add to iCalendar | all action hosts | `cal_url` |
| `action_link` | Link | all action hosts | `link` |
| `action_login` | Log in | all action hosts | — |
| `action_logout` | Log out | all action hosts | — |
| `action_register` | Register | all action hosts | — |
| `action_save` | Save post to collection | all action hosts | `icon_active`, `label_active`, `tooltip_active` |
| `add_to_cart` | Add to cart | all action hosts | — |
| `ask_chatgpt` | Summarize with ChatGPT | all action hosts | `llm_prompt` |
| `ask_claude` | Summarize with Claude | all action hosts | `llm_prompt` |
| `ask_copilot` | Summarize with Copilot | all action hosts | `llm_prompt` |
| `ask_google_ai` | Summarize with Google AI Mode | all action hosts | `llm_prompt` |
| `ask_mistral` | Summarize with Mistral | all action hosts | `llm_prompt` |
| `ask_perplexity` | Summarize with Perplexity | all action hosts | `llm_prompt` |
| `back_to_top` | Back to top | all action hosts | — |
| `call` | Phone call | all action hosts | `phone` |
| `claim_post` | Claim post | all action hosts | — |
| `copy_to_clipboard` | Copy to clipboard | all action hosts | `copy_value`, `copy_event`, `icon_active`, `label_active`, `tooltip_active`, `toast_message` |
| `delete_post` | Delete post | all action hosts | — |
| `direct_message` | Message post | all action hosts | — |
| `direct_message_user` | Message post author | all action hosts | — |
| `edit_post` | Edit post | all action hosts | — |
| `get_directions` | Get directions | all action hosts | `address` |
| `go_back` | Go back | all action hosts | — |
| `go_to_next` | Go to next | all action hosts | — |
| `go_to_previous` | Go to previous | all action hosts | — |
| `open_flyout` | Open flyout | all action hosts | `flyout_template` |
| `open_menu` | Open menu | all action hosts | `menu_entries` |
| `open_modal` | Open modal | all action hosts | `modal_id`, `modal_context_id`, `modal_chat_target` |
| `open_vx_cart` | Open cart | all action hosts | — |
| `open_vx_inbox` | Open inbox | all action hosts | — |
| `open_vx_notifications` | Open notifications | all action hosts | — |
| `open_vx_user_menu` | Open user menu | all action hosts | `menu` |
| `promote_post` | Promote post | all action hosts | — |
| `publish_post` | Publish post | all action hosts | — |
| `relist_post` | Relist post | all action hosts | — |
| `scroll_to_section` | Scroll to section | all action hosts | `scroll_to` |
| `select` | Select | `ef-card` | — |
| `select_addition` | Select add-on | all action hosts | `addition_id`, `icon_active`, `label_active`, `tooltip_active` |
| `send_email` | Email | all action hosts | `email` |
| `set_field_value` | Set field value | all action hosts | `field_post_id`, `field_key`, `field_mode`, `field_values` |
| `share_post` | Share post | all action hosts | `toast_message` |
| `show_post_on_map` | Show on map | all action hosts | — |
| `switch_listing_plan` | Switch listing plan | all action hosts | — |
| `unpublish_post` | Unpublish post | all action hosts | — |
| `upgrade_listing_plan` | Upgrade listing plan | all action hosts | — |
| `view_post_stats` | View post stats | all action hosts | — |
| `vote_downvote` | Downvote | all action hosts | `vote_field_key` |
| `vote_upvote` | Upvote | all action hosts | `vote_field_key` |

<!-- AUTO-GENERATED:actions END -->

**Runtime ownership:** Check the selected action’s `handler`, `runtime`, `feedback` and availability in `ef_action_types()` before diagnosing an inert button. A Voxel profile alone does not establish that Voxel owns the click handler.

**Crossing into Voxel's renderer — translate value shapes, don't just forward them.**
Native rows (`handler => ['native_voxel', …]`) leave EF's render path entirely:
`Native_Voxel_Renderer` rebuilds a `ts_*` payload and fires
`voxel/advanced-list/action:<action>`, so Voxel's own templates draw the markup. EF and
Voxel agree on most cell shapes, which makes the ones that *disagree* easy to miss —
they fail silently inside Voxel's template rather than erroring in EF.

Known divergence — **SVG icons**: EF stores an SVG icon as a bare attachment id
(`['value' => '123', 'library' => 'svg']`) and resolves it through
`wp_get_attachment_image_src()`. Voxel's `get_icon_markup()` instead guards on
`$icon['value']['url']` and only builds that `['id' => int, 'url' => string]` pair when
it parses an `svg:123` *string* — an array argument is forwarded untouched. Handing EF's
array straight over skips the guard, reaches `Icons_Manager::render_icon()` with an
unresolvable value, and renders nothing. Font-library icons (`ms`, `eff`, `las`) and
string icons agree on both sides, so the bug shows only for SVG icons on native rows —
the same icon renders correctly on a non-native row.

When adding or changing a cell that reaches a native row, diff EF's stored shape against
what the consuming Voxel function actually dereferences, and convert at the boundary
(`Native_Voxel_Renderer::to_voxel_icon()` is the pattern). Verify by asserting on the
dispatched `ts_*` payload, not on EF's stored value — a unit test that only checks EF's
side cannot see this class of defect.

## Render-attribute keys must be unique per emitted element

Elementor's `add_render_attribute()` **merges** into an existing key rather than replacing
it (`Controls_Stack::add_render_attribute()` → `array_merge`), and render-attribute state
lives on the **widget**, which a post loop reuses for every card it renders. Any attr key
derived from a per-render counter therefore restarts at `0` on the second card and merges
into the first card's values:

```
card 1 → href="/a" class="ef-buttons-item ef-action--primary"
card 2 → href="/a /b" class="… ef-action--primary ef-buttons-item ef-action--secondary"
```

Symptoms are easy to misread because the markup *looks* populated in devtools: the URL is
visibly present but **unclickable** (it contains a space, so the browser can't navigate
it), and buttons/pills render **unstyled** because conflicting action presentation classes
both match the `:is(.ef-buttons-item,.ef-card-action).ef-action--{name}` rules
emitted by `tokens/runtime.php`. The **first** card on a page always renders correctly —
breakage grows with position in the loop, which is the diagnostic tell. Nothing in the PHP
errors, so unit tests and the quality gate stay green.

Always mint keys through `ef_unique_attr_key( $base )` (`includes/render/links.php`) rather
than passing a bare or per-instance-counter key to `ef_build_attributes()`. Keys are
internal registry handles only — nothing depends on their numbering — so a monotonic
per-request suffix is free and makes the collision structurally impossible. This applies to
every element rendered more than once per page: action rows, card buttons, card tag
actions, media links, and wrapper roots.

When testing this class of defect, assert against a stub that reproduces Elementor's
`array_merge` semantics; a stub that overwrites will pass while the real renderer is broken.

---

## Action row sub-field shape

Use the following as a vocabulary guide for older rows, not a storage template. For current native actions read the host's generated control and the typed export: action-specific cells belong under `action_payload.value`, not alongside `type`. Determine applicability and defaults from the selected host, not from the length of the catalog.

| Cell | Type | Default | Used when `type=` |
|---|---|---|---|
| `type` | host-specific enum | check host | drives dispatch |
| `label` | string | `''` | any |
| `icon` | string | `''` | any |
| `tooltip` | string | `''` | any — non-empty emits `data-tooltip` + `aria-label` |
| `link` | Link primitive (`{url, is_external, nofollow}`) | — | `action_link` |
| `address` | string | `''` | `get_directions` |
| `phone` | string | `''` | `call` |
| `email` | string | `''` | `send_email` |
| `modal_id` | string | `''` | `open_modal` |
| `scroll_to` | string | `''` | `scroll_to_section` |
| `cart_text` | string | `''` | `add_to_cart` |
| `cal_start_date` | string | `''` | `action_gcal`, `action_ical` |
| `cal_end_date` | string | `''` | `action_gcal`, `action_ical` |
| `cal_title` | string | `''` | `action_gcal`, `action_ical` |
| `cal_desc` | string | `''` | `action_gcal`, `action_ical` |
| `cal_location` | string | `''` | `action_gcal`, `action_ical` |
| `cal_url` | string | `''` | `action_ical` |

Plus the inherited loop-envelope cells from `EF_Loopable_Row_Prop_Type` (`_voxel_loop`, `_voxel_loop_limit`, `_voxel_loop_offset`, `_ef_loop_sort`, `_visibility`) — same as `tag-row` / `heading-row` (see [`widgets.md`](widgets.md)).

## Common patterns by use case

| Use case | `type` | Required cells |
|---|---|---|
| Whole-card-clickable to permalink | `action_link` | `link.destination` = vx envelope wrapping `@post(permalink)` |
| Phone call | `call` | `phone` = `@post(<phone_field_key>)` or static |
| Email | `send_email` | `email` = `@post(<email_field_key>)` or static |
| Get directions | `get_directions` | `address` = `@post(location.address)` — always opens new tab |
| Show on map | `show_post_on_map` | none — page must contain a `ts-map` widget |
| Open modal | `open_modal` | Use the stored picker target, e.g. `tpl:<template-id>`; verify the resolved dialog ID separately |
| Scroll to section | `scroll_to_section` | `scroll_to` = element id (`#` optional) |
| Share post | `share_post` | Optional `toast_message` for clipboard fallback; preserve the target URL |
| Add to cart | `add_to_cart` | optional `cart_text` (label override); requires Voxel commerce |
| Save / Follow post / Follow author | `action_save` / `action_follow_post` / `action_follow` | none — Voxel-runtime, logged-in user |
| Edit / Delete / Publish / Unpublish post | `edit_post` / `delete_post` / `publish_post` / `unpublish_post` | none — Voxel gates by capability |
| Promote / View stats | `promote_post` / `view_post_stats` | none — Voxel commerce/analytics gated |
| Calendar export (Google) | `action_gcal` | `cal_start_date`, `cal_end_date`, `cal_title` (+ optional `cal_desc`, `cal_location`) |
| Calendar export (iCal) | `action_ical` | `cal_url` (or the same `cal_*` group when composing the `.ics` server-side) |
| Back to top / Go back | `back_to_top` / `go_back` | none |
| Select add-on | `select_addition` | none — Voxel commerce add-on flow |
| Open VX inbox / notifications / cart / user-menu | `open_vx_inbox` / `open_vx_notifications` / `open_vx_cart` / `open_vx_user_menu` | none — requires a Voxel user-bar widget on the page |

## Voxel-runtime dependencies

Use this table to identify the consumer to exercise. Verify the actual rendered target and handler, not just the presence of a button.

| Action | Voxel piece required |
|---|---|
| `show_post_on_map` | A `ts-map` widget rendered on the same page. |
| `add_to_cart`, `select_addition`, `promote_post` | Voxel commerce module active. |
| `action_save`, `action_follow`, `action_follow_post` | Voxel auth + collections runtime; user logged in. |
| `edit_post`, `delete_post`, `publish_post`, `unpublish_post` | Voxel post-state runtime + post-author capability. |
| `view_post_stats` | Voxel stats panel (`ts-post-stats` template). |
| `share_post` | EF `assets/js/frontend/action-share.js` handles `data-ef-share` via native sharing or clipboard fallback. |
| `back_to_top`, `go_back` | None beyond Voxel frontend JS bootstrap. |
| `open_vx_inbox`, `open_vx_notifications`, `open_vx_cart`, `open_vx_user_menu` | A Voxel **user-bar widget** rendered on the same page (registers the popup targets). Action emits `data-ef-vx-popup="<slot>"`; `assets/js/vx-popup.js` dispatches to the user-bar's existing popup. |

For native Voxel actions, test with the required record, user capabilities and mounted runtime. Distinguish intentional unavailability from a broken handler.

## Native action tooltip ownership

- Inspect live claimable-post markup first. Voxel claim can consume tooltip text for `aria-label` without emitting `data-tooltip`; EF strips the advanced-list wrapper that owned the tooltip. Use `includes/actions/native-voxel-renderer.php` to decorate the actual interactive root with the normalized payload and enqueue the shared `ef-tooltip` runtime. Keep empty/flyout-suppressed tooltips absent; do not edit vendor markup.
- Standalone text rows use the existing `tooltip` modifier; keep the field gated by `tooltip` **or** `action` so persisted action-only rows work. In tooltip-only mode, ignore hidden action/disabled values and retain a focusable explanatory trigger. Align RowBuilder gate tests and real disclosure fixtures. Browser rows with actions must use `action_payload` (`ef-action-payload`), not `payload`; otherwise tooltip-only checks can pass without hydrating a real action.
- Test real hover and focus-visible for pills and buttons on an unverified published post with claim plans enabled, without submitting a claim. Authored disabled claims bypass native rendering and must be focusable with an explanation and no navigation. Park the pointer away from `(0, 0)` so the WordPress admin bar cannot intercept. Purge if the public markup is stale despite reload. Isolate real WordPress HTML Tag Processor tests with their decoder, token map and named-character-reference dependencies, so helper mocks or fallback behavior do not leak across tests.

## Self-exclusion in relation loops/feeds (#18 — by construction)

Whenever a loop or `ts-post-feed` iterates a relation that can include the current post (related-CPT feeds, same-taxonomy feeds, sibling relations), the planner MUST inject an exclusion of the current post id into the query at compose time (the feed's exclude / `post__not_in` setting, or a `_vx_loop` filter). This makes the relation-loop-self regression — a post silently listing itself in its own related feed — **structurally impossible**, not merely something the `relation-loop-self` criterion catches after the fact. The criterion stays as the falsifier; construct-time exclusion is the primary defense.

## Loopable action-rows (contact-method repeaters, taxonomy sub-fields, Voxel taxonomies)

`Action_Row` extends `Loopable_Row` (`ef-parts.md` §Actions §Loop expansion). Each row carries its own `_vx_loop` / `_vx_visibility` / `_ef_loop_transform` cells via the base-class auto-merge, expanded by `Base::expand_rows($settings, 'ts_actions', new Action_Row_Definition())` at render time. The same placement rule applies to other composite row surfaces such as `ef-card.content_blocks`: if only one row is meant to repeat, put `_vx_loop` on that row's `value`, not on the host widget.

**SSOT incompleteness gap (read this before reading the SSOT).** The committed artifact `cli/src/generated/widget-schemas.json` lists each widget's own declared props, but **does NOT include auto-merged base-class props from `Loopable_Row`** (`_vx_loop`, `_vx_visibility`, `_ef_loop_transform`). A bare `jq '.widgets[] | select(.name=="ef-card") | .rows."action-row".props | keys'` returns 18 props — none of which are the loop / visibility cells. Those cells ARE valid on every action-row; the schema artifact just doesn't expose them. To verify a row supports loop / visibility, check `ef-parts.md` §<Part_Name> §Loop expansion (the per-part contract) OR the PHP class declaration of the row's definition object. Treating the SSOT as a closed list for row-level props produces false-negative "phantom prop" findings from the `ssot-integrity` criterion — the criterion MUST cross-reference `ef-parts.md` before flagging row-level `_vx_loop` / `_vx_visibility` / `_ef_loop_transform`.

**Pattern A — row-level loop over a repeater (production-proven for contact-method repeaters):**

```
ts_actions:
  - { type: "call",       phone: "@tags()@post(<repeater>.<value_field>)@endtags()",  label: "@tags()@post(<repeater>.<value_field>)@endtags()",
      _vx_loop: "@post(<repeater>)",
      _vx_visibility: { behavior: show, rules: [[
        { type: "dtag", tag: "@post(<repeater>.<type_field>)", compare: "contains", arguments: ["phone"] }
      ]]} }
  - { type: "send_email", email: "@tags()@post(<repeater>.<value_field>)@endtags()",  label: "@tags()@post(<repeater>.<value_field>)@endtags()",
      _vx_loop: "@post(<repeater>)",
      _vx_visibility: { behavior: show, rules: [[
        { type: "dtag", tag: "@post(<repeater>.<type_field>)", compare: "contains", arguments: ["email"] }
      ]]} }
  # one row per sub-type — e.g. linkedin / facebook / twitter / instagram / website
```

**Canonical stored envelope (golden — never re-derive from PHP source).** The Pattern-A shorthand above maps to these exact `$$type` envelopes in `_elementor_data`. This JSON **is** the contract — copy it verbatim and swap the leaf expressions. (Earlier revisions credited an `EF\Envelope::vx_loop()` / `::vx_visibility()` / `::vx_rule_dtag()` factory in `includes/envelope-builder.php`. No such class, methods, or file exist on `origin/main`; calling them fatals. Build the envelope literally.)

```json
{
  "_vx_loop": {
    "$$type": "vx-loop",
    "value": {
      "tag":    { "$$type": "string", "value": "@post(<repeater>)" },
      "limit":  null,
      "offset": null
    }
  },
  "_vx_visibility": {
    "$$type": "vx-visibility",
    "value": {
      "behavior": "show",
      "rules": [
        [ { "type": "dtag", "tag": "@post(<repeater>.<type_field>)", "compare": "contains", "arguments": ["phone"] } ]
      ]
    }
  }
}
```

`rules` is an **array of arrays** — outer = OR groups, inner = AND conditions. `limit`/`offset` are `null` (no cap) or a `{$$type:"number", value:N}` envelope. When no on-site template yet uses `_vx_loop` (first relation-loop deployment — there was no golden node to dump during a relation-field migration on a data-rich CPT), this block IS the golden source; do not read `loop-resolver.php` / `envelope-builder.php` to re-derive it. In mutator scripts, build these envelopes literally from the golden JSON above; there is no `EF\Envelope` factory on `origin/main`.

**Why `contains`, not `is_equal_to`** — `<repeater>.<type_field>` is a **taxonomy / multiselect** sub-field. Its value is `["phone"]` (array), not `"phone"` (string). `is_equal_to "phone"` evaluates false because `["phone"] != "phone"`. `contains "phone"` evaluates true. This applies to ANY repeater sub-field of type taxonomy / multiselect / post-relation: ALWAYS use `contains` for the dtag comparator. The matching pitfall is documented in `voxel-field-types.md:689` for the field-level `conditions` registry (`taxonomy:contains`); the same rule applies at runtime via the dtag comparator. The data-wiring criterion checks for `is_equal_to` on a sub-field whose §2a Field Inventory class is taxonomy / multiselect / post-relation and emits severity `C`.

**Pattern B — splice `ts-advanced-list` (Voxel-runtime alternative):**

Voxel's `ts-advanced-list` widget iterates a repeater natively with per-sub-type sub-templates (each sub-type gets its own `<a>` markup). For any contact-method repeater where every sub-type needs a distinct link shape (`tel:` / `mailto:` / `https://`) — splicing a known-good `ts-advanced-list` instance is simpler than Pattern A. Read it from production via `wpdev elementor:dump <site> ts-advanced-list --post <prod_post_id> --json` and re-embed the entire node (id + every setting) verbatim, then strip plugin pollution (`eael_*`, `jet_*`, `__globals__`, `_voxel_dynamic_attrs`) before re-emitting. Both patterns are valid; pick A when you want EF V4 design-system styling through atomic dynamic styles, B when you want zero-config parity with the legacy Voxel UI.

**Visibility-rule fragility on structured-array fields (work-hours, location, repeaters):**

`dtag is_not_empty` on `@post(<key>)` for a **work-hours**, **location**, **repeater**, **product**, or other structured-array field DOES NOT reliably evaluate true even when postmeta contains array data. The dtag comparator's `is_not_empty` was designed for scalar strings; structured-array fields encode emptiness internally (a work-hours field with `status: closed` for every day is "non-empty as a value" but "empty as a schedule"). When you need to gate a section on whether the structured field has meaningful data:

- **Preferred**: let the `ts-*` widget handle emptiness internally (e.g. `ts-work-hours` renders "Closed" labels when the schedule is all-closed; no outer vis-gate needed).
- **Alternative**: gate on a scalar sub-key — e.g. `@post(schedule.0.status) is_not_empty` for the first group, OR `@post(<repeater>.0.<value_field>) is_not_empty` for the first repeater row.
- **Forbidden**: `@post(<structured-field>) is_not_empty` as a section-level gate — it produces silent rendering bugs that lint can't see.

The `hierarchy` criterion surfaces structured-field `is_not_empty` rules as severity `I` with a "fragile vis-gate — prefer widget-internal handling or scalar sub-key gate" finding.

**Phase 6 browser verification is the only catcher for these classes.** Action-row loop + visibility bugs (wrong comparator, missing loop, fragile vis-gate) ALL pass `wpdev elementor:lint` because the prop names are valid; the bug is semantic, not schema-level. [`rules.md`](../core/rules.md) Rule 7 is the gate.

## `actions_embedded` (ef-card only)

`ef-card` carries a sibling string prop `actions_embedded` that switches the actions strip layout. Enum (from the SSOT — `wpdev elementor:schema <site> ef-card --prop actions_embedded`):

| Value | Label | Meaning |
|---|---|---|
| `''` | Default | Inherit — card resolves to `yes` unless the card is a ghost-with-body, in which case `no`. |
| `'yes'` | Embedded footer strip | Chip-style buttons sharing the card footer (`.ef-card-footer`). |
| `'no'` | Stacked buttons | One button per row, full-width (`.ef-card-actions.ef-buttons`). |

`ef-navbar`'s `cta_ts_actions` does not expose `actions_embedded` — the navbar Actions part is constructed with `embedded=true` and always renders as buttons.

## See also

- [`widgets.md`](widgets.md) — `tags` repeater on `ef-card` (same loop-envelope inheritance pattern as `ts_actions`).
- [`ef-widgets.md`](ef-widgets.md) §ef-card — full `ef-card` prop surface including `actions_embedded` and the `cta_*` action-slot props on `ef-navbar`.
- [`ef-parts.md`](ef-parts.md) §Actions / §Action_Slot — Part-level contracts (`Actions::repeater_control()`, `Action_Slot::props()`, `to_link()`, `to_render_item()`) and the §action-row generated cell table.
- [`rules.md`](../core/rules.md) — Rule 1 (SSOT-first), Rule 5 (static vs dynamic per render context).

