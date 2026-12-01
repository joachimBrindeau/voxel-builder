# CPT Repair Workflow

Restore or extend an existing Voxel CPT/taxonomy definition, registration, search
configuration/index, or native template assignment/resolution. Compare the runtime
registry with the stored definition and its managed blueprint before deciding that a
missing runtime type is new. Only a genuinely new type goes to
[`cpt-lifecycle.md`](cpt-lifecycle.md); metadata-only convergence goes to
[`field-metadata.md`](field-metadata.md).

## Phase 1 — Resolve Owner and Baseline

**Entry:** Site and suspected CPT/taxonomy key are known; no mutation has occurred.

1. Read the managed registry/blueprint and runtime object (public/show UI/archive/
   rewrite/REST/supports/taxonomies). Record the actual template resolved on a
   representative URL; inspect published documents and Voxel-referenced revisions.
2. Freeze affected records across statuses (IDs, slugs, status and dates), sample field
   and relation data and rendered URLs, and capture search/filter/index evidence when touched.
3. Before applying an authorized repair, capture the full owned config and a restorable
   DB export. Follow the site's sanctioned command surface; baseline reads do not grant
   permission to write.

**Exit:** The persisted/runtime discrepancy and source owner are known; a mutating path
has a rollback file and written baseline.

## Phase 2 — Classify Fault Surface

**Entry:** Baseline identifies which layer owns each discrepancy.

1. Partition by owned delta; record handoff inputs and keep passing owners untouched:

