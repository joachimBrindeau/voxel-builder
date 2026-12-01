# Elementor template and wrapper mutations

Use for changes to template ownership, reusable sections or wrapper settings. The [existing-data mutation contract](elementor-mutation-tools.md) owns preimages, authorization, writer selection and recovery.

## Duplicate-section removal

1. On the public consumer, resolve the selected section's node ID and Elementor document
   ancestor. Export that owner and the included template claimed to replace it through
   `elementor_export`; inspect actual bindings and destinations, not heading similarity
   alone. Distinguish the redundant local subtree from the retained template-reference
   host, even when both render the same subject.
2. Freeze the complete owner preimage and retained template separately. Locate exactly
   one target under its expected parent and record its original child index. Build the
   candidate by removing only that subtree; preserve parent settings, ordered remaining
   children and the template-reference host's complete settings and target ID. Reinsert
   the removed subtree at its original index in a candidate copy and require full
   type-sensitive equality with the preimage. This inverse check detects collateral
   changes that a missing-heading assertion cannot.
3. Refresh the authoritative owner before application and enforce its preimage through
   the [guarded mutation procedure](elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs).
   Validate and write through the supported owner; preserve a rollback export rather
   than rebuilding the section from memory. After a guard refusal, reconcile drift
   before preparing new bytes.
4. Re-export the entire changed owner and require exact candidate equality. Re-export
   the retained shared template independently and compare it with its own preimage;
   keeping its reference intact does not prove its content stayed unchanged. Complete
   lint and cache/derived-state refresh as separate gates.
5. On the canonical public consumer at desktop and mobile widths, require the removed
   section to be absent, the retained section to render once with the expected links,
   and no empty gap or horizontal overflow. Inspect settled screenshots and exercise a
   retained destination. For a shared owner, check another representative consumer and
   disclose the sample boundary; one record cannot establish every dynamic context.

## Donor-based single replacement

Use with [site port](../../workflows/site-port.md) for cross-CPT copying, including within one site.
Capture shared site context once; focus discovery on differing schemas, populated
records, assignments and dependencies.

1. Export donor/target trees and page settings, main/custom single assignments and
   recursively included templates. Inventory reverse references to superseded documents,
   including tab settings. Map populated target fields absent from the donor to retained
   native display locations or approved omissions; copying composition must not silently
   remove a target article, FAQ or sources. Freeze record-content preservation separately.
2. Capture multi-record field inventories through each `$post->get_fields()` repository,
   never by rebinding `$post->post_type->get_fields()` in a loop. Type-level field objects
   can cache the first record's values even after `set_post`; use per-post cloned fields
   and verify distinct known relation identities before trusting preservation baselines.
   Verify relation keys, cardinality and provider expressions from schemas and saved
   records. Compare direct relations with unions through related records before choosing
   statistic sources; equal counts can conceal different membership. Adapt headings,
   pluralization, related-item queries/cards and empty gates together. Remove filters
   redundant with the fixed target population. Preserve same-site shared IDs only with
   verified record/loop compatibility; cross-site media requires target attachment mapping.
3. For an explicit command-copy request, extract each complete donor `data` array to an
   immutable JSON file, then `cp <donor.json> <target-copy.json>` before adapting it.
   For a required saved-template copy, provision detached card slots through
   `wpdev voxel:cards <site> --type <target> --sizes <donor-sizes> --no-assign-main`
   (inspect current help and existing custom-slot effects first), and import each copy with
   `wpdev elementor:import <site> <detached-id> <target-copy.json>`. Re-export immediately
   and require type-sensitive complete-tree equality with the donor; record source ID,
   destination ID, role and equality per variant. Stage a single in an unassigned owner
   when an exact unadapted saved copy is required; otherwise retain the assigned owner's
   current valid tree until the reviewed adaptation is ready. A successful raw import
   proves copy persistence only, not target-context rendering or native-save preservation.
   Build one consistent map for cloned node IDs and row `_rid` values, including filter
   targets and aggregate `loops.<row-id>` references. Assert every target resolves to the
   intended cloned loop: donor data can already contain stale references, so mechanical
   remapping alone is insufficient. Validate the complete assembled candidate and bind
   independent review to those exact bytes before guarded application.
4. Prefer replacing a suitable existing assigned main owner over creating another parallel
   single. Apply/read back through the canonical writer and complete required derived-state
   refresh and public checks. Then detach superseded custom registrations and obsolete tab
   settings through their owning paths. Recheck reverse references immediately before
   retiring only authorized detached documents. Check exact published template-title
   uniqueness too: card scaffolding can leave a detached old document with the new card's
   name, and name-based includes then resolve fail-closed even when the numeric main role
   is correct. Treat a site-wide cleanup plan as evidence, not scoped deletion authority;
   if it includes unrelated candidates, use the supported explicit-ID retirement path
   for the authorized set rather than applying the whole plan. Verify main-role and
   name-based resolution afterward; revision pruning is not template retirement.
