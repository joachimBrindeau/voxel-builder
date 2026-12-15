# Elementor Existing-Data Mutation Tools


> Migrating a page OFF legacy Elementor V3 (containers + `heading`/`text-editor`/`button`/`counter`/`nested-accordion`) onto EF V4 atomics is its own workflow — see [`migrate.md`](../../workflows/migrate.md) for the Iron Law (drop structure/styling aggressively, preserve data verbatim), the `migrate:main`/`migrate:containers` structural pass, and the parallel fan-out consolidation. That per-section consolidation fan-out follows the same dispatch shape as Phase 3 build — **a Workflow `parallel()` step when opted into multi-agent orchestration (with per-section isolation if writing files), inline single-message dispatch otherwise** — per [`parallel-dispatch.md`](./parallel-dispatch.md) §Fan-out → Workflow expression map. The notes below cover smaller in-place edits.

Same pipeline, with one extra Phase 0:

## Capture current state

**Phase 0 — Capture current state.**
```bash
wpdev elementor:dump <site> all --post <id> --json > /tmp/before-<id>.json
wpdev elementor:tree <site> <id> > /tmp/before-tree-<id>.txt
```

For automation, distinguish the export transports before parsing. The CLI
`wpdev elementor:export <site> <id>` prints a receipt containing the saved JSON path;
read that file rather than treating stdout as JSON. The MCP `elementor_export`
response contains metadata and a `data` node array. For large documents, save each
complete response directly to a private scratch file before parsing, for example
`mcporter call wpdev.elementor_export site=<site> postId=<id> --output json` with
stdout redirected to the file. Verify the returned `postId` and extract `data`;
reject error envelopes or incomplete JSON before deriving any candidate. Use
`get_page_structure` for ownership or staged-state inspection, not as the typed
preimage: its plain settings can expand inherited defaults and project nested cells.
Assert an array before traversing it, and inspect
EF node `elType` as well as legacy `widgetType` so atomic widgets are not silently
omitted from inventories. Treat corpus-wide `elementor:dump` output as discovery,
not an import tree: it can be flattened and its `--json` stdout can contain a warning
before the JSON payload. Prefer full structured owner exports for candidates. Save
before, candidate, immediate-readback and final-readback exports to distinct paths;
reusing an export filename destroys the preimage needed to explain later drift.

If a custom embed is now only an empty HTML shell, look up the parent document's native WordPress revisions and export the relevant revision IDs read-only. Match the exact node ID and row `_rid` to recover the original player URL; corroborate against another revision or the native core body if available. Build the change from the current published tree, never from the historical tree, and do not restore or publish a revision just to recover the URL.

Before constructing or adapting nodes, resolve each widget by name in the current
`cli/src/generated/widget-schemas.json`. Read its `props`, `rows`, enum values, and
repeater `rowPart` together, and compute catalogue counts from those entries. Treat
older planning tables and saved examples as illustrative: retired heading/media row
kinds or obsolete claims about wrapper registration must yield to the generated
schema. Validate the candidate with `wpdev elementor:validate --file <candidate.json>`
before import; recognizing a widget name alone does not validate its row shapes.
Check nested row keys against their owning rowPart as well as running the validator;
a clean command result alone does not prove every nested key is supported.
Derive Expected DOM selectors and executable browser probes from the renderer's exact
class contract, not capability shorthand: native contained media emits
`ef-media-frame--fit-contain`, not a standalone `fit-contain`. Exercise positive and
negative controls before trusting a compound assertion; a cover baseline returning
false cannot prove its class test can ever return true. Invoke method-level controls
at the actual resolved-input boundary (for example, Media receives a scalar
`media_type`), and label those controls separately from rendered browser acceptance. For search
rows, distinguish authored placeholder/source/archive cells from renderer-derived
accessible labels. Confirm both schema and renderer before adding a guessed label prop.
If a leaf exposes an unsupported, unused key, remove only that key from the authoritative
blueprint and dispatch input, reconcile the plan, and revalidate that leaf; preserve its
passing siblings. Update the generator too when it remains a runnable source, so rerunning
it cannot resurrect the rejected property.

