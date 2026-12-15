# Directory of people

Use when a request asks for a directory, annuaire or listing of people (practitioners, experts, members, vendors) on a Voxel site. Decide the record owner before proposing any structure.

## Settle two questions first

Ask them separately; the answers are independent and together decide the whole design.

1. **Who creates the listing?** The people themselves, or the owner (import, open-data feed)?
2. **What is the record?** A dedicated listing type modelled on the site's existing listing type, or the person's native `profile`?

| | Dedicated CPT, self-submitted | Dedicated CPT, imported | Role + native `profile` |
|---|---|---|---|
| Record creator | the person, through a public create-post form | the owner | the person, by registering |
| Directory at launch | empty | filled | empty |
| Moderation before publication | native: submission status `pending` | not needed | not available (see constraints) |
| Same URL hierarchy as existing listings | yes | yes | no, profile keeps its own URL |
| Several listings or locations per person | yes | yes | no, one profile per account |
| New post type | yes (`workflows/cpt-lifecycle.md`) | yes | no |

- When the site already has a listing type built this way (organisations, companies), default to **a dedicated CPT modelled on it**, including for self-registration: owners read "the same as what we did for X" as the simplest option, and it gives native moderation, the shared hierarchy and several locations. Offer role + `profile` as the lighter alternative, not as the default.
- Self-submission still needs an account: the role only decides who may create a listing, and the person is the listing's author. A role describes a user, not a listing.
- Never create accounts for people who did not ask: it is a consent and security problem. An imported directory has no accounts.

Resolve ambiguous audience words before designing: "private" may mean private-practice people (public directory) or a non-public directory (transactional recipe: noindex, sitemap exclusion, in-platform messages). State the reading taken and ask.

## Baseline read before recommending

First search the repo's issue tracker for an existing directory spec (`gh issue list --search "therapist OR thérapeute OR praticien OR directory"`). When one exists, it already decides the type key, parent rule, professions, taxonomy and display rules: align the plan to it instead of asking the owner again.

Read-only, on the target site:

1. Post counts per type and status, and the hierarchy tree, to see where listings would attach.
2. Fields of the existing listing type to model on, of `profile`, and of the types a listing would relate to. A bare `profile` (title only) means the blueprint has never been applied there.
3. The stored Voxel roles option, the user count, and whether WordPress-level registration is open.
4. The taxonomies attached to the existing listing type, with their term trees and counts.
5. The shared blueprints in Voxel Addon. Their relation targets are generic keys; compare them with the site's actual type keys and plan a site-scoped variant rather than hard-coding.
6. Existing territory or parent records that already carry a text section for these people with nothing behind it: that is the natural display slot.

## Showing people on territory pages

When listings are parented to communes like the existing listing type, wire them into the territory single, not a separate page per intent: the structure query and the practitioner query of a city share one page.

