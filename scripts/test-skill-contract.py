#!/usr/bin/env python3
"""Validate voxel-builder SKILL.md frontmatter and routing contracts."""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover - CI/runtime dependency check
    raise SystemExit(f"PyYAML is required: {exc}")

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
ARCHIVE_META = ROOT / "templates/pages/archive/meta.yml"
TEMPLATE_INDEX = ROOT / "templates/index.md"
BUILD_WORKFLOW = ROOT / "workflows/build.md"
PLANNING_WORKFLOW = ROOT / "workflows/page-planning.md"
ARCHETYPE_REFERENCE = ROOT / "references/core/page-plan-archetypes.md"
ORGANIZATION_WORKFLOW = ROOT / "workflows/organization-profile.md"
GEOLOCATION_WORKFLOW = ROOT / "workflows/geolocation.md"
WORKFLOW_INDEX = ROOT / "workflows/README.md"

errors: list[str] = []
content = SKILL.read_text(encoding="utf-8")

if not content.startswith("---\n"):
    errors.append("SKILL.md frontmatter must start at byte 0")

match = re.search(r"\n---\s*\n", content[4:])
if not match:
    errors.append("SKILL.md frontmatter closing delimiter is missing")
    frontmatter: dict[str, object] = {}
else:
    end = match.start() + 4
    try:
        parsed = yaml.safe_load(content[4:end])
    except yaml.YAMLError as exc:
        errors.append(f"SKILL.md frontmatter is invalid YAML: {exc}")
        parsed = {}
    frontmatter = parsed if isinstance(parsed, dict) else {}
    if not content[end + len(match.group(0)) - 1 :].strip():
        errors.append("SKILL.md body must not be empty")

required = {"name", "description", "version", "author", "license", "platforms", "metadata"}
missing = sorted(required - set(frontmatter))
if missing:
    errors.append(f"SKILL.md frontmatter missing fields: {missing}")

if frontmatter.get("name") != "voxel-builder":
    errors.append("name must equal voxel-builder")

description_value = frontmatter.get("description")
if not isinstance(description_value, str):
    errors.append("description must be a string")
    description = ""
else:
    description = description_value
    if len(description) > 60:
        errors.append(f"description is {len(description)} chars; maximum is 60")
    if not description.endswith("."):
        errors.append("description must end with a period")
    if re.search(r"\b(powerful|comprehensive|seamless|advanced)\b", description, re.I):
        errors.append("description contains marketing language")

version = frontmatter.get("version")
if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
    errors.append("version must be semver")

if frontmatter.get("author") != "Joachim Brindeau (joachimBrindeau), Hermes Agent":
    errors.append("author must credit Joachim Brindeau first and Hermes Agent second")

platforms = frontmatter.get("platforms")
if platforms != ["linux", "macos"]:
    errors.append("platforms must be [linux, macos] for the POSIX shell scripts")

metadata = frontmatter.get("metadata")
hermes = metadata.get("hermes") if isinstance(metadata, dict) else None
if not isinstance(hermes, dict):
    errors.append("metadata.hermes must be a mapping")
else:
    tags = hermes.get("tags")
    if not isinstance(tags, list) or not tags:
        errors.append("metadata.hermes.tags must be a non-empty list")
    related = hermes.get("related_skills")
    if not isinstance(related, list):
        errors.append("metadata.hermes.related_skills must be a list")

if "allowed-tools" in frontmatter:
    errors.append("legacy Claude allowed-tools frontmatter must not be present")

for marker in (
    "`workflows/archive-search-pages.md`",
    "`workflows/integrity-loop.md`",
    "`workflows/organization-profile.md`",
):
    if marker not in content:
        errors.append(f"router missing {marker}")

archive_meta = yaml.safe_load(ARCHIVE_META.read_text(encoding="utf-8"))
if not isinstance(archive_meta, dict) or archive_meta.get("type") != "legacy-page-archive":
    errors.append("archive starter metadata must use type legacy-page-archive")

index_content = TEMPLATE_INDEX.read_text(encoding="utf-8")
if "| archive | legacy-page-archive |" not in index_content:
    errors.append("template index must classify archive as legacy-page-archive")

for route_file in (BUILD_WORKFLOW, PLANNING_WORKFLOW, ARCHETYPE_REFERENCE):
    route_content = route_file.read_text(encoding="utf-8")
    if "legacy-page-archive" not in route_content or "workflows/archive-search-pages.md" not in route_content:
        errors.append(
            f"{route_file.relative_to(ROOT)} must exclude the legacy archive starter from native archive routing"
        )

organization_content = ORGANIZATION_WORKFLOW.read_text(encoding="utf-8")
if ".agents/skills/voxel-builder" in organization_content:
    errors.append("organization workflow must not use an installation-layout path")
if "python3 scripts/validate-organization-profile.py" not in organization_content:
    errors.append("organization workflow must use the repo-relative validator path")

geolocation_content = GEOLOCATION_WORKFLOW.read_text(encoding="utf-8")
workflow_index_content = WORKFLOW_INDEX.read_text(encoding="utf-8")
if "[`local-page-justification.md`](local-page-justification.md)" not in geolocation_content:
    errors.append("geolocation workflow must invoke local-page-justification.md")