5. When adding a standalone target article from a donor collection wrapper, reset its
   grid to the intended reading width; a single child in a retained `0.5fr 1fr` grid
   occupies only the first track. Check overlapping related-item and hierarchy sections
   against actual destinations and omit duplicate navigation while retaining coverage.
   Test rich and sparse target records at desktop/mobile widths: record-owned H1, retained
   article, own sources/FAQ, target navigation, media, empty gates and overflow. Expand FAQ
   answers and compare complete text plus actual paragraph/emphasis/list elements. Verify
   loop membership as well as cardinality against current target relations; compare first
   page size with the configured page size and total, traverse pagination for missing or
   duplicate members, and exercise filtering/clearing. Donor counts are not target expectations.
6. Check sections after loops for context leakage and click related destinations. Reconcile
   requested all-record coverage against the canonical URL inventory separately from sampled
   visual/interaction checks. At handoff compare untouched records, donor and shared trees
   against preimages. Report preparation, application/readback, retirement and browser verdicts
   separately; a pending review or passing validator leaves replacement unfinished.

## Peer-matched field explanations and reusable sections

1. Export the supplied document and locate the exact node. Inspect the exemplar's
   complete heading/body rows and the target rows' question/content bindings. Capture
   the settled public baseline on a populated record; a library preview can lack record
   context and cannot establish whether the dynamic text works.
2. For accordion-to-expanded parity, clone the exemplar's native heading and rich-text
   body shapes for each target field. Move that accordion's label binding into the
   heading value and retain its content binding in the body. Preserve the exemplar,
   field order and unrelated settings; regenerate cloned row IDs and remove obsolete
   accordion-only presentation by constructing from the exemplar rather than merely
   switching `kind`. Match the exemplar's semantic tag and style, not a guessed default.
3. Resolve requested reusable sections in the destination library before creating new
   ones. For a cross-site section absent from the source library, inspect its active
   single template for an embedded section. Extract the exact section when reuse is
   requested, preserving repeater context and native empty gates; do not duplicate a
   whole article template to obtain one FAQ.
4. Inspect the destination CPT's field definitions separately from the template tree.
   A copied `@post(sources)` or `@post(faq)` binding does not provision its repeater.
   Keep schema provisioning and content backfill as explicit handoffs; never copy donor
   answers or bypass empty gates just to make the section appear. Report absent-field
   and empty-record cases distinctly from a failed template inclusion.
5. Insert references as empty `ef-wrapper` hosts in `mode: template` with verified
   destination `template_id` values. For an instruction such as before Related, resolve
   that semantic anchor's node and parent, then insert ordered sibling hosts immediately
   before it. Preserve shared-template ownership rather than copying its children into
   every consumer. Prove full-tree equality after reversing only the approved row and
   host changes, then follow the [guarded mutation procedure](elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs).
6. Re-export and compare the saved tree, core state and reused templates separately.
   Reload Elementor and verify the in-memory host order and IDs. On a public populated
   consumer, require each question heading and complete rich body, no remaining target
   accordions, no literal dynamic tags, and desktop/mobile bounds and readable paint.
   Transparent template hosts may emit no host `data-id`; verify included content and
   its native gate instead of treating the missing host element as a rendering failure.
   Classify a correctly hidden empty section as hidden, not as a visible-section pass.

## Static references to native Sources repeater

1. Export the live page, native record data and existing shared Sources template.
   Extract the legacy card's ordered title/URL pairs into a ledger; reconcile its
   count and unique destinations in code so migration cannot silently drop references.
2. Inspect the target's live repeater definition. Research missing metadata from the
   exact official documents and publisher notices; distinguish institutional authorship
   from website publishing responsibility. Use publication/update or effective-version
   dates, never retrieval dates, and leave unverified fields empty. Preserve functioning
   source URLs even when they redirect to versioned document URLs.
3. Back up, prepare and apply only the Sources field through `voxel:apply-content`.
   Read back the complete record before touching the builder. Voxel may omit empty
   optional child keys: accept only that observed omission for explicitly empty input
   cells; require every populated value, row order/count and unrelated field to match.
4. Re-read the builder after the field write and research interval; an earlier prepared
   tree may now be stale. Replace only the legacy references card with a native
   `ef-wrapper` in `mode: template`, binding the verified shared template ID. Reuse a
   working inclusion's current envelopes, give the host a unique ID, and keep its
   `elements` empty. Preserve surrounding FAQ/content and the shared template itself;
   copying the template's children would create a second maintenance owner.
