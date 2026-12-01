# Elementor surgical mutators

Use when the [tool choice](elementor-mutation-tools.md#choosing-the-mutation-tool) calls for authoring a PHP mutator. The [existing-data mutation contract](elementor-mutation-tools.md) owns authorization, guarded execution and recovery.

## Tree-walking patcher and raw compare-and-set

**Hard rule: never use `wp eval '...'` heredoc for `_elementor_data` mutations.** Backslash-escape and PHP-namespace separators inside heredocs parse-fail in shells and have cost multiple sessions a debug round. Always:

1. Write the patcher to `/tmp/<task>-mutator.php` first (regular `Write` tool). The script reads `_elementor_data`, `json_decode`s it, walks the tree, mutates by widget id, re-encodes with `JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES`, and writes back via `update_post_meta`. Use the `EF\Envelope::responsive_string(...)` / `::image(...)` / `::vx_visibility(...)` factories for any `$$type` envelope (see [`actions.md`](../ef/actions.md) §Loopable action-rows) — hand-authored envelopes with missing inner `$$type` markers render as absent and lint can't always catch a partial shape.
2. Run it through the atomic loop: `wpdev elementor:mutate <site> <id> /tmp/<task>-mutator.php` — never raw `wp eval-file` for a single-post `_elementor_data` change, because that skips the CSS-regen + cache-purge tail and the page renders stale. Add `--fetch "https://<site>.<tld>/<slug>/"` to surface a 4xx/5xx the lint can't see.
3. Then run [Phase 6 browser verification](../verification/browser.md).

Pattern for a tree-walking patcher (idempotent, preserves siblings):

```php
<?php
$post_id = <post_id>;
$raw = get_post_meta($post_id, '_elementor_data', true);
$data = json_decode($raw, true);
if (!is_array($data)) { throw new \RuntimeException("decode failed"); }

$walk = function (&$nodes) use (&$walk) {
    foreach ($nodes as &$node) {
        if (($node['id'] ?? '') === '<target_widget_id>') {
            $node['settings']['<prop>'] = ['$$type' => 'string', 'value' => 'new value'];
        }
        if (!empty($node['elements'])) { $walk($node['elements']); }
    }
};
$walk($data);

$json = wp_json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
// WordPress unslashes only the new value; prev_value is compared RAW.
update_post_meta($post_id, '_elementor_data', wp_slash($json), $raw);
if (get_post_meta($post_id, '_elementor_data', true) !== $json) { throw new \RuntimeException("write conflict"); }
echo "patched\n";
```

**Pass `prev_value` raw, never `wp_slash($raw)`.** The compare-and-set arm of
`update_post_meta` matches `prev_value` against the stored value verbatim, while it
unslashes only the new value. Slashing both makes every compare miss, so the write is
skipped and the call still returns without an error — a silent no-op that looks like
success until a read-back proves otherwise. Always assert the read-back equals the
encoded JSON before reporting a post as written.

Always `JSON_UNESCAPED_UNICODE` — French accents (`é`, `è`, `ç`) round-trip through WP slashing layers cleanly only with this flag (otherwise `é` can lose its backslash and end up as literal `u00e9`).

## A committed mutator must satisfy the enforced writer policy

Any committed file writing `_elementor_data` is statically analysed by
`cli/src/utils/elementor/storage-writer-policy.php`, gated by
`cli/src/utils/elementor/storage-contract.test.ts`. The guard proves the write
path rather than trusting it, so it rejects shapes that are correct at runtime:

- **The whole value must be one `wp_slash(...)` call.** `wp_slash($json)` passes;
  slashing a fragment, or concatenating, does not.
- **Every call in the file must be direct.** An *indirect* call in a file that
  mentions `_elementor_data` — `$make_row()`, `$fresh_id()`, `call_user_func` —
  is unprovable and fails the gate even when the callee is a harmless local
  closure. Inline the helper, or hoist a constant tree to a plain array literal.
  A self-recursive walker (`$walk` used via `use (&$walk)`) is still accepted.
- **`$wpdb->update/query` on a meta table** needs a whole `wp_json_encode(...)`
  (or `maybe_serialize(json_decode(...))`) value, not an arbitrary string.

A throwaway `/tmp` mutator is not scanned, but anything landing under `tools/`
is, so write it in the compliant shape from the start. Run
`bun test cli/src/utils/elementor/storage-contract.test.ts` before committing.

Guard failures must produce a nonzero command result. In PHP, `exit("message")` prints text but exits successfully; use an exception or the CLI's error mechanism so the mutation wrapper cannot continue its success tail after a failed guard.

Resetting a value to an **existing** schema default can legitimately remove the entire cell during normalization. For example, an explicit pill/button row `variant: dynamic` can canonicalize to omission. Compare that normalized tree against the exact planned default-cell removals, keep untouched paths exact, and require idempotence. This is not permission to change the schema default or accept unrelated normalization drift.

Build the closeout document set from the actual write ledger, not only a CPT card registry. Supporting single/map/template owners changed during follow-through need the same recursive row-invariant scan and read-back gate as the primary cards. Include their nested repeater children and any transitively included templates in scope.
