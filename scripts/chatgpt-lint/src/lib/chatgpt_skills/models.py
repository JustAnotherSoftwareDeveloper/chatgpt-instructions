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
MAX_ZIP_FILES = 500
MAX_UNCOMPRESSED_FILE_BYTES = 25 * 1024 * 1024
MAX_ZIP_BYTES = 50 * 1024 * 1024


class SkillDiscoveryError(ValueError):
    """Raised when a CLI target path cannot be inspected as a skill directory."""


class SkillPackagingError(ValueError):
    """Raised when a skill bundle cannot be safely packaged into a zip archive."""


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


@dataclass(frozen=True, slots=True)
class PackageConfig:
    """Immutable configuration controlling ChatGPT Skill zip packaging limits.

    Attributes:
        max_files: Maximum number of files permitted in a single skill zip.
        max_uncompressed_file_bytes: Maximum uncompressed size of any file.
        max_archive_bytes: Maximum compressed ``.zip`` archive size in bytes.
    """

    max_files: int = MAX_ZIP_FILES
    max_uncompressed_file_bytes: int = MAX_UNCOMPRESSED_FILE_BYTES
    max_archive_bytes: int = MAX_ZIP_BYTES

    def __post_init__(self) -> None:
        """Validate packaging limit bounds on construction."""
        if self.max_files <= 0:
            raise ValueError(f"max_files must be > 0, got {self.max_files}.")
        if self.max_uncompressed_file_bytes <= 0:
            raise ValueError(
                "max_uncompressed_file_bytes must be > 0, "
                f"got {self.max_uncompressed_file_bytes}."
            )
        if self.max_archive_bytes <= 0:
            raise ValueError(
                f"max_archive_bytes must be > 0, got {self.max_archive_bytes}."
            )


@dataclass(frozen=True, slots=True)
class PackagedSkill:
    """Metadata describing one packaged Global ChatGPT Skill ``.zip`` archive.

    Attributes:
        skill_name: Top-level skill directory name stored inside the archive.
        source_dir: Source Global ChatGPT Skill directory that was packaged.
        archive_path: Destination ``.zip`` path written to disk.
        file_count: Total number of files stored inside the archive.
        uncompressed_bytes: Sum of uncompressed bytes across archived files.
        archive_bytes: Final compressed ``.zip`` size on disk in bytes.
        entries: Deterministically sorted POSIX member names inside the zip.
    """

    skill_name: str
    source_dir: Path
    archive_path: Path
    file_count: int
    uncompressed_bytes: int
    archive_bytes: int
    entries: tuple[str, ...]
