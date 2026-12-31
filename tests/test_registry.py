"""Offline registry checks and an integration test with Cognithor's installer."""

import asyncio
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
INDEX = json.loads((ROOT / "registry.json").read_bytes())
ENTRIES = {entry["name"]: entry for entry in INDEX["skills"]}

# Include short words inside other words, shared file formats, and common requests.
REQUESTS = {
    "Set up a new project": "project-setup",
    "Prepare for my meeting with X": "meeting-preparation",
    "Write a summary of cloud storage": "web-research",
    "Create an agenda for tomorrow": "meeting-preparation",
    "Convert Markdown to PDF": "markdown-to-pdf",
    "Play an ARC-AGI-3 game": "arc-agi3-benchmark",
    "Review this pull request": "code-review",
    "Prepare a contact profile for the client": "contact-research",
    "Review the NDA": "contract-review",
    "What did I do today?": "daily-report",
    "Analyze this PDF": "document-analysis",
    "Clean up my inbox": "email-triage",
    "What do we know about solar panels?": "knowledge-synthesis",
    "Find the best deals on a PS5 Pro": "marketplace-monitor",
    "Render this equation as a PDF": "math-renderer",
    "What are the action items?": "meeting-minutes",
    "Give me a morning briefing": "morning-briefing",
    "Scan Reddit for potential customers": "reddit-lead-hunter",
    "Organize my task list": "todo-management",
    "Create a Typst invoice": "typst-documents",
    "Turn this into a workflow": "workflow-recorder",
}


def test_index_and_publishers():
    assert INDEX["total"] == len(INDEX["skills"]) == len(ENTRIES)
    assert set(ENTRIES) == {path.name for path in SKILLS.iterdir() if path.is_dir()}
    publishers = json.loads((ROOT / "publishers.json").read_bytes())["publishers"]
    counts = Counter(entry["author_github"] for entry in ENTRIES.values())
    for publisher in publishers:
        assert publisher["skills_published"] == counts[publisher["github_username"]]


@pytest.mark.parametrize("slug", ENTRIES)
def test_skill_metadata(slug):
    directory = SKILLS / slug
    entry = ENTRIES[slug]
    manifest = json.loads((directory / "manifest.json").read_bytes())
    raw = (directory / "skill.md").read_bytes()
    before, header, body = raw.decode("utf-8").split("---", 2)
    assert not before and body.strip()
    fields = yaml.safe_load(header)
    assert re.fullmatch(r"[a-z][a-z0-9_-]{2,63}", slug)
    for key in ("name", "description", "category", "trigger_keywords", "tools_required", "priority"):
        assert fields[key] and fields[key] == manifest[key]
    for key in ("name", "description", "category", "version", "author_github", "tools_required"):
        assert entry[key] == manifest[key]
    assert entry["content_hash"] == manifest["content_hash"] == hashlib.sha256(raw).hexdigest()

    keywords = [word.strip().casefold() for word in fields["trigger_keywords"]]
    assert all(keywords) and len(set(keywords)) == len(keywords)
    tools = set(fields["tools_required"])
    assert tools.isdisjoint({"email_send", "delete_file"})
    assert len(tools) == len(fields["tools_required"])
    # Check tool calls in inline code even without an installed Cognithor catalog.
    calls = set(re.findall(r"`([a-z]+_[a-z_]+)\(", body))
    assert not calls - tools


def test_trigger_phrases():
    """Each example should have a unique highest-priority literal match."""
    assert set(REQUESTS.values()) == set(ENTRIES)
    manifests = [json.loads(p.read_bytes()) for p in SKILLS.glob("*/manifest.json")]
    for query, expected in REQUESTS.items():
        hits = {
            m["name"]: m["priority"] for m in manifests
            if any(word.casefold() in query.casefold() for word in m["trigger_keywords"])
        }
        assert hits, query
        assert [name for name, priority in hits.items() if priority == max(hits.values())] == [
            expected
        ], (query, hits)


def test_community_install_and_matching(tmp_path):
    """Use the host's validator and fuzzy matcher. Only the download transport is local."""
    pytest.importorskip("cognithor", reason="Requires Cognithor with its integrations catalog")
    from cognithor.skills.community.client import CommunityRegistryClient
    from cognithor.skills.registry import SkillRegistry

    class LocalClient(CommunityRegistryClient):
        async def _fetch_text(self, url):
            return (ROOT / url.removeprefix("local/")).read_text(encoding="utf-8")

        async def _fetch_json(self, url):
            return json.loads(await self._fetch_text(url))

    async def install():
        client = LocalClient(community_dir=tmp_path / "community", registry_url="local")
        for name in ENTRIES:
            result = await client.install(name)
            assert result.success, (name, result.errors)

    asyncio.run(install())
    registry = SkillRegistry()
    assert registry.load_from_directories([tmp_path]) == len(ENTRIES)
    available = sorted({tool for entry in ENTRIES.values() for tool in entry["tools_required"]})
    for query, expected in REQUESTS.items():
        match = registry.match_best(query, available_tools=available)
        assert match and match.skill.slug == expected, (query, match)
