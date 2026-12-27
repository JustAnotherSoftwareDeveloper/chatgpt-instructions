from __future__ import annotations

import json
from typing import TYPE_CHECKING

import pytest
from click.testing import CliRunner

from cli.chatgpt_skill_check import main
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
        f"# Demo Skill\n\n"
        f"Run `python3 scripts/format.py` to generate output.\n",
    )
    _write(skill / "scripts" / "format.py", "print('ok')\n")
    return skill


def test_cli_clean_skill_text_and_json_output(tmp_path: Path) -> None:
    skill = _make_clean_skill(tmp_path)
    runner = CliRunner()

    text_res = runner.invoke(main, [str(skill)])
    assert text_res.exit_code == int(ExitCode.OK)
    assert text_res.output == ""

    json_res = runner.invoke(main, [str(skill), "--json"])
    assert json_res.exit_code == int(ExitCode.OK)
    payload = json.loads(json_res.output)
    assert payload == {
        "summary": {"total": 0, "errors": 0, "warnings": 0},
        "diagnostics": [],
    }


def test_cli_warnings_strict_and_errors_exit_codes(tmp_path: Path) -> None:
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

    warn_res = runner.invoke(main, [str(skill)])
    assert warn_res.exit_code == int(ExitCode.OK)
    assert "[warning] SKILL-SIZE-001" in warn_res.output

    strict_res = runner.invoke(main, [str(skill), "--strict"])
    assert strict_res.exit_code == int(ExitCode.VALIDATION_ERROR)
    assert "[warning] SKILL-SIZE-001" in strict_res.output

    # Introduce an error via non-Python script.
    _write(skill / "scripts" / "bad.sh", "echo nope\n")
    err_res = runner.invoke(main, [str(skill), "--json"])
    assert err_res.exit_code == int(ExitCode.VALIDATION_ERROR)
    payload = json.loads(err_res.output)
    assert payload["summary"]["errors"] == 1
    assert any(d["rule"] == "SKILL-SCRIPT-001" for d in payload["diagnostics"])


def test_cli_invalid_inputs_and_help(tmp_path: Path) -> None:
    runner = CliRunner()

    missing_res = runner.invoke(main, [str(tmp_path / "missing")])
    assert missing_res.exit_code == int(ExitCode.INVALID_INPUT)
    assert "Error:" in missing_res.output

    file_target = _write(tmp_path / "plain.md", "# Plain\n")
    file_res = runner.invoke(main, [str(file_target)])
    assert file_res.exit_code == int(ExitCode.INVALID_INPUT)
    assert "Error:" in file_res.output

    help_res = runner.invoke(main, ["-h"])
    assert help_res.exit_code == int(ExitCode.OK)
    assert "chatgpt-skill-check" in help_res.output
