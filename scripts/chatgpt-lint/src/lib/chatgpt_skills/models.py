"""Domain models, configuration, and errors for Global ChatGPT Skill validation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ast import Module
    from pathlib import Path

    from lib.shared import FrontmatterResult, MarkdownDocument

DEFAULT_MAX_SKILL_LINES = 500
MAX_SKILL_NAME_CHARS = 64
MAX_SKILL_DESCRIPTION_CHARS = 1024
MAX_SKILL_COMPATIBILITY_CHARS = 500
MIN_SHORT_DESCRIPTION_CHARS = 25
MAX_SHORT_DESCRIPTION_CHARS = 64


class SkillDiscoveryError(ValueError):
    """Raised when a CLI target path cannot be inspected as a skill directory."""


@dataclass(frozen=True, slots=True)
class SkillCheckConfig:
    """Immutable configuration controlling Global ChatGPT Skill thresholds.

    Attributes:
        max_skill_lines: Warning threshold for ``SKILL.md`` total line count.
    """

    max_skill_lines: int = DEFAULT_MAX_SKILL_LINES

    def __post_init__(self) -> None:
        """Validate configuration bounds on construction."""
        if self.max_skill_lines <= 0:
            raise ValueError(
                f"max_skill_lines must be > 0, got {self.max_skill_lines}."
            )


@dataclass(frozen=True, slots=True)
class SkillDocument:
    """Loaded ``SKILL.md`` file with parsed frontmatter and Markdown structure.

    Attributes:
        path: Filesystem path to ``SKILL.md``.
        display_path: Deterministic POSIX display path for diagnostics.
        text: Raw UTF-8 text content of ``SKILL.md``.
        frontmatter: Parsed leading YAML frontmatter result.
        markdown: Parsed structural ``MarkdownDocument`` of the full file.
        line_count: Total number of lines in ``SKILL.md``.
    """

    path: Path
    display_path: str
    text: str
    frontmatter: FrontmatterResult
    markdown: MarkdownDocument
    line_count: int


@dataclass(frozen=True, slots=True)
class ScriptFile:
    """Loaded Python script file under ``skills/<name>/scripts/``.

    Attributes:
        path: Filesystem path to the ``.py`` script.
        display_path: Deterministic POSIX display path for diagnostics.
        text: Raw UTF-8 source text of the script.
        tree: Parsed Python AST module.
    """

    path: Path
    display_path: str
    text: str
    tree: Module
