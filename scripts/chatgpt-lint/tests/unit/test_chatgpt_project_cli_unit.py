from __future__ import annotations

import json
from typing import TYPE_CHECKING

import pytest
from click.testing import CliRunner

from cli.chatgpt_project_check import main
from lib.shared import ExitCode

if TYPE_CHECKING:
    from pathlib import Path

pytestmark = pytest.mark.unit


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _make_clean_project(root: Path) -> Path:
    proj = root / "demo"
    _write(
        proj / "MAIN.md",
        "# Demo Project\n\n"
        "Files live under `/mnt/data/<file>.md`.\n\n"
        "| Skill | File | Use When |\n"
        "| :--- | :--- | :--- |\n"
        "| `alpha` | `alpha.md` | Run alpha. |\n",
    )
    _write(proj / "alpha.md", "# Alpha\n\nExecute alpha workflow cleanly.\n")
    return proj


def test_cli_clean_project_text_and_json_output(tmp_path: Path) -> None:
    proj = _make_clean_project(tmp_path)
    runner = CliRunner()

    text_res = runner.invoke(main, [str(proj)])
    assert text_res.exit_code == int(ExitCode.OK)
    assert text_res.output == ""

    json_res = runner.invoke(main, [str(proj), "--json"])
    assert json_res.exit_code == int(ExitCode.OK)
    payload = json.loads(json_res.output)
    assert payload == {
        "summary": {"total": 0, "errors": 0, "warnings": 0},
        "diagnostics": [],
    }


def test_cli_warnings_strict_and_errors_exit_codes(tmp_path: Path) -> None:
    proj = _make_clean_project(tmp_path)
    # Exact MAIN.md length sits above 87.5% (warning) and within 100% (not error).
    warn_limit = str(len((proj / "MAIN.md").read_text(encoding="utf-8")))
    runner = CliRunner()

    warn_res = runner.invoke(main, [str(proj), "--max-main-chars", warn_limit])
    assert warn_res.exit_code == int(ExitCode.OK)
    assert "[warning] PROJ-BUDGET-001" in warn_res.output

    strict_res = runner.invoke(
        main,
        [str(proj), "--strict", "--max-main-chars", warn_limit],
    )
    assert strict_res.exit_code == int(ExitCode.VALIDATION_ERROR)
    assert "[warning] PROJ-BUDGET-001" in strict_res.output

    err_res = runner.invoke(main, [str(proj), "--max-main-chars", "50"])
    assert err_res.exit_code == int(ExitCode.VALIDATION_ERROR)
    assert "[error] PROJ-BUDGET-001" in err_res.output


def test_cli_plan_flag_and_invalid_inputs_exit_two(tmp_path: Path) -> None:
    proj = _make_clean_project(tmp_path)
    runner = CliRunner()

    # Valid --plan free option passes cleanly on 2-file project.
    free_res = runner.invoke(main, [str(proj), "--plan", "free"])
    assert free_res.exit_code == int(ExitCode.OK)

    # Nonexistent target -> exit 2.
    missing_res = runner.invoke(main, [str(tmp_path / "missing")])
    assert missing_res.exit_code == int(ExitCode.INVALID_INPUT)
    assert "Error:" in missing_res.output

    # Non-directory target -> exit 2.
    file_target = _write(tmp_path / "plain.md", "# Plain\n")
    file_res = runner.invoke(main, [str(file_target)])
    assert file_res.exit_code == int(ExitCode.INVALID_INPUT)
    assert "Error:" in file_res.output

    # Non-positive --max-main-chars -> exit 2.
    zero_res = runner.invoke(main, [str(proj), "--max-main-chars", "0"])
    assert zero_res.exit_code == int(ExitCode.INVALID_INPUT)
    assert "positive integer" in zero_res.output

    neg_res = runner.invoke(main, [str(proj), "--max-main-chars", "-10"])
    assert neg_res.exit_code == int(ExitCode.INVALID_INPUT)

    # Help flag -> exit 0.
    help_res = runner.invoke(main, ["-h"])
    assert help_res.exit_code == int(ExitCode.OK)
    assert "chatgpt-project-check" in help_res.output
