from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = ROOT / "plugins" / "phasekeeper"


def test_marketplace_points_to_phasekeeper_plugin() -> None:
    marketplace = json.loads((ROOT / ".agents" / "plugins" / "marketplace.json").read_text())

    assert marketplace["name"] == "phasekeeper-marketplace"
    assert marketplace["plugins"][0]["name"] == "phasekeeper"
    assert marketplace["plugins"][0]["source"]["path"] == "./plugins/phasekeeper"


def test_plugin_manifest_points_to_skills_directory() -> None:
    manifest = json.loads((PLUGIN_ROOT / ".codex-plugin" / "plugin.json").read_text())

    assert manifest["name"] == "phasekeeper"
    assert manifest["skills"] == "./skills/"
    assert manifest["interface"]["displayName"] == "Phasekeeper"
    assert manifest["interface"]["category"] == "Coding"


def test_skill_frontmatter_declares_phasekeeper() -> None:
    skill = (PLUGIN_ROOT / "skills" / "phasekeeper" / "SKILL.md").read_text()

    assert skill.startswith("---\n")
    assert "name: phasekeeper" in skill
    assert "description:" in skill
    assert "Session Start" in skill
    assert "Session Close" in skill


def test_skill_ui_metadata_exists() -> None:
    metadata = (PLUGIN_ROOT / "skills" / "phasekeeper" / "agents" / "openai.yaml").read_text()

    assert "display_name: Phasekeeper" in metadata
    assert "short_description:" in metadata
    assert "default_prompt:" in metadata
