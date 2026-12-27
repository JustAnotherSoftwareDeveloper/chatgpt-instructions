"""Link resolution and Python-only script enforcement rules for Global Skills."""

from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import TYPE_CHECKING

from lib.shared import Diagnostic, Severity

from .discovery import format_display_path
from .models import ScriptFile

if TYPE_CHECKING:
    from .models import SkillDocument

RULE_LINK = "SKILL-LINK-001"
RULE_SCRIPT = "SKILL-SCRIPT-001"

_URL_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]+:")
_INLINE_CODE_RE = re.compile(r"(`+)([^`]+?)\1")
_BUNDLE_PATH_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_./:-])((?:\./|\.\./)*(?:references|scripts|assets|agents)/[^\s'\"`()\[\],;:]+)"
)
_PLACEHOLDER_CHARS = frozenset({"<", ">", "*", "{", "}"})

_HARMLESS_SCRIPT_DIR_FILES = frozenset({".gitkeep", "README.md"})
_DISALLOWED_SCRIPT_SUFFIXES = frozenset(
    {
        ".sh",
        ".bash",
        ".zsh",
        ".ksh",
        ".fish",
        ".js",
        ".ts",
        ".mjs",
        ".cjs",
        ".rb",
        ".pl",
        ".php",
        ".ps1",
        ".bat",
        ".cmd",
    }
)


def _validate_relative_target(
    skill_dir: Path,
    skill_root_resolved: Path,
    doc_display: str,
    line: int,
    raw_target: str,
) -> Diagnostic | None:
    """Validate that one relative path from ``SKILL.md`` stays inside root."""
    if Path(raw_target).is_absolute():
        return Diagnostic(
            path=doc_display,
            line=line,
            rule=RULE_LINK,
            severity=Severity.ERROR,
            message=(
                f"Reference '{raw_target}' must be a relative path inside the "
                "skill directory."
            ),
        )

    candidate = skill_dir / raw_target
    resolved = candidate.resolve()
    if not resolved.is_relative_to(skill_root_resolved):
        return Diagnostic(
            path=doc_display,
            line=line,
            rule=RULE_LINK,
            severity=Severity.ERROR,
            message=(
                f"Reference '{raw_target}' escapes the skill directory via "
                "path traversal or symlink."
            ),
        )

    if not resolved.is_file():
        return Diagnostic(
            path=doc_display,
            line=line,
            rule=RULE_LINK,
            severity=Severity.ERROR,
            message=(
                f"Referenced file '{raw_target}' does not exist inside the "
                "skill directory."
            ),
        )

    return None


def _extract_backtick_bundle_refs(doc: SkillDocument) -> list[tuple[int, str]]:
    """Extract backticked paths targeting ``references/``, ``scripts/``, etc."""
    lines = doc.text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    refs: list[tuple[int, str]] = []
    for line_no, line in enumerate(lines, start=1):
        if line_no in doc.markdown.fenced_line_numbers:
            continue
        for code_match in _INLINE_CODE_RE.finditer(line):
            inner = code_match.group(2)
            if "://" in inner:
                continue
            for token_match in _BUNDLE_PATH_TOKEN_RE.finditer(inner):
                raw_token = token_match.group(1)
                token = raw_token.split("#", 1)[0].split("?", 1)[0].rstrip(".")
                if token.endswith("/") or any(ch in token for ch in _PLACEHOLDER_CHARS):
                    continue
                refs.append((line_no, token))
    return refs


def check_skill_links(
    skill_dir: Path,
    doc: SkillDocument | None,
) -> list[Diagnostic]:
    """Enforce ``SKILL-LINK-001`` for relative links and backticked bundle paths.

    Args:
        skill_dir: Root directory of a single Global ChatGPT Skill.
        doc: Loaded ``SkillDocument``, or ``None`` if ``SKILL.md`` is missing.

    Returns:
        Error diagnostics for broken, absolute, traversing, or symlink-escaping
        references in ``SKILL.md``.
    """
    if doc is None:
        return []

    skill_root_resolved = skill_dir.resolve()
    diagnostics: list[Diagnostic] = []
    seen: set[tuple[int, str]] = set()

    for link in doc.markdown.links:
        target = link.target.strip()
        if target.startswith("#") or _URL_SCHEME_RE.match(target) is not None:
            continue
        cleaned = target.split("#", 1)[0].split("?", 1)[0].strip()
        if not cleaned:
            continue
        key = (link.line, cleaned)
        if key in seen:
            continue
        seen.add(key)
        diag = _validate_relative_target(
            skill_dir, skill_root_resolved, doc.display_path, link.line, cleaned
        )
        if diag is not None:
            diagnostics.append(diag)

    for line_no, token in _extract_backtick_bundle_refs(doc):
        key = (line_no, token)
        if key in seen:
            continue
        seen.add(key)
        diag = _validate_relative_target(
            skill_dir, skill_root_resolved, doc.display_path, line_no, token
        )
        if diag is not None:
            diagnostics.append(diag)

    return diagnostics


def _is_leaked_test_filename(name: str) -> bool:
    """Return True when ``name`` matches pytest leaked test filename patterns."""
    return name == "conftest.py" or (
        name.endswith(".py") and (name.startswith("test_") or name.endswith("_test.py"))
    )


def _has_shebang(path: Path) -> bool:
    """Return True when ``path`` begins with a POSIX ``#!`` shebang."""
    with path.open("rb") as handle:
        return handle.read(2) == b"#!"


def check_skill_scripts(
    skill_dir: Path,
    *,
    display_root: Path | None = None,
) -> tuple[list[Diagnostic], list[ScriptFile]]:
    """Enforce ``SKILL-SCRIPT-001`` for Python-only scripts and leaked tests.

    Args:
        skill_dir: Root directory of a single Global ChatGPT Skill.
        display_root: Optional root for deterministic diagnostic path display.

    Returns:
        Tuple of ``(diagnostics, parsed_scripts)`` where ``parsed_scripts``
        contains all syntactically valid ``.py`` scripts under ``scripts/``
        for downstream AST security inspection.
    """
    diagnostics: list[Diagnostic] = []
    parsed_scripts: list[ScriptFile] = []
    skill_root_resolved = skill_dir.resolve()

    leaked_test_dirs: list[Path] = []
    for candidate in sorted(skill_dir.rglob("*")):
        rel_parts = candidate.relative_to(skill_dir).parts
        if "__pycache__" in rel_parts:
            continue
        if candidate.is_dir() and candidate.name == "tests":
            leaked_test_dirs.append(candidate)
            diagnostics.append(
                Diagnostic(
                    path=format_display_path(candidate, display_root),
                    line=None,
                    rule=RULE_SCRIPT,
                    severity=Severity.ERROR,
                    message=(
                        "Leaked tests/ directory is not allowed inside a Global "
                        "ChatGPT Skill bundle; keep unit tests under tests/skills/."
                    ),
                )
            )
            continue

        if candidate.is_file() and _is_leaked_test_filename(candidate.name):
            if any(candidate.is_relative_to(tdir) for tdir in leaked_test_dirs):
                continue
            diagnostics.append(
                Diagnostic(
                    path=format_display_path(candidate, display_root),
                    line=None,
                    rule=RULE_SCRIPT,
                    severity=Severity.ERROR,
                    message=(
                        f"Leaked test file '{candidate.name}' is not allowed inside "
                        "a Global ChatGPT Skill bundle; keep unit tests under "
                        "tests/skills/."
                    ),
                )
            )

    scripts_dir = skill_dir / "scripts"
    if not scripts_dir.is_dir():
        return diagnostics, parsed_scripts

    for entry in sorted(scripts_dir.rglob("*")):
        rel_parts = entry.relative_to(skill_dir).parts
        if "__pycache__" in rel_parts:
            continue
        if any(entry.is_relative_to(tdir) for tdir in leaked_test_dirs):
            continue
        if entry.is_dir():
            continue

        entry_display = format_display_path(entry, display_root)
        resolved = entry.resolve()
        if not resolved.is_relative_to(skill_root_resolved):
            diagnostics.append(
                Diagnostic(
                    path=entry_display,
                    line=None,
                    rule=RULE_SCRIPT,
                    severity=Severity.ERROR,
                    message="Script symlink escapes the skill directory.",
                )
            )
            continue

        suffix = entry.suffix.lower()
        if suffix == ".py":
            try:
                source = entry.read_text(encoding="utf-8")
            except UnicodeDecodeError as exc:
                diagnostics.append(
                    Diagnostic(
                        path=entry_display,
                        line=None,
                        rule=RULE_SCRIPT,
                        severity=Severity.ERROR,
                        message=f"Python script is not valid UTF-8: {exc.reason}.",
                    )
                )
                continue

            try:
                tree = ast.parse(source, filename=entry_display)
            except SyntaxError as exc:
                err_line = exc.lineno if exc.lineno and exc.lineno >= 1 else None
                diagnostics.append(
                    Diagnostic(
                        path=entry_display,
                        line=err_line,
                        rule=RULE_SCRIPT,
                        severity=Severity.ERROR,
                        message=f"Python syntax error in script: {exc.msg}.",
                    )
                )
                continue

            parsed_scripts.append(
                ScriptFile(
                    path=entry,
                    display_path=entry_display,
                    text=source,
                    tree=tree,
                )
            )
            continue

        is_executable = bool(entry.stat().st_mode & 0o111)
        if suffix in _DISALLOWED_SCRIPT_SUFFIXES:
            diagnostics.append(
                Diagnostic(
                    path=entry_display,
                    line=None,
                    rule=RULE_SCRIPT,
                    severity=Severity.ERROR,
                    message=(
                        f"Non-Python script '{entry.name}' is not allowed; Global "
                        "ChatGPT Skill scripts must be Python-only (.py)."
                    ),
                )
            )
        elif is_executable or _has_shebang(entry):
            diagnostics.append(
                Diagnostic(
                    path=entry_display,
                    line=None,
                    rule=RULE_SCRIPT,
                    severity=Severity.ERROR,
                    message=(
                        f"Executable non-Python file '{entry.name}' is not allowed "
                        "inside scripts/; Global ChatGPT Skill scripts must be "
                        "Python-only (.py)."
                    ),
                )
            )
        elif entry.name not in _HARMLESS_SCRIPT_DIR_FILES:
            diagnostics.append(
                Diagnostic(
                    path=entry_display,
                    line=None,
                    rule=RULE_SCRIPT,
                    severity=Severity.ERROR,
                    message=(
                        f"Unsupported non-Python file '{entry.name}' inside "
                        "scripts/; only Python (.py) scripts are allowed."
                    ),
                )
            )

    return diagnostics, parsed_scripts
