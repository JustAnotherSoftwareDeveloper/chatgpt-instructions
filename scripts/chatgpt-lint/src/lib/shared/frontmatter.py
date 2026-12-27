"""YAML frontmatter parser with exact line-offset tracking."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

import yaml


class FrontmatterStatus(StrEnum):
    """Outcome classification for frontmatter parsing."""

    OK = "ok"
    MISSING = "missing"
    UNCLOSED = "unclosed"
    INVALID_YAML = "invalid_yaml"
    NON_MAPPING = "non_mapping"


@dataclass(frozen=True, slots=True)
class FrontmatterResult:
    """Parsed YAML frontmatter payload, normalized body, and line metadata.

    Attributes:
        status: Parse outcome status.
        data: Parsed mapping when ``status`` is ``FrontmatterStatus.OK``.
        body: LF-normalized Markdown body (or full text when frontmatter is
            missing or unclosed).
        frontmatter_start_line: 1-based line of opening ``---`` if present.
        frontmatter_end_line: 1-based line of closing ``---`` if closed.
        body_start_line: 1-based line number in the original document where
            ``body`` starts.
        error: Human-readable error detail for failed parses.
        error_line: 1-based line number associated with ``error``.
    """

    status: FrontmatterStatus
    data: dict[str, object] | None
    body: str
    frontmatter_start_line: int | None
    frontmatter_end_line: int | None
    body_start_line: int
    error: str | None = None
    error_line: int | None = None


def _normalize_newlines(text: str) -> str:
    """Normalize CRLF/CR line endings to LF and strip an optional UTF-8 BOM."""
    cleaned = text.removeprefix("\ufeff")
    return cleaned.replace("\r\n", "\n").replace("\r", "\n")


def parse_frontmatter(text: str) -> FrontmatterResult:
    """Parse leading YAML frontmatter from Markdown text.

    Handles LF and CRLF line endings, missing or unclosed frontmatter blocks,
    malformed YAML syntax, and non-mapping YAML root values while preserving
    exact 1-based line offsets for downstream diagnostics.

    Args:
        text: Raw Markdown document content.

    Returns:
        Structured ``FrontmatterResult`` with parsed data or error details.
    """
    normalized = _normalize_newlines(text)
    lines = normalized.split("\n")

    if not lines or lines[0].rstrip(" \t") != "---":
        return FrontmatterResult(
            status=FrontmatterStatus.MISSING,
            data=None,
            body=normalized,
            frontmatter_start_line=None,
            frontmatter_end_line=None,
            body_start_line=1,
        )

    close_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].rstrip(" \t") == "---":
            close_idx = idx
            break

    if close_idx is None:
        return FrontmatterResult(
            status=FrontmatterStatus.UNCLOSED,
            data=None,
            body=normalized,
            frontmatter_start_line=1,
            frontmatter_end_line=None,
            body_start_line=1,
            error="Opening frontmatter delimiter '---' has no matching closing '---'.",
            error_line=1,
        )

    raw_yaml = "\n".join(lines[1:close_idx])
    body = "\n".join(lines[close_idx + 1 :])
    end_line = close_idx + 1
    body_start_line = close_idx + 2

    try:
        loaded: object = yaml.safe_load(raw_yaml)
    except yaml.YAMLError as exc:
        error_line = 1
        if isinstance(exc, yaml.MarkedYAMLError) and exc.problem_mark is not None:
            error_line = exc.problem_mark.line + 2
        return FrontmatterResult(
            status=FrontmatterStatus.INVALID_YAML,
            data=None,
            body=body,
            frontmatter_start_line=1,
            frontmatter_end_line=end_line,
            body_start_line=body_start_line,
            error=str(exc),
            error_line=error_line,
        )

    if not isinstance(loaded, dict):
        return FrontmatterResult(
            status=FrontmatterStatus.NON_MAPPING,
            data=None,
            body=body,
            frontmatter_start_line=1,
            frontmatter_end_line=end_line,
            body_start_line=body_start_line,
            error=(f"YAML frontmatter must be a mapping, got {type(loaded).__name__}."),
            error_line=1,
        )

    mapping: dict[str, object] = {}
    for key, value in loaded.items():  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(key, str):
            return FrontmatterResult(
                status=FrontmatterStatus.NON_MAPPING,
                data=None,
                body=body,
                frontmatter_start_line=1,
                frontmatter_end_line=end_line,
                body_start_line=body_start_line,
                error="YAML frontmatter mapping keys must be strings.",
                error_line=1,
            )
        mapping[key] = value

    return FrontmatterResult(
        status=FrontmatterStatus.OK,
        data=mapping,
        body=body,
        frontmatter_start_line=1,
        frontmatter_end_line=end_line,
        body_start_line=body_start_line,
    )