- Add the new type to the territory type's `hierarchy-children` relation targets; without it a children loop filtered on the new type stays empty.
- In the territory single, add card loops over the commune's children filtered by type (one per profession group) before the generic "how to consult" text, each hidden when empty; leave the existing listing loop untouched.
- Exclude the new type from the shared siblings section, which otherwise lists people as neighbouring territories.
- Build the card from the existing listing type's medium card.
- Keep one Person/Physician schema owner (the listing's own page); territory pages do not emit a second.

## Native settings to check before calling something work

Read the theme's submission and settings code before listing a behaviour as something to build; presenting a native setting as a chantier costs the owner a correction.

- **Moderation queue** is the listing type's submission settings: creation status `pending`, and update status `pending` (re-validate each edit) or `publish`. No code.
- **Notifications** on submitted, approved and rejected are native post events.
- What remains to build for self-submission is the type itself and the public create-post form.

## Shared type taxonomy

When the owner wants one classification for both listing kinds, rename the existing taxonomy key to a neutral one and add a second tree for the new kind, rather than creating a parallel taxonomy.

- The rename belongs to `workflows/cpt-repair.md` through the key-rename owner. Its preview is the first evidence: it reports term rows, storage locations, affected Elementor documents and key collisions, and defaults to preserving public URLs. Templates that read the type through the field key, not the taxonomy key, are unaffected.
- Keep the existing tree and its assignments untouched; add a new root with the new kind's terms as children, and attach the taxonomy to both post types.
- Whether a taxonomy field or terms filter can be limited to one branch is unproven: report it as an open capability question, because without it each form and filter shows the other kind's terms.
- A profession term replaces a separate specialty taxonomy; keep conditions or techniques as their own taxonomies.

## Constraints of the role + `profile` variant

Read from the theme source; re-prove in a browser during implementation and report as source-read until exercised.

- **A profile is always created published, and cannot be saved as draft.** Pending moderation fights the theme. Gate directory membership on the native verified signal instead, and verify after checking the professional identifier.
- **Native search filters have no role predicate.** Role exists only as a visibility rule, not as an index filter. If verification is granted only to the target role, verified is equivalent to listed.
- **One profile per account**, and the profile URL stays the profile type's own: list a person on a territory page through a relation, not by nesting.
- Check the first-party addon for existing profile hooks (publish on verification, thin-profile noindex overlay) and build on them.

## Broad versus regulated scope

When the owner widens the audience beyond a regulated profession (doctors → therapists at large), a registry identifier can no longer be mandatory. Request it where the profession has one and a declared qualification otherwise; verified then becomes a trust mark set after checking an identifier, separate from the approval that publishes a listing. Say plainly that this mark is the only thing distinguishing a registered professional from an unregulated practice, and leave the accepted-professions list to the owner.

## Paid, professionally verified directories

- Separate professional admission, listing moderation, one-off listing eligibility and recurring entitlements. Email confirmation, a native verification flag, a completed order and a paid plan do not substitute for admission. Give verified members no public badge when the policy excludes all unverified listings.
- Trace Voxel Paid Listings and Paid Memberships separately before proposing reuse. A paid package may allocate a draft during entry or checkout continuation, and native rejected-listing edits can require paid relisting. Define corrections that retain a valid slot before final refusal; prove that retry, refund, revocation and subscription cancellation each affect only the intended state. Source support is not sandbox acceptance.
- Keep professional verification evidence out of native registration profile fields and all public projections: Voxel's registration field saver writes to the native profile. Enforce eligibility server-side at checkout, writes and publication; private visibility alone is not authorization. For healthcare, default to factual listings and no paid prioritization, and keep profession-specific review and production payment authorization separate from specification and sandbox implementation.

## What to surface to the owner

- The directory starts empty: plan a visible registration call on territory and organisation pages.
- Reviews, ratings and paid ranking stay off unless explicitly requested.
- Legal and professional-ethics constraints on publishing professional data are the owner's review; flag them as unresearched unless researched.
- Open decisions to put in front of the owner, not to settle silently: which professions are in scope, whether edits return to pending, free or plan-backed listing, dedicated role or generic account.
- Dependencies to check before promising delivery: whether role entry URLs and registration policy work end to end, and whether a guarded writer exists for Voxel role configuration (a preview-only config command is not a writer).

## Interim waitlist before the directory ships

A landing page with a registration-interest form, reached from the header's announcement banner and a navbar link, can collect interest before the type exists. Route the page to `workflows/build.md` as content work, outside the directory spec.

- It is a waitlist, not account creation, while site registration is closed: say so on the page and in the success message, and promise only a later contact without a date. Use the owner's wording for the action (e.g. "s'inscrire", not "se pré-inscrire") everywhere: CTA, form title, banner label, FAQ, excerpt.
- Form: email first and required; profession and commune required only if they will steer rollout; name optional; no placeholders (they read as pre-filled). Copy the `ef-form` field/recipient shapes from a live export; recipient `source: user` keeps the owner's address out of the tree. Test with a real browser submit, then delete the stored test submission.
- Page copy is honest about the empty directory: no testimonials or patient-volume promises; real counts from the database, and check that figures shown locally also hold in production.
- Legal content (privacy notice, consent text, protected titles) is the owner's call; when the owner says they will handle it, build without it and list it as open.
- The banner and navbar link change the site-wide header: add them when the owner asks, as one guarded write to the header document (export preimage, validate, re-export to prove no concurrent edit, import, readback-equal, purge), then verify on home, archive, a single and the landing page that both lead there.
- Address practitioners in the banner's first words ("Vous êtes thérapeute en cabinet ?") so patients can ignore it; one link, dismissible. The banner's CTA is a standard EF button (`dynamic` variant by default) and dismissal persists across pages until the message or label changes; check both in a browser after enabling it.
- For "how many visits does the live site get", answer from the analytics owner: Umami when configured, otherwise the Voxel visit log per `using-umami` §No Umami on the site, stating that it counts only record views.
- When the owner asks for best practices first, delegate the primary-source research (peer listing pages, form guidance, waitlist honesty) and do the read-only site preflight meanwhile; write nothing to the site until the research returns.
- A draft page 404s publicly and on `?page_id=`; publish it (owner asked for the page) before browser acceptance rather than fighting preview auth.

## Acceptance shape

One browser journey with a disposable account. Self-submitted CPT: register, submit a listing, confirm absence from territory page, search, map and sitemap while pending; approve as administrator; confirm presence under each filter and on the related organisation page; reject or delete and confirm removal. Role + profile: same journey with verification in place of approval. Controls: a territory with no published people hides the section without a gap; each form and filter shows only its own taxonomy branch; a listing that showed its type before a taxonomy rename shows the same type at the same URL after it. Remove the fixture and confirm it left the index.
