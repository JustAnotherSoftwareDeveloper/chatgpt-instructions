"""Pure-Python Markdown extractor helpers for validation rules."""

from __future__ import annotations

import re
from dataclasses import dataclass

_FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
_ATX_HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?[ \t]*$")
_TABLE_DELIM_CELL_RE = re.compile(r"^:?-{1,}:?$")
_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)]+)\)")
_INLINE_CODE_RE = re.compile(r"(`+)([^`]+?)\1")
_MD_PATH_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])([A-Za-z0-9_./-]+\.md)(?![A-Za-z0-9_-])"
)
_SLOT_TOKEN_RE = re.compile(r"(\{\{|\}\})")


@dataclass(frozen=True, slots=True)
class CodeFence:
    """Fenced code block extracted from Markdown text.

    Attributes:
        start_line: 1-based line number of the opening fence.
        end_line: 1-based inclusive line number of the closing fence (or last
            document line if unclosed).
        fence_char: Fence character (``"`"`` or ``"~"``).
        fence_length: Number of characters in the opening fence.
        info: Stripped info string following the opening fence.
        content: Raw lines inside the fence joined with newlines.
        closed: Whether a matching closing fence was encountered.
    """

    start_line: int
    end_line: int
    fence_char: str
    fence_length: int
    info: str
    content: str
    closed: bool


@dataclass(frozen=True, slots=True)
class Heading:
    """ATX Markdown heading outside fenced code blocks.

    Attributes:
        line: 1-based line number of the heading.
        level: Heading level between 1 and 6.
        text: Cleaned heading title text.
    """

    line: int
    level: int
    text: str


@dataclass(frozen=True, slots=True)
class MarkdownTable:
    """Live GFM pipe table outside fenced code blocks.

    Attributes:
        start_line: 1-based line number of the header row.
        end_line: 1-based inclusive line number of the final row.
        headers: Stripped header cell values.
        rows: Tuple of data row tuples.
        raw_text: Raw Markdown source spanning the full table.
    """

    start_line: int
    end_line: int
    headers: tuple[str, ...]
    rows: tuple[tuple[str, ...], ...]
    raw_text: str


@dataclass(frozen=True, slots=True)
class MarkdownLink:
    """Inline Markdown link or image outside fenced code and inline code spans.

    Attributes:
        line: 1-based line number containing the link.
        text: Link label or image alt text.
        target: Parsed link destination without surrounding ``<...>`` or title.
        is_image: True for ``![alt](target)`` image syntax.
    """

    line: int
    text: str
    target: str
    is_image: bool


@dataclass(frozen=True, slots=True)
class BacktickRef:
    """Backticked ``.md`` file reference outside fenced code blocks.

    Attributes:
        line: 1-based line number where the inline code span appears.
        raw: Full inner content of the enclosing backtick span.
        path: Extracted ``.md`` path token.
    """

    line: int
    raw: str
    path: str


@dataclass(frozen=True, slots=True)
class TagOccurrence:
    """Opening or closing XML-like tag occurrence.

    Attributes:
        tag: Tag name without angle brackets.
        line: 1-based line number of the tag.
        is_closing: True for ``</tag>``, False for ``<tag>``.
    """

    tag: str
    line: int
    is_closing: bool


@dataclass(frozen=True, slots=True)
class TagBlock:
    """Balanced XML-like tag block outside code fences and inline code spans.

    Attributes:
        tag: Tag name without angle brackets.
        start_line: 1-based line of the opening tag.
        end_line: 1-based inclusive line of the closing tag.
        content: Text strictly between the opening and closing tags.
        raw_text: Full source lines from ``start_line`` through ``end_line``.
    """

    tag: str
    start_line: int
    end_line: int
    content: str
    raw_text: str


@dataclass(frozen=True, slots=True)
class TemplateSlot:
    """Balanced double-brace template slot ``{{...}}``.

    Attributes:
        line: 1-based line where ``{{`` opens.
        name: Stripped inner slot text.
        raw: Exact ``{{...}}`` substring.
    """

    line: int
    name: str
    raw: str


@dataclass(frozen=True, slots=True)
class TemplateSlotIssue:
    """Structural defect in double-brace ``{{...}}`` template slots.

    Attributes:
        line: 1-based line number where the issue occurs.
        kind: Issue code (``unclosed_open``, ``unmatched_close``,
            ``nested_open``, or ``empty_slot``).
        message: Human-readable explanation.
    """

    line: int
    kind: str
    message: str


