"""Deterministic diagnostic sorting, exit codes, and text/JSON formatting."""

from __future__ import annotations

import json
from typing import TYPE_CHECKING

from .models import Diagnostic, ExitCode, Severity

if TYPE_CHECKING:
    from collections.abc import Iterable


def sort_diagnostics(diagnostics: Iterable[Diagnostic]) -> list[Diagnostic]:
    """Return diagnostics ordered deterministically.

    Orders by ``(path, line or 0, rule, severity, message)``.

    Args:
        diagnostics: Iterable of diagnostics to sort.

    Returns:
        Sorted list of diagnostics.
    """
    return sorted(diagnostics, key=Diagnostic.sort_key)


def determine_exit_code(
    diagnostics: Iterable[Diagnostic],
    *,
    strict: bool = False,
) -> ExitCode:
    """Compute CLI exit code from emitted diagnostics.

    Args:
        diagnostics: Emitted diagnostics for a validation run.
        strict: Treat warnings as validation failures when true.

    Returns:
        ``ExitCode.VALIDATION_ERROR`` if any error is present (or any warning
        when ``strict`` is true), otherwise ``ExitCode.OK``.
    """
    for diagnostic in diagnostics:
        if diagnostic.severity is Severity.ERROR or strict:
            return ExitCode.VALIDATION_ERROR
    return ExitCode.OK


def diagnostic_to_dict(diagnostic: Diagnostic) -> dict[str, str | int | None]:
    """Convert a diagnostic into a JSON-serializable dictionary.

    Args:
        diagnostic: Diagnostic instance to serialize.

    Returns:
        Dictionary with ``path``, ``line``, ``rule``, ``severity``, and
        ``message`` keys.
    """
    return {
        "path": diagnostic.path,
        "line": diagnostic.line,
        "rule": diagnostic.rule,
        "severity": str(diagnostic.severity),
        "message": diagnostic.message,
    }


def format_diagnostics_text(diagnostics: Iterable[Diagnostic]) -> str:
    """Render diagnostics in deterministic human-readable text format.

    Args:
        diagnostics: Diagnostics to sort and render.

    Returns:
        Newline-delimited diagnostic lines, or an empty string if none exist.
    """
    ordered = sort_diagnostics(diagnostics)
    lines: list[str] = []
    for item in ordered:
        location = f"{item.path}:{item.line}" if item.line is not None else item.path
        lines.append(f"{location}: [{item.severity}] {item.rule}: {item.message}")
    return "\n".join(lines)


def format_diagnostics_json(diagnostics: Iterable[Diagnostic]) -> str:
    """Render diagnostics in deterministic JSON format with summary counts.

    Args:
        diagnostics: Diagnostics to sort and serialize.

    Returns:
        Pretty-printed JSON string containing ``summary`` and ``diagnostics``.
    """
    ordered = sort_diagnostics(diagnostics)
    error_count = sum(1 for item in ordered if item.severity is Severity.ERROR)
    warning_count = len(ordered) - error_count
    payload = {
        "summary": {
            "total": len(ordered),
            "errors": error_count,
            "warnings": warning_count,
        },
        "diagnostics": [diagnostic_to_dict(item) for item in ordered],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)
