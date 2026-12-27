"""Frontmatter (``SKILL-FM-001``) and size/trigger (``SKILL-SIZE-001``) rules."""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

from lib.shared import Diagnostic, FrontmatterStatus, Severity

from .discovery import format_display_path
from .models import (
    MAX_SKILL_COMPATIBILITY_CHARS,
    MAX_SKILL_DESCRIPTION_CHARS,
    MAX_SKILL_NAME_CHARS,
    SkillCheckConfig,
)

if TYPE_CHECKING:
    from pathlib import Path

    from .models import SkillDocument

RULE_FRONTMATTER = "SKILL-FM-001"
RULE_SIZE = "SKILL-SIZE-001"

_SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_OPENCODE_FORBIDDEN_KEYS = ("selection", "class")
_CATCHALL_DESC_RE = re.compile(
    r"\b(?:anything|everything|general(?:[- ]purpose)?\s+helper|"
    r"all\s+tasks|any\s+task|all\s+requests|any\s+request|do\s+it\s+all)\b",
    re.IGNORECASE,
)
_FIRST_PERSON_DESC_RE = re.compile(
    r"\b(?:i\s+(?:can|will|help|am|assist|provide|handle|generate|create|"
    r"analyze|run|perform)|i'm|i'll|(?:use|ask|tell)\s+me|my)\b",
    re.IGNORECASE,
)


