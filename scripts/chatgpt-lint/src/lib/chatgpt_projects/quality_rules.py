"""Budget, chunking, and craft rules PROJ-BUDGET-001, PROJ-CHUNK-001, PROJ-CRAFT-001."""

from __future__ import annotations

from collections import defaultdict
from typing import TYPE_CHECKING

from lib.shared import (
    Diagnostic,
    FrontmatterStatus,
    Severity,
    analyze_negation_density,
    count_tokens,
    extract_xml_tag_blocks,
    find_cross_file_duplicates,
    parse_frontmatter,
    simulate_chunk_boundaries,
)

from .discovery import format_display_path
from .models import (
    MAIN_WARN_RATIO,
    PLAN_CAP_WARN_RATIO,
    PLAN_FILE_CAPS,
)

if TYPE_CHECKING:
    from collections.abc import Mapping, Sequence
    from pathlib import Path

    from lib.shared import ChunkSpan, DuplicateNgram

    from .models import ProjectCheckConfig, ProjectDocument

RULE_BUDGET = "PROJ-BUDGET-001"
RULE_CHUNK = "PROJ-CHUNK-001"
RULE_CRAFT = "PROJ-CRAFT-001"


def check_budgets(
    project_dir: Path,
    docs_by_name: Mapping[str, ProjectDocument],
    uploaded_md_files: int,
    *,
    config: ProjectCheckConfig,
    display_root: Path | None = None,
) -> list[Diagnostic]:
    """Enforce ``PROJ-BUDGET-001`` for ``MAIN.md`` character and plan file caps.

    Args:
        project_dir: Root directory of a single ChatGPT Project.
        docs_by_name: Top-level Markdown documents keyed by filename.
        uploaded_md_files: Number of uploaded project ``.md`` files inside
            ``project_dir`` (excluding root ``MAIN.md``).
        config: Active project validation configuration.
        display_root: Optional root for deterministic diagnostic path display.

    Returns:
        Warning or error diagnostics when character or file-count thresholds
        are exceeded.
    """
    diagnostics: list[Diagnostic] = []

    main_doc = docs_by_name.get("MAIN.md")
    if main_doc is not None:
        char_count = len(main_doc.text)
        max_chars = config.max_main_chars
        warn_chars = max_chars * MAIN_WARN_RATIO
        if char_count > max_chars:
            diagnostics.append(
                Diagnostic(
                    path=main_doc.display_path,
                    line=None,
                    rule=RULE_BUDGET,
                    severity=Severity.ERROR,
                    message=(
                        f"MAIN.md length ({char_count} chars) exceeds maximum "
                        f"budget of {max_chars} chars."
                    ),
                )
            )
        elif char_count > warn_chars:
            diagnostics.append(
                Diagnostic(
                    path=main_doc.display_path,
                    line=None,
                    rule=RULE_BUDGET,
                    severity=Severity.WARNING,
                    message=(
                        f"MAIN.md length ({char_count} chars) exceeds 87.5% "
                        f"warning threshold ({warn_chars:g} of {max_chars} chars)."
                    ),
                )
            )

    plan_cap = PLAN_FILE_CAPS[config.plan]
    warn_cap = plan_cap * PLAN_CAP_WARN_RATIO
    project_display = format_display_path(project_dir, display_root)
    if uploaded_md_files > plan_cap:
        diagnostics.append(
            Diagnostic(
                path=project_display,
                line=None,
                rule=RULE_BUDGET,
                severity=Severity.ERROR,
                message=(
                    f"Project contains {uploaded_md_files} uploaded project .md "
                    f"files (excluding MAIN.md), exceeding the '{config.plan}' "
                    f"plan cap of {plan_cap}."
                ),
            )
        )
    elif uploaded_md_files > warn_cap:
        diagnostics.append(
            Diagnostic(
                path=project_display,
                line=None,
                rule=RULE_BUDGET,
                severity=Severity.WARNING,
                message=(
                    f"Project contains {uploaded_md_files} uploaded project .md "
                    f"files (excluding MAIN.md), exceeding 80% of the "
                    f"'{config.plan}' plan cap ({plan_cap})."
                ),
            )
        )

    return diagnostics


def _resolve_force_fallback(config: ProjectCheckConfig) -> bool:
    """Probe token backend once so offline runs avoid per-line retries."""
    if config.force_token_fallback:
        return True
    probe = count_tokens(
        "probe",
        encoding=config.token_encoding,
        encoder_loader=config.encoder_loader,
    )
    return probe.backend == "fallback"


def _spans_chunk_split(
    start_line: int,
    end_line: int,
    spans: Sequence[ChunkSpan],
) -> bool:
    """Return True when a line range is not wholly contained in any chunk."""
    if len(spans) <= 1:
        return False
    wholly_contained = any(
        span.start_line <= start_line and end_line <= span.end_line for span in spans
    )
    return not wholly_contained