@dataclass(frozen=True, slots=True)
class MarkdownDocument:
    """Parsed structural view of a Markdown document.

    Attributes:
        headings: ATX headings outside code fences.
        code_fences: Fenced code blocks.
        tables: Live GFM pipe tables outside code fences.
        links: Inline links and images outside code fences and inline code.
        backtick_md_refs: Backticked ``.md`` path references outside fences.
        fenced_line_numbers: 1-based line numbers belonging to fenced blocks.
    """

    headings: tuple[Heading, ...]
    code_fences: tuple[CodeFence, ...]
    tables: tuple[MarkdownTable, ...]
    links: tuple[MarkdownLink, ...]
    backtick_md_refs: tuple[BacktickRef, ...]
    fenced_line_numbers: frozenset[int]


def _normalize_lines(text: str) -> list[str]:
    """Split normalized LF text into lines."""
    return text.replace("\r\n", "\n").replace("\r", "\n").split("\n")


def _is_closing_fence(line: str, fence_char: str, min_length: int) -> bool:
    """Return True when ``line`` closes an open code fence."""
    stripped = line.lstrip(" ")
    leading_spaces = len(line) - len(stripped)
    if leading_spaces > 3:
        return False
    tail = stripped.rstrip(" \t")
    return len(tail) >= min_length and set(tail) == {fence_char}


def extract_code_fences(
    text: str,
    *,
    start_line: int = 1,
) -> tuple[list[CodeFence], frozenset[int]]:
    """Extract CommonMark fenced code blocks and their 1-based line numbers.

    Args:
        text: Markdown document text.
        start_line: 1-based line offset for the first line of ``text``.

    Returns:
        Tuple of ``(code_fences, fenced_line_numbers)``.
    """
    lines = _normalize_lines(text)
    fences: list[CodeFence] = []
    fenced_lines: set[int] = set()

    in_fence = False
    open_line = 0
    fence_char = ""
    fence_len = 0
    info = ""
    content_lines: list[str] = []

    for offset, line in enumerate(lines):
        line_no = start_line + offset
        if not in_fence:
            match = _FENCE_OPEN_RE.match(line)
            if match is None:
                continue
            marker = match.group(1)
            raw_info = match.group(2)
            # CommonMark forbids backticks in the info string of backtick fences.
            if marker[0] == "`" and "`" in raw_info:
                continue
            in_fence = True
            open_line = line_no
            fence_char = marker[0]
            fence_len = len(marker)
            info = raw_info.strip()
            content_lines = []
            fenced_lines.add(line_no)
            continue

        fenced_lines.add(line_no)
        if _is_closing_fence(line, fence_char, fence_len):
            fences.append(
                CodeFence(
                    start_line=open_line,
                    end_line=line_no,
                    fence_char=fence_char,
                    fence_length=fence_len,
                    info=info,
                    content="\n".join(content_lines),
                    closed=True,
                )
            )
            in_fence = False
        else:
            content_lines.append(line)

    if in_fence:
        fences.append(
            CodeFence(
                start_line=open_line,
                end_line=start_line + len(lines) - 1,
                fence_char=fence_char,
                fence_length=fence_len,
                info=info,
                content="\n".join(content_lines),
                closed=False,
            )
        )

    return fences, frozenset(fenced_lines)


def _strip_inline_code(line: str) -> str:
    """Replace inline code spans with spaces to preserve line structure."""
    return _INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), line)


