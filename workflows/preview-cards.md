# Preview Cards Workflow

Create a complete Voxel CPT card family through one SSOT split:

- `wpdev voxel:cards` owns generated EF envelopes, template posts, Voxel registration,
  duplicate/stale cleanup, Elementor save/CSS, and large-as-main assignment.
- The LLM owns semantic composition after scaffold: field selection, content density,
  media and alt bindings, actions, visibility, language, and site focus.

Never expand `card-bindings.ts` into a site-content policy engine. Command output is a
valid transport scaffold, not the final editorial card design. A strip-only edit on
an existing card uses [card actions](card-actions.md); card-family design consumes its
payload contract without a second tree write. A donor replacement uses [site port](site-port.md)
when the required output is the donor composition adapted to the target, rather than a
new native sized family.

## Phase 1 — Inventory

**Entry:** site and CPT key known.

1. Read `references/core/rules.md`, `references/core/criteria.md`, and
   `references/ef/card-scaffolding.md`.
2. Discover the [native readers](../references/core/command-surface.md#wpdev-mcp-vs-cli)
   for field definitions, sample values, assigned templates and card audit. Scope
   the evidence to this CPT; `voxel:cards --audit` names the audit operation.
3. Classify fields by card use: identity, summary, logo, cover, taxonomy/status pills,
   location, relation/count, trust proof, contact/action destination, and fallback.

**Exit:** field-to-card matrix names every chosen binding and why it belongs.

## Phase 2 — Push Canonical Templates

**Entry:** inventory complete and destructive replacement explicitly approved when needed.

1. For replacement, use the [clean replacement gate](../references/ef/card-scaffolding.md#clean-replacement-protocol).
   A new one-CPT family does not authorize deleting existing cards.
2. Discover the canonical scaffold owner for the exact CPT and four sizes. The
   CLI identifies this operation (`voxel:cards --type <key> --sizes small,medium,large,link`),
   not proof of a guarded transport. Require reviewed scope, assignment preimages,
   recovery and save effects; block if the owner or approved exception cannot supply them.
3. Read back the assigned IDs: large as base `card`, all four as `custom_card`.

**Exit:** four normalized scaffold posts exist and Voxel config points main to large.

## Phase 3 — LLM Card Blueprints

**Entry:** canonical IDs and field matrix available.

Design each preview-card size independently:

1. `small`: identity, logo when real, concise differentiator, one primary destination.
2. `medium`: small content plus one useful metadata cluster (a heading row with a `subtitle`) and compact actions.
3. `large`: strongest real cover, logo, identity, richer summary, useful taxonomy/trust
   rows, and complete actions. This is always main.
4. `link`: accessible inline identity and destination; no decorative noise.

Every used dynamic image requires a semantic dynamic alt binding from its owning image
field when available; title is fallback only. Every card needs an accessible permalink
path. Add other actions only when a real field or Voxel-native destination supports them.
Never invent phone, email, URL, relation, taxonomy, or image data.

Preview cards never use `kind: rich_text`. Secondary copy uses `kind: heading` with
`tag: span`. Small and medium bind `@post(hook)` only when the CPT defines a hook field,
else the native `@post(excerpt)` property; large always binds `@post(excerpt)`. Link has
no secondary copy: one linked `heading`/`span` title with an icon only.

Before mutation, confirm every dynamic tag resolves on a live sample via `wpdev voxel:data`.
A field-scoped tag on a CPT without that field renders empty and must be replaced by the
native property or omitted, never left blank.

**Exit:** four blueprints specify content rows, media/logo bindings, alt bindings,
actions, visibility gates, and fallbacks.

## Phase 4 — LLM Mutation

**Entry:** blueprints approved by evidence.

1. Export each scaffold with `wpdev elementor:export`.
2. Mutate through generated widget schema shapes only. Preserve canonical atomic base props.
3. Normalize and validate each candidate offline, then use the [guarded document owner](../references/core/command-surface.md#write--verify).
   Verify editor save and CSS effects separately; do not substitute an unguarded import.
4. Do not alter Voxel registration IDs during content mutation.

**Exit:** all four stored cards match their field-aware blueprints.

## Phase 5 — Verification Gate and Convergence Proof

**Entry:** mutations written.

1. `wpdev elementor:codegen --check` passes.
2. `wpdev elementor:codegen:verify <site> --widget ef-card` passes.
3. EF migrator reports target version with zero pending steps.
4. Normalize-export comparison is idempotent for all four cards.
5. Elementor lint passes with zero findings for every ID.
6. `wpdev voxel:templates` proves large is base/main and all four custom registrations exist.
7. `wpdev voxel:cards --audit` reports four present and zero drift/duplicate/stale/missing.
8. Browser verification covers populated and sparse sample records, desktop/mobile,
   media alts, actions, tag leakage, console/page errors, and screenshots.

**Exit:** command and LLM stages converge on one schema-valid, registered, rendered card family.