def check_chunk_boundaries(
    docs_by_name: Mapping[str, ProjectDocument],
    *,
    config: ProjectCheckConfig,
) -> list[Diagnostic]:
    """Enforce ``PROJ-CHUNK-001`` for templates and tables spanning chunk splits.

    Simulates mechanical File Search chunking (default 800 tokens / 400
    overlap) on every non-``MAIN.md`` project file and warns when an
    ``<output_template>`` block or live Markdown table spans a chunk split.

    Args:
        docs_by_name: Top-level Markdown documents keyed by filename.
        config: Active project validation configuration.

    Returns:
        Warning diagnostics for blocks or tables crossing simulated chunk
        boundaries.
    """
    sibling_names = sorted(name for name in docs_by_name if name != "MAIN.md")
    if not sibling_names:
        return []

    use_fallback = _resolve_force_fallback(config)
    diagnostics: list[Diagnostic] = []

    for name in sibling_names:
        doc = docs_by_name[name]
        spans = simulate_chunk_boundaries(
            doc.text,
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            encoding=config.token_encoding,
            force_fallback=use_fallback,
            encoder_loader=config.encoder_loader,
        )
        blocks, _ = extract_xml_tag_blocks(doc.text, "output_template")
        chunk_label = f"{config.chunk_size}/{config.chunk_overlap}-token"
        diagnostics.extend(
            Diagnostic(
                path=doc.display_path,
                line=block.start_line,
                rule=RULE_CHUNK,
                severity=Severity.WARNING,
                message=(
                    "<output_template> block "
                    f"(lines {block.start_line}-{block.end_line}) spans a "
                    f"simulated {chunk_label} chunk split."
                ),
            )
            for block in blocks
            if _spans_chunk_split(block.start_line, block.end_line, spans)
        )

        diagnostics.extend(
            Diagnostic(
                path=doc.display_path,
                line=table.start_line,
                rule=RULE_CHUNK,
                severity=Severity.WARNING,
                message=(
                    f"Markdown table (lines {table.start_line}-{table.end_line}) "
                    f"spans a simulated {chunk_label} chunk split."
                ),
            )
            for table in doc.markdown.tables
            if _spans_chunk_split(table.start_line, table.end_line, spans)
        )

    return diagnostics


def _strip_frontmatter_for_craft(doc: ProjectDocument) -> tuple[str, int]:
    """Return Markdown body and 1-based start line with YAML frontmatter stripped."""
    fm = parse_frontmatter(doc.text)
    if fm.status is FrontmatterStatus.OK:
        return fm.body, fm.body_start_line
    return doc.text, 1


def _blank_table_lines(doc: ProjectDocument, text: str, start_line: int) -> str:
    """Replace Markdown table lines in ``text`` with blank lines, keeping offsets."""
    if not doc.markdown.tables:
        return text
    table_lines: set[int] = set()
    for table in doc.markdown.tables:
        table_lines.update(range(table.start_line, table.end_line + 1))
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    return "\n".join(
        "" if (start_line + idx) in table_lines else line
        for idx, line in enumerate(lines)
    )


def check_craft(
    docs_by_name: Mapping[str, ProjectDocument],
    *,
    config: ProjectCheckConfig,
) -> list[Diagnostic]:
    """Enforce ``PROJ-CRAFT-001`` for cross-file duplication and negation density.

    Args:
        docs_by_name: Top-level Markdown documents keyed by filename.
        config: Active project validation configuration.

    Returns:
        Warning diagnostics summarizing duplicated n-gram groups across files
        and flagging files with elevated behavioral negation density.
    """
    diagnostics: list[Diagnostic] = []

    stripped_docs = {
        name: _strip_frontmatter_for_craft(doc) for name, doc in docs_by_name.items()
    }
    file_texts = {
        name: (
            _blank_table_lines(docs_by_name[name], body, body_start)
            if name == "MAIN.md"
            else body
        )
        for name, (body, body_start) in stripped_docs.items()
    }
    line_offsets = {name: body_start for name, (_, body_start) in stripped_docs.items()}

    duplicates = find_cross_file_duplicates(
        file_texts,
        ngram_size=config.ngram_size,
        min_files=2,
        line_offsets=line_offsets,
    )
    grouped: dict[tuple[str, ...], list[DuplicateNgram]] = defaultdict(list)
    for dup in duplicates:
        grouped[dup.files].append(dup)

    for file_tuple in sorted(grouped):
        items = grouped[file_tuple]
        primary_name = file_tuple[0]
        other_files = ", ".join(file_tuple[1:])
        primary_lines = [
            line
            for file_name, line in items[0].occurrences
            if file_name == primary_name
        ]
        diagnostics.append(
            Diagnostic(
                path=docs_by_name[primary_name].display_path,
                line=primary_lines[0],
                rule=RULE_CRAFT,
                severity=Severity.WARNING,
                message=(
                    f"Cross-file prose duplication with {other_files} "
                    f"({len(items)} shared {config.ngram_size}-gram(s), "
                    f"e.g. '{items[0].ngram}')."
                ),
            )
        )

    for name in sorted(docs_by_name):
        doc = docs_by_name[name]
        body, body_start = stripped_docs[name]
        report = analyze_negation_density(body, start_line=body_start)
        if (
            report.negation_count >= config.min_negation_count
            and report.density_per_100_words > config.max_negation_density
        ):
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=report.matches[0].line,
                    rule=RULE_CRAFT,
                    severity=Severity.WARNING,
                    message=(
                        f"Elevated behavioral negation density: "
                        f"{report.negation_count} negations in "
                        f"{report.total_words} words "
                        f"({report.density_per_100_words:.2f} per 100 words, "
                        f"threshold {config.max_negation_density:g}; excluded "
                        f"{report.excluded_redirect_count} routing redirects)."
                    ),
                )
            )

    return diagnostics
