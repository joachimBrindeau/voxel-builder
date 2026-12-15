# Reference Finder

Use this index for a narrow topic lookup after routing, or for a lookup-only question.
[SKILL.md](../SKILL.md#primary-route-ownership) owns intake and route precedence.
The [workflow index](../workflows/README.md) owns workflow scope and exit artifacts;
the selected workflow owns the steps and required reads. This page points to reference
owners. Use family indexes for complete catalogs. The [role index](subagents/README.md)
owns named brief discovery for workflow-declared fan-out.

## Core contracts (`core/`)

| Look up | Reference owner |
|---|---|
| Required safety rules and completion checks | [Core rules](core/rules.md) |
| Command selection, MCP/CLI boundaries, or retired verbs | [Command surface](core/command-surface.md) for skill operations; [wpdev ops](core/wpdev-ops.md) for general site/DB operations; [wpdev coverage](core/wpdev-coverage.md) for the command inventory |
| CPT blueprint JSON vs. page-plan Blueprint | [CPT JSON skeleton](core/blueprint-format.md) for type registration; [page-plan contract](core/page-plan-contract.md) for section artifacts; [archetypes](core/page-plan-archetypes.md) for layout and vocabulary choices |
| Which checks apply, and what evidence do they require? | [Criteria](core/criteria.md), the human view linking to the canonical machine catalog and schema |
| Complete-site journeys, integration and shared-surface ownership | [Site composition](core/site-composition.md) |
| Batches, waves, return envelopes, retries, and centralized writes | [Bounded atomic dispatch](core/parallel-dispatch.md) |
| Existing Elementor data: baseline, writer choice, review, or rollback | [Mutation tools](core/elementor-mutation-tools.md); [build troubleshooting](core/build-troubleshooting.md) for conditional failures |
| Full-tree import, native Publish/Update, or a schema-default change | [Document import and save preservation](core/elementor-document-save.md) |
| PHP patcher, raw compare-and-set, or the storage writer policy | [Surgical mutators](core/elementor-surgical-mutators.md) |
| Donor replacement, shared sections, responsive wrappers or landmarks | [Template and wrapper mutations](core/elementor-template-mutations.md) |
| Card labels, Fields, tooltips or action groups | [Card row mutations](core/elementor-card-row-mutations.md) |
| Comparison tables, preview-card surfaces or row media | [Card surfaces](core/elementor-card-surfaces.md) |
| Filter option labels/media, source readiness or profile collections | [Filter mutations and readiness](core/elementor-filter-mutations.md) |
| Where is a saved Elementor setting enabled? | [Saved setting inventory](core/saved-setting-inventory.md) |

## Elementor Framework (`ef/`)

| Look up | Reference owner |
|---|---|
| Widget choice, atomic envelopes, reserved cells, or per-widget props | [Widget index](ef/widgets.md) routes to widget details. Use the [generated widget tables](ef/ef-widgets.md) and [schema mirror](ef/widget-schemas.json) offline; inspect the live schema for site-specific registration. See [schema ownership](ef/ef-authoring-ssot.md#schema-ownership). |
| Shared Parts | [Parts index](ef/ef-parts.md): [base/render contracts](ef/ef-parts-core.md), [media, navigation and generated Part catalog](ef/ef-parts-media-nav.md), [generated row schemas](ef/ef-parts-row-surfaces.md) |
| `ef_*` helper signatures | [Helper index](ef/ef-helpers.md): [atomic/settings](ef/ef-helpers-atomic-settings.md), [loops/actions](ef/ef-helpers-loops-actions.md), [layout/assets](ef/ef-helpers-layout-assets.md), [data/forms/admin](ef/ef-helpers-data-forms-admin.md) |
| `ts_actions` and navbar CTA action cells | [Action catalog](ef/actions.md) |
| Preview card sizes, registration, and scaffolding | [Card scaffolding](ef/card-scaffolding.md) |
| Palette, system slots, and `_light` tints | [EF color tokens](ef/ef-color-tokens.md) |
| Section backgrounds or masonry vs. explicit grid spans | [Section rhythm](ef/section-rhythm.md) for backgrounds; [masonry and bento](ef/masonry.md) for grid choice |
| Composing dynamic text with fallbacks, numbers, or relations | [Dynamic text cookbook](ef/dynamic-text.md) |
| Editor iframe, preview refresh, or teardown | [Editor runtime](ef/ef-editor-runtime.md) |
| Copying an Elementor subtree: IDs, setting ownership, and verification | [Template transplant notes](ef/template-transplants.md) |

## Voxel platform (`voxel/`)

| Look up | Reference owner |
|---|---|
| Registered field keys and exact native configuration | [Field types index](voxel/voxel-field-types.md): [core inputs](voxel/voxel-field-types-core.md), [advanced types](voxel/voxel-field-types-advanced.md), [selection/configuration patterns](voxel/voxel-field-types-patterns.md). Use the [field inventory](voxel/voxel-field-inventory.md) for native and add-on availability. |
| Viewer/role-based field visibility | [Visibility rules](voxel/voxel-field-visibility.md) |
| Definition descriptions, placeholders, or bounds | [Field metadata semantics](voxel/field-metadata-spec.md) points to the machine policy and operations; stored record values are separate. |
| Dynamic tags | [Dynamic tags index](voxel/voxel-tags.md): [expressions and modifiers](voxel/voxel-tags-expressions.md), [runtime loops, visibility and feeds](voxel/voxel-tags-runtime.md) |
| Authoring EF/Voxel loops, count sources, or hierarchical menus | [Loop authoring](voxel/voxel-loop-authoring.md) |
| Search | [Search index](voxel/voxel-search.md): [filters, sorts and query context](voxel/voxel-search-query.md), [index tables and maps](voxel/voxel-search-index-maps.md) |
| Timeline | [Timeline index](voxel/voxel-timeline.md): [walls, reviews, comments and follows](voxel/voxel-timeline-social.md), [messages and notifications](voxel/voxel-timeline-messaging.md) |
| Commerce | [Commerce index](voxel/voxel-commerce.md): [products and bookings](voxel/voxel-commerce-products.md), [memberships and paid listings](voxel/voxel-commerce-plans.md), [payment providers](voxel/voxel-commerce-payments.md) |
| Platform | [Platform index](voxel/voxel-platform.md): [types, taxonomies and roles](voxel/voxel-platform-content-model.md), [widgets and relations](voxel/voxel-platform-widgets-relations.md), [auth, media and async runtime](voxel/voxel-platform-runtime.md) |
| Voxel `ts-*` widget settings, including `ts-create-post` | [Theme widget reference](voxel/ts-widgets.md) |
| Which template wins, which records use it, or how can a Main assignment appear in another editor tab safely? | [Template resolution](voxel/template-resolution.md) for options, assignments and revisions; [template eligibility](voxel/template-eligibility.md) for active owners and record linkage; [editor projection](voxel/template-resolution.md#editor-discoverability-versus-registration) for view-only discoverability |
| Native review lifecycle, rating profiles, imported reviews or upgrade tests | [Review architecture](voxel/voxel-timeline-social.md#review-architecture-and-verification): [native source snapshot](voxel/voxel-timeline-reviews.md), [category profiles](voxel/voxel-per-category-rating-profiles.md), [imported rows](voxel/voxel-imported-reviews.md), [verification matrix](voxel/voxel-review-verification.md) |
| Regional service filtering or private account proposals scoped by relation | [Regional service filters](voxel/voxel-loop-authoring.md#regional-service-filters); [private owned relation constraints](voxel/voxel-loop-authoring.md#private-owned-relation-constraints) |
| New-CPT prerequisite failures, lifecycle recovery, or private RFQ/ticket variants | [CPT preflight](../workflows/cpt-lifecycle.md#phase-0--prerequisites) owns plugin prerequisite checks; [lifecycle operations](voxel/cpt-lifecycle-operations.md) covers operational details; [transactional CPT recipe](voxel/transactional-cpt-recipe.md) covers variant deltas. |
| Which Voxel release added a feature? | [Changelog lookup](voxel/voxel-changelog.md) |
| Generated assets, relation N+1s, or cache behavior | [Performance patterns](voxel/performance-patterns.md) |
| Who owns this database state, and is it an orphan? | [Cleanup ownership matrix](voxel/database-cleanup.md) |

## Lean SEO and editorial references (`voxel/`)

| Look up | Reference owner |
|---|---|
| Metadata, generated OG cards, JSON-LD, Markdown, crawl/permalinks; or site-wide redirects, tags, media, maintenance and purge | The [settings surface table](../workflows/settings.md#route-table) already indexes the module references. [Settings substrate](voxel/lean-seo-settings-substrate.md) explains the shared store, field catalog, and token dialects. |
| Lean SEO PHP source, hooks, or portability | [Plugin internals](voxel/lean-seo-plugin-internals.md) and the [crawl/permalink/linking source map](voxel/lean-seo-crawl-permalinks-linking-reference.md); [source engineering](voxel/lean-seo-source-engineering.md) covers portability and quality gates. |
| Voxel landing/archive collision or redirect diagnosis | [Voxel/Lean SEO routing notes](voxel/voxel-lean-seo-routing.md) for symptoms; use the redirect repository contract from the settings surface table above for any write. |
| Effective description source, bulk range audit, generation, or author-bio truncation | [Excerpt and description reference](voxel/lean-seo-excerpt-meta-descriptions.md) for source selection, generation and truncation; [bulk range audit](voxel/lean-seo-excerpt-bulk-range-audit.md) for corpus-wide classification. |
| Editorial trust, upstream SEO methodology, and human-prose review | [SEO authoring](voxel/claude-seo-authoring.md) |
| Glossary field model or DefinedTerm JSON-LD | [Defined-term recipe](voxel/seo-defined-terms.md) links to the graph and verification reference. |
| Evidence for exact `sameAs` equivalence | [Identity linking rules](voxel/sameas-identity-links.md) |
| Visible question/answer rows or an above-article summary | [FAQ standard](voxel/faq-authoring.md) for Q&A; [key takeaways standard](voxel/key-takeaways-authoring.md) for bullets and TL;DR |
| City-child uniqueness, URL, and `areaServed` | [Geolocated service reference](voxel/seo-geolocation-pages.md) |
| Site-specific content-image direction and QA | [Image generation reference](voxel/image-generation.md); [editorial run gates](voxel/editorial-image-run-gates.md) for per-record art direction, QA, and handoff |

## Curation, audit, and verification

| Look up | Reference owner |
|---|---|
| Curation commands, field semantics, record lifecycle, merge/delete, or bulk rich-text formatting | The [curation workflow's reference index](../workflows/curation.md#reference-index) owns that list. |
| Corrupted copy or surgical repair | [Content surgery](curation/content-surgery.md): [backup diff and restore](curation/backup-diff-and-surgical-restore.md), [dynamic field ownership](curation/voxel-dynamic-content-surgery.md), [telegraphic fragment harness](curation/telegraphic-fragment-repair-field-harness.md), [French copy corruption patterns](curation/klarc-french-copy-corruption.md) |
| Site-wide marker cleanup | [AI-marker cleanup](curation/sitewide-ai-marker-cleanup.md) |
| Audit severity, confidence, and evidence brief templates | [Audit brief templates](audit/briefs.md); named role contracts are separate. |
| Session isolation, render capture, computed layout assertions and migration baseline | [Browser protocol](verification/browser.md) |
| Capture receipts, compare confidential URLs, test text preservation or reconcile runtime drift | [Browser evidence](verification/browser-evidence.md) |
| Sticky layouts, metadata cards or painted reading measure | [Layout patterns](verification/browser-layout-patterns.md) |
| Pointer and keyboard journeys, dialogs, focus, Back or date controls | [Navigation and input](verification/browser-navigation.md) |
| Product promises, managed legal shells or generated hub projections | [Product and managed surfaces](verification/browser-managed-surfaces.md) |
| Image fitting, lightbox, external playback, consent requests or maps | [Media, carousels and maps](verification/browser-media.md) |
| Origin vs. edge, optimizer CSS or deployed uploads | [Delivery verification](verification/browser-delivery.md) |
| Preserve behavior while repairing existing data | [Behavior contract](verification/behavior-contract.md) |
| Date/range controls and URL round-trip | [Interval filter acceptance](interval-filter-acceptance.md) |
| Visible-copy checks and correction evidence | [Content quality checklist](verification/content-quality-worker.md); use its evidence checks under the selected workflow's write authority. |

## Icons, templates, and workflow assets

| Look up | Reference owner |
|---|---|
| Material Symbols names, stored values, and catalog search | [Material Symbols index](icons/material-symbols/README.md) for the generated inventory and repair; [curated picks](icons/material-symbols/top-picks.md) by use case. |
| Optional native `icon` children bound per Voxel repeater row | [Repeater-row icon binding](icons/material-symbols/lookup-and-repair.md#bind-icons-per-voxel-repeater-row) |
| Taxonomy **term** `voxel_icon` metadata across EF packs | [Populate taxonomy term icons](icons/material-symbols/lookup-and-repair.md#populate-taxonomy-term-icons) owns this narrow procedure designated by SKILL.md; it is not a Material Symbols-only lookup. |
| Saved section starters or current widget fixtures | [Template store](../templates/README.md) links its catalog; [example inventory](../examples/README.md) owns fixture provenance. Both are starting data, not schema authority. |
| Which tags or literals can survive template sanitization? | [Placeholder policy](templates/placeholder-policy.md) |
| Organization profile prompts and schemas (`organization/`) | [Organization workflow's required references](../workflows/organization-profile.md#required-references-and-contracts) own the global prompt and four lane contracts. These are workflow assets, not reusable named role briefs. |

Put catalog detail in its family index, workflow steps in their workflow, and leaf
interfaces in their named briefs. When a reference is not linked by SKILL.md, a workflow,
or the role index, add a topic link here in its family so the flat discovery gate can
find it. Keep optional cross-links distinct from required workflow reads.
