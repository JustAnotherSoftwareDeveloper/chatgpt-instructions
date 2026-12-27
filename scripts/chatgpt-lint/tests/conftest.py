"""Shared pytest helpers and fixtures for chatgpt-lint unit tests."""

from __future__ import annotations

from dataclasses import dataclass

from lib.shared import Diagnostic, Severity


@dataclass(frozen=True, slots=True)
class FakeTokenEncoder:
    """Deterministic in-memory fake implementing ``TokenEncoder``."""

    def encode(
        self,
        text: str,
        *,
        disallowed_special: tuple[str, ...] = (),
    ) -> list[int]:
        del disallowed_special
        return [idx for idx, _ in enumerate(text.split())]


def make_diagnostic(
    *,
    path: str = "projects/demo/MAIN.md",
    line: int | None = 1,
    rule: str = "PROJ-TEST-001",
    severity: Severity = Severity.ERROR,
    message: str = "Sample diagnostic message.",
) -> Diagnostic:
    """Build a ``Diagnostic`` instance with concise test defaults."""
    return Diagnostic(
        path=path,
        line=line,
        rule=rule,
        severity=severity,
        message=message,
    )
