"""Structural Project validation rules (LAYOUT, ROUTE, REF, TPL)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import TYPE_CHECKING

from lib.shared import (
    Diagnostic,
    Severity,
    extract_template_slots,
    extract_xml_tag_blocks,
)

from .discovery import format_display_path

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence
    from pathlib import Path

    from lib.shared import MarkdownTable

    from .models import ProjectDocument

RULE_LAYOUT = "PROJ-LAYOUT-001"
RULE_ROUTE = "PROJ-ROUTE-001"
RULE_REF = "PROJ-REF-001"
RULE_TPL = "PROJ-TPL-001"

_MNT_DATA_PREFIX = "/mnt/data/"
_FILE_COLUMN_HEADERS = frozenset({"file", "files", "path", "file path", "document"})
_TABLE_MD_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_./<>:-])((?:/mnt/data/)?[A-Za-z0-9_./-]+\.md)(?![A-Za-z0-9_>-])"
)


@dataclass(frozen=True, slots=True)
class _RoutedEntry:
    """Single Markdown file entry parsed from a ``MAIN.md`` routing table."""

    line: int
    filename: str


def check_layout(
    project_dir: Path,
    all_md_files: Sequence[Path],
    *,
    display_root: Path | None = None,
) -> list[Diagnostic]:
    """Enforce ``PROJ-LAYOUT-001`` by rejecting nested Markdown files.

    Args:
        project_dir: Root directory of a single ChatGPT Project.
        all_md_files: All ``*.md`` files discovered recursively under
            ``project_dir``.
        display_root: Optional root for deterministic diagnostic path display.

    Returns:
        Error diagnostics for every ``.md`` file nested inside a subdirectory.
    """
    diagnostics: list[Diagnostic] = []
    for md_path in sorted(all_md_files):
        if md_path.parent != project_dir:
            rel_posix = md_path.relative_to(project_dir).as_posix()
            diagnostics.append(
                Diagnostic(
                    path=format_display_path(md_path, display_root),
                    line=None,
                    rule=RULE_LAYOUT,
                    severity=Severity.ERROR,
                    message=(
                        f"Nested Markdown file '{rel_posix}' is not allowed; "
                        "ChatGPT Projects require a flat directory layout."
                    ),
                )
            )
    return diagnostics


def _extract_routing_entries(main_doc: ProjectDocument) -> list[_RoutedEntry]:
    """Extract routed ``.md`` filenames from live Markdown tables in ``MAIN.md``."""
    table_target_cols: list[tuple[MarkdownTable, set[int]]] = [
        (
            table,
            {
                idx
                for idx, header in enumerate(table.headers)
                if header.strip().lower() in _FILE_COLUMN_HEADERS
            },
        )
        for table in main_doc.markdown.tables
    ]
    has_typed_table = any(target_cols for _, target_cols in table_target_cols)

    entries: list[_RoutedEntry] = []
    for table, target_cols in table_target_cols:
        if has_typed_table and not target_cols:
            continue
        for row_idx, row in enumerate(table.rows):
            row_line = table.start_line + 2 + row_idx
            for col_idx, cell in enumerate(row):
                if target_cols and col_idx not in target_cols:
                    continue
                for match in _TABLE_MD_TOKEN_RE.finditer(cell):
                    raw_token = match.group(1)
                    normalized = raw_token.removeprefix(_MNT_DATA_PREFIX)
                    if normalized == "MAIN.md":
                        continue
                    entries.append(_RoutedEntry(line=row_line, filename=normalized))
    return entries


def _has_mnt_data_reference(text: str, fenced_lines: frozenset[int]) -> bool:
    """Return True when ``/mnt/data/`` appears outside fenced code blocks."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    return any(
        _MNT_DATA_PREFIX in line
        for line_no, line in enumerate(lines, start=1)
        if line_no not in fenced_lines
    )


