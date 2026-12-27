"""Prompt craft heuristics: cross-file n-gram duplication and negation density."""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass
from typing import TYPE_CHECKING

from .markdown_ast import extract_code_fences

if TYPE_CHECKING:
    from collections.abc import Mapping

_WORD_RE = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?")
_HEADING_LINE_RE = re.compile(r"^ {0,3}#{1,6}(?:[ \t]|$)")
_EMPHASIS_RE = re.compile(r"(\*\*|__|\*)")
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")
_NEGATION_RE = re.compile(
    r"\b("
    r"do\s+not|don't|does\s+not|doesn't|"
    r"must\s+not|mustn't|should\s+not|shouldn't|"
    r"cannot|can't|never|avoid|forbid(?:den)?|prohibit(?:ed)?"
    r")\b",
    re.IGNORECASE,
)
_REDIRECT_VERB = (
    r"(?:use|see|refer\s+to|route\s+to|delegate\s+to|"
    r"handled\s+by|owned\s+by|defer\s+to)"
)
_ROUTING_REDIRECT_RE = re.compile(
    rf"(?:"
    rf"\b{_REDIRECT_VERB}\s+`?[\w./-]+\.md`?"
    rf"|\b{_REDIRECT_VERB}\s+`[a-z0-9][a-z0-9_-]*`"
    rf"|\(\s*(?:use|see)\s+`?[a-z0-9][a-z0-9_.-]*`?\s*\)"
    rf")",
    re.IGNORECASE,
)


@dataclass(frozen=True, slots=True)
class DuplicateNgram:
    """Normalized word n-gram duplicated across multiple files.

    Attributes:
        ngram: Space-joined normalized n-gram string.
        files: Sorted unique file paths containing the n-gram.
        occurrences: Sorted ``(path, line)`` start locations across all files.
    """

    ngram: str
    files: tuple[str, ...]
    occurrences: tuple[tuple[str, int], ...]


@dataclass(frozen=True, slots=True)
class NegationMatch:
    """Single behavioral negation hit outside sibling routing redirects.

    Attributes:
        line: 1-based line number containing the match.
        phrase: Normalized matched negation phrase.
        clause: Trimmed sentence or line context around the negation.
    """

    line: int
    phrase: str
    clause: str


@dataclass(frozen=True, slots=True)
class NegationDensityReport:
    """Behavioral negation-density summary for a Markdown document.

    Attributes:
        total_words: Total prose words counted outside fenced code blocks.
        negation_count: Behavioral negation matches excluding routing redirects.
        excluded_redirect_count: Negations skipped as sibling routing redirects.
        density_per_100_words: Behavioral negations per 100 prose words.
        matches: Ordered tuple of counted behavioral negation matches.
    """

    total_words: int
    negation_count: int
    excluded_redirect_count: int
    density_per_100_words: float
    matches: tuple[NegationMatch, ...]


