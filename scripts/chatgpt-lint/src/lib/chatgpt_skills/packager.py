"""Deterministic `.zip` packager for Global ChatGPT Skill bundles.

Produces OpenAI ChatGPT Skills upload archives containing a single top-level
``<skill-name>/`` root folder, excluding hidden and cache artifacts, enforcing
symlink containment, and checking OpenAI file-count and byte-size limits.
"""

from __future__ import annotations

import os
import tempfile
import zipfile
from pathlib import Path
from typing import TYPE_CHECKING

from lib.shared import ExitCode, determine_exit_code

from .discovery import discover_skill_dirs
from .models import (
    PackageConfig,
    PackagedSkill,
    SkillPackagingError,
)
from .validator import validate_skills

if TYPE_CHECKING:
    from lib.shared import Diagnostic

_DETERMINISTIC_ZIP_TIMESTAMP = (2020, 1, 1, 0, 0, 0)
_EXCLUDED_DIR_NAMES = frozenset(
    {
        "__MACOSX",
        "__pycache__",
        ".git",
        ".mypy_cache",
        ".pytest_cache",
        ".ruff_cache",
        ".venv",
    }
)
_EXCLUDED_FILE_NAMES = frozenset(
    {
        ".DS_Store",
        "Thumbs.db",
        "desktop.ini",
    }
)
_EXCLUDED_SUFFIXES = frozenset({".pyc", ".pyo", ".pyd"})


def _is_excluded_dir(name: str) -> bool:
    """Return True when a directory name should be excluded from skill zips."""
    return name.startswith(".") or name in _EXCLUDED_DIR_NAMES


def _is_excluded_file(name: str) -> bool:
    """Return True when a filename should be excluded from skill zips."""
    if name.startswith(".") or name in _EXCLUDED_FILE_NAMES:
        return True
    return Path(name).suffix.lower() in _EXCLUDED_SUFFIXES


def _collect_skill_files(
    skill_dir: Path,
    *,
    skill_name: str,
    config: PackageConfig,
) -> list[tuple[str, Path, int]]:
    """Collect and validate deterministic archive entries for one skill dir.

    Args:
        skill_dir: Path to one Global ChatGPT Skill directory.
        skill_name: Validated top-level directory name stored inside the zip.
        config: Packaging limit configuration.

    Returns:
        Sorted list of ``(arcname, resolved_file_path, size_bytes)`` tuples.

    Raises:
        SkillPackagingError: If the skill is missing ``SKILL.md``, contains
            duplicate ``SKILL.md`` manifests, contains unsafe symlinks, or
            exceeds file-count or per-file byte limits.
    """
    resolved_root = skill_dir.resolve()
    manifest_files: list[str] = []
    collected: list[tuple[str, Path, int]] = []

    for dirpath_str, dirnames, filenames in os.walk(skill_dir, followlinks=False):
        current_dir = Path(dirpath_str)
        kept_dirs: list[str] = []
        for dirname in sorted(dirnames):
            if _is_excluded_dir(dirname):
                continue
            candidate_dir = current_dir / dirname
            if candidate_dir.is_symlink():
                rel_dir = candidate_dir.relative_to(skill_dir).as_posix()
                raise SkillPackagingError(
                    f"Directory symlink '{skill_name}/{rel_dir}' is not allowed "
                    "inside a packaged skill bundle."
                )
            kept_dirs.append(dirname)
        dirnames[:] = kept_dirs

        for filename in sorted(filenames):
            if _is_excluded_file(filename):
                continue
            candidate = current_dir / filename
            rel_path = candidate.relative_to(skill_dir)
            arcname = f"{skill_name}/{rel_path.as_posix()}"

            if candidate.is_symlink():
                if not candidate.exists():
                    raise SkillPackagingError(
                        f"Broken symlink '{arcname}' cannot be packaged."
                    )
                resolved_file = candidate.resolve()
                if not resolved_file.is_relative_to(resolved_root):
                    raise SkillPackagingError(
                        f"Symlink '{arcname}' escapes the skill directory."
                    )
            else:
                resolved_file = candidate.resolve()

            if not resolved_file.is_file():
                raise SkillPackagingError(
                    f"Non-regular file '{arcname}' cannot be packaged."
                )

            if filename.lower() == "skill.md":
                manifest_files.append(arcname)

            file_size = resolved_file.stat().st_size
            if file_size > config.max_uncompressed_file_bytes:
                raise SkillPackagingError(
                    f"File '{arcname}' is {file_size} bytes, exceeding the "
                    f"{config.max_uncompressed_file_bytes}-byte per-file limit."
                )

            collected.append((arcname, resolved_file, file_size))

    expected_manifest = f"{skill_name}/SKILL.md"
    if expected_manifest not in manifest_files:
        raise SkillPackagingError(
            f"Skill directory '{skill_name}' is missing required root SKILL.md."
        )
    if len(manifest_files) > 1:
        joined = ", ".join(sorted(manifest_files))
        raise SkillPackagingError(
            f"Skill directory '{skill_name}' contains multiple SKILL.md "
            f"manifests: {joined}."
        )
    if len(collected) > config.max_files:
        raise SkillPackagingError(
            f"Skill '{skill_name}' contains {len(collected)} files, exceeding "
            f"the {config.max_files}-file archive limit."
        )

    collected.sort(key=lambda item: item[0])
    return collected


def _file_external_attr(file_path: Path) -> int:
    """Compute normalized POSIX file permissions for a ``ZipInfo`` entry."""
    mode = 0o100755 if (file_path.stat().st_mode & 0o111) else 0o100644
    return mode << 16


