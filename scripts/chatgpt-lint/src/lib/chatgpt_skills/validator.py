"""Top-level orchestrator for Global ChatGPT Skill validation."""

from __future__ import annotations

from typing import TYPE_CHECKING

from lib.shared import (
    Diagnostic,
    Severity,
    parse_frontmatter,
    parse_markdown,
    sort_diagnostics,
)

from .discovery import discover_skill_dirs, format_display_path
from .metadata_rules import RULE_FRONTMATTER, check_frontmatter, check_skill_size
from .models import SkillCheckConfig, SkillDocument
from .openai_yaml_rules import check_openai_yaml
from .security_rules import check_skill_security
from .structure_rules import RULE_LINK, check_skill_links, check_skill_scripts

if TYPE_CHECKING:
    from pathlib import Path


def _load_skill_document(
    skill_dir: Path,
    *,
    display_root: Path | None,
) -> tuple[SkillDocument | None, list[Diagnostic]]:
    """Load and parse ``SKILL.md`` inside ``skill_dir`` if present."""
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists() and not skill_md.is_symlink():
        return None, []

    skill_display = format_display_path(skill_md, display_root)
    if not skill_md.resolve().is_relative_to(skill_dir.resolve()):
        return None, [
            Diagnostic(
                path=skill_display,
                line=None,
                rule=RULE_LINK,
                severity=Severity.ERROR,
                message="SKILL.md symlink escapes the skill directory.",
            )
        ]

    if not skill_md.is_file():
        return None, []

    try:
        text = skill_md.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        return None, [
            Diagnostic(
                path=skill_display,
                line=None,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message=f"SKILL.md is not valid UTF-8: {exc.reason}.",
            )
        ]

    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    return (
        SkillDocument(
            path=skill_md,
            display_path=skill_display,
            text=text,
            frontmatter=parse_frontmatter(text),
            markdown=parse_markdown(text),
            line_count=len(normalized.splitlines()),
        ),
        [],
    )


def validate_skill(
    skill_dir: Path,
    *,
    config: SkillCheckConfig | None = None,
    display_root: Path | None = None,
) -> list[Diagnostic]:
    """Validate a single Global ChatGPT Skill directory against all 6 rules.

    Args:
        skill_dir: Path to one Global ChatGPT Skill directory.
        config: Optional threshold configuration (defaults to 500 max lines).
        display_root: Optional root directory used to format diagnostic paths.

    Returns:
        Deterministically sorted list of emitted ``Diagnostic`` objects.
    """
    active_config = config or SkillCheckConfig()
    doc, load_diagnostics = _load_skill_document(skill_dir, display_root=display_root)

    diagnostics: list[Diagnostic] = list(load_diagnostics)
    if not load_diagnostics:
        diagnostics.extend(check_frontmatter(skill_dir, doc, display_root=display_root))
    diagnostics.extend(check_openai_yaml(skill_dir, display_root=display_root))
    diagnostics.extend(check_skill_links(skill_dir, doc))

    script_diagnostics, parsed_scripts = check_skill_scripts(
        skill_dir, display_root=display_root
    )
    diagnostics.extend(script_diagnostics)
    diagnostics.extend(check_skill_security(doc, parsed_scripts))
    diagnostics.extend(check_skill_size(doc, config=active_config))

    return sort_diagnostics(diagnostics)


def validate_skills(
    target: Path,
    *,
    config: SkillCheckConfig | None = None,
) -> list[Diagnostic]:
    """Validate either a single skill directory or a parent ``skills/`` dir.

    Args:
        target: Single Global Skill directory or parent directory of skills.
        config: Optional threshold configuration.

    Returns:
        Deterministically sorted diagnostics aggregated across all discovered
        skill directories.

    Raises:
        SkillDiscoveryError: If ``target`` does not exist or is not a
            directory.
    """
    active_config = config or SkillCheckConfig()
    skill_dirs = discover_skill_dirs(target)
    display_root = target.parent if skill_dirs == [target] else target

    diagnostics: list[Diagnostic] = []
    for skill_dir in skill_dirs:
        diagnostics.extend(
            validate_skill(
                skill_dir,
                config=active_config,
                display_root=display_root,
            )
        )
    return sort_diagnostics(diagnostics)
