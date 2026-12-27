"""Top-level orchestrator for ChatGPT Project validation."""

from __future__ import annotations

from typing import TYPE_CHECKING

from lib.shared import Diagnostic, Severity, parse_markdown, sort_diagnostics

from .discovery import discover_project_dirs, format_display_path
from .models import ProjectCheckConfig, ProjectDocument
from .quality_rules import check_budgets, check_chunk_boundaries, check_craft
from .structure_rules import (
    RULE_LAYOUT,
    check_layout,
    check_routing,
    check_sibling_refs,
    check_templates,
)

if TYPE_CHECKING:
    from pathlib import Path


def _load_top_level_docs(
    project_dir: Path,
    all_md_files: list[Path],
    *,
    display_root: Path | None,
) -> tuple[dict[str, ProjectDocument], list[Diagnostic]]:
    """Load and parse all top-level ``*.md`` files inside ``project_dir``."""
    docs: dict[str, ProjectDocument] = {}
    diagnostics: list[Diagnostic] = []
    for md_path in sorted(all_md_files):
        if md_path.parent != project_dir:
            continue
        display_path = format_display_path(md_path, display_root)
        try:
            text = md_path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            diagnostics.append(
                Diagnostic(
                    path=display_path,
                    line=None,
                    rule=RULE_LAYOUT,
                    severity=Severity.ERROR,
                    message=f"Markdown file is not valid UTF-8: {exc.reason}.",
                )
            )
            continue
        docs[md_path.name] = ProjectDocument(
            name=md_path.name,
            path=md_path,
            display_path=display_path,
            text=text,
            markdown=parse_markdown(text),
        )
    return docs, diagnostics


def validate_project(
    project_dir: Path,
    *,
    config: ProjectCheckConfig | None = None,
    display_root: Path | None = None,
) -> list[Diagnostic]:
    """Validate a single ChatGPT Project directory against all 7 ``PROJ-*`` rules.

    Args:
        project_dir: Path to one ChatGPT Project directory.
        config: Optional threshold configuration (defaults to Plus plan,
            8,000-char ``MAIN.md`` cap, 800/400 chunking).
        display_root: Optional root directory used to format diagnostic paths.

    Returns:
        Deterministically sorted list of emitted ``Diagnostic`` objects.
    """
    active_config = config or ProjectCheckConfig()
    all_md_files = sorted(project_dir.rglob("*.md"))
    docs_by_name, load_diagnostics = _load_top_level_docs(
        project_dir,
        all_md_files,
        display_root=display_root,
    )
    uploaded_md_files = sum(
        1 for md_path in all_md_files if md_path != project_dir / "MAIN.md"
    )

    diagnostics: list[Diagnostic] = list(load_diagnostics)
    diagnostics.extend(
        check_layout(project_dir, all_md_files, display_root=display_root)
    )
    diagnostics.extend(
        check_routing(project_dir, docs_by_name, display_root=display_root)
    )
    diagnostics.extend(check_sibling_refs(docs_by_name))
    diagnostics.extend(check_templates(docs_by_name))
    diagnostics.extend(
        check_budgets(
            project_dir,
            docs_by_name,
            uploaded_md_files,
            config=active_config,
            display_root=display_root,
        )
    )
    diagnostics.extend(check_chunk_boundaries(docs_by_name, config=active_config))
    diagnostics.extend(check_craft(docs_by_name, config=active_config))

    return sort_diagnostics(diagnostics)


def validate_projects(
    target: Path,
    *,
    config: ProjectCheckConfig | None = None,
) -> list[Diagnostic]:
    """Validate either a single project directory or a parent ``projects/`` dir.

    Args:
        target: Single project directory or parent directory of projects.
        config: Optional threshold configuration.

    Returns:
        Deterministically sorted diagnostics aggregated across all discovered
        project directories.

    Raises:
        ProjectDiscoveryError: If ``target`` does not exist or is not a
            directory.
    """
    active_config = config or ProjectCheckConfig()
    project_dirs = discover_project_dirs(target)
    display_root = target.parent if project_dirs == [target] else target

    diagnostics: list[Diagnostic] = []
    for project_dir in project_dirs:
        diagnostics.extend(
            validate_project(
                project_dir,
                config=active_config,
                display_root=display_root,
            )
        )
    return sort_diagnostics(diagnostics)
