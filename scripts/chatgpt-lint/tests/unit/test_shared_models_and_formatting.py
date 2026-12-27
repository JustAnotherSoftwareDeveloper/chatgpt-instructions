from __future__ import annotations

import ast
import json
from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

from lib.shared import (
    Diagnostic,
    ExitCode,
    Severity,
    determine_exit_code,
    diagnostic_to_dict,
    format_diagnostics_json,
    format_diagnostics_text,
    sort_diagnostics,
)
from tests.conftest import make_diagnostic

pytestmark = pytest.mark.unit


def test_enums_expose_expected_wire_values() -> None:
    assert Severity.ERROR == "error"
    assert Severity.WARNING == "warning"
    assert int(ExitCode.OK) == 0
    assert int(ExitCode.VALIDATION_ERROR) == 1
    assert int(ExitCode.INVALID_INPUT) == 2


def test_diagnostic_is_frozen_and_validates_line_bounds() -> None:
    diag = make_diagnostic(line=10)

    with pytest.raises(FrozenInstanceError):
        diag.message = "mutated"  # type: ignore[misc]

    with pytest.raises(ValueError, match="must be >= 1"):
        make_diagnostic(line=0)

    with pytest.raises(ValueError, match="must be >= 1"):
        make_diagnostic(line=-5)


def test_sort_diagnostics_orders_by_path_line_rule_severity_message() -> None:
    items = [
        make_diagnostic(path="b.md", line=1, rule="R1", message="m1"),
        make_diagnostic(path="a.md", line=2, rule="R1", message="m1"),
        make_diagnostic(path="a.md", line=None, rule="R2", message="m1"),
        make_diagnostic(
            path="a.md",
            line=1,
            rule="R1",
            severity=Severity.WARNING,
            message="b",
        ),
        make_diagnostic(
            path="a.md",
            line=1,
            rule="R1",
            severity=Severity.ERROR,
            message="b",
        ),
        make_diagnostic(
            path="a.md",
            line=1,
            rule="R1",
            severity=Severity.ERROR,
            message="a",
        ),
    ]

    ordered = sort_diagnostics(items)

    assert [(d.path, d.line, d.rule, d.severity, d.message) for d in ordered] == [
        ("a.md", None, "R2", Severity.ERROR, "m1"),
        ("a.md", 1, "R1", Severity.ERROR, "a"),
        ("a.md", 1, "R1", Severity.ERROR, "b"),
        ("a.md", 1, "R1", Severity.WARNING, "b"),
        ("a.md", 2, "R1", Severity.ERROR, "m1"),
        ("b.md", 1, "R1", Severity.ERROR, "m1"),
    ]


@pytest.mark.parametrize(
    ("severities", "strict", "expected"),
    [
        pytest.param((), False, ExitCode.OK, id="empty-default"),
        pytest.param((), True, ExitCode.OK, id="empty-strict"),
        pytest.param((Severity.WARNING,), False, ExitCode.OK, id="warning-non-strict"),
        pytest.param(
            (Severity.WARNING,),
            True,
            ExitCode.VALIDATION_ERROR,
            id="warning-strict",
        ),
        pytest.param(
            (Severity.ERROR,),
            False,
            ExitCode.VALIDATION_ERROR,
            id="error-non-strict",
        ),
        pytest.param(
            (Severity.WARNING, Severity.ERROR),
            False,
            ExitCode.VALIDATION_ERROR,
            id="mixed-error-wins",
        ),
    ],
)
def test_determine_exit_code(
    severities: tuple[Severity, ...],
    strict: bool,
    expected: ExitCode,
) -> None:
    diagnostics = [make_diagnostic(severity=sev) for sev in severities]

    assert determine_exit_code(diagnostics, strict=strict) is expected


def test_format_diagnostics_text_handles_empty_and_mixed_lines() -> None:
    assert format_diagnostics_text([]) == ""

    diagnostics = [
        make_diagnostic(
            path="b.md",
            line=12,
            rule="RULE-2",
            severity=Severity.WARNING,
            message="Watch budget.",
        ),
        make_diagnostic(
            path="a.md",
            line=None,
            rule="RULE-1",
            severity=Severity.ERROR,
            message="Missing file.",
        ),
    ]

    rendered = format_diagnostics_text(diagnostics)

    assert rendered == (
        "a.md: [error] RULE-1: Missing file.\nb.md:12: [warning] RULE-2: Watch budget."
    )


def test_format_diagnostics_json_produces_sorted_payload_and_summary() -> None:
    diagnostics = [
        make_diagnostic(
            path="z.md",
            line=4,
            rule="R-WARN",
            severity=Severity.WARNING,
            message="Warn.",
        ),
        make_diagnostic(
            path="a.md",
            line=None,
            rule="R-ERR",
            severity=Severity.ERROR,
            message="Err.",
        ),
    ]

    raw = format_diagnostics_json(diagnostics)
    parsed = json.loads(raw)

    assert parsed == {
        "summary": {"total": 2, "errors": 1, "warnings": 1},
        "diagnostics": [
            diagnostic_to_dict(diagnostics[1]),
            diagnostic_to_dict(diagnostics[0]),
        ],
    }


def test_shared_package_contains_zero_click_imports() -> None:
    shared_dir = Path(__file__).resolve().parents[2] / "src" / "lib" / "shared"
    py_files = sorted(shared_dir.glob("*.py"))
    assert py_files

    for py_file in py_files:
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert alias.name != "click"
                    assert not alias.name.startswith("click.")
            elif isinstance(node, ast.ImportFrom) and node.module is not None:
                assert node.module != "click"
                assert not node.module.startswith("click.")


def test_diagnostic_sort_key_directly() -> None:
    diag = Diagnostic("file.md", None, "RULE-1", Severity.WARNING, "msg")
    assert diag.sort_key() == ("file.md", 0, "RULE-1", "warning", "msg")