def _split_table_row(line: str) -> list[str]:
    """Split a GFM pipe-table row into stripped cell strings."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith(r"\|"):
        stripped = stripped[:-1]

    cells: list[str] = []
    current: list[str] = []
    idx = 0
    while idx < len(stripped):
        char = stripped[idx]
        if char == "\\" and idx + 1 < len(stripped) and stripped[idx + 1] == "|":
            current.append("|")
            idx += 2
            continue
        if char == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
        idx += 1
    cells.append("".join(current).strip())
    return cells


def _is_table_delimiter(line: str, expected_cols: int) -> bool:
    """Return True when ``line`` is a valid GFM table delimiter row."""
    if "|" not in line:
        return False
    cells = _split_table_row(line)
    if len(cells) != expected_cols:
        return False
    return all(_TABLE_DELIM_CELL_RE.match(cell) is not None for cell in cells)


def _extract_tables(
    lines: list[str],
    fenced_lines: frozenset[int],
    *,
    start_line: int,
) -> list[MarkdownTable]:
    """Extract live GFM tables outside fenced code blocks."""
    tables: list[MarkdownTable] = []
    idx = 0
    total = len(lines)

    while idx + 1 < total:
        line_no = start_line + idx
        next_line_no = line_no + 1
        if line_no in fenced_lines or next_line_no in fenced_lines:
            idx += 1
            continue

        header_line = lines[idx]
        delim_line = lines[idx + 1]
        if "|" not in header_line:
            idx += 1
            continue

        headers = _split_table_row(header_line)
        if not _is_table_delimiter(delim_line, len(headers)):
            idx += 1
            continue

        rows: list[tuple[str, ...]] = []
        end_idx = idx + 1
        cursor = idx + 2
        while cursor < total:
            cursor_line_no = start_line + cursor
            candidate = lines[cursor]
            if (
                cursor_line_no in fenced_lines
                or not candidate.strip()
                or "|" not in candidate
                or _ATX_HEADING_RE.match(candidate) is not None
            ):
                break
            rows.append(tuple(_split_table_row(candidate)))
            end_idx = cursor
            cursor += 1

        tables.append(
            MarkdownTable(
                start_line=line_no,
                end_line=start_line + end_idx,
                headers=tuple(headers),
                rows=tuple(rows),
                raw_text="\n".join(lines[idx : end_idx + 1]),
            )
        )
        idx = end_idx + 1

    return tables


def _parse_link_target(raw_destination: str) -> str:
    """Extract destination path/URL from inside Markdown link parentheses."""
    dest = raw_destination.strip()
    if dest.startswith("<") and ">" in dest:
        return dest[1 : dest.index(">")].strip()
    parts = dest.split(maxsplit=1)
    return parts[0] if parts else ""


def _clean_heading_text(raw_text: str) -> str:
    """Remove optional ATX closing hash markers from a heading title."""
    cleaned = raw_text.strip()
    return re.sub(r"[ \t]+#+$", "", cleaned).strip()


def parse_markdown(text: str, *, start_line: int = 1) -> MarkdownDocument:
    """Parse headings, code fences, live tables, links, and backtick refs.

    Args:
        text: Markdown source text.
        start_line: 1-based line offset for the first line of ``text``.

    Returns:
        Immutable ``MarkdownDocument`` summarizing all extracted elements.
    """
    lines = _normalize_lines(text)
    fences, fenced_lines = extract_code_fences(text, start_line=start_line)
    tables = _extract_tables(lines, fenced_lines, start_line=start_line)

    headings: list[Heading] = []
    links: list[MarkdownLink] = []
    backtick_refs: list[BacktickRef] = []

    for offset, line in enumerate(lines):
        line_no = start_line + offset
        if line_no in fenced_lines:
            continue

        heading_match = _ATX_HEADING_RE.match(line)
        if heading_match is not None:
            level = len(heading_match.group(1))
            title = _clean_heading_text(heading_match.group(2) or "")
            headings.append(Heading(line=line_no, level=level, text=title))

        for code_match in _INLINE_CODE_RE.finditer(line):
            inner = code_match.group(2).strip()
            backtick_refs.extend(
                BacktickRef(
                    line=line_no,
                    raw=inner,
                    path=token_match.group(1),
                )
                for token_match in _MD_PATH_TOKEN_RE.finditer(inner)
            )

        scrubbed = _strip_inline_code(line)
        for link_match in _LINK_RE.finditer(scrubbed):
            target = _parse_link_target(link_match.group(3))
            if target:
                links.append(
                    MarkdownLink(
                        line=line_no,
                        text=link_match.group(2),
                        target=target,
                        is_image=bool(link_match.group(1)),
                    )
                )

    return MarkdownDocument(
        headings=tuple(headings),
        code_fences=tuple(fences),
        tables=tuple(tables),
        links=tuple(links),
        backtick_md_refs=tuple(backtick_refs),
        fenced_line_numbers=fenced_lines,
    )


def extract_xml_tag_blocks(
    text: str,
    tag: str,
    *,
    start_line: int = 1,
) -> tuple[list[TagBlock], list[TagOccurrence]]:
    """Extract balanced XML-like tag blocks and report unmatched tags.

    Ignores tags occurring inside fenced code blocks or inline backtick spans
    (such as prose documenting ``<output_template>``).

    Args:
        text: Markdown source text.
        tag: Tag name to match (for example, ``"output_template"``).
        start_line: 1-based line offset for the first line of ``text``.

    Returns:
        Tuple of ``(balanced_blocks, unmatched_occurrences)``.

    Raises:
        ValueError: If ``tag`` is empty or contains non-identifier characters.
    """
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", tag):
        raise ValueError(f"Invalid XML tag name: {tag!r}.")

    lines = _normalize_lines(text)
    _, fenced_lines = extract_code_fences(text, start_line=start_line)
    tag_re = re.compile(rf"<(/?){re.escape(tag)}>")

    blocks: list[TagBlock] = []
    unmatched: list[TagOccurrence] = []

    open_line_idx: int | None = None
    open_col_end: int = 0

    for idx, line in enumerate(lines):
        line_no = start_line + idx
        if line_no in fenced_lines:
            continue
        scrubbed = _strip_inline_code(line)
        for match in tag_re.finditer(scrubbed):
            is_closing = match.group(1) == "/"
            if not is_closing:
                if open_line_idx is not None:
                    unmatched.append(
                        TagOccurrence(tag=tag, line=line_no, is_closing=False)
                    )
                else:
                    open_line_idx = idx
                    open_col_end = match.end()
            elif open_line_idx is None:
                unmatched.append(TagOccurrence(tag=tag, line=line_no, is_closing=True))
            else:
                if open_line_idx == idx:
                    content = line[open_col_end : match.start()]
                else:
                    first_part = lines[open_line_idx][open_col_end:]
                    middle_parts = lines[open_line_idx + 1 : idx]
                    last_part = line[: match.start()]
                    content = "\n".join([first_part, *middle_parts, last_part])
                blocks.append(
                    TagBlock(
                        tag=tag,
                        start_line=start_line + open_line_idx,
                        end_line=line_no,
                        content=content,
                        raw_text="\n".join(lines[open_line_idx : idx + 1]),
                    )
                )
                open_line_idx = None

    if open_line_idx is not None:
        unmatched.append(
            TagOccurrence(
                tag=tag,
                line=start_line + open_line_idx,
                is_closing=False,
            )
        )

    return blocks, unmatched


def extract_template_slots(
    text: str,
    *,
    start_line: int = 1,
) -> tuple[list[TemplateSlot], list[TemplateSlotIssue]]:
    """Extract double-brace ``{{...}}`` template slots and delimiter defects.

    Skips fenced code blocks while scanning inline text (including inline code
    spans that embed template slots such as ``tags: [{{...}}]``).

    Args:
        text: Markdown source text.
        start_line: 1-based line offset for the first line of ``text``.

    Returns:
        Tuple of ``(slots, issues)``.
    """
    lines = _normalize_lines(text)
    _, fenced_lines = extract_code_fences(text, start_line=start_line)

    slots: list[TemplateSlot] = []
    issues: list[TemplateSlotIssue] = []

    open_line: int | None = None
    buffer_parts: list[str] = []

    for offset, line in enumerate(lines):
        line_no = start_line + offset
        if line_no in fenced_lines:
            if open_line is not None:
                issues.append(
                    TemplateSlotIssue(
                        line=open_line,
                        kind="unclosed_open",
                        message="Unclosed '{{' before fenced code block.",
                    )
                )
                open_line = None
                buffer_parts = []
            continue

        pos = 0
        for match in _SLOT_TOKEN_RE.finditer(line):
            delimiter = match.group(1)
            if delimiter == "{{":
                if open_line is not None:
                    issues.append(
                        TemplateSlotIssue(
                            line=line_no,
                            kind="nested_open",
                            message="Nested '{{' encountered before closing '}}'.",
                        )
                    )
                    buffer_parts.append(line[pos : match.end()])
                else:
                    open_line = line_no
                    buffer_parts = []
            elif open_line is None:
                issues.append(
                    TemplateSlotIssue(
                        line=line_no,
                        kind="unmatched_close",
                        message="Unmatched '}}' without preceding '{{'.",
                    )
                )
            else:
                buffer_parts.append(line[pos : match.start()])
                inner = "".join(buffer_parts)
                stripped = inner.strip()
                if not stripped:
                    issues.append(
                        TemplateSlotIssue(
                            line=open_line,
                            kind="empty_slot",
                            message="Empty template slot '{{}}' is not allowed.",
                        )
                    )
                else:
                    slots.append(
                        TemplateSlot(
                            line=open_line,
                            name=stripped,
                            raw=f"{{{{{inner}}}}}",
                        )
                    )
                open_line = None
                buffer_parts = []
            pos = match.end()

        if open_line is not None:
            buffer_parts.append(line[pos:] + "\n")

    if open_line is not None:
        issues.append(
            TemplateSlotIssue(
                line=open_line,
                kind="unclosed_open",
                message="Unclosed '{{' reached end of document.",
            )
        )

    return slots, issues
