# Voxel curation operation map

Start with [MCP discovery and routing](../core/command-surface.md#wpdev-mcp-vs-cli). This map names operations, not commands to run. See [Content writes](../core/command-surface.md#content-writes) for Voxel readback, writer and manifest contracts.

## Discovery and lifecycle

| Need | Owner and acceptance |
|---|---|
| Identify the target site/workspace, CPT and record | Follow discovery in the command surface. Freeze exact IDs, environment and owners. A ranked sample (`voxel:sample`) helps identify field shapes, not full corpus coverage. For an export (`voxel:export`), verify complete scope and inspect side effects rather than assuming equivalence with repeated record reads. |
| Create, edit, merge or delete a record | Discover the owning post, field and relation capabilities. Follow the [curation workflow](../../workflows/curation.md), including both confirmation gates for merge/delete. `voxel:create`, `voxel:delete` and `voxel:assign` administer CPTs or template roles; they do not manage individual records. |
| Repair profile/user linkage or backfill authors | Resolve the existing post and user before touching either. Preserve and read back both directions of the [profile identity invariant](field-semantics.md#profile--wordpress-user-invariant). A post edit is not a user-meta operation. If no discovered writer preserves both owner contracts and recovery, report the missing capability. |
| Verify cache, index and template state | Verify record values separately from public output and derived state. An index rebuild, blueprint-cache clear and option repair are distinct operations; use [CPT introspection](../core/command-surface.md#cpt-introspection) to match their effects and scope. |

## Field rules

- Inspect the live definition and owner readback before authoring. Submit only the approved delta and confirm unrelated values are unchanged. Verify relation target IDs and preserve the live cardinality; read-side expanded objects need not be valid write input.
- Plugin-owned per-post overlays require a registered post-meta schema. In the `voxel:set-field` and `voxel:apply-content` contracts, JSON `null` deletes a registered meta row; `""` is a stored value. Verify absence separately from a blank rendering. Guarded manifests include the requested overlay's presence/value in the preimage and recovery evidence.
- The `voxel:set-field` contract accepts attachment ID lists for Voxel `File_Field` subclasses such as `profile-avatar` and a complete `address`/`latitude`/`longitude` object for locations (`null` clears the location). A refusal does not authorize direct metadata writes.
- Whole `product` payloads are not supported by `voxel:set-field`. Treat a required product mutation as an owner capability gap if neither surface exposes it with the required gates. For a typed implementation, native `editing_value()` is the input shape for sanitization and validation, not decoded stored meta. Reload the field before restoring a disabled state so stale in-memory data does not resurrect removed keys. Check `modules.custom_currency.enabled` as a separate configuration dependency: the currency sanitizer can reject a payload missing that key. Resolving it is not implicit permission to change product-type settings.
- For imported commerce prices, normalize into `\Voxel\get_primary_currency()`. Prefer an official target-market quote. If the market cleanly omits the product, use a second official quote with explicit currency and convert once using a dated, sealed reference rate. Network, GraphQL, malformed-response, identity and variant-set failures are acquisition errors, not FX fallback triggers. Where native primary-currency behavior owns cart, checkout and orders, omit per-product `currency` and verify native cart eligibility after a supported migration.

For unresolved permalink placeholders, resolve each anchor separately from native relations, wording and verified canonical destination identity. Change only proven hrefs. Checkpoint ambiguous destinations as explicit decisions; one proven mapping does not authorize a global replacement.
