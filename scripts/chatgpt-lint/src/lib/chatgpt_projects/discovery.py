"""Filesystem discovery and deterministic display-path formatting for Projects."""

from __future__ import annotations

from typing import TYPE_CHECKING

from .models import ProjectDiscoveryError

if TYPE_CHECKING:
    from pathlib import Path


def discover_project_dirs(target: Path) -> list[Path]:
    """Resolve a target directory into one or more ChatGPT Project directories.

    A directory containing ``MAIN.md`` or any direct ``*.md`` file is treated
    as a single project directory. Otherwise, non-hidden immediate
    subdirectories are returned in sorted order. An empty directory without
    subdirectories is treated as a single project directory so missing
    ``MAIN.md`` diagnostics are reported cleanly.

    Args:
        target: Candidate single project directory or parent ``projects/``
            directory.

    Returns:
        Sorted list of discovered project directory paths.

    Raises:
        ProjectDiscoveryError: If ``target`` does not exist or is not a
            directory.
    """
    if not target.exists():
        raise ProjectDiscoveryError(f"Target path does not exist: '{target}'.")
    if not target.is_dir():
        raise ProjectDiscoveryError(f"Target path is not a directory: '{target}'.")

    entries = sorted(target.iterdir(), key=lambda item: item.name)
    has_direct_markdown = any(
        entry.is_file() and entry.suffix == ".md" for entry in entries
    )
    if has_direct_markdown:
        return [target]

    subdirs = [
        entry for entry in entries if entry.is_dir() and not entry.name.startswith(".")
    ]
    if subdirs:
        return subdirs

    if target.name == "projects":
        return []

    return [target]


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
