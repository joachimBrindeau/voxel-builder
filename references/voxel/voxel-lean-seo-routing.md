# Voxel + Lean SEO routing notes

Use when Voxel page/template URLs, CPT prefixes, and Lean SEO redirects overlap.

## Establish redirect ownership

1. Use [MCP discovery](../core/command-surface.md#wpdev-mcp-vs-cli) for the matching
   site. Capture exact redirect IDs, source/target paths, codes, active flags, and
   wildcard matches through the Lean SEO redirect owner. Independently inspect
   the first HTTP response and the full hop chain for both slash forms.
2. For an approved stale exact row, deactivate rather than delete. The
   [Lean SEO redirect repository](lean-seo-redirects.md#repository-contract) owns
   validation, transaction and cache invalidation. Use a discovered equivalent
   tool that preserves those effects and the required stale-edit protection. If
   unavailable, mark automation blocked; the operator can review the native
   Redirects screen separately. Its row action toggles rather than setting an
   absolute state: recheck the row and never retry blindly.
3. Read back row state and recheck both slash forms: first status, `Location`,
   redirect owner, hop count and final URL. Record any cache disagreement as
   unresolved. Redirect-table changes do not require Elementor CSS or a Voxel
   index rebuild.

## Resolver pitfall

If Lean SEO resolves right page but `redirect_canonical` sends user elsewhere, inspect resolver query vars. Page resolution should clear post-style vars too, including `p`:

```php
unset( $query['pagename'], $query['name'], $query['error'], $query['attachment'], $query['post_type'], $query['p'] );
```

Prefer fixing stale vars + caches over disabling canonical redirects.

## Landing/archive split

- `/thing` = landing page, cloned from landing sibling like `/blog`.
- `/recherche/thing` = searchable archive, cloned from sibling `recherche/*` pattern.
- Navbar normally links landing page.
- Landing CTA can link search archive.
- CPT singles can remain under `/thing/{post_slug}` if routing supports prefix.
