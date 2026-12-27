"""Sidecar ``agents/openai.yaml`` validation rules (``SKILL-YAML-001``)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import cast

import yaml

from lib.shared import Diagnostic, Severity

from .discovery import format_display_path
from .models import MAX_SHORT_DESCRIPTION_CHARS, MIN_SHORT_DESCRIPTION_CHARS

RULE_OPENAI_YAML = "SKILL-YAML-001"

_ALLOWED_TOP_LEVEL_KEYS = frozenset({"interface", "policy", "dependencies"})
_ALLOWED_POLICY_KEYS = frozenset({"allow_implicit_invocation"})
_ALLOWED_DEPENDENCIES_KEYS = frozenset({"tools"})
_ICON_KEYS = ("icon_small", "icon_large", "icon")
_OPTIONAL_INTERFACE_STR_KEYS = ("brand_color", "default_prompt")
_ALLOWED_INTERFACE_KEYS = frozenset(
    {"display_name", "short_description", *_ICON_KEYS, *_OPTIONAL_INTERFACE_STR_KEYS}
)
_OPTIONAL_TOOL_STR_KEYS = ("value", "description", "transport", "url")
_ALLOWED_TOOL_KEYS = frozenset({"type", *_OPTIONAL_TOOL_STR_KEYS})
_URL_SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]+:")


def _validate_icon_path(
    skill_dir: Path,
    skill_root_resolved: Path,
    yaml_display: str,
    key: str,
    raw_value: object,
) -> list[Diagnostic]:
    """Validate one optional icon path inside ``agents/openai.yaml``."""
    if not isinstance(raw_value, str) or not raw_value.strip():
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=f"interface.{key} must be a non-empty relative path string.",
            )
        ]

    if _URL_SCHEME_RE.match(raw_value) is not None or Path(raw_value).is_absolute():
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=(
                    f"interface.{key} ({raw_value!r}) must be a relative path "
                    "inside the skill directory."
                ),
            )
        ]

    resolved = (skill_dir / raw_value).resolve()
    if not resolved.is_relative_to(skill_root_resolved):
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=(
                    f"interface.{key} ({raw_value!r}) escapes the skill directory."
                ),
            )
        ]

    if not resolved.is_file():
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=(
                    f"interface.{key} ({raw_value!r}) does not resolve to an "
                    "existing file."
                ),
            )
        ]

    return []


def _validate_interface_section(
    skill_dir: Path,
    skill_root_resolved: Path,
    yaml_display: str,
    interface: object,
) -> list[Diagnostic]:
    """Validate optional ``interface`` mapping in ``agents/openai.yaml``."""
    if not isinstance(interface, dict):
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message="Section 'interface' must be a YAML mapping.",
            )
        ]

    iface = cast("dict[object, object]", interface)
    diagnostics: list[Diagnostic] = [
        Diagnostic(
            path=yaml_display,
            line=None,
            rule=RULE_OPENAI_YAML,
            severity=Severity.ERROR,
            message=(
                f"Unknown key '{unknown_key}' in agents/openai.yaml interface section."
            ),
        )
        for unknown_key in sorted(
            str(k) for k in iface if k not in _ALLOWED_INTERFACE_KEYS
        )
    ]
    display_name = iface.get("display_name")
    if not isinstance(display_name, str) or not display_name.strip():
        diagnostics.append(
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=(
                    "interface.display_name is required and must be a non-empty string."
                ),
            )
        )

    if "short_description" in iface:
        short_desc = iface["short_description"]
        if not isinstance(short_desc, str) or not short_desc.strip():
            diagnostics.append(
                Diagnostic(
                    path=yaml_display,
                    line=None,
                    rule=RULE_OPENAI_YAML,
                    severity=Severity.ERROR,
                    message="interface.short_description must be a non-empty string.",
                )
            )
        elif not (
            MIN_SHORT_DESCRIPTION_CHARS
            <= len(short_desc)
            <= MAX_SHORT_DESCRIPTION_CHARS
        ):
            diagnostics.append(
                Diagnostic(
                    path=yaml_display,
                    line=None,
                    rule=RULE_OPENAI_YAML,
                    severity=Severity.ERROR,
                    message=(
                        f"interface.short_description length must be between "
                        f"{MIN_SHORT_DESCRIPTION_CHARS} and "
                        f"{MAX_SHORT_DESCRIPTION_CHARS} characters "
                        f"({len(short_desc)})."
                    ),
                )
            )

    for icon_key in _ICON_KEYS:
        if icon_key in iface:
            diagnostics.extend(
                _validate_icon_path(
                    skill_dir,
                    skill_root_resolved,
                    yaml_display,
                    icon_key,
                    iface[icon_key],
                )
            )

    for str_key in _OPTIONAL_INTERFACE_STR_KEYS:
        if str_key in iface:
            str_val = iface[str_key]
            if not isinstance(str_val, str) or not str_val.strip():
                diagnostics.append(
                    Diagnostic(
                        path=yaml_display,
                        line=None,
                        rule=RULE_OPENAI_YAML,
                        severity=Severity.ERROR,
                        message=f"interface.{str_key} must be a non-empty string.",
                    )
                )

    return diagnostics


def _validate_policy_section(yaml_display: str, policy: object) -> list[Diagnostic]:
    """Validate optional ``policy`` mapping in ``agents/openai.yaml``."""
    if not isinstance(policy, dict):
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message="Section 'policy' must be a YAML mapping.",
            )
        ]

    pol = cast("dict[object, object]", policy)
    diagnostics: list[Diagnostic] = [
        Diagnostic(
            path=yaml_display,
            line=None,
            rule=RULE_OPENAI_YAML,
            severity=Severity.ERROR,
            message=(
                f"Unknown key '{unknown_key}' in agents/openai.yaml policy "
                "section; allowed key is 'allow_implicit_invocation'."
            ),
        )
        for unknown_key in sorted(str(k) for k in pol if k not in _ALLOWED_POLICY_KEYS)
    ]

    if "allow_implicit_invocation" in pol:
        allow_val = pol["allow_implicit_invocation"]
        if type(allow_val) is not bool:
            diagnostics.append(
                Diagnostic(
                    path=yaml_display,
                    line=None,
                    rule=RULE_OPENAI_YAML,
                    severity=Severity.ERROR,
                    message="policy.allow_implicit_invocation must be a boolean.",
                )
            )

    return diagnostics


def _validate_dependencies_section(
    yaml_display: str,
    dependencies: object,
) -> list[Diagnostic]:
    """Validate optional ``dependencies`` mapping in ``agents/openai.yaml``."""
    if not isinstance(dependencies, dict):
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message="Section 'dependencies' must be a YAML mapping.",
            )
        ]

    deps = cast("dict[object, object]", dependencies)
    diagnostics: list[Diagnostic] = [
        Diagnostic(
            path=yaml_display,
            line=None,
            rule=RULE_OPENAI_YAML,
            severity=Severity.ERROR,
            message=(
                f"Unknown key '{unknown_key}' in agents/openai.yaml dependencies "
                "section; allowed key is 'tools'."
            ),
        )
        for unknown_key in sorted(
            str(k) for k in deps if k not in _ALLOWED_DEPENDENCIES_KEYS
        )
    ]
    if "tools" not in deps:
        return diagnostics

    tools = deps["tools"]
    if not isinstance(tools, list):
        diagnostics.append(
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message="dependencies.tools must be a list of tool mappings.",
            )
        )
        return diagnostics

    tool_items = cast("list[object]", tools)
    for idx, entry in enumerate(tool_items):
        if not isinstance(entry, dict):
            diagnostics.append(
                Diagnostic(
                    path=yaml_display,
                    line=None,
                    rule=RULE_OPENAI_YAML,
                    severity=Severity.ERROR,
                    message=f"dependencies.tools[{idx}] must be a YAML mapping.",
                )
            )
            continue

        entry_map = cast("dict[object, object]", entry)
        diagnostics.extend(
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=(f"Unknown key '{unknown_key}' in dependencies.tools[{idx}]."),
            )
            for unknown_key in sorted(
                str(k) for k in entry_map if k not in _ALLOWED_TOOL_KEYS
            )
        )
        tool_type = entry_map.get("type")
        if not isinstance(tool_type, str) or not tool_type.strip():
            diagnostics.append(
                Diagnostic(
                    path=yaml_display,
                    line=None,
                    rule=RULE_OPENAI_YAML,
                    severity=Severity.ERROR,
                    message=(
                        f"dependencies.tools[{idx}].type is required and must be "
                        "a non-empty string."
                    ),
                )
            )

        for field in _OPTIONAL_TOOL_STR_KEYS:
            if field in entry_map:
                field_val = entry_map[field]
                if not isinstance(field_val, str) or not field_val.strip():
                    diagnostics.append(
                        Diagnostic(
                            path=yaml_display,
                            line=None,
                            rule=RULE_OPENAI_YAML,
                            severity=Severity.ERROR,
                            message=(
                                f"dependencies.tools[{idx}].{field} must be a "
                                "non-empty string."
                            ),
                        )
                    )

    return diagnostics


def check_openai_yaml(
    skill_dir: Path,
    *,
    display_root: Path | None = None,
) -> list[Diagnostic]:
    """Enforce ``SKILL-YAML-001`` for optional ``agents/openai.yaml`` sidecars.

    Args:
        skill_dir: Root directory of a single Global ChatGPT Skill.
        display_root: Optional root for deterministic diagnostic path display.

    Returns:
        Error diagnostics for malformed YAML, invalid UTF-8, unknown keys,
        invalid section types, bad icon paths, non-boolean
        ``allow_implicit_invocation``, or invalid tool specs.
    """
    yaml_path = skill_dir / "agents" / "openai.yaml"
    if not yaml_path.exists() and not yaml_path.is_symlink():
        return []

    yaml_display = format_display_path(yaml_path, display_root)
    skill_root_resolved = skill_dir.resolve()
    resolved_yaml = yaml_path.resolve()
    if not resolved_yaml.is_relative_to(skill_root_resolved):
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message="agents/openai.yaml symlink escapes the skill directory.",
            )
        ]

    if not yaml_path.is_file():
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message="agents/openai.yaml must be a regular file.",
            )
        ]

    try:
        raw_text = yaml_path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        return [
            Diagnostic(
                path=yaml_display,
                line=None,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=f"agents/openai.yaml is not valid UTF-8: {exc.reason}.",
            )
        ]

    try:
        loaded: object = yaml.safe_load(raw_text)
    except yaml.YAMLError as exc:
        err_line = 1
        if isinstance(exc, yaml.MarkedYAMLError) and exc.problem_mark is not None:
            err_line = exc.problem_mark.line + 1
        return [
            Diagnostic(
                path=yaml_display,
                line=err_line,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message=f"Invalid YAML in agents/openai.yaml: {exc}",
            )
        ]

    if not isinstance(loaded, dict) or any(
        not isinstance(k, str)
        for k in loaded  # pyright: ignore[reportUnknownVariableType]
    ):
        return [
            Diagnostic(
                path=yaml_display,
                line=1,
                rule=RULE_OPENAI_YAML,
                severity=Severity.ERROR,
                message="agents/openai.yaml root must be a mapping with string keys.",
            )
        ]

    loaded_map = cast("dict[str, object]", loaded)
    diagnostics: list[Diagnostic] = [
        Diagnostic(
            path=yaml_display,
            line=None,
            rule=RULE_OPENAI_YAML,
            severity=Severity.ERROR,
            message=(
                f"Unknown top-level key '{key}' in agents/openai.yaml; "
                "allowed keys are 'dependencies', 'interface', and 'policy'."
            ),
        )
        for key in sorted(loaded_map)
        if key not in _ALLOWED_TOP_LEVEL_KEYS
    ]

    if "interface" in loaded_map:
        diagnostics.extend(
            _validate_interface_section(
                skill_dir,
                skill_root_resolved,
                yaml_display,
                loaded_map["interface"],
            )
        )
    if "policy" in loaded_map:
        diagnostics.extend(_validate_policy_section(yaml_display, loaded_map["policy"]))
    if "dependencies" in loaded_map:
        diagnostics.extend(
            _validate_dependencies_section(yaml_display, loaded_map["dependencies"])
        )
    return diagnostics