if "[`local-page-justification.md`](local-page-justification.md) | geolocation |" not in workflow_index_content:
    errors.append("workflow index must classify local-page-justification as a geolocation sub-pipeline")

article = ROOT / "references/voxel/article-delivery.md"
for path, markers in [
    (WORKFLOW_INDEX, ["content-generation.md#complete-articles"]),
    (ROOT / "workflows/content-generation.md", ["## Complete articles", "../references/voxel/article-delivery.md"]),
    (article, ["seo-cluster", "seo-content-brief", "seo-dataforseo", "api_request", "Claude Blog", "n8n Humanizer", "post_excerpt", "130-150", "sources", "faq", "takeaways", "icon", "desktop", "mobile"]),
]:
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    for marker in markers:
        if marker not in text:
            errors.append(f"{path.name}: missing article contract: {marker}")

# Glossary drafts use the content workflow, not blog execution. Check handoffs
# in their owning phases so a list of skill names cannot satisfy the contract.
generation = (ROOT / "workflows/content-generation.md").read_text(encoding="utf-8")
phases = dict(re.findall(r"^## Phase (\d+) - (.*?)(?=^## Phase |\Z)", generation, re.M | re.S))
reviewer = (ROOT / "references/subagents/voxel-content-author.md").read_text(encoding="utf-8")
for section, markers in [
    (content, ["glossary entries", "`workflows/content-generation.md`"]),
    (workflow_index_content, ["content-generation.md#glossary-entries"]),
    (generation, ["## Delivery mode", "`.test`", "`publish`", "draft-only", "production", "## Glossary entries", "BLOCKED"]),
    (phases.get("4", ""), ["`publish`", "status", "canonical URL"]),
    (phases.get("1", ""), ["`seo-dataforseo`", "`seo-cluster`", "`seo-content-brief`"]),
    (phases.get("2", ""), ["voxel-content-author.md", "`creative/humanizer`", "#mandatory-n8n-humanizer"]),
    (phases.get("4", ""), ["#mandatory-n8n-humanizer", "#content-writes"]),
    (phases.get("3", ""), ["`seo-content`", "independent verdict", "SHA-256", "Candidate-only", "Do not enter apply"]),
    (reviewer, ["content-generation.md#glossary-entries", "`seo-content`", "SHA-256", "`blocked`"]),
    (phases.get("5", ""), ["`seo-page`", "`seo-schema`", "noindex"]),
]:
    for marker in markers:
        _, found, section = section.partition(marker)
        if not found:
            errors.append(f"missing or misplaced glossary handoff: {marker}")
            break

# This applies even to routes that never enter content-generation.md.
for path in (SKILL, ROOT / "references/core/rules.md", article):
    if "claude-seo-authoring.md#mandatory-n8n-humanizer" not in path.read_text(encoding="utf-8"):
        errors.append(f"{path.name}: missing shared n8n Humanizer gate")

# Complete articles and glossary entries share one icon + image contract. Check
# its single owner, both incoming routes and its place before publication.
def section(text: str, heading: str) -> str:
    return text.partition(heading)[2].split("\n## ", 1)[0]

media_link = "editorial-image-run-gates.md#editorial-media-contract"
media = section((ROOT / "references/voxel/editorial-image-run-gates.md").read_text(encoding="utf-8"), "## Editorial media contract")
for marker in ["../../workflows/image-generation.md", "`seo-image-gen`", "`seo-images`", "`elementor-framework-icon-system`", "approved references",
               "#assign-icons-to-voxel-records", "#mandatory-n8n-humanizer", "independent review", "descriptive alt",
               "myproof-illustration-guidelines.md", "#002234", "draft-only", "budget", "listing", "menu", "desktop", "mobile"]:
    if marker not in media:
        errors.append(f"shared media contract missing: {marker}")
if "Claude Blog" in media:
    errors.append("shared media contract must not copy article-only blog gates")
article_text = article.read_text(encoding="utf-8")
if media_link not in article_text or "#002234" in article_text:
    errors.append("article delivery must link the shared media contract instead of copying it")
defined_terms = (ROOT / "references/voxel/seo-defined-terms.md").read_text(encoding="utf-8")
for text, markers in [
    (section(generation, "## Glossary entries"), [media_link]),
    (phases.get("4", ""), [media_link, "`publish`"]),
    (phases.get("5", ""), [media_link]),
    (section(defined_terms, "## Per-term completion checklist"), [media_link]),
]:
    for marker in markers:
        _, found, text = text.partition(marker)
        if not found:
            errors.append(f"missing or misplaced glossary media gate: {marker}")
            break

if "Default to **candidate-only**" in generation:
    errors.append("local content generation must not default to candidate-only")

if len(content) > 100_000:
    errors.append("SKILL.md exceeds 100,000 characters")

if errors:
    print("Skill contract failures:")
    for error in errors:
        print(f"  - {error}")
    sys.exit(1)

print(
    "Skill contract OK "
    f"(description={len(description)} chars; {len(content.splitlines())} lines)"
)