| Source delta | Receiving workflow |
|---|---|
| CPT/taxonomy registration, definition, filter/order/index, native template assignment, or key | This workflow |
| Record values, dates/status, links or relations | [Curation](curation.md), including [date/status corrections](curation.md#date-and-status-corrections); use the editorial owner for new copy |
| Elementor tree content, loops or layout | [Build](build.md) for general data; use the [index](README.md) for narrow artifacts |
| Public archive/search document, URL or result behavior | [Archive/search](archive-search-pages.md) |
| Lean SEO projection/configuration | [Settings](settings.md) |
| Measurable cache or generated-asset bottleneck | [Performance](performance.md); a stale view alone is a freshness check, not a new task |

2. Give each separate task exact keys, IDs/URLs, baseline fingerprints and expected
   evidence. If none belongs here, stop after routing; do not apply a registry change.

**Exit:** Every requested fix has exactly one owner and only CPT-owned deltas advance here.

## Phase 3 — Repair the CPT Source

**Entry:** A CPT-owned delta is classified, authorized, and backed up.

1. Update the owning blueprint first when managed; reconcile the live config through
   [`command-surface.md`](../references/core/command-surface.md). For a new field on
   an existing type, use its [schema-only provisioning gate](../references/core/command-surface.md#schema-only-field-provisioning).
   Record backfill and public bindings are independently authorized handoffs, not steps
   of provisioning. Use the rekey section below for existing keys, never registry edits alone.
2. Preserve the registry storage type. For an exact replacement, follow the
   [single-field CAS gate](../references/core/command-surface.md#exact-field-replacement).
   Instantiate every changed field (including repeater children) in live Voxel and call
   its `sanitize()` with a representative valid value without persisting probe content.
   `select`/`multiselect` choices must be a list of `{value,label}` rows, not an object map.
3. For search definitions, verify the filter/order keys against live config. Recreate the
   index when its column schema changed, then reindex and prove the expected columns and
   indexed status. A command that rebuilds all managed types requires authorization for
   that scope; prefer the sanctioned target-scoped path when available. After any
   filter/taxonomy rename or deletion, use
   [Stored Search Config Drift](archive-search-pages.md#stored-search-config-drift) across
   every stored Elementor document; Elementor lint and the Voxel filters audit miss this drift.
   Hand off stale tree references with exact document paths to the archive/search or
   other tree owner. Include required reference repairs in the rename plan before apply.
4. For assignment/resolution repair, prove template eligibility and the chosen native role
   on real eligible and ineligible/sparse controls. When the assigned document is correct
   but its tree is wrong, hand off the exact document to its tree owner rather than
   rebuilding it here.

**Exit:** The approved CPT delta reads back; affected dependent work is verified by its
owner or remains explicitly pending/blocked.

## Phase 4 — Refresh Derived State

**Entry:** CPT source changes are applied.

1. Invalidate affected Voxel/object and LiteSpeed/page caches and confirm a fresh render
   path (cache-busted or known miss). Do not treat an `x-litespeed-cache: hit` as fresh proof.
2. If a handoff changed Elementor or Lean SEO output, require the receiving owner's
   regeneration/invalidation and read-back evidence; verify generated assets exist if affected.

**Exit:** A fresh render path is proven and affected generated assets are present.

## Phase 5 — Verify All Affected Surfaces

**Entry:** Applicable caches and derived indexes/assets are refreshed.

1. Verify live CPT runtime state and exact source config through the discovered
   read owner. Prove untouched records and unrelated config stayed unchanged;
   for schema-only provisioning, verify panels and the second preview per its gate.
2. Verify every affected URL when the record count is small; otherwise sample each
   template/path class. On touched surfaces assert no placeholder domains, tag leaks, stale
   text, duplicate mutually exclusive results, or old schema values. Check singles,
   archive/search, Markdown, sitemaps and permalinks as applicable; parse touched JSON-LD
   and compare its key nodes/properties with source data.

**Exit:** All applicable checks pass or remaining failures are listed with their blocker
and owning handoff.

## Renaming a CPT or Taxonomy Key

> Discover the supported rekey owner and current safety contract. Local
> `wpdev voxel:rekey --help` checks CLI registration, not live availability.
> Preview and apply must use the same reviewed scope. Block when no supported
> owner can preserve the required guards and recovery.

Renaming a key requires the discovered native rekey owner, not a registry edit.
The CLI forms below identify its plan, apply and verify operations; run them only
under an [approved scoped exception](../references/core/command-surface.md#wpdev-mcp-vs-cli)
with a reviewed plan, write-time guard and restorable backup. Otherwise block apply.
A Voxel key is simultaneously a `wp_posts.post_type` value, a dictionary key in
`voxel:post_types`, an embedded token in Elementor control *names* (`ts_filter_list__<cpt>`),
a MySQL table suffix (`wp_voxel_index_<cpt>`), a derived relation key
(`hierarchy-<cpt>-ancestors`), and an option/setting-name suffix. Editing one location
leaves a CPT that half-exists.

```sh
wpdev voxel:rekey <site> --from=<old> --to=<new>            # dry-run plan (default)
wpdev voxel:rekey <site> --from=<old> --to=<new> --apply    # backup, rename, rebuild, verify
wpdev voxel:rekey <site> --from=<old> --to=<new> --verify   # residual check only
wpdev voxel:rekey <site> --from=<old> --to=<new> --type=taxonomy
```

Two traps this command exists to prevent:

- **Public URLs follow the key, not the slug field.** Voxel only honours
  `settings.permalinks.slug` when `settings.permalinks.custom` is `true` (and
  `options.archive.custom_slug` only when `options.archive.slug` is `'custom'`). With the
  usual inert defaults, renaming the key moves every public URL even though a slug field
  holding the old value is still visible in the registry. `--urls=preserve` (the default)
  pins the old path by activating those switches; `--urls=follow` moves URLs deliberately
  and requires you to add redirects.
- **Grepping for the old key is the wrong success test.** `glossaire` is a substring of
  `glossaire_category`, a *different* taxonomy, and of unrelated relation keys and body
  copy. `--verify` instead proves completeness by idempotence (re-running the rule table
  must find nothing) plus delimited-identifier survival.

For recovery, use the reviewed backup/restore owner and account separately
for any index table introduced by the rename: a dump restore alone may leave
it behind. Confirm its identity and scope with the cleanup owner before removal;
stop if this recovery cannot be verified. The CLI output is recovery evidence,
not permission for a direct table drop.

To extend coverage, add the storage location to the rule table in
`cli/src/utils/voxel/rekey/rules.ts` — the single spec that both the dry-run and the apply
execute rather than editing the applier. Discover `voxel:rekey` through the
workspace command catalog for its current flags and execution eligibility.
This workflow does not authorize a denied command or bypass its guards.

## Common Pitfalls

- Voxel CPT config storage type matters; `wp option update --format=json` can break sites that expect a JSON string.
- Voxel can load malformed nested field definitions without failing until content is sanitized. Verify changed repeater children through the live field runtime; object-shaped select choices crash native `Select_Field::sanitize()`.
- Elementor revisions/custom-template references may still render even when the published template was patched.
- Escaped placeholders can appear as `https:\/\/example.com`, `https:\\/\\/example.com`, or plain URLs; search rendered HTML and DB values.
- If JSON-LD ignores a meta field, check whether the schema config uses a hardcoded `@value:` or the wrong source prefix.
- Page-cache hits can make successful fixes look unapplied; force a real cache miss before debugging code.
