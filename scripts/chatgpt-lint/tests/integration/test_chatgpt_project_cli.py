from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from lib.shared import ExitCode

pytestmark = pytest.mark.integration

_REPO_ROOT = Path(__file__).resolve().parents[4]
_LIVE_PROJECTS_DIR = _REPO_ROOT / "projects"
_CLI_BIN = Path(sys.executable).parent / "chatgpt-project-check"


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    assert _CLI_BIN.exists(), f"Expected installed CLI script at {_CLI_BIN}"
    return subprocess.run(  # noqa: S603
        [str(_CLI_BIN), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def test_cli_live_projects_exit_zero_with_zero_errors() -> None:
    result = _run_cli(str(_LIVE_PROJECTS_DIR), "--json")

    assert result.returncode == int(ExitCode.OK), result.stderr
    assert result.stderr == ""
    payload = json.loads(result.stdout)
    assert payload["summary"]["errors"] == 0
    assert payload["summary"]["total"] == payload["summary"]["warnings"]

    single_result = _run_cli(str(_LIVE_PROJECTS_DIR / "fantasy-football"), "--json")
    assert single_result.returncode == int(ExitCode.OK)
    single_payload = json.loads(single_result.stdout)
    assert single_payload["summary"]["errors"] == 0


def test_cli_subprocess_modes_flags_and_exit_codes(tmp_path: Path) -> None:
    proj = tmp_path / "demo"
    _write(
        proj / "MAIN.md",
        "# Demo\n\n"
        "Flat files live under `/mnt/data/<file>.md`.\n\n"
        "| Skill | File | Use When |\n"
        "| :--- | :--- | :--- |\n"
        "| `step` | `step.md` | Execute step. |\n",
    )
    _write(proj / "step.md", "# Step\n\nExecute step cleanly.\n")

    # Clean project -> exit 0, empty stdout in text mode.
    clean = _run_cli(str(proj))
    assert clean.returncode == int(ExitCode.OK)
    assert clean.stdout == ""
    assert clean.stderr == ""

    # Warning via --max-main-chars -> exit 0 without --strict, exit 1 with --strict.
    warn_limit = str(len((proj / "MAIN.md").read_text(encoding="utf-8")))
    warn = _run_cli(str(proj), "--max-main-chars", warn_limit)
    assert warn.returncode == int(ExitCode.OK)
    assert "[warning] PROJ-BUDGET-001" in warn.stdout

    strict = _run_cli(str(proj), "--strict", "--max-main-chars", warn_limit)
    assert strict.returncode == int(ExitCode.VALIDATION_ERROR)
    assert "[warning] PROJ-BUDGET-001" in strict.stdout

    # Error via --max-main-chars -> exit 1 + JSON payload on stdout only.
    err = _run_cli(str(proj), "--json", "--max-main-chars", "40")
    assert err.returncode == int(ExitCode.VALIDATION_ERROR)
    assert err.stderr == ""
    err_payload = json.loads(err.stdout)
    assert err_payload["summary"]["errors"] == 1
    assert err_payload["diagnostics"][0]["rule"] == "PROJ-BUDGET-001"

    # Plan cap error via --plan free on 6 uploaded sibling files (excluding MAIN.md).
    big = tmp_path / "big"
    siblings = [f"f{i}.md" for i in range(1, 7)]
    rows = "\n".join(f"| `{s[:-3]}` | `{s}` | Use {s}. |" for s in siblings)
    _write(
        big / "MAIN.md",
        "# Big\n\n`/mnt/data/<file>.md`\n\n"
        "| Skill | File | Use When |\n"
        "| --- | --- | --- |\n" + rows + "\n",
    )
    for name in siblings:
        _write(big / name, f"# {name}\n\nIndependent task for {name}.\n")
    plan_err = _run_cli(str(big), "--plan", "free", "--json")
    assert plan_err.returncode == int(ExitCode.VALIDATION_ERROR)
    plan_payload = json.loads(plan_err.stdout)
    assert any(
        d["rule"] == "PROJ-BUDGET-001" and d["severity"] == "error"
        for d in plan_payload["diagnostics"]
    )

    # Invalid CLI arguments -> exit 2 with error on stderr, nothing on stdout.
    for bad_args in (
        (str(tmp_path / "nonexistent"),),
        (str(proj / "MAIN.md"),),
        (str(proj), "--max-main-chars", "0"),
        (str(proj), "--plan", "enterprise"),
    ):
        bad = _run_cli(*bad_args)
        assert bad.returncode == int(ExitCode.INVALID_INPUT)
        assert bad.stdout == ""
        assert bad.stderr.strip() != ""