def _write_archive_file(
    temp_path: Path,
    archive_path: Path,
    entries: list[tuple[str, Path, int]],
    *,
    max_archive_bytes: int,
) -> int:
    """Write deterministic zip entries to ``temp_path`` and verify size."""
    with zipfile.ZipFile(
        temp_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as archive:
        for arcname, resolved_file, _ in entries:
            info = zipfile.ZipInfo(
                filename=arcname,
                date_time=_DETERMINISTIC_ZIP_TIMESTAMP,
            )
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3  # Unix POSIX permissions
            info.external_attr = _file_external_attr(resolved_file)
            archive.writestr(info, resolved_file.read_bytes())

    archive_bytes = temp_path.stat().st_size
    if archive_bytes > max_archive_bytes:
        raise SkillPackagingError(
            f"Archive '{archive_path.as_posix()}' is {archive_bytes} bytes, "
            f"exceeding the {max_archive_bytes}-byte limit."
        )
    return archive_bytes


def package_skill(
    skill_dir: Path,
    output_dir: Path,
    *,
    config: PackageConfig | None = None,
) -> PackagedSkill:
    """Package one Global ChatGPT Skill directory into ``<output_dir>/<name>.zip``.

    Writes deterministically to a temporary file inside ``output_dir`` and
    atomically replaces the destination archive after verifying size limits.

    Args:
        skill_dir: Path to one Global ChatGPT Skill directory.
        output_dir: Destination directory where ``<name>.zip`` is written.
        config: Optional packaging limit configuration.

    Returns:
        ``PackagedSkill`` metadata for the created archive.

    Raises:
        SkillPackagingError: If ``skill_dir`` or ``output_dir`` is invalid,
            if ``output_dir`` overlaps ``skill_dir``, or if bundle contents
            violate safety or size constraints.
    """
    active_config = config or PackageConfig()
    if not skill_dir.exists() or not skill_dir.is_dir():
        raise SkillPackagingError(
            f"Skill path does not exist or is not a directory: '{skill_dir}'."
        )
    if output_dir.exists() and not output_dir.is_dir():
        raise SkillPackagingError(
            f"Output path exists and is not a directory: '{output_dir}'."
        )

    resolved_skill = skill_dir.resolve()
    skill_name = resolved_skill.name
    if not skill_name:
        raise SkillPackagingError(
            f"Skill directory '{skill_dir}' does not have a valid directory name."
        )
    resolved_output = output_dir.resolve()
    if resolved_output.is_relative_to(resolved_skill):
        raise SkillPackagingError(
            f"Output directory '{output_dir}' must not be inside skill "
            f"directory '{skill_dir}'."
        )

    entries = _collect_skill_files(
        skill_dir, skill_name=skill_name, config=active_config
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    archive_path = output_dir / f"{skill_name}.zip"
    uncompressed_bytes = sum(size for _, _, size in entries)

    temp_fd, temp_name = tempfile.mkstemp(
        dir=output_dir,
        prefix=f".{skill_name}-",
        suffix=".zip.tmp",
    )
    os.close(temp_fd)
    temp_path = Path(temp_name)

    try:
        archive_bytes = _write_archive_file(
            temp_path,
            archive_path,
            entries,
            max_archive_bytes=active_config.max_archive_bytes,
        )
        temp_path.chmod(0o644)
        temp_path.replace(archive_path)
    except BaseException:
        temp_path.unlink(missing_ok=True)
        raise

    return PackagedSkill(
        skill_name=skill_name,
        source_dir=skill_dir,
        archive_path=archive_path,
        file_count=len(entries),
        uncompressed_bytes=uncompressed_bytes,
        archive_bytes=archive_bytes,
        entries=tuple(arcname for arcname, _, _ in entries),
    )


def package_skills(
    target: Path,
    output_dir: Path,
    *,
    validate: bool = True,
    strict: bool = False,
    config: PackageConfig | None = None,
) -> tuple[list[PackagedSkill], list[Diagnostic]]:
    """Discover, optionally validate, and package one or more Global Skills.

    When ``validate`` is True, all discovered skills are validated before any
    archive is written. If validation fails (errors, or warnings when
    ``strict`` is True), no ``.zip`` files are created and the diagnostics are
    returned alongside an empty archive list.

    Args:
        target: Single Global Skill directory or parent ``skills/`` directory.
        output_dir: Destination directory for generated ``.zip`` archives.
        validate: Validate bundles via ``validate_skills`` prior to zipping.
        strict: Treat validation warnings as failures when ``validate`` is True.
        config: Optional packaging limit configuration.

    Returns:
        Tuple of ``(packaged_skills, diagnostics)``.

    Raises:
        SkillDiscoveryError: If ``target`` does not exist or is not a directory.
        SkillPackagingError: If no skills are discovered or any bundle violates
            packaging safety or size limits.
    """
    effective_target = (
        target.resolve() if target.exists() and target.name in {"", ".."} else target
    )
    skill_dirs = discover_skill_dirs(effective_target)
    if not skill_dirs:
        raise SkillPackagingError(
            f"No Global ChatGPT Skill directories found under '{target}'."
        )

    diagnostics: list[Diagnostic] = []
    if validate:
        diagnostics = validate_skills(effective_target)
        if determine_exit_code(diagnostics, strict=strict) is not ExitCode.OK:
            return [], diagnostics

    packaged = [
        package_skill(skill_dir, output_dir, config=config) for skill_dir in skill_dirs
    ]
    return packaged, diagnostics