def check_routing(
    project_dir: Path,
    docs_by_name: Mapping[str, ProjectDocument],
    *,
    display_root: Path | None = None,
) -> list[Diagnostic]:
    """Enforce ``PROJ-ROUTE-001`` for ``MAIN.md`` routing table 1:1 parity.

    Args:
        project_dir: Root directory of a single ChatGPT Project.
        docs_by_name: Top-level Markdown documents keyed by filename.
        display_root: Optional root for deterministic diagnostic path display.

    Returns:
        Error diagnostics when ``MAIN.md`` is missing, lacks a routing table
        or ``/mnt/data/`` reference, misses sibling files, routes nonexistent
        files, or contains duplicate routing entries.
    """
    main_doc = docs_by_name.get("MAIN.md")
    if main_doc is None:
        return [
            Diagnostic(
                path=format_display_path(project_dir / "MAIN.md", display_root),
                line=None,
                rule=RULE_ROUTE,
                severity=Severity.ERROR,
                message="Missing required MAIN.md project instructions file.",
            )
        ]

    diagnostics: list[Diagnostic] = []
    sibling_names = {name for name in docs_by_name if name != "MAIN.md"}
    routed_entries = _extract_routing_entries(main_doc)

    if not routed_entries:
        if sibling_names:
            diagnostics.append(
                Diagnostic(
                    path=main_doc.display_path,
                    line=None,
                    rule=RULE_ROUTE,
                    severity=Severity.ERROR,
                    message=(
                        "MAIN.md must include a Markdown routing table referencing "
                        "/mnt/data/<file>.md for all sibling project files."
                    ),
                )
            )
        return diagnostics

    if not _has_mnt_data_reference(
        main_doc.text,
        main_doc.markdown.fenced_line_numbers,
    ):
        diagnostics.append(
            Diagnostic(
                path=main_doc.display_path,
                line=routed_entries[0].line,
                rule=RULE_ROUTE,
                severity=Severity.ERROR,
                message=(
                    "MAIN.md routing section must reference /mnt/data/ paths "
                    "for uploaded project files."
                ),
            )
        )

    seen_routed: set[str] = set()
    for entry in routed_entries:
        if entry.filename in seen_routed:
            diagnostics.append(
                Diagnostic(
                    path=main_doc.display_path,
                    line=entry.line,
                    rule=RULE_ROUTE,
                    severity=Severity.ERROR,
                    message=(f"Duplicate routing table entry for '{entry.filename}'."),
                )
            )
            continue
        seen_routed.add(entry.filename)
        if entry.filename not in sibling_names:
            diagnostics.append(
                Diagnostic(
                    path=main_doc.display_path,
                    line=entry.line,
                    rule=RULE_ROUTE,
                    severity=Severity.ERROR,
                    message=(
                        "Routing table references missing sibling file "
                        f"'/mnt/data/{entry.filename}'."
                    ),
                )
            )

    diagnostics.extend(
        Diagnostic(
            path=main_doc.display_path,
            line=None,
            rule=RULE_ROUTE,
            severity=Severity.ERROR,
            message=f"Sibling file '{unrouted}' is not routed in MAIN.md.",
        )
        for unrouted in sorted(sibling_names - seen_routed)
    )

    return diagnostics


def check_sibling_refs(
    docs_by_name: Mapping[str, ProjectDocument],
) -> list[Diagnostic]:
    """Enforce ``PROJ-REF-001`` for backticked ``.md`` sibling references.

    Accepts both bare filenames (``foo.md``) and ``/mnt/data/foo.md`` paths
    resolving to an existing top-level file in the same project. Ignores URL
    spans (containing ``://``) and fenced code blocks.

    Args:
        docs_by_name: Top-level Markdown documents keyed by filename.

    Returns:
        Error diagnostics for every unresolved backticked ``.md`` reference.
    """
    diagnostics: list[Diagnostic] = []
    existing_files = set(docs_by_name)

    for name in sorted(docs_by_name):
        doc = docs_by_name[name]
        for ref in doc.markdown.backtick_md_refs:
            if "://" in ref.raw:
                continue
            candidate = ref.path.removeprefix(_MNT_DATA_PREFIX)
            if candidate not in existing_files:
                diagnostics.append(
                    Diagnostic(
                        path=doc.display_path,
                        line=ref.line,
                        rule=RULE_REF,
                        severity=Severity.ERROR,
                        message=(
                            f"Unresolved sibling Markdown reference `{ref.path}` "
                            "does not match any file in this project."
                        ),
                    )
                )

    return diagnostics


def check_templates(
    docs_by_name: Mapping[str, ProjectDocument],
) -> list[Diagnostic]:
    """Enforce ``PROJ-TPL-001`` for ``<output_template>`` and ``{{...}}`` slots.

    Args:
        docs_by_name: Top-level Markdown documents keyed by filename.

    Returns:
        Error diagnostics for unbalanced/duplicate ``<output_template>`` tags
        and malformed double-brace ``{{...}}`` slot delimiters.
    """
    diagnostics: list[Diagnostic] = []

    for name in sorted(docs_by_name):
        doc = docs_by_name[name]
        blocks, unmatched = extract_xml_tag_blocks(doc.text, "output_template")
        for occurrence in unmatched:
            if occurrence.is_closing:
                message = (
                    "Unmatched closing </output_template> tag without an opening tag."
                )
            else:
                message = "Unclosed or nested <output_template> opening tag."
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=occurrence.line,
                    rule=RULE_TPL,
                    severity=Severity.ERROR,
                    message=message,
                )
            )

        diagnostics.extend(
            Diagnostic(
                path=doc.display_path,
                line=extra_block.start_line,
                rule=RULE_TPL,
                severity=Severity.ERROR,
                message=(
                    "Multiple <output_template> blocks are not allowed "
                    "(at most one pair per file)."
                ),
            )
            for extra_block in blocks[1:]
        )

        _, slot_issues = extract_template_slots(doc.text)
        diagnostics.extend(
            Diagnostic(
                path=doc.display_path,
                line=issue.line,
                rule=RULE_TPL,
                severity=Severity.ERROR,
                message=issue.message,
            )
            for issue in slot_issues
        )

    return diagnostics
