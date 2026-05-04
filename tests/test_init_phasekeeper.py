from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = ROOT / "plugins" / "phasekeeper"
SCRIPT = PLUGIN_ROOT / "scripts" / "init_phasekeeper.py"


def run_init(target: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(target), *args],
        text=True,
        capture_output=True,
        check=False,
    )


def test_scaffolds_missing_workflow_files(tmp_path: Path) -> None:
    result = run_init(tmp_path)

    assert result.returncode == 0, result.stderr
    assert (tmp_path / "AGENTS.md").is_file()
    assert (tmp_path / "WORKFLOW.md").is_file()
    assert (tmp_path / "PROGRESS.md").is_file()
    assert (tmp_path / "docs" / "boards" / "README.md").is_file()
    assert (tmp_path / "docs" / "boards" / "phase-board.template.md").is_file()
    assert (tmp_path / "docs" / "specs" / "phase-spec.template.md").is_file()
    assert "CREATED AGENTS.md" in result.stdout


def test_templates_capture_phase_approval_and_real_progress(tmp_path: Path) -> None:
    result = run_init(tmp_path)

    assert result.returncode == 0, result.stderr

    spec = (tmp_path / "docs" / "specs" / "phase-spec.template.md").read_text(
        encoding="utf-8"
    )
    board = (tmp_path / "docs" / "boards" / "phase-board.template.md").read_text(
        encoding="utf-8"
    )
    progress = (tmp_path / "PROGRESS.md").read_text(encoding="utf-8")

    assert "Status: DRAFT" in spec
    assert "Approved by:" in spec
    assert "Phase state:" in board
    assert "Last updated:" in board
    assert "No sessions archived yet" in progress
    assert "### YYYY-MM-DD - Session 1" not in progress


def test_refuses_to_overwrite_existing_files_without_force(tmp_path: Path) -> None:
    agents = tmp_path / "AGENTS.md"
    agents.write_text("custom instructions\n", encoding="utf-8")

    result = run_init(tmp_path)

    assert result.returncode == 0, result.stderr
    assert agents.read_text(encoding="utf-8") == "custom instructions\n"
    assert "SKIPPED AGENTS.md" in result.stdout


def test_force_overwrites_existing_files(tmp_path: Path) -> None:
    agents = tmp_path / "AGENTS.md"
    agents.write_text("custom instructions\n", encoding="utf-8")

    result = run_init(tmp_path, "--force")

    assert result.returncode == 0, result.stderr
    assert "Phasekeeper" in agents.read_text(encoding="utf-8")
    assert "OVERWROTE AGENTS.md" in result.stdout


def test_force_still_reports_created_for_missing_files(tmp_path: Path) -> None:
    result = run_init(tmp_path, "--force")

    assert result.returncode == 0, result.stderr
    assert "CREATED AGENTS.md" in result.stdout
