# Dynamic Open Graph images

Use this reference through the settings workflow's Route O. Lean SEO owns generated social cards; EF owns site tokens and installed fonts. Configuring cards consumes existing featured attachments; route new artwork to image-generation only when authorized.

## 1. Inventory and rollback

1. Discover installed `wpdev` tool schemas. Read `og_profile_get` and `og_defaults_get` for every live target; preserve exact stored rows and normalized profiles. Obtain `local_db_backup` before site-wide mutation. Restore an originally present row through `og_profile_restore`, or an absent row through `og_profile_reset`, with explicit confirmation.
2. Freeze public targets and published subjects: IDs, canonical URLs, featured images and generated status. Include homepage, posts index, sparse utility/legal pages and taxonomy archives; retain intentional noindex. An empty target can be configured but is not runtime-accepted.
3. Read `schema_catalog` for each target and resolve bindings with `dynamic_value_preview` on populated and sparse subjects. Use exact catalog provider, key and type.

**Gate:** complete inventory, usable local assets, exact before-state and rollback material exist.

## 2. Canonical design and dynamic bindings

- Leave background, text, accent and font style overrides absent to inherit branding. The renderer consumes EF's `color-white`, `color-text`, `color-primary` and `family-heading` through its public runtime. Copying resolved values into profiles freezes them and creates drift.
- Inspect resolved branding and image pixels. A named family does not prove it painted: check warnings, local variant compatibility and glyph coverage. Lean SEO accepts registered local TTF/OTF/WOFF/WOFF2 only when the host's FreeType probe succeeds, preferring an upright weight nearest 700. Webfont coverage compares painted glyphs against a missing-glyph sentinel; conservative fallback is possible for unusual glyphs. Report unsupported-host fallback rather than treating bundled DejaVu as canonical. Include actual accented/script text and long titles.
- Inherit the native logo when usable; SVG requires a safe raster fallback. Explicit logo overrides must reference verified local raster attachments, not filesystem paths or remote URLs. After a rebrand or on a site cloned from another, read every profile's `style.logo`: a stored override pins the old artwork while `custom_logo` changes. Remove the key (resave the profile without it) so cards inherit `custom_logo`, then regenerate every card; already-generated cards also keep an old accent colour until regenerated.
- Inspect the template registry. Prefer `photo-panel` for featured imagery with readable copy; use typography-only when a target has no meaningful photo source. Preserve site identity rather than copying another site's palette or tagline.
- Slots are ordered fallback chains. A catalog-confirmed photo binding can be `{"@source":{"provider":"wordpress","key":"featured_image_id","type":"number"}}`. Keep the subject's featured image first and a verified site-owned raster attachment ID last. Prove missing-photo fallback explicitly.
- Bind headline to catalog-confirmed H1/title sources in the intended order; verify homepage separately because core title and visible H1 can differ. Terms use their catalog-confirmed name source. Keep optional subtitle/badge concise and truthful; prefer verified dynamic variables when those own the value. List per-type sources with `apply_filters('lean_core/dynamic_sources', [], ['kind'=>'post','type'=><cpt>,'id'=><id>])`; a Voxel field binds as `{"@source":{"provider":"voxel","key":"field:hook","type":"text"}}` followed by a literal fallback string. Give every public CPT with a meaningful featured image its own profile (service CPTs default to a bare typography card otherwise); a CPT that `lean_seo_og_validate_profile` rejects as not a public target keeps its featured-image fallback.
- Validate a candidate with `lean_seo_og_validate_profile($target, $input)` and check resolved slots per subject with `lean_seo_og_payload('post', $id)` before generating.
- Profiles (`lean_seo_og_images`) and metadata fallback rows (`lean_seo_meta`) are distinct owners. Inspect OG type, scoped fallback and global fallback with `og_defaults_get`; retain valid choices or change through the supported metadata owner. Generated publications replace the queried object's public image once available; defaults remain necessary for missing publications and other contexts.

**Gate:** intentional templates, dynamic chains, inherited branding or disclosed font limitations, and validated fallback assets exist for every target.

## 3. Save, preview and generate

1. Save through `og_profile_set` (`confirmed: true`), then compare fresh `og_profile_get` with the candidate. A save is not bulk publication; raw option/PHP writes are not substitutes.
2. Open `/wp-admin/admin.php?page=lean-seo-og-images` in a task-owned authenticated browser. Select real subjects and exercise Preview. Inspect font, logo, overflow, crop and contrast on a typical article, longest title, homepage and missing-photo fallback before bulk work.
3. Generate representative subjects through the owning CLI:
   ```sh
   wpdev wp <site> lean-seo og-images generate <target> <id>
   wpdev wp <site> lean-seo og-images status <target> <id>
   ```
   Targets use `post:<slug>` or `tax:<slug>`. Reserve `--force` for intentional unchanged rerenders, not failed fingerprint/asset checks.
4. Backfill missing/stale cards explicitly:
   ```sh
   wpdev wp <site> lean-seo og-images backfill <target> --batches=10
   wpdev wp <site> lean-seo og-images status <target>
   ```
   Each batch processes at most five objects. `regenerate` handles stale cards only, retaining missing cards; it is not initial backfill. Read progress to terminal completion and reconcile per-object outcomes with the frozen ID set. Saved, scheduled, completed and all-ready are separate states. Bulk batches advance on WP-Cron and can sit at `processed: 0` locally; for a small corpus loop `og-images generate post:<type> <id>` over `wp post list --post_type=<type> --post_status=publish --field=ID` instead of polling cron.

**Gate:** profile readback and representative real previews pass; every required published subject is ready or explicitly unmet.

## 4. Public acceptance

1. Purge through the supported workspace cache owner. Fetch every touched canonical URL and record OG/Twitter image, generated attachment identity, served image status/type/dimensions. Aggregate the entire inventory in code; sample success cannot close all-target setup.
2. In an anonymous browser, visit representative pages and their exact emitted image URLs. Prove decoded 1200×630 images, differing article artwork, readable long/accented copy and sparse-page fallback. Inspect actual pixels, not just family names or metadata. External social-platform cache refresh is separate from local acceptance.
3. Check console/page/request errors on affected routes. Preserve local crawl blocking; `.test` setup is not production deployment.
4. Report configured target count, published/ready counts, fallback cases, browser observations and warnings separately. Font blockers or failed generation remain unmet even when other cards work.
