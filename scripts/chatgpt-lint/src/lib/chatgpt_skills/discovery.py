"""Filesystem discovery and deterministic display-path formatting for Skills."""

from __future__ import annotations

from typing import TYPE_CHECKING

from .models import SkillDiscoveryError

if TYPE_CHECKING:
    from pathlib import Path

_SKILL_BUNDLE_SUBDIRS = frozenset({"agents", "assets", "references", "scripts"})


def discover_skill_dirs(target: Path) -> list[Path]:
    """Resolve a target directory into one or more Global ChatGPT Skill dirs.

    A directory containing ``SKILL.md`` is treated as a single skill directory.
    Otherwise, immediate non-hidden subdirectories are inspected: if any
    subdirectory contains ``SKILL.md``, or if none of the subdirectories are
    standard skill-bundle folders (``agents``, ``assets``, ``references``,
    ``scripts``), those subdirectories are returned in sorted order. Otherwise,
    ``target`` itself is returned as a single skill directory so missing
    ``SKILL.md`` diagnostics are reported cleanly.

    Args:
        target: Candidate single skill directory or parent ``skills/``
            directory.

    Returns:
        Sorted list of discovered skill directory paths.

    Raises:
        SkillDiscoveryError: If ``target`` does not exist or is not a
            directory.
    """
    if not target.exists():
        raise SkillDiscoveryError(f"Target path does not exist: '{target}'.")
    if not target.is_dir():
        raise SkillDiscoveryError(f"Target path is not a directory: '{target}'.")

    if (target / "SKILL.md").is_file():
        return [target]

    entries = sorted(target.iterdir(), key=lambda item: item.name)
    subdirs = [
        entry for entry in entries if entry.is_dir() and not entry.name.startswith(".")
    ]
    if not subdirs:
        has_visible_files = any(
            not entry.is_dir() and not entry.name.startswith(".") for entry in entries
        )
        if target.name == "skills" and not has_visible_files:
            return []
        return [target]

    if any((subdir / "SKILL.md").is_file() for subdir in subdirs):
        return subdirs

    if any(subdir.name in _SKILL_BUNDLE_SUBDIRS for subdir in subdirs):
        return [target]

    return subdirs


def format_display_path(path: Path, display_root: Path | None) -> str:
    """Render a deterministic POSIX path relative to ``display_root`` if possible.

    Args:
        path: File or directory path to format.
        display_root: Optional base directory used to compute relative paths.

    Returns:
        POSIX-formatted relative path, or ``path.as_posix()`` when outside
        ``display_root`` or when ``display_root`` is omitted.
    """
    if display_root is not None:
        try:
            rel = path.relative_to(display_root)
        except ValueError:
            return path.as_posix()
        return rel.as_posix() if rel.parts else "."
    return path.as_posix()