def _find_top_level_key_line(
    text: str,
    key: str,
    *,
    start_line: int = 1,
    end_line: int | None = None,
    fallback: int = 1,
) -> int:
    """Return the 1-based line number of a top-level YAML key, or ``fallback``."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    upper = len(lines) if end_line is None else min(end_line, len(lines))
    key_prefix = f"{key}:"
    for line_no in range(start_line, upper + 1):
        if lines[line_no - 1].startswith(key_prefix):
            return line_no
    return fallback


def _validate_skill_name(
    skill_dir: Path,
    doc: SkillDocument,
    data: dict[str, object],
    fm_end: int,
) -> list[Diagnostic]:
    """Validate the required ``name`` field in ``SKILL.md`` frontmatter."""
    line = _find_top_level_key_line(doc.text, "name", start_line=2, end_line=fm_end)
    if "name" not in data:
        return [
            Diagnostic(
                path=doc.display_path,
                line=1,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message="SKILL.md frontmatter is missing required key 'name'.",
            )
        ]

    raw_name = data["name"]
    if not isinstance(raw_name, str) or not raw_name.strip():
        return [
            Diagnostic(
                path=doc.display_path,
                line=line,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message="Frontmatter key 'name' must be a non-empty string.",
            )
        ]

    diagnostics: list[Diagnostic] = []
    if len(raw_name) > MAX_SKILL_NAME_CHARS:
        diagnostics.append(
            Diagnostic(
                path=doc.display_path,
                line=line,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message=(
                    f"Frontmatter key 'name' exceeds {MAX_SKILL_NAME_CHARS} "
                    f"characters ({len(raw_name)})."
                ),
            )
        )
    if _SKILL_NAME_RE.fullmatch(raw_name) is None:
        diagnostics.append(
            Diagnostic(
                path=doc.display_path,
                line=line,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message=(
                    f"Frontmatter key 'name' ({raw_name!r}) must use lowercase "
                    "alphanumeric characters separated by single hyphens."
                ),
            )
        )
    if raw_name != skill_dir.name:
        diagnostics.append(
            Diagnostic(
                path=doc.display_path,
                line=line,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message=(
                    f"Frontmatter key 'name' ({raw_name!r}) must match skill "
                    f"directory name ({skill_dir.name!r})."
                ),
            )
        )
    return diagnostics


def _validate_skill_description(
    doc: SkillDocument,
    data: dict[str, object],
    fm_end: int,
) -> list[Diagnostic]:
    """Validate the required ``description`` field in ``SKILL.md`` frontmatter."""
    if "description" not in data:
        return [
            Diagnostic(
                path=doc.display_path,
                line=1,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message="SKILL.md frontmatter is missing required key 'description'.",
            )
        ]

    line = _find_top_level_key_line(
        doc.text, "description", start_line=2, end_line=fm_end
    )
    raw_desc = data["description"]
    if not isinstance(raw_desc, str) or not raw_desc.strip():
        return [
            Diagnostic(
                path=doc.display_path,
                line=line,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message="Frontmatter key 'description' must be a non-empty string.",
            )
        ]

    if len(raw_desc) > MAX_SKILL_DESCRIPTION_CHARS:
        return [
            Diagnostic(
                path=doc.display_path,
                line=line,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message=(
                    f"Frontmatter key 'description' exceeds "
                    f"{MAX_SKILL_DESCRIPTION_CHARS} characters ({len(raw_desc)})."
                ),
            )
        ]

    return []


def check_frontmatter(
    skill_dir: Path,
    doc: SkillDocument | None,
    *,
    display_root: Path | None = None,
) -> list[Diagnostic]:
    """Enforce ``SKILL-FM-001`` for ``SKILL.md`` presence and YAML frontmatter.

    Args:
        skill_dir: Root directory of a single Global ChatGPT Skill.
        doc: Loaded ``SkillDocument``, or ``None`` if ``SKILL.md`` is missing.
        display_root: Optional root for deterministic diagnostic path display.

    Returns:
        Error diagnostics for missing ``SKILL.md``, malformed frontmatter,
        invalid field types/bounds, directory mismatch, or OpenCode-only keys.
    """
    if doc is None:
        return [
            Diagnostic(
                path=format_display_path(skill_dir / "SKILL.md", display_root),
                line=None,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message="Missing required SKILL.md file.",
            )
        ]

    fm = doc.frontmatter
    if fm.status is FrontmatterStatus.MISSING:
        return [
            Diagnostic(
                path=doc.display_path,
                line=1,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message=(
                    "SKILL.md must begin with valid YAML frontmatter delimited "
                    "by '---'."
                ),
            )
        ]

    if fm.status is not FrontmatterStatus.OK or fm.data is None:
        return [
            Diagnostic(
                path=doc.display_path,
                line=fm.error_line or 1,
                rule=RULE_FRONTMATTER,
                severity=Severity.ERROR,
                message=fm.error or "Invalid YAML frontmatter in SKILL.md.",
            )
        ]

    data = fm.data
    fm_end = fm.frontmatter_end_line or 1
    diagnostics: list[Diagnostic] = []

    for forbidden_key in _OPENCODE_FORBIDDEN_KEYS:
        if forbidden_key in data:
            key_line = _find_top_level_key_line(
                doc.text, forbidden_key, start_line=2, end_line=fm_end
            )
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=key_line,
                    rule=RULE_FRONTMATTER,
                    severity=Severity.ERROR,
                    message=(
                        f"OpenCode-only frontmatter key '{forbidden_key}' is not "
                        "allowed in Global ChatGPT Skills."
                    ),
                )
            )

    diagnostics.extend(_validate_skill_name(skill_dir, doc, data, fm_end))
    diagnostics.extend(_validate_skill_description(doc, data, fm_end))

    if "compatibility" in data:
        compat_line = _find_top_level_key_line(
            doc.text, "compatibility", start_line=2, end_line=fm_end
        )
        compat = data["compatibility"]
        if not isinstance(compat, str):
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=compat_line,
                    rule=RULE_FRONTMATTER,
                    severity=Severity.ERROR,
                    message="Frontmatter key 'compatibility' must be a string.",
                )
            )
        elif len(compat) > MAX_SKILL_COMPATIBILITY_CHARS:
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=compat_line,
                    rule=RULE_FRONTMATTER,
                    severity=Severity.ERROR,
                    message=(
                        f"Frontmatter key 'compatibility' exceeds "
                        f"{MAX_SKILL_COMPATIBILITY_CHARS} characters ({len(compat)})."
                    ),
                )
            )

    if "metadata" in data:
        meta_line = _find_top_level_key_line(
            doc.text, "metadata", start_line=2, end_line=fm_end
        )
        metadata = data["metadata"]
        if not isinstance(metadata, dict):
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=meta_line,
                    rule=RULE_FRONTMATTER,
                    severity=Severity.ERROR,
                    message=(
                        "Frontmatter key 'metadata' must be a mapping of string "
                        "keys to string values."
                    ),
                )
            )
        else:
            for meta_key, meta_val in metadata.items():  # pyright: ignore[reportUnknownVariableType]
                if not isinstance(meta_key, str) or not isinstance(meta_val, str):
                    diagnostics.append(
                        Diagnostic(
                            path=doc.display_path,
                            line=meta_line,
                            rule=RULE_FRONTMATTER,
                            severity=Severity.ERROR,
                            message=(
                                "Frontmatter key 'metadata' must map string keys "
                                "to string values."
                            ),
                        )
                    )
                    break

    return diagnostics


def check_skill_size(
    doc: SkillDocument | None,
    *,
    config: SkillCheckConfig | None = None,
) -> list[Diagnostic]:
    """Enforce ``SKILL-SIZE-001`` for ``SKILL.md`` length and trigger phrasing.

    Args:
        doc: Loaded ``SkillDocument``, or ``None`` if ``SKILL.md`` is missing.
        config: Optional configuration with ``max_skill_lines`` threshold.

    Returns:
        Warning diagnostics when ``SKILL.md`` exceeds ``max_skill_lines`` or
        when ``description`` uses catchall or first-person phrasing.
    """
    if doc is None:
        return []

    active_config = config or SkillCheckConfig()
    diagnostics: list[Diagnostic] = []

    if doc.line_count > active_config.max_skill_lines:
        diagnostics.append(
            Diagnostic(
                path=doc.display_path,
                line=None,
                rule=RULE_SIZE,
                severity=Severity.WARNING,
                message=(
                    f"SKILL.md has {doc.line_count} lines, exceeding the "
                    f"{active_config.max_skill_lines}-line progressive-disclosure "
                    "budget; move deep detail into references/."
                ),
            )
        )

    fm = doc.frontmatter
    if fm.status is FrontmatterStatus.OK and fm.data is not None:
        raw_desc = fm.data.get("description")
        if isinstance(raw_desc, str) and raw_desc.strip():
            fm_end = fm.frontmatter_end_line or 1
            desc_line = _find_top_level_key_line(
                doc.text, "description", start_line=2, end_line=fm_end
            )
            catchall = _CATCHALL_DESC_RE.search(raw_desc)
            if catchall is not None:
                diagnostics.append(
                    Diagnostic(
                        path=doc.display_path,
                        line=desc_line,
                        rule=RULE_SIZE,
                        severity=Severity.WARNING,
                        message=(
                            f"Frontmatter description uses catchall phrasing "
                            f"({catchall.group(0)!r}); narrow the global trigger "
                            "boundary."
                        ),
                    )
                )
            first_person = _FIRST_PERSON_DESC_RE.search(raw_desc)
            if first_person is not None:
                diagnostics.append(
                    Diagnostic(
                        path=doc.display_path,
                        line=desc_line,
                        rule=RULE_SIZE,
                        severity=Severity.WARNING,
                        message=(
                            f"Frontmatter description uses first-person phrasing "
                            f"({first_person.group(0)!r}); write descriptions in "
                            "third person."
                        ),
                    )
                )

    return diagnostics
