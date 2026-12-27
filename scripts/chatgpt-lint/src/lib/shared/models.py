"""Core validation enums and immutable diagnostic models."""

from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum, StrEnum


class Severity(StrEnum):
    """Diagnostic severity level emitted by validators."""

    ERROR = "error"
    WARNING = "warning"


class ExitCode(IntEnum):
    """Process exit codes for validation CLIs."""

    OK = 0
    VALIDATION_ERROR = 1
    INVALID_INPUT = 2


@dataclass(frozen=True, slots=True)
class Diagnostic:
    """Single validation finding attached to a path and optional line.

    Attributes:
        path: Target file or directory path associated with the finding.
        line: Optional 1-based line number where the issue occurs.
        rule: Stable rule identifier such as ``PROJ-ROUTE-001``.
        severity: Error or warning severity classification.
        message: Human-readable explanation of the violation.
    """

    path: str
    line: int | None
    rule: str
    severity: Severity
    message: str

    def __post_init__(self) -> None:
        """Validate line-number bounds on construction."""
        if self.line is not None and self.line < 1:
            raise ValueError(f"Diagnostic line must be >= 1, got {self.line}.")

    def sort_key(self) -> tuple[str, int, str, str, str]:
        """Return the canonical deterministic ordering key."""
        return (self.path, self.line or 0, self.rule, str(self.severity), self.message)
