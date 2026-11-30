# CPT Lifecycle Operational Reference

## Field And Setting Reference

### Field key conventions

| Key | Consumer | Auto-integration |
|-----|----------|-----------------|
| `h1` | `LEAN_SEO_FIELD_TITLE` | `<title>` tag, og:title |
| `faq` (repeater: `question`/`answer`) | `lean_seo_get_repeater()` | optional on-page Q&A only — **do NOT emit `FAQPage` schema** for glossary/definition CPTs (Google deprecated FAQ rich results 2026-05-07) |
| `content` | Standard WYSIWYG | Template content via `@post(content)` |

### Admin step convention

- Keep existing public/core fields in their original step.
- Add `ui-admin` after the last core field, then place native WordPress/admin-owned fields beneath it.
- Default `ui-admin.visibility_rules` to `[[{"type":"user:role","value":"administrator"}]]`.
- Preserve explicit user-defined `visibility_rules`; absence alone triggers the administrator default.
- Use Voxel `visibility_rules`, never `conditions`, for role-based visibility.

```bash
wpdev voxel:field-schema <site> --cpts=<cpt> --key=ui-admin \
  --patch='{"type":"ui-step","label":"Admin","key":"ui-admin"}'
wpdev voxel:field-schema <site> --cpts=<cpt> --key=ui-admin \
  --patch='{}' --move-after=<last-core-field>
```

`voxel:field-schema` supplies the administrator rule only when neither stored schema nor requested patch defines `visibility_rules`.

### Voxel settings that must override defaults

| Setting | Default | Required | Why |
|---------|---------|----------|-----|
| `has_archive` | `"auto"` (=true) | `"disabled"` | Conflicts with lean-seo parent-page URLs |
| `hierarchical` | disabled | `"enabled"` | Required for cross-type routing |
| `publicly_queryable` | enabled | `"enabled"` | Required for sitemap + Smart Internal Linking |
| `with_front` | true | `false` | Prevents double-prefixing |

### Common failures

| Symptom | Root cause | Fix |
|---------|------------|-----|
| `Unknown column '_keywords' in 'field list'` on save | Row reindex did not regenerate columns after a filter schema change | Require the discovered index recreation owner for the approved scope, then reindex and verify the column set. |
| `Call to undefined method Voxel\Post_Types\Index_Table::delete()` | `delete()` is not part of the API | Trace the [native index API](../core/command-surface.md#voxel-index_table--php-api) for the typed owner; PHP methods are not a manual fallback. |
| Reindex reports `0 posts indexed` and a later insert still crashes | An empty CPT can retain a stale column set | Verify columns even on an empty CPT. A site-wide recreation is not a substitute for an approved one-CPT operation. |

### Files modified per CPT creation

| File | Changes |
|------|---------|
| `plugins/custom/voxel-addon/modules/Templates/blueprints/<key>/post_types.json` | New blueprint |
| `plugins/custom/voxel-addon/modules/Templates/Templates.php` | Register blueprint |
| `wp_options` (`lean_seo_schema`) | Schema config for the new CPT |

## Revisions accumulate during the lifecycle

Two distinct revision streams accrue while building or modifying a CPT:

- **WP post revisions** can retain `_elementor_data` clones for the four template roles.
- **Voxel admin-config revisions** are full CPT snapshots stored under
  `voxel:post-type-<key>:revisions`, separate from WordPress revisions.

See [revision ownership](template-resolution.md#revisions--two-distinct-systems)
for read-only inventory and the separate retention route.
