from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from lib.shared import ExitCode

pytestmark = pytest.mark.integration

_CLI_BIN = Path(sys.executable).parent / "chatgpt-skill-check"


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


def test_cli_subprocess_single_and_parent_skills_dir(tmp_path: Path) -> None:
    skills_root = tmp_path / "skills"
    alpha = _make_clean_skill(skills_root, "alpha-tool")
    _make_clean_skill(skills_root, "beta-tool")

    # Single clean skill -> exit 0, empty text output.
    single_res = _run_cli(str(alpha))
    assert single_res.returncode == int(ExitCode.OK)
    assert single_res.stdout == ""
    assert single_res.stderr == ""

    # Parent skills/ directory -> exit 0, clean JSON payload.
    parent_res = _run_cli(str(skills_root), "--json")
    assert parent_res.returncode == int(ExitCode.OK)
    assert parent_res.stderr == ""
    assert json.loads(parent_res.stdout) == {
        "summary": {"total": 0, "errors": 0, "warnings": 0},
        "diagnostics": [],
    }


def test_cli_subprocess_warnings_strict_errors_and_invalid_args(
    tmp_path: Path,
) -> None:
    skill = tmp_path / "warn-and-err"
    _write(
        skill / "SKILL.md",
        "---\n"
        "name: warn-and-err\n"
        "description: I can help with everything for this workflow.\n"
        "---\n\n"
        "# Warn And Err\n\n"
        "Process external web HTML payloads.\n",
    )

    # Warnings only -> exit 0 without --strict, exit 1 with --strict.
    warn_res = _run_cli(str(skill))
    assert warn_res.returncode == int(ExitCode.OK)
    assert "[warning] SKILL-SIZE-001" in warn_res.stdout
    assert "[warning] SKILL-SEC-001" in warn_res.stdout

    strict_res = _run_cli(str(skill), "--strict")
    assert strict_res.returncode == int(ExitCode.VALIDATION_ERROR)

    # Add script security + non-Python errors -> exit 1 + JSON on stdout only.
    _write(skill / "scripts" / "fetch.py", "import requests\n")
    _write(skill / "scripts" / "helper.sh", "echo nope\n")

    before_files = sorted(p.relative_to(skill).as_posix() for p in skill.rglob("*"))
    err_res = _run_cli(str(skill), "--json")
    after_files = sorted(p.relative_to(skill).as_posix() for p in skill.rglob("*"))
    assert before_files == after_files  # Strictly read-only

    assert err_res.returncode == int(ExitCode.VALIDATION_ERROR)
    assert err_res.stderr == ""
    payload = json.loads(err_res.stdout)
    rules = {d["rule"] for d in payload["diagnostics"]}
    assert {"SKILL-SEC-001", "SKILL-SCRIPT-001", "SKILL-SIZE-001"}.issubset(rules)

    # Invalid inputs -> exit 2 with error on stderr and nothing on stdout.
    for bad_args in (
        (str(tmp_path / "nonexistent"),),
        (str(skill / "SKILL.md"),),
        ("--unknown-flag", str(skill)),
    ):
        bad = _run_cli(*bad_args)
        assert bad.returncode == int(ExitCode.INVALID_INPUT)
        assert bad.stdout == ""
        assert bad.stderr.strip() != ""
