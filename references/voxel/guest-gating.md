# Guest gating for directories (registration walls)

For feed limits and optional overflow content, start with **EF capability** and the **Staging change recipe**. For a registration wall, also apply the sign-in design, SEO and map guidance below.

## User preferences (standing)

- When the user names a mechanism ("auth-wall the feed", "count clicks"), design that mechanism. Give the SEO trade-off once, then build what they asked for. Don't keep re-proposing a different pattern such as action-gating.
- Gate the **depth of a feed**, not the record pages. Signed-out visitors see up to N cards. For registration, explicitly choose a sign-in card as the overflow template; it occupies slot N+1 only when more results exist. Signed-in visitors get pagination, filters and sorting unchanged.
- For registration, use a **real, editable EF sign-in card** in the next grid slot, never a full-row banner. Preserve the latest saved design, including separate Login and Register actions. Use native EF variants and top-edge media, not gate-specific CSS. When a card serves different content types, use “results” rather than “companies” in the `{total}` heading.
- Meter **interactions**, not positions. On a gated feed's map every pin is real, and each pin preview opened counts; after the free openings, a click opens sign-in. Locking pins by list position was rejected.
- On Cosmetic Labs, limit public company feeds to 3 guest results when linked to a map and 5 otherwise, with the sign-in card in the next slot when more companies exist. Verify the map source’s feed target and meter, not just the presence of a map on the page: an independent location map does not establish a binding. Preserve all pins. Classify by the loop’s actual records, not the page URL: keep company relations on service and region pages gated, but leave services, regions, mixed collections and all other non-company feeds open. Check each grid independently on a mixed page, including its filters and pagination. Keep the plugin default off. Do not pad short lists or gate navigation, galleries, video chapters or account-only loops. Verify a broad search, a single result, clearing filters and a page-2 URL after async loading settles.

## SEO rules (primary-source backed)

| Pattern | Effect | Verdict |
|---|---|---|
| Full login wall, bots included | 401/403 pages drop out of the index; a 200 login page gets folded together as duplicates or treated as a soft 404 | Never for ranking pages |
| Wall for users, full content for verified bots | Allowed only with `isAccessibleForFree:false` + `hasPart.cssSelector` markup (this covers free registration walls and the `WebPage` type), flexible sampling (meter or lead-in), and bots verified by reverse+forward DNS or Google's published IP ranges, never by UA string | Doable but risky. It needs per-visitor responses, so the CDN cache must be split |
| Same HTML for everyone, capped depth (first N cards + sign-in card) | No cloaking and one cacheable anonymous variant. Cost: crawlers lose feed links past N, so records must stay in the XML sitemap and linked from other records | Preferred |
| Modal overlay over indexed content | Hits Google's intrusive-interstitial rule | Avoid |

The doctrine.fr mechanism (observed): a server-side IP meter of one free decision. Over quota it sends a 302 to a separate noindex signup page, with a captcha "view without an account" escape route. It has no paywall markup, and its bot recognition is done server-side. Copy the idea of a meter, not the 302 or the missing markup.

## Before gating

1. Size the stakes first: Search Console clicks by page type (records, geo hubs, services), the share of record clicks that are brand-name lookups, and current sign-ups (which need an analytics event).
2. Close bypasses. Anonymous REST collections must not expose the data being gated. Voxel public CPTs expose `voxel_fields` over `wp/v2`, so check `/wp-json/wp/v2/<cpt>?per_page=50` anonymously.
3. Add analytics events for "gate shown" and "sign-in clicked" before launch, or the effect can't be measured.

## EF capability

- Treat `guest_limit` as the signed-out result cap, not the page size. Blank or zero means unlimited. The editor previews the guest state. In pagination mode, a positive limit suppresses the guest pager and collapses later page requests to the first window with the base canonical, even without an overflow template.
- The cap has to hold on the asynchronous feed routes too (filter results, filter options). A server-side map pin-preview meter applies only to maps bound to a gated feed. Its state is keyed by a salted IP hash plus the feed identity, with a 30-day window; re-opening a pin is free and meter responses are `no-store`.
- Trace each loop to its immediate feed owner (Block, Pagination, Carousel or Masonry). For a looped Template wrapper, keep the repeated result template on the child and set `guest_limit` and `guest_template` on the parent. A visible limit field alone does not identify a feed. For editor visibility checks, follow `elementor-editor-runtime-debugging`.
- Keep `guest_template` optional and independent of authentication. A saved template may contain ordinary content without a heading or action. Put `{total}` in its text for the matching count. When the goal is registration, author a heading and native Log in or Register actions in the template and verify the return to the same feed. Check the installed renderer before relying on an empty selection; older builds may inject a sign-in card.

## Staging change recipe

1. Read the parent’s saved limit and overflow reference. Apply only the approved delta through the [guarded writer](../core/command-surface.md#write--verify), retain the rollback bundle, read back and purge. Use disposable fixtures for alternate configurations.
2. In a signed-out browser, scope counts to the specific grid. With more than N matches, expect N real cards and, only if configured and renderable, one `[data-ef-guest-gate]` immediately after them. Verify distinctive template text and the resolved total. With no template, count the real cards independently of the absent marker: the cap must still hold without a placeholder or built-in prompt.
3. Filter to exactly N and fewer than N matches: neither should show overflow. Clear the filter and check the restored result count and slot after asynchronous updates settle. For pagination, confirm a `?ef_page_<id>=2` request shows the same first window with the base canonical. Verify normal pagination in a signed-in session.
