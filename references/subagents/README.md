# Named Specialist Briefs

Use this index when the selected workflow declares named fan-out. The workflow owns
when to delegate and the acceptance gates; the linked brief owns the leaf inputs,
allowed tools, and role-specific output. [Bounded atomic dispatch](../core/parallel-dispatch.md)
owns batching, waves, retry limits, aggregation, and centralized writes. Use its
[common return envelope](../core/parallel-dispatch.md#required-leaf-envelope) with the
payload required by the declaring workflow and brief. The main agent owns authoritative
writes, reconciliation, and final verification.

## Role index

| Leaf | Brief | Result |
|---|---|---|
| One document's Navigator labels | [`node-name-author`](node-name-author.md) | Complete one-word naming map with dependency constraints |
| Page or template context and tier inventory | [`voxel-page-auditor`](voxel-page-auditor.md) | Read-only global findings and a manifest for downstream leaves |
| One widget's settings, DOM, or planned JSON | [`voxel-widget-builder`](voxel-widget-builder.md) | Audit findings or scoped build JSON, in the dispatched mode |
| One approved Elementor finding | [`voxel-elementor-fixer`](voxel-elementor-fixer.md) | Scoped repair material and verification plan |
| Exact widget, field, or schema question | [`voxel-schema-detective`](voxel-schema-detective.md) | Read-only, source-backed answer |
| One Plan Document criterion | [`voxel-plan-reviewer`](voxel-plan-reviewer.md) | Adversarial finding, not a plan edit |
| One planned section's layout | [`voxel-layout-architect`](voxel-layout-architect.md) | Layout map, not widget content or tree assembly |
| One plan's production phrasing | [`voxel-heading-curator`](voxel-heading-curator.md) | Peer-backed heading palette, not new copy |
| Entity, relation, taxonomy, profile, or user scope | [`voxel-curator-agent`](voxel-curator-agent.md) | Read-only investigation or expected-state verification |
| One finding from a completed integrity scan | [`voxel-integrity-reviewer`](voxel-integrity-reviewer.md) | Evidence sufficiency, confidence, and one workflow handoff |
| Visible FAQ for one content item | [`voxel-faq-author`](voxel-faq-author.md) | Source-supported Q&A rows, not FAQ schema |
| Visible summary of one article | [`voxel-takeaways-author`](voxel-takeaways-author.md) | Source-supported takeaway bullets and optional TL;DR |
| Stored CPT record content (H1, hook, excerpt, sources, body) | [`voxel-content-author`](voxel-content-author.md) | Candidate field values or review verdict, in the dispatched mode |
| CPT field-definition UX metadata (description, placeholder, bounds) | [`voxel-field-metadata-author`](voxel-field-metadata-author.md) | Candidate metadata for one definition path, not record values |

For audit packet templates and severity codes, use the [audit references](../audit/briefs.md).
Organization profile lane prompts and schemas are owned by the [Organization workflow](../../workflows/organization-profile.md#required-references-and-contracts), not this role catalog.