For a shared action cutover, inventory the registered document types and relevant statuses on each target environment, including shared templates: a page-only inventory or WordPress `post_type=any` can miss rendered owners. Match the old action type and exact destination or template reference, not its translated label. Freeze each document/node/row ID and reconcile the inventory with representative public consumers. Replace the typed discriminator and kind-specific payload together against the current row schema. Preserve row IDs, enabled state, labels, order, styles and shared destination templates unless separately in scope. Require a full typed-tree diff limited to the approved action cells before applying through the guarded document owner, then follow [browser action verification](../verification/browser-navigation.md#navigation-and-conversion-defect-triage).

Then proceed through Phases 1-5. The captured before-state is the rollback target.

Elementor MCP's plain composition compiler can silently drop EF compound `action_payload` cells even if dry-run succeeds without warnings: assert the persisted typed link and real anchor before publishing. When the draft's native editor is available, set only the missing destination with the EF action control and save the draft through the UI; wait for owner readback instead of assuming the immediate click persisted. Verify the destination, exact node order, and any normalizer-added row IDs/landmark ID before rerunning strict validation and signed-preview browser checks. Do not retry the whole composition append or patch post meta to compensate.

For a standalone Card video, preserve the original `_rid` and exact provider URL in the native source envelope. Set `kind: media`, `media_type: video` and `media_video_url`; encode `media_position` as an `ef-responsive-string` with a typed desktop value such as `top-main` for a player above the body. Follow the [placement policy](../../SKILL.md#card-media-placement) and omit unrelated optional settings. In the public browser, handle consent, scroll the target iframe into view, and wait for its `src` to match the actual provider URL. Use Playwright `page.frameLocator()` scoped to that card to click the provider's Play control, then require the frame's `<video>` to be unpaused with advancing `currentTime`. A visible iframe, HTTP 200, or preload traffic alone does not establish playback.

For tags printed in a heading, inspect `heading.textContent`, `heading.innerHTML` and the suspected child element: `<strong>` in the text, `&lt;strong&gt;` in the HTML and no `strong` child means literal copy, not bold formatting. Trace the nearest `[data-id]` and `[data-elementor-id]` to `get-page-structure` with `include_content=true`; match the row by `_rid` and determine whether its value is static or record-bound. For a static label, change only that value in the authorized template, preserving the heading level and adjacent dynamic rows. After publication, reload the reported URL without cache-busting. If the stored tree matches the candidate but the public heading is stale, check the response cache headers; for a confirmed production cache hit, run the authorized `./wpdev purge <site> --remote` and reopen the same URL rather than writing the template again. Check the exact heading text, unchanged adjacent content and generated table-of-contents label. Resolve the link’s fragment to the actual heading; to claim the link scrolls there, activate the visible link and verify the heading enters the viewport after scrolling settles. A matching `:target` proves identity, not scroll position.

For an ordinary ampersand printed as literal `&amp;` in a native plain text row, compare stored text, DOM textContent and innerHTML before choosing the owner. When storage is preencoded and the literal renderer correctly emits `&amp;amp;`, correct only the authored cell to the ordinary `&`; retain its plain semantic tag and envelope. Do not convert the row to rich text or globally decode the renderer. Prove the one-cell inverse full-tree delta, then verify exact public text and desktop/mobile paint separately.

For literal corrections to existing rich core `post_content`, preserve the exact markup preimage and compare byte-for-byte after writing. Prefer the sanctioned `voxel:set-field` explicit `post_content` core key over the normalized `description` alias, but verify its stored result: explicit core routing still runs WordPress save hooks and is not a byte-preservation guarantee. Read back immediately even when the command reports success; stop on a mismatch and diagnose the write boundary before retrying. Never accept normalized-candidate success as proof that the original body structure survived.

**Mandatory gate — Behavior Contract + DOM-text baseline.** Before mutating existing data, the command-host authors a Behavior Contract triple (what must not change / allowed structural delta / forbidden semantic delta) and captures a DOM-text baseline of the affected widgets' data-bound props, per [`behavior-contract.md`](../verification/behavior-contract.md). The post-mutation re-audit diffs the new DOM-text against that baseline — a changed data-bound value the contract pinned is a Forbidden Semantic Delta violation → roll back. No baseline → no fix. The contract is authored by the command-host (not the fixer) and the re-audit is the reviewer; that author≠repairer≠reviewer separation is what makes "this is a refactor, not a behaviour change" verifiable rather than asserted. Greenfield builds (no prior data) skip this gate.

If the modification only touches a few widgets, the subagent brief becomes "modify this widget by changing prop X to Y" and the subagent receives the current widget JSON as input. Other widgets are left untouched.

When independent workers return repairs against the same document preimage, merge their
node-ID replacements centrally into one fresh tree. Require each exact node preimage,
reject overlapping edits until reconciled, then validate the merged full tree before one
canonical mutation and exact read-back. Never sequentially import independent full-tree
candidates: the later candidate would restore its old baseline over the earlier repair.

For risky migrations keep current-document preimages and scoped restore evidence
per [core rule 6](rules.md); preserve revisions and autosaves.

## Writer selection and review

### Choosing the mutation tool

| Mutation type | Tool | Why |
|---|---|---|
| Surgical patch on 1-3 widgets | author `/tmp/<task>-mutator.php`, then `wpdev elementor:mutate <site> <id> /tmp/<task>-mutator.php [--fetch <url>]` | **Canonical post-write repair path** — sequentially runs the mutator (via `wp eval-file --skip-plugins`) → lints → regenerates per-post CSS → purges LiteSpeed+page cache → optionally fetches the URL for an HTTP-status check. This pipeline is not a transaction: later failure does not automatically undo persistence. Replaces the 6 manual commands the loop used to need (CSS regen + purge were forgotten on every iteration before this wrapper existed). |
| Add / remove repeater rows on one widget | same — author mutator, run via `wpdev elementor:mutate` | Re-emitting the whole tree risks losing unrelated edits; the tree-walking patcher preserves siblings. |
| Full subtree rewrite (whole template) | [Guarded document owner](command-surface.md#write--verify) | Match the approved preimage at write time; verify editor-equivalent save separately when required. |
| Reviewed data-only changes without editor-save hooks | `wpdev elementor:apply-data <site> --manifest <file>` for a dry-run, then the same manifest with `--yes --rollback <new-private-path>`. Use `--prepare` only when the candidate is tied to the current preimage but does not already have its raw hash. | Records contain `id`, `type`, `document`, and `expectedBeforeSha256` from the exact stored preimage. Hash the original `readElementorData(...).sourceRaw`, not the formatted MCP export; verify the parsed raw bytes match the exact export used to assemble the candidate. The writer does deployed-schema validation, raw CAS and exact readback without editor-save hooks. Keep lint, full rebuild-purge and browser acceptance separate. Inspect current help and transport eligibility first. |
| Bulk same-prop change across many posts | scalar: `wpdev elementor:set-value <site> --map /tmp/fixes.json --yes` (entries carry their own `post`); structural: loop `wpdev elementor:mutate <site> <id> <mutator>` over the id list from `elementor:icons`/`elementor:anchors --json` | Each write stays inside the lint → CSS regen → purge loop; a raw `wp eval-file` `get_posts()` loop bypasses all three and is not a fallback. |
| Strip redundant wrapper containers around `ef-*` widgets (incl. single-`ef-card` root) | `wpdev elementor:strip:wrappers <site> --fix --yes` | Site-wide canonical wrapper-cleanup; lint-aware, idempotent; handles single-card-at-root + deeper redundant wrappers in one pass. Snapshot first and use only for an approved site-wide cleanup. |
| Strip per-node style overrides | `wpdev elementor:strip:styles <site> --post <id> --fix --yes` | When audit flags style overrides that should be globals. |
| Fix unicode corruption (`u00e9` leaks) | `wpdev db:encoding <site> --fix -y` | Repairs the database, not just `_elementor_data`. Site-wide only, no `--post` selector. Require site-wide approval and restorable database backup through [Database cleanup](../../workflows/database-cleanup.md); do not delete revisions to establish a baseline. |

### Guarded recovery for surgical repairs

1. Prepare the reviewed candidate and a separate rollback before applying. Bind both to
   complete, parseable exports; pin the full original tree, approved candidate, native
   core state and any reused destination template separately.
2. Require the supported locked runner, exact full-tree preimage and expected target-row
   count in the forward mutator. Use raw-value CAS and immediate readback; guard refusal
   must exit nonzero. On migration-lock contention, inspect the command log and re-export
   to establish whether anything persisted. Retry the same supported locked runner only
   after contention clears and the current preimage is still compatible; never force-release
   the lock or bypass the runner, because it serializes competing document migrations.
   Validate stale, unlocked and CAS-conflict paths as synthetic checks,
   then keep those results separate from browser acceptance.
3. If the preimage has drifted before application, record a typed path-level diff and
   separate changed target nodes from unrelated siblings. Stop for overlapping ownership;
   for unrelated drift, capture a fresh full preimage and reassemble only the approved
   node deltas onto it. Recheck core fields and dependency trees, refresh affected browser
   baselines, then regenerate the forward and expected-after rollback guards. Prove the
   rebase by restoring the replaced node(s) in a copy of the candidate and requiring
   full typed-tree equality with the fresh preimage; compare the target's parent settings
   and ordered children too. Rerun validation and manifest preparation for these new bytes,
   rather than changing only `expectedBeforeSha256`. Keep the old export as historical
   evidence, not the new rollback target: otherwise recovery would erase the unrelated
   edit. A fresh read alone is not an atomic write guard.
4. On any ambiguous wrapper result, reexport before choosing recovery. A write followed
   by failed lint or purge is neither an untouched page nor an automatically rolled-back
   operation. Continue only the missing validated tail when the persisted candidate is exact.
   Check lint's process status and top-level `ok`/`error` before counting `findings`: an
   application failure can return `findings: []`, which is not a clean lint result.
   Capture live lint before the write and compare the complete finding identities
   (owner, property path, category and message), not only their count. Require no new
   findings rather than identical before/after lists: an existing finding disappearing
   is an improvement, not a regression. When only proven unchanged baseline findings
   remain, validate the new subtree independently and run
   the missed supported cache/CSS tail, such as `wpdev purge <site>`. Keep baseline
   findings and the wrapper's failed result visible; subtree validation does not make
   the full document lint-clean. Track write, lint, purge and warm-up separately so a
   later failure neither triggers a duplicate write nor disappears behind an earlier
   successful stage.
5. Run rollback through the same canonical mutation owner only when current full state
   equals the approved expected-after tree. Restore the original object-preserving tree
   under raw CAS; stop on divergence instead of refreshing the expected hash to force it.
   A pre-write refusal needs no rollback, and a full database backup is not surgical recovery.
6. After forward or recovery, independently compare the full typed tree, native core and
   referenced template, then lint, purge and repeat the real affected journeys. Unexpected
   core/template drift needs separately scoped recovery; a successful tree restore alone
   does not establish preservation of those other owners.

### Reviewed-plan artifact binding

Before widget fan-out, bind the Plan, review and manifest without a circular hash:

1. Retain the exact reviewed Plan bytes and their `reviewed_pre_gate_plan_sha256`.
2. Change only the complete gate marker to green; compute `final_gated_plan_sha256` afterward and store both hashes in a separate receipt. Pin the build manifest to the final hash.
3. Verify the reviewed-to-final diff is exactly that marker replacement. To reconstruct the reviewed hash, restore the complete original marker, including any explanatory suffix; replacing only `green` with a generic `pending` string tests different bytes.
4. If actual payload validation reveals a Blueprint defect, invalidate the receipt, correct the authoritative Blueprint and manifest, and rerun only affected criteria against the new reviewed hash. Recompute the gate before retrying rejected builders; retain failed artifacts as evidence. Planning passes do not override an actual validation failure.
5. When only freshness or acceptance-harness criteria fail, retain independently passing criteria whose inputs are unchanged. Map each finding to a corrected check and request a targeted re-review of affected leaves; preserve the reviewed harness bytes and version its replacement so the reproduced failure remains inspectable. Verify delivered artifact hashes and current dependency pins before consuming the result. A corrected synthetic control or new BEFORE capture clears neither candidate AFTER acceptance nor an unrelated baseline defect.
6. After review, refresh the complete owner preimage, native core fields, included-template trees and relevant schema/renderer pins. Require the candidate and prepared manifest to match those exact inputs, rerun strict validation, preparation and dry-run, then bind their artifacts in a separate receipt. If preparation runs while review is pending, keep the write gate closed until delivery is consumed; a fresh dry-run is not review authorization. Reconcile any drift before applying under the canonical CAS guard, because a read-only preflight cannot prevent a later concurrent write.

### Concurrent renderer and schema reconciliation

Use this branch when a reviewed data candidate is unchanged but its schema or renderer
has changed. Complete one bounded reconciliation pass before considering a new write.

1. Preserve reviewed candidate, harness and baseline bytes. Snapshot complete current
   dependency files and compute exact old-to-current diffs; a hash identifies a version
   but cannot explain its behavior. Bind each diff to both endpoint hashes. If the source
   changes after its snapshot, capture the new bytes before describing the diff as current.
2. Map generated-schema differences to semantic JSON paths and trace renderer changes to
   the actual row path used by the candidate. Table-only schema changes need not invalidate
   text-row editorial approval; escaping or typography changes in shared text rendering
   require fresh rendered-copy checks even when stored text is exact.
3. Version the capture runner and output paths while retaining the reviewed extraction and
   comparison logic. Capture the same bounded URL/viewport set, pin dependencies before and
   after each capture, and retain full source snapshots and screenshot hashes. Compare fresh
   and historical raw text, ordered H1–H6 headings, native action/accessibility attributes,
   nested icon glyphs, media identities and section ownership. Report each differing key;
   refreshing source pins alone does not reconcile a behavioral change.
4. Refresh complete owner and included-template trees plus native core fields, compare them
   with the prior preflight, then rerun strict validation, manifest preparation and dry-run.
   Bind these artifacts and the baseline comparison in one receipt. Keep stored-data
   preservation, renderer equivalence and candidate AFTER acceptance as separate verdicts.
5. Send only affected criteria and the completed receipt to the independent reviewer; retain
   unaffected passes. Consume normal delivery and recheck its bound inputs immediately
   before the canonical CAS write. If relevant files drift again during this pass, yield with
   the changed paths and pending gate rather than repeatedly recapturing a moving runtime.

## Reference routes

Use the [family index](../README.md#core-contracts-core) to choose a guide by topic, or follow a section link below.

### Full-tree import and save verification

For transport selection, per-document readback, builder mode and cache refresh, see [full-tree import and save verification](elementor-document-save.md#full-tree-import-and-save-verification).

### Native editor save preservation

For Publish/Update, stale autosaves and guarded restoration, see [native editor save preservation](elementor-document-save.md#native-editor-save-preservation).

### Changing an EF schema default is a data mutation

For defaults persisted by omission and the required migration, see [schema default changes](elementor-document-save.md#changing-an-ef-schema-default-is-a-data-mutation).

### A committed mutator must satisfy the enforced writer policy

For the PHP patcher, raw compare-and-set and static enforcement, see [the mutator writer policy](elementor-surgical-mutators.md#a-committed-mutator-must-satisfy-the-enforced-writer-policy).

### Duplicate-section removal

For a redundant local section with a retained shared inclusion, see [duplicate-section removal](elementor-template-mutations.md#duplicate-section-removal).

### Donor-based single replacement

For detached copies, target rebinding and scoped retirement, see [donor-based single replacement](elementor-template-mutations.md#donor-based-single-replacement).

### Peer-matched field explanations and reusable sections

For accordion-to-expanded parity or shared section hosts, see [peer-matched field explanations and reusable sections](elementor-template-mutations.md#peer-matched-field-explanations-and-reusable-sections).

### Static references to native Sources repeater

For ledgered title/URL migration and reuse of the shared Sources template, see [static references to a native Sources repeater](elementor-template-mutations.md#static-references-to-native-sources-repeater).

### Responsive wrapper settings

For per-breakpoint overrides and measured padding, see [responsive wrapper settings](elementor-template-mutations.md#responsive-wrapper-settings).

### Site-wide wrapper-tag revisions

For root landmarks, direct-main tags and corpus-wide inventory, see [site-wide wrapper-tag revisions](elementor-template-mutations.md#site-wide-wrapper-tag-revisions).

### Dynamic template references

For replacing per-type template hosts with a dynamic ID/name binding, see [dynamic template references](elementor-template-mutations.md#dynamic-template-references).

### Card author visibility by host page

For hiding the author by the queried page rather than the loop item, see [card author visibility by host page](elementor-template-mutations.md#card-author-visibility-by-host-page).

### Selected-row propagation

For copying a nested `_rid` group across semantic owners, see [selected-row propagation](elementor-card-row-mutations.md#selected-row-propagation).

### Heading-adjacent label propagation

For native preceding labels and bounded preservation checks, see [heading-adjacent label propagation](elementor-card-row-mutations.md#heading-adjacent-label-propagation).

### Dynamic section-introduction rows

For a native paragraph bound to the current profile after its H2, see [dynamic section-introduction rows](elementor-card-row-mutations.md#dynamic-section-introduction-rows).

### Dynamic label modifiers

For capitalization or other display-only modifier chains, see [dynamic label modifiers](elementor-card-row-mutations.md#dynamic-label-modifiers).

### Dynamic label truncation

For one-line paint and full-label tooltip access, see [dynamic label truncation](elementor-card-row-mutations.md#dynamic-label-truncation).

### Computed Field states

For matched display/variant precedence and truth-table controls, see [computed Field states](elementor-card-row-mutations.md#computed-field-states).

### Linked Field pills

For value pills pointing to each related record, see [linked Field pills](elementor-card-row-mutations.md#linked-field-pills).

### Looping Field row limits

For visual line limits and access to every hidden member, see [looping Field row limits](elementor-card-row-mutations.md#looping-field-row-limits).

### Card action grouping

For native inline footer groups that preserve original actions, see [card action grouping](elementor-card-row-mutations.md#card-action-grouping).

### Dynamic tooltips on existing card rows

For row-scoped dynamic expressions and native hover/Tab checks, see [dynamic tooltips on existing card rows](elementor-card-row-mutations.md#dynamic-tooltips-on-existing-card-rows).

### Native comparison tables

For ordered criteria, native header semantics and keyboard column reachability, see [native comparison tables](elementor-card-surfaces.md#native-comparison-tables).

### Complete filter configuration and option media

For a selected filter, provider-owned labels/media and neutral sorts, see [complete filter configuration](elementor-filter-mutations.md#complete-filter-configuration-and-option-media).

### Filter-row derived-state recovery

For manifest reconciliation, typed source registration and active generations, see [filter-row derived-state recovery](elementor-filter-mutations.md#filter-row-derived-state-recovery).

### Profile collections and new filter readiness

For author context, queued backfill and profile-child membership, see [profile collections and new filter readiness](elementor-filter-mutations.md#profile-collections-and-new-filter-readiness).