5. Prove the single-node delta, validate, then prepare/dry-run/apply through
   `elementor:apply-data` with a new private rollback bundle. On preimage refusal,
   follow [guarded recovery for surgical repairs](elementor-mutation-tools.md#guarded-recovery-for-surgical-repairs); retain separately verified field writes instead of
   replaying them or restoring the whole database. Read back the entire tree and shared
   template, then run live lint and `wpdev rebuild <site> --only purge`.
6. In desktop/mobile browsers, require the old card to be absent and the rendered
   unique destination list to equal the ledger in order. Count unique URLs separately
   from anchors: the shared template can link both title and URL for each source.
   Inspect the first and last entries, metadata, bounds and actual destination clicks.
   Report inherited title truncation separately from successful no-overflow checks;
   DOM text presence alone does not prove a complete title is readable.

## Responsive wrapper settings

1. Resolve the active template and root wrapper, then export its complete responsive
   setting before changing framework code. Inspect every stored breakpoint: an explicit
   tablet/mobile false overrides an enabled desktop value, so desktop success alone
   does not establish that padding is enabled throughout the responsive layout.
2. Change only the requested breakpoint cells inside their existing typed envelopes;
   preserve already-correct cells and inherited values outside the requested scope.
   Reverse those cell changes in a candidate copy and require full typed-tree equality
   with the preimage before using the guarded writer.
3. After readback and purge, measure computed padding on the actual rendered wrapper
   at desktop, tablet and mobile widths. Use its real `data-id` and semantic element;
   inspect screenshots and horizontal bounds separately from the stored switch.

## Site-wide wrapper-tag revisions

For fullscreen roots, inspect both stored tag and effective mode-forced tag before choosing a repair. Fullscreen renders `main` even when Tag is absent or says `div`; changing that cell to `div` cannot remove a nested main. When the document landmark detector recognizes an explicit main root, storing `tag: main` can preserve fullscreen layout while suppressing its redundant outer landmark. Verify the installed detector, unique IDs, computed geometry and browser workflow before accepting this native-data repair. Audit inline repeated cards too: a fixed Name on a card can duplicate IDs even when its loop host has dynamic identity; remove an unused fixed Name rather than changing the loop renderer without evidence.

1. Enumerate documents with `elementor_pages`, exclude `type: revision` from the
   current-document set, and classify trash and drafts explicitly. Export each
   in-scope owner with `elementor_export`; persist and aggregate a ledger keyed by
   document ID and node ID. For root-only requests inspect the exported `data`
   collection itself, not every descendant. Record native `_cssid.value`,
   `editor_settings.title`, current `tag.value`, parent, proposed tag, reason and
   included-template target. Compare exact decoded values rather than searching
   serialized JSON for a label. Reconcile unique exported IDs with the enumerated
   set before claiming all-document coverage. Inspect drafts separately; leave
   other agents' active fixtures and historical documents outside the write set.
   Partition matches into already-correct and needing-change sets before preparing
   mutation artifacts; when the latter is empty, finish with public verification
   rather than rewriting or pruning correct documents.
2. Classify tags from the actual content and inclusion graph. Apply the SKILL.md
   direct-main rule; keep deeper grids, pagination shells, and template-loop hosts
   neutral unless their rendered scope warrants a semantic element. Do not use
   `article` on a collection shell to claim article semantics for its results.
   Avoid duplicate sectioning when a reusable template's sole card already owns
   that same semantic content unit.
3. Freeze a tag-only allowlist and any necessary navigation-name attributes. Use
   native `attributes` → `key-value` → `string` envelopes for `aria-label`; absence
   from a widget-specific prop listing alone does not establish that inherited
   native attributes are unsupported. Validate the actual save/runtime contract.
4. Capture DOM text, headings, links, wrapper tags, computed grid/padding, and
   representative desktop/mobile screenshots before writing. Tag changes can
   activate tag-specific CSS, so unchanged layout settings do not prove unchanged
   spacing. In EF, direct-main `header`/`section` wrappers inherit native section
   rhythm unless their responsive padding explicitly opts out; classify that
   measured spacing change separately from unintended content/layout drift rather
   than adding compensating CSS or silently claiming pixel equality. Keep unrelated
   heading corrections outside a tag-only change.
5. Re-read the authoritative stored document immediately before mutation and
   enforce its preimage. On mismatch, compare the drift before classifying it as
   concurrent editing or normalization; never erase it with an old full export.
   If the same nodes, tags, or hierarchy changed, pause and coordinate ownership
   before replanning. A failed preimage check proves refusal, not a completed edit.
6. Apply through the canonical owner in the [existing-data mutation contract](elementor-mutation-tools.md). Read back every changed
   document and require all differences to match the tag/attribute allowlist.
   Re-enumerate wrappers to prove coverage, then verify main uniqueness,
   direct-main tags, absence of nested headers, localized navigation names,
   text/link preservation, and layout in the real browser. Bind each expected root
   to its actual `data-id` and require it to be a `main`, exactly one document
   `main`, and zero `main main` descendants. Inspect actual IDs separately: a
   suffixed ID such as `main-2` alone proves neither a duplicate nor a missing
   landmark. Report whole-corpus stored coverage separately from sampled public
   consumer checks, including for a no-op. Treat a normalized-away explicit `div`
   as the existing schema default, not automatically a missing tag.

## Dynamic template references

Use this recipe to collapse N per-type template wrappers (each gated on
`@post(post_type.key) is_equal_to <type>`) into one host.

1. `template_id` accepts a numeric ID or a template name, and is a direct-`vx` prop.
   The single replacement host keeps `mode: template` and stores
   `template_id: {"$$type":"vx","value":"@post(post_type.key)-large"}`; drop its
   per-type `behavior` gate and the sibling wrappers. Leave the loop wrapper, its
   query and every node outside the loop's children untouched.
2. Names resolve fail-closed: only an exact, unique, *published* `elementor_library`
   title matches. A missing, draft or duplicated title resolves to 0 and the host
   renders nothing, with no error and no lint finding. List library titles
   (`wpdev wp <site> post list --post_type=elementor_library --fields=ID,post_title`)
   and check for duplicate titles before relying on a convention.
3. Build a per-type ledger before writing: old wrapper's template ID/title versus the
   title the expression yields for that type. Classify each type as same template,
   different template (for example an assigned `<type>-card` replaced by an existing
   `<type>-large`), or no matching name. The Voxel `card` role and the naming
   convention are independent, so a type can have an assigned card and still lack
   `<type>-<size>`. Include types absent from the old wrapper list: the dynamic name
   also newly matches them. Report the different and missing rows with the change;
   creating or renaming templates to fill gaps is a separate, approved step.
4. Prove resolution per type with a read-only `wpdev wp <site> eval-file` probe before
   the write: for one published record per type, `\Voxel\set_current_post()`, render
   the expression through `\Voxel\render('@tags()…@endtags()')`, pass it to
   `ef_template_reference_id()`, and render a throwaway `\EF\Elements\Wrapper` with
   the `vx` cell via `ef_capture_output`. Nonzero ID plus non-trivial HTML is the
   positive control; a type without the template is the negative control.
5. Capture the rendered section per representative URL before writing (HTTP status,
   presence, card count, links, SHA-256 of the section HTML, tag-leak check). After
   apply and purge, same-template types must hash identically; only the ledger's
   different-template types may differ, and those need desktop/mobile browser
   acceptance. Record URLs where the section is gated off as not exercised rather than
   passed. Find consumers by searching `_elementor_data` for both the numeric ID and
   the template title: name references are invisible to an ID-only scan.
6. Apply as a reviewed data-only change: strict `elementor:validate --file`, then
   `elementor:apply-data --prepare` → dry-run → `--yes --rollback <new path>`. Prove
   the delta by restoring the loop's original children in a copy of the readback and
   requiring equality with the preimage.
7. A dynamic name is known only while its loop item renders, so static asset and
   preload discovery cannot see the target. Check painted card styling in the browser
   on a type that changed template instead of assuming head-time CSS covered it.

Non-interactive pitfalls on this path:

- Keep the manifest's current-document preimage and rollback bundle without pruning
  revisions. Check `_edit_lock` and compare any `<id>-autosave-v1` with the stored tree.
  If editor work conflicts, reconcile with its owner before writing; preserve the
  autosave and make sure the editor reloads the verified current document before Save.
- `wpdev rebuild <site> --only purge` runs for minutes and floods stdout with spinner
  frames. Redirect it to a scratch log, give it a long timeout, and read the
  `Rebuild complete` line after stripping carriage returns; a truncated tail is not a
  purge result.

## Card author visibility by host page

For a preview-card author row hidden on profile pages, use the native row behavior query with a render-scope predicate `@site(queried.post_type)` equal to `profile` and `render_behavior: hide`. Confirm the queried-object provider is active: `@post(post_type.key)` follows the card's loop item, not the host page. Verify both profile and non-profile contexts, and inspect the actual consumer template ID first; a profile list explicitly using `post-medium` cannot exercise a condition added only to `post-large`. Do not silently reassign that list to obtain acceptance.