def _extract_prose_segments(
    text: str,
    *,
    start_line: int = 1,
) -> list[list[tuple[str, int]]]:
    """Extract lowercased prose word segments broken by fences, blanks, and headings."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    _, fenced_lines = extract_code_fences(text, start_line=start_line)
    segments: list[list[tuple[str, int]]] = []
    current: list[tuple[str, int]] = []
    for offset, line in enumerate(lines):
        line_no = start_line + offset
        if (
            line_no in fenced_lines
            or not line.strip()
            or _HEADING_LINE_RE.match(line) is not None
        ):
            if current:
                segments.append(current)
                current = []
            continue
        current.extend(
            (match.group(0).lower(), line_no) for match in _WORD_RE.finditer(line)
        )
    if current:
        segments.append(current)
    return segments


def find_cross_file_duplicates(
    files: Mapping[str, str],
    *,
    ngram_size: int = 8,
    min_files: int = 2,
    line_offsets: Mapping[str, int] | None = None,
) -> list[DuplicateNgram]:
    """Detect normalized prose n-grams duplicated across distinct files.

    Skips fenced code blocks, breaks n-gram windows across blank lines and
    Markdown headings, and returns results in deterministic order sorted by
    ``(files, ngram)``.

    Args:
        files: Mapping from file path label to Markdown text.
        ngram_size: Number of consecutive words per n-gram (must be >= 1).
        min_files: Minimum number of distinct files required to report an
            n-gram (must be >= 2).
        line_offsets: Optional mapping from file path label to 1-based starting
            line offset (defaults to ``1`` per file).

    Returns:
        Deterministically ordered list of ``DuplicateNgram`` findings.

    Raises:
        ValueError: If ``ngram_size < 1`` or ``min_files < 2``.
    """
    if ngram_size < 1:
        raise ValueError(f"ngram_size must be >= 1, got {ngram_size}.")
    if min_files < 2:
        raise ValueError(f"min_files must be >= 2, got {min_files}.")

    ngram_occurrences: dict[str, list[tuple[str, int]]] = defaultdict(list)
    ngram_files: dict[str, set[str]] = defaultdict(set)

    for path in sorted(files):
        base_line = line_offsets.get(path, 1) if line_offsets is not None else 1
        for segment in _extract_prose_segments(files[path], start_line=base_line):
            if len(segment) < ngram_size:
                continue
            for idx in range(len(segment) - ngram_size + 1):
                window = segment[idx : idx + ngram_size]
                ngram_text = " ".join(word for word, _ in window)
                occ_line = window[0][1]
                ngram_occurrences[ngram_text].append((path, occ_line))
                ngram_files[ngram_text].add(path)

    duplicates: list[DuplicateNgram] = []
    for ngram_text, paths in ngram_files.items():
        if len(paths) < min_files:
            continue
        sorted_files = tuple(sorted(paths))
        sorted_occurrences = tuple(sorted(set(ngram_occurrences[ngram_text])))
        duplicates.append(
            DuplicateNgram(
                ngram=ngram_text,
                files=sorted_files,
                occurrences=sorted_occurrences,
            )
        )

    duplicates.sort(key=lambda item: (item.files, item.ngram))
    return duplicates


def is_routing_redirect(clause: str) -> bool:
    """Return True when a clause redirects work to a sibling file or skill.

    Recognizes patterns such as ``for X, see `foo.md` ``,
    ``do not ...; use `foo.md` ``, and ``(use find-options)``.

    Args:
        clause: Single sentence or line segment to inspect.

    Returns:
        True if the clause contains a sibling routing redirect pattern.
    """
    return _ROUTING_REDIRECT_RE.search(clause) is not None


def analyze_negation_density(
    text: str,
    *,
    start_line: int = 1,
) -> NegationDensityReport:
    """Measure behavioral negation density while excluding routing redirects.

    Skips fenced code blocks, strips Markdown emphasis markers so constructs
    like ``do **not**`` are detected, and ignores negations inside sibling
    routing redirect sentences.

    Args:
        text: Markdown document text to analyze.
        start_line: 1-based line offset for the first line of ``text``.

    Returns:
        ``NegationDensityReport`` with counts, density per 100 words, and hits.
    """
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    _, fenced_lines = extract_code_fences(text, start_line=start_line)

    total_words = 0
    excluded_redirects = 0
    matches: list[NegationMatch] = []

    for offset, line in enumerate(lines):
        line_no = start_line + offset
        if line_no in fenced_lines:
            continue

        total_words += len(_WORD_RE.findall(line))
        cleaned_line = _EMPHASIS_RE.sub("", line)

        for sentence in _SENTENCE_SPLIT_RE.split(cleaned_line):
            clause = sentence.strip()
            if not clause:
                continue
            negations = list(_NEGATION_RE.finditer(clause))
            if not negations:
                continue
            if is_routing_redirect(clause):
                excluded_redirects += len(negations)
                continue
            for hit in negations:
                phrase = re.sub(r"\s+", " ", hit.group(1).lower())
                matches.append(
                    NegationMatch(
                        line=line_no,
                        phrase=phrase,
                        clause=clause,
                    )
                )

    negation_count = len(matches)
    density = (negation_count / total_words) * 100.0 if total_words > 0 else 0.0
    return NegationDensityReport(
        total_words=total_words,
        negation_count=negation_count,
        excluded_redirect_count=excluded_redirects,
        density_per_100_words=density,
        matches=tuple(matches),
    )
