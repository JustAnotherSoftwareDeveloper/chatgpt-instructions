from __future__ import annotations

import json
from typing import TYPE_CHECKING

import pytest
from click.testing import CliRunner

from cli.chatgpt_skill_zip import main
from lib.shared import ExitCode

if TYPE_CHECKING:
    from pathlib import Path

pytestmark = pytest.mark.unit


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _make_clean_skill(root: Path, name: str = "demo-skill") -> Path:
    skill = root / name
    _write(
        skill / "SKILL.md",
        f"---\n"
        f"name: {name}\n"
        f"description: Formats Markdown release notes from JSON changelogs.\n"
        f"---\n\n"
        f"# Demo Skill\n",
    )
    return skill


def test_zip_cli_clean_skill_text_and_json(tmp_path: Path) -> None:
    skill = _make_clean_skill(tmp_path / "skills", "demo-skill")
    out_dir = tmp_path / "dist"
    runner = CliRunner()

    text_res = runner.invoke(main, [str(skill), "-o", str(out_dir)])
    assert text_res.exit_code == int(ExitCode.OK)
    assert "demo-skill.zip (1 file," in text_res.output
    assert (out_dir / "demo-skill.zip").is_file()

    json_res = runner.invoke(main, [str(skill), "-o", str(out_dir), "--json"])
    assert json_res.exit_code == int(ExitCode.OK)
    payload = json.loads(json_res.output)
    assert payload["summary"] == {"archives": 1, "errors": 0, "warnings": 0}
    assert payload["diagnostics"] == []
    assert len(payload["archives"]) == 1
    assert payload["archives"][0]["skill"] == "demo-skill"
    assert payload["archives"][0]["files"] == 1


def test_zip_cli_warnings_strict_errors_and_no_validate(tmp_path: Path) -> None:
    skill = tmp_path / "warn-skill"
    _write(
        skill / "SKILL.md",
        "---\n"
        "name: warn-skill\n"
        "description: I can help with anything in this workspace.\n"
        "---\n\n"
        "# Warn Skill\n",
    )
    runner = CliRunner()

    warn_out = tmp_path / "dist-warn"
    warn_res = runner.invoke(main, [str(skill), "-o", str(warn_out)])
    assert warn_res.exit_code == int(ExitCode.OK)
    assert "[warning] SKILL-SIZE-001" in warn_res.output
    assert (warn_out / "warn-skill.zip").is_file()

    strict_out = tmp_path / "dist-strict"
    strict_res = runner.invoke(main, [str(skill), "-o", str(strict_out), "--strict"])
    assert strict_res.exit_code == int(ExitCode.VALIDATION_ERROR)
    assert "[warning] SKILL-SIZE-001" in strict_res.output
    assert not strict_out.exists()

    skip_out = tmp_path / "dist-skip"
    skip_res = runner.invoke(
        main, [str(skill), "-o", str(skip_out), "--strict", "--no-validate", "--json"]
    )
    assert skip_res.exit_code == int(ExitCode.OK)
    skip_payload = json.loads(skip_res.output)
    assert skip_payload["summary"] == {"archives": 1, "errors": 0, "warnings": 0}
    assert (skip_out / "warn-skill.zip").is_file()

    _write(skill / "scripts" / "bad.sh", "echo nope\n")
    err_out = tmp_path / "dist-err"
    err_res = runner.invoke(main, [str(skill), "-o", str(err_out), "--json"])
    assert err_res.exit_code == int(ExitCode.VALIDATION_ERROR)
    err_payload = json.loads(err_res.output)
    assert err_payload["summary"]["archives"] == 0
    assert err_payload["summary"]["errors"] == 1
    assert not err_out.exists()


def test_zip_cli_invalid_inputs_and_help(tmp_path: Path) -> None:
    runner = CliRunner()

    missing_res = runner.invoke(main, [str(tmp_path / "missing")])
    assert missing_res.exit_code == int(ExitCode.INVALID_INPUT)
    assert "Error:" in missing_res.output

    empty_skills = tmp_path / "skills"
    empty_skills.mkdir()
    empty_res = runner.invoke(main, [str(empty_skills)])
    assert empty_res.exit_code == int(ExitCode.INVALID_INPUT)
    assert "Error:" in empty_res.output

    help_res = runner.invoke(main, ["-h"])
    assert help_res.exit_code == int(ExitCode.OK)
    assert "chatgpt-skill-zip" in help_res.output
