from __future__ import annotations

import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from lib.shared import ExitCode

pytestmark = pytest.mark.integration

_CLI_BIN = Path(sys.executable).parent / "chatgpt-skill-zip"


def _run_cli(*args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    assert _CLI_BIN.exists(), f"Expected installed CLI script at {_CLI_BIN}"
    return subprocess.run(  # noqa: S603
        [str(_CLI_BIN), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _make_clean_skill(root: Path, name: str) -> Path:
    skill = root / name
    _write(
        skill / "SKILL.md",
        f"---\n"
        f"name: {name}\n"
        f"description: Validates and normalizes structured data tables offline.\n"
        f"---\n\n"
        f"# {name}\n\n"
        f"Use [reference](references/spec.md) and `python3 scripts/run.py`.\n",
    )
    _write(skill / "references" / "spec.md", "# Spec\n\nDetails.\n")
    _write(skill / "scripts" / "run.py", "def main() -> int:\n    return 0\n")
    _write(
        skill / "agents" / "openai.yaml",
        "interface:\n"
        f"  display_name: {name}\n"
        "  short_description: Normalize and verify structured tables locally.\n"
        "policy:\n"
        "  allow_implicit_invocation: true\n",
    )
    return skill


def test_zip_cli_subprocess_single_and_parent_skills(tmp_path: Path) -> None:
    skills_root = tmp_path / "skills"
    alpha = _make_clean_skill(skills_root, "alpha-tool")
    _make_clean_skill(skills_root, "beta-tool")

    # Default -o dist resolves relative to cwd.
    single_res = _run_cli(str(alpha), cwd=tmp_path)
    assert single_res.returncode == int(ExitCode.OK)
    assert single_res.stderr == ""
    assert "dist/alpha-tool.zip (4 files," in single_res.stdout

    alpha_zip = tmp_path / "dist" / "alpha-tool.zip"
    assert alpha_zip.is_file()
    with zipfile.ZipFile(alpha_zip, "r") as zf:
        assert zf.testzip() is None
        assert zf.namelist() == [
            "alpha-tool/SKILL.md",
            "alpha-tool/agents/openai.yaml",
            "alpha-tool/references/spec.md",
            "alpha-tool/scripts/run.py",
        ]

    # Parent skills/ directory with --json emits valid JSON on stdout only.
    out_dir = tmp_path / "out"
    parent_res = _run_cli(str(skills_root), "-o", str(out_dir), "--strict", "--json")
    assert parent_res.returncode == int(ExitCode.OK)
    assert parent_res.stderr == ""
    payload = json.loads(parent_res.stdout)
    assert payload["summary"] == {"archives": 2, "errors": 0, "warnings": 0}
    assert [item["skill"] for item in payload["archives"]] == [
        "alpha-tool",
        "beta-tool",
    ]
    assert (out_dir / "alpha-tool.zip").read_bytes() == alpha_zip.read_bytes()


def test_zip_cli_subprocess_strict_failure_and_invalid_args(tmp_path: Path) -> None:
    skill = tmp_path / "warn-skill"
    _write(
        skill / "SKILL.md",
        "---\n"
        "name: warn-skill\n"
        "description: I can help with everything for this workflow.\n"
        "---\n\n"
        "# Warn Skill\n",
    )
    out_dir = tmp_path / "dist"

    # Strict validation failure -> exit 1, diagnostics on stderr, no zip written.
    strict_res = _run_cli(str(skill), "-o", str(out_dir), "--strict")
    assert strict_res.returncode == int(ExitCode.VALIDATION_ERROR)
    assert strict_res.stdout == ""
    assert "[warning] SKILL-SIZE-001" in strict_res.stderr
    assert not out_dir.exists()

    # Invalid inputs -> exit 2, error on stderr, empty stdout.
    for bad_args in (
        (str(tmp_path / "missing"),),
        (str(skill / "SKILL.md"),),
        ("--unknown-flag", str(skill)),
    ):
        bad = _run_cli(*bad_args)
        assert bad.returncode == int(ExitCode.INVALID_INPUT)
        assert bad.stdout == ""
        assert bad.stderr.strip() != ""
