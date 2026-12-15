# Elementor document import and save preservation

Use when importing a full tree, testing native Publish/Update, or changing a schema default that may already be persisted by omission. Start with the [existing-data mutation contract](elementor-mutation-tools.md).

## Full-tree import and save verification

1. Choose a writer using [Write + verify](command-surface.md#write--verify).
   The required write-time preimage and editor-equivalent save are independent
   capabilities; neither a tool name nor a fresh export supplies both.
   For a live-only repair, verify separately that the full preimage is published,
   the caller's reviewed hash uses the writer's raw encoding, and the write targets
   that published document without saving, publishing or deleting staged work.
   Treat the staged flag as presence evidence only; capture and check the staged
   tree separately wherever the native owner exposes it. Require a proven non-touching
   write path before applying: Publish can release unrelated edits, and a fresh export
   cannot replace a caller-bound write-time comparison. For a manifest-based write, require the chosen
   writer's deployed-schema dry run to pass on the reviewed bytes; offline lint or
   a preview from another tool does not establish that this writer accepts them.
   When filling an empty native template and exact tree preservation is required,
   prefer the existing canonical import writer behind a write-time preimage check.
   Reconcile the filter manifest and verify readback. Do not round-trip through
   Elementor Save merely to copy the tree: it can prune defaults and add revisions.
2. Read back one document at a time, recording exact comparison with the
   reviewed candidate and retained paths. Stop on unexplained differences before
   applying other documents; distinguish proven default pruning from data loss.
3. Obtain live lint for every written document and verify each applicable cache
   layer through its discovered owner. If only the public render is stale after
   exact storage readback, diagnose the cache layer rather than repeating the write.
   An atomic EF document may report `css-empty` after a successful save: verify the
   site's shared runtime stylesheets and computed layout instead of treating that
   receipt alone as either a failure or a rendered pass.
4. For a newly created native builder page, verify `_elementor_edit_mode` as well as
   the stored tree. A successful import/save can leave the flag absent, producing a
   normal theme title with no EF body. Read back metadata and the public main/h1/loop
   counts before publication acceptance. Enable builder mode only on an explicitly
   authored builder page through the sanctioned owner; do not apply it to managed legal
   or dynamically templated records to hide a separate rendering defect.

## Native editor save preservation

For row-level authoring constraints before save, see [native text and media row capabilities](elementor-card-surfaces.md#native-text-and-media-row-capabilities).

1. Capture the full approved tree and native core/field state immediately before the
   browser save, separately from the original rollback export. Pin embedded iframe/script
   markup and dynamic bindings as well as visible text; text equality misses lost media.
2. Reload an editor opened before a CLI write before using Publish/Update, because its
   stale in-memory document can overwrite the repair. Reload alone is insufficient when
   Elementor selects an older autosave: compare `elementor.config.document.revisions.current_id`
   and the loaded tree against the fresh owner export before saving. Use the native
   editor to load the verified current document while retaining autosaves; if that
   is not possible, mark native-save verification blocked. If the clean document's save control
   is disabled, make a reversible native-field edit and return it to its exact original
   value before saving; confirm the control becomes enabled rather than injecting editor state.
3. Click native Publish/Update, wait for settled completion, then export the entire tree
   and core state again. Classify exact changed paths: proven schema-default pruning is
   distinct from stripped embeds, changed bindings or cleared `post_content`. A disabled
   Publish button and no visible error establish completion, not preservation.
4. In existing EF Navbar rows, check sibling label envelopes and stored highlight markup explicitly: a native save can promote a Voxel expression from `string` to `vx` and strip `<mark>` from an untouched sibling even when the edited link is saved correctly. Do not equate unchanged visible words with preservation.
5. On forbidden drift, stop further saves and capture the post-save preimage. Restore
   only the verified QA-induced delta through guarded owner paths; compare against that
   fresh preimage so recovery cannot erase concurrent work. Keep approved repairs only
   when their separation from the drift is proven. Read back tree and core independently,
   purge, and rerun public acceptance. Restoration recovers data; it does not pass the
   native-save gate or establish the sanitizer's root cause.

## Changing an EF schema default is a data mutation

The EF save normalizer prunes every stored cell equal to its schema default, so a
default is not a cosmetic fallback — it is the persisted value for every author who
accepted it. Flipping `default` in `schemas/**/*.schema.json` therefore silently
rewrites what already-saved documents mean, and no test catches it because fixtures
and unit suites are regenerated from the new default.

The reference failure: the shared media Part's `default_type` moved from `image` /
`icon` to the None sentinel `''`. Every slot authored on the old default had been
stored WITHOUT its `{prefix}_type` cell, so those slots resolved to no handler and
their media vanished sitewide — image, icon, inline heading media alike.

When a default changes, before merging:

1. Ask whether the old default was *persisted by absence*. If the normalizer prunes
   that cell, the answer is yes and existing data now reads differently.
2. Quantify through a discovered read owner covering every `_elementor_data` row
   in scope, or report the missing evidence. Count absent/empty cells whose old
   default's own source cell still carries content, across all page/template
   statuses and nested repeater `children`.
3. Ship a `migrations/steps/<NNN>-*.php` step in the SAME change that writes the old
   default back, gated on that source cell still having content so a genuinely empty
   slot keeps the new default. See
   `1336-content-row-media-type-none-recovery.php`.
4. Verify by re-running the scan (expect zero) and by rendering an affected URL —
   stored equality alone does not prove the handler resolves.
