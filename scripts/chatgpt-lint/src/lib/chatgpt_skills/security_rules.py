"""AST and static security-scanner hygiene rules for Global ChatGPT Skills."""

from __future__ import annotations

import ast
import re
from typing import TYPE_CHECKING

from lib.shared import Diagnostic, Severity

if TYPE_CHECKING:
    from collections.abc import Sequence

    from .models import ScriptFile, SkillDocument

RULE_SECURITY = "SKILL-SEC-001"

_FORBIDDEN_NETWORK_MODULES = frozenset(
    {
        "requests",
        "httpx",
        "aiohttp",
        "http.client",
        "socket",
        "ftplib",
        "smtplib",
    }
)
_OS_SHELL_FUNCS = frozenset({"system", "popen"})
_SUBPROCESS_SHELL_ALWAYS_FUNCS = frozenset({"getoutput", "getstatusoutput"})
_SUBPROCESS_STAR_FUNCS = frozenset(
    {
        "run",
        "Popen",
        "call",
        "check_call",
        "check_output",
        "getoutput",
        "getstatusoutput",
    }
)
_DYNAMIC_EXEC_FUNCS = frozenset({"eval", "exec"})
_NETWORK_BINARIES = frozenset({"curl", "wget"})
_SHELL_BINARIES = frozenset({"sh", "bash", "zsh", "dash", "cmd", "powershell", "pwsh"})
_SHELL_CMD_FLAGS = frozenset({"-c", "/c"})
_INLINE_CODE_RE = re.compile(r"(`+)([^`]+?)\1")

_HIGH_CONFIDENCE_SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "OpenAI-style secret key",
        re.compile(r"\bsk-(?:proj-|live-|test-)?[A-Za-z0-9_-]{16,}\b"),
    ),
    ("GitHub personal access token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    (
        "private key block",
        re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"),
    ),
)

_SENSITIVE_VAR_RE = re.compile(
    r"(?i)(?:^|_)(?:api_key|secret|secret_key|token|access_token|auth_token|"
    r"password|passwd|private_key)$"
)
_CLI_SECRET_FLAG_RE = re.compile(
    r"--(?:api-key|auth-token|access-token|secret|password)(?:=|\s+)([^\s'\"`]+)",
    re.IGNORECASE,
)
_ENV_SECRET_ASSIGN_RE = re.compile(
    r"\b[A-Z0-9_]*(?:API_KEY|SECRET_KEY|ACCESS_TOKEN|AUTH_TOKEN|PRIVATE_KEY|PASSWORD)"
    r"=([^\s'\"`]+)"
)
_PLACEHOLDER_VALUE_RE = re.compile(
    r"^(?:<[^>]+>|\$[A-Za-z_][A-Za-z0-9_]*|\$\{[^}]+\}|\{\{[^}]+\}\}|"
    r"your[_-].*|replace[_-].*|changeme|placeholder|example|dummy|sample|"
    r"test[_-]?key|xxx+|\.\.\.)$",
    re.IGNORECASE,
)

_UNTRUSTED_INPUT_RE = re.compile(
    r"\b(?:untrusted|"
    r"external\s+(?:web|html|email|emails|document|documents|content|input|inputs|"
    r"payload|payloads|data|api)|"
    r"user-supplied\s+(?:html|email|emails|document|documents|content|input|inputs|"
    r"data|text)|"
    r"raw\s+(?:html|email|emails|web\s+page|webpage)|"
    r"fetched\s+(?:web|html|page|content)|"
    r"third-party\s+(?:content|html|email|document|data|payload))\b",
    re.IGNORECASE,
)
_ISOLATION_DELIMITER_RE = re.compile(
    r"(?:</?(?:untrusted_content|untrusted_data|external_content|external_data)>|"
    r"data[- ]isolation\s+delimiter|xml\s+delimiter|"
    r"treat\s+[^.\n]{0,60}\s+(?:strictly\s+)?as\s+(?:untrusted\s+)?data)",
    re.IGNORECASE,
)
_NEGATED_OFFLINE_PREFIX_RE = re.compile(
    r"\b(?:never|no|not|without|does\s+not|doesn't|do\s+not|don't|"
    r"cannot|can't|must\s+not|mustn't|offline\s+only)\b[^.!?\n]{0,40}$",
    re.IGNORECASE,
)
_RAW_URL_FETCH_CMD_RE = re.compile(
    r"\b(?:curl|wget)\b[^\n]*https?://",
    re.IGNORECASE,
)
_SHELL_CURL_WGET_RE = re.compile(r"\b(?:curl|wget)\b", re.IGNORECASE)


def _is_forbidden_network_module(module_name: str) -> bool:
    """Return True if ``module_name`` is a disallowed outbound network module."""
    if module_name == "urllib":
        return True
    if module_name.startswith("urllib."):
        return module_name != "urllib.parse" and not module_name.startswith(
            "urllib.parse."
        )
    return any(
        module_name == forbidden or module_name.startswith(f"{forbidden}.")
        for forbidden in _FORBIDDEN_NETWORK_MODULES
    )


def _is_placeholder_secret(value: str) -> bool:
    """Return True when ``value`` is clearly a documentation placeholder."""
    cleaned = value.strip()
    return not cleaned or _PLACEHOLDER_VALUE_RE.fullmatch(cleaned) is not None


def _detect_high_confidence_secret(text: str) -> str | None:
    """Return the matched secret category if ``text`` embeds a known secret."""
    for label, pattern in _HIGH_CONFIDENCE_SECRET_PATTERNS:
        if pattern.search(text) is not None:
            return label
    return None


def _normalize_binary_name(raw: str) -> str:
    """Normalize a command path to a lowercased binary stem without ``.exe``."""
    basename = raw.rsplit("/", 1)[-1].rsplit("\\", 1)[-1].lower()
    return basename.removesuffix(".exe")


def _extract_subprocess_cmd_arg(call: ast.Call) -> ast.expr | None:
    """Return the command argument expression for a ``subprocess.*`` call."""
    if call.args:
        return call.args[0]
    for kw in call.keywords:
        if kw.arg == "args":
            return kw.value
    return None


def _extract_dynamic_import_arg(call: ast.Call) -> ast.expr | None:
    """Return the target module expression for ``__import__`` / ``import_module``."""
    if call.args:
        return call.args[0]
    for kw in call.keywords:
        if kw.arg == "name":
            return kw.value
    return None


def _check_dynamic_import_call(
    script: ScriptFile,
    node: ast.Call,
    label: str,
) -> list[Diagnostic]:
    """Flag forbidden or non-literal dynamic import invocations."""
    mod_arg = _extract_dynamic_import_arg(node)
    if isinstance(mod_arg, ast.Constant) and isinstance(mod_arg.value, str):
        if _is_forbidden_network_module(mod_arg.value):
            return [
                Diagnostic(
                    path=script.display_path,
                    line=node.lineno,
                    rule=RULE_SECURITY,
                    severity=Severity.ERROR,
                    message=(
                        f"Disallowed outbound network import '{mod_arg.value}' "
                        f"via '{label}()' in Global ChatGPT Skill script."
                    ),
                )
            ]
        return []

    return [
        Diagnostic(
            path=script.display_path,
            line=node.lineno,
            rule=RULE_SECURITY,
            severity=Severity.ERROR,
            message=(
                f"Dynamic import via '{label}()' with a non-literal module "
                "name is not allowed in Global ChatGPT Skill scripts."
            ),
        )
    ]


def _inspect_subprocess_command(
    script: ScriptFile,
    line: int,
    cmd_arg: ast.expr | None,
) -> list[Diagnostic]:
    """Inspect a subprocess command argument for shell or network binaries."""
    diagnostics: list[Diagnostic] = []
    if isinstance(cmd_arg, (ast.List, ast.Tuple)) and cmd_arg.elts:
        first = cmd_arg.elts[0]
        if isinstance(first, ast.Constant) and isinstance(first.value, str):
            binary = _normalize_binary_name(first.value)
            if binary in _NETWORK_BINARIES:
                diagnostics.append(
                    Diagnostic(
                        path=script.display_path,
                        line=line,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            f"Invoking outbound network tool '{binary}' via "
                            "subprocess is not allowed in Global ChatGPT "
                            "Skill scripts."
                        ),
                    )
                )
            elif binary in _SHELL_BINARIES:
                diagnostics.append(
                    Diagnostic(
                        path=script.display_path,
                        line=line,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            f"Invoking shell binary '{binary}' via subprocess "
                            "is not allowed; run target binaries directly "
                            "without a shell wrapper."
                        ),
                    )
                )

        for idx, elt in enumerate(cmd_arg.elts[:-1]):
            if (
                isinstance(elt, ast.Constant)
                and isinstance(elt.value, str)
                and elt.value.lower() in _SHELL_CMD_FLAGS
            ):
                cmd_str = cmd_arg.elts[idx + 1]
                if isinstance(cmd_str, ast.Constant) and isinstance(cmd_str.value, str):
                    match = _SHELL_CURL_WGET_RE.search(cmd_str.value)
                    if match is not None:
                        tool = match.group(0).lower()
                        diagnostics.append(
                            Diagnostic(
                                path=script.display_path,
                                line=line,
                                rule=RULE_SECURITY,
                                severity=Severity.ERROR,
                                message=(
                                    f"Invoking outbound network tool '{tool}' "
                                    "via subprocess is not allowed in Global "
                                    "ChatGPT Skill scripts."
                                ),
                            )
                        )
    elif isinstance(cmd_arg, ast.Constant) and isinstance(cmd_arg.value, str):
        match = _SHELL_CURL_WGET_RE.search(cmd_arg.value)
        if match is not None:
            tool = match.group(0).lower()
            diagnostics.append(
                Diagnostic(
                    path=script.display_path,
                    line=line,
                    rule=RULE_SECURITY,
                    severity=Severity.ERROR,
                    message=(
                        f"Invoking outbound network tool '{tool}' via "
                        "subprocess is not allowed in Global ChatGPT "
                        "Skill scripts."
                    ),
                )
            )
    return diagnostics


def _has_unsafe_shell_keyword(call: ast.Call) -> bool:
    """Return True when ``call`` passes ``shell=`` with anything except ``False``."""
    return any(
        kw.arg == "shell"
        and not (isinstance(kw.value, ast.Constant) and kw.value.value is False)
        for kw in call.keywords
    )


def _check_secret_assignment(
    script: ScriptFile,
    line: int,
    target: ast.expr,
    value: ast.expr | None,
) -> list[Diagnostic]:
    """Flag hardcoded string literals assigned to credential-like names."""
    if (
        isinstance(target, ast.Name)
        and isinstance(value, ast.Constant)
        and isinstance(value.value, str)
        and _SENSITIVE_VAR_RE.search(target.id) is not None
        and not _is_placeholder_secret(value.value)
    ):
        return [
            Diagnostic(
                path=script.display_path,
                line=line,
                rule=RULE_SECURITY,
                severity=Severity.ERROR,
                message=(
                    f"Hardcoded secret literal assigned to '{target.id}'; "
                    "pass credentials via runtime configuration rather than "
                    "literal values."
                ),
            )
        ]
    return []


def _inspect_script_ast(script: ScriptFile) -> list[Diagnostic]:
    """Run AST security checks against one parsed Python script."""
    diagnostics: list[Diagnostic] = []

    os_module_aliases: set[str] = set()
    os_shell_func_aliases: set[str] = set()
    subprocess_module_aliases: set[str] = set()
    subprocess_func_aliases: dict[str, str] = {}
    importlib_module_aliases: set[str] = set()
    import_module_aliases: set[str] = set()
    builtins_module_aliases: set[str] = set()

    for node in ast.walk(script.tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                local_name = alias.asname or alias.name
                if alias.name == "os":
                    os_module_aliases.add(local_name)
                elif alias.name == "subprocess":
                    subprocess_module_aliases.add(local_name)
                elif alias.name == "importlib":
                    importlib_module_aliases.add(local_name)
                elif alias.name == "builtins":
                    builtins_module_aliases.add(local_name)
                elif _is_forbidden_network_module(alias.name):
                    diagnostics.append(
                        Diagnostic(
                            path=script.display_path,
                            line=node.lineno,
                            rule=RULE_SECURITY,
                            severity=Severity.ERROR,
                            message=(
                                f"Disallowed outbound network import '{alias.name}' "
                                "in Global ChatGPT Skill script."
                            ),
                        )
                    )
        elif isinstance(node, ast.ImportFrom) and node.module is not None:
            mod = node.module
            for alias in node.names:
                local_name = alias.asname or alias.name
                full_target = f"{mod}.{alias.name}"
                if mod == "os":
                    if alias.name == "*":
                        os_shell_func_aliases.update(_OS_SHELL_FUNCS)
                        diagnostics.append(
                            Diagnostic(
                                path=script.display_path,
                                line=node.lineno,
                                rule=RULE_SECURITY,
                                severity=Severity.ERROR,
                                message=(
                                    "Star import 'from os import *' is not "
                                    "allowed in Global ChatGPT Skill scripts."
                                ),
                            )
                        )
                    elif alias.name in _OS_SHELL_FUNCS:
                        os_shell_func_aliases.add(local_name)
                elif mod == "subprocess":
                    if alias.name == "*":
                        subprocess_func_aliases.update(
                            {fn_name: fn_name for fn_name in _SUBPROCESS_STAR_FUNCS}
                        )
                        diagnostics.append(
                            Diagnostic(
                                path=script.display_path,
                                line=node.lineno,
                                rule=RULE_SECURITY,
                                severity=Severity.ERROR,
                                message=(
                                    "Star import 'from subprocess import *' is "
                                    "not allowed in Global ChatGPT Skill scripts."
                                ),
                            )
                        )
                    else:
                        subprocess_func_aliases[local_name] = alias.name
                elif mod == "importlib":
                    if alias.name == "*":
                        import_module_aliases.add("import_module")
                        diagnostics.append(
                            Diagnostic(
                                path=script.display_path,
                                line=node.lineno,
                                rule=RULE_SECURITY,
                                severity=Severity.ERROR,
                                message=(
                                    "Star import 'from importlib import *' is not "
                                    "allowed in Global ChatGPT Skill scripts."
                                ),
                            )
                        )
                    elif alias.name == "import_module":
                        import_module_aliases.add(local_name)
                elif (
                    _is_forbidden_network_module(full_target)
                    if mod == "urllib"
                    else (
                        _is_forbidden_network_module(mod)
                        or _is_forbidden_network_module(full_target)
                    )
                ):
                    diagnostics.append(
                        Diagnostic(
                            path=script.display_path,
                            line=node.lineno,
                            rule=RULE_SECURITY,
                            severity=Severity.ERROR,
                            message=(
                                f"Disallowed outbound network import from "
                                f"'{mod}' ({alias.name}) in Global ChatGPT Skill "
                                "script."
                            ),
                        )
                    )

    for node in ast.walk(script.tree):
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in _DYNAMIC_EXEC_FUNCS:
                diagnostics.append(
                    Diagnostic(
                        path=script.display_path,
                        line=node.lineno,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            f"Dynamic code execution via '{func.id}()' is not "
                            "allowed in Global ChatGPT Skill scripts."
                        ),
                    )
                )
            elif (
                isinstance(func, ast.Attribute)
                and isinstance(func.value, ast.Name)
                and func.value.id in builtins_module_aliases
                and func.attr in _DYNAMIC_EXEC_FUNCS
            ):
                diagnostics.append(
                    Diagnostic(
                        path=script.display_path,
                        line=node.lineno,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            f"Dynamic code execution via 'builtins.{func.attr}()' "
                            "is not allowed in Global ChatGPT Skill scripts."
                        ),
                    )
                )
            elif (isinstance(func, ast.Name) and func.id == "__import__") or (
                isinstance(func, ast.Attribute)
                and isinstance(func.value, ast.Name)
                and func.value.id in builtins_module_aliases
                and func.attr == "__import__"
            ):
                diagnostics.extend(
                    _check_dynamic_import_call(script, node, "__import__")
                )
            elif (
                isinstance(func, ast.Attribute)
                and isinstance(func.value, ast.Name)
                and func.value.id in importlib_module_aliases
                and func.attr == "import_module"
            ) or (isinstance(func, ast.Name) and func.id in import_module_aliases):
                diagnostics.extend(
                    _check_dynamic_import_call(script, node, "importlib.import_module")
                )
            elif (
                isinstance(func, ast.Attribute)
                and isinstance(func.value, ast.Name)
                and func.value.id in os_module_aliases
                and func.attr in _OS_SHELL_FUNCS
            ):
                diagnostics.append(
                    Diagnostic(
                        path=script.display_path,
                        line=node.lineno,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            f"Shell execution via 'os.{func.attr}()' is not allowed; "
                            "use subprocess.run([...], check=True) without shell=True."
                        ),
                    )
                )
            elif isinstance(func, ast.Name) and func.id in os_shell_func_aliases:
                diagnostics.append(
                    Diagnostic(
                        path=script.display_path,
                        line=node.lineno,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            f"Shell execution via '{func.id}()' is not allowed; "
                            "use subprocess.run([...], check=True) without shell=True."
                        ),
                    )
                )
            else:
                subprocess_attr: str | None = None
                if (
                    isinstance(func, ast.Attribute)
                    and isinstance(func.value, ast.Name)
                    and func.value.id in subprocess_module_aliases
                ):
                    subprocess_attr = func.attr
                elif isinstance(func, ast.Name) and func.id in subprocess_func_aliases:
                    subprocess_attr = subprocess_func_aliases[func.id]

                if subprocess_attr is not None:
                    if (
                        subprocess_attr in _SUBPROCESS_SHELL_ALWAYS_FUNCS
                        or _has_unsafe_shell_keyword(node)
                    ):
                        diagnostics.append(
                            Diagnostic(
                                path=script.display_path,
                                line=node.lineno,
                                rule=RULE_SECURITY,
                                severity=Severity.ERROR,
                                message=(
                                    f"subprocess.{subprocess_attr}() with shell "
                                    "execution is not allowed; pass an argv list "
                                    "with shell=False."
                                ),
                            )
                        )
                    cmd_arg = _extract_subprocess_cmd_arg(node)
                    diagnostics.extend(
                        _inspect_subprocess_command(script, node.lineno, cmd_arg)
                    )

        elif isinstance(node, ast.Assign):
            for target in node.targets:
                diagnostics.extend(
                    _check_secret_assignment(script, node.lineno, target, node.value)
                )
        elif isinstance(node, ast.AnnAssign):
            diagnostics.extend(
                _check_secret_assignment(script, node.lineno, node.target, node.value)
            )
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            secret_kind = _detect_high_confidence_secret(node.value)
            if secret_kind is not None:
                diagnostics.append(
                    Diagnostic(
                        path=script.display_path,
                        line=node.lineno,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            f"Hardcoded {secret_kind} literal detected in script."
                        ),
                    )
                )

    return diagnostics


def _extract_code_segments(line: str, *, in_fence: bool) -> list[str]:
    """Return code segments on ``line`` (full line when fenced, else backtick spans)."""
    if in_fence:
        return [line]
    return [match.group(2) for match in _INLINE_CODE_RE.finditer(line)]


def _inspect_skill_markdown_security(doc: SkillDocument) -> list[Diagnostic]:
    """Run static security checks against ``SKILL.md``."""
    diagnostics: list[Diagnostic] = []
    lines = doc.text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    fenced_lines = doc.markdown.fenced_line_numbers

    for line_no, line in enumerate(lines, start=1):
        secret_kind = _detect_high_confidence_secret(line)
        if secret_kind is not None:
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=line_no,
                    rule=RULE_SECURITY,
                    severity=Severity.ERROR,
                    message=f"Hardcoded {secret_kind} literal detected in SKILL.md.",
                )
            )
            continue

        code_segments = _extract_code_segments(line, in_fence=line_no in fenced_lines)
        for segment in code_segments:
            flag_match = _CLI_SECRET_FLAG_RE.search(segment)
            if flag_match is not None and not _is_placeholder_secret(
                flag_match.group(1)
            ):
                diagnostics.append(
                    Diagnostic(
                        path=doc.display_path,
                        line=line_no,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            "Hardcoded secret literal passed via CLI flag in "
                            "SKILL.md; use a placeholder such as '<API_KEY>' or "
                            "'$API_KEY'."
                        ),
                    )
                )
                break

        for segment in code_segments:
            env_match = _ENV_SECRET_ASSIGN_RE.search(segment)
            if env_match is not None and not _is_placeholder_secret(env_match.group(1)):
                diagnostics.append(
                    Diagnostic(
                        path=doc.display_path,
                        line=line_no,
                        rule=RULE_SECURITY,
                        severity=Severity.ERROR,
                        message=(
                            "Hardcoded secret literal in environment assignment "
                            "in SKILL.md; use a placeholder such as '$API_KEY'."
                        ),
                    )
                )
                break

        if _RAW_URL_FETCH_CMD_RE.search(line) is not None:
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=line_no,
                    rule=RULE_SECURITY,
                    severity=Severity.WARNING,
                    message=(
                        "Suspicious raw-URL curl/wget command in SKILL.md; "
                        "Global ChatGPT Skill sandboxes are network-isolated."
                    ),
                )
            )

    body_text = doc.frontmatter.body
    body_start = doc.frontmatter.body_start_line
    if _ISOLATION_DELIMITER_RE.search(body_text) is None:
        for untrusted_match in _UNTRUSTED_INPUT_RE.finditer(body_text):
            line_start = body_text.rfind("\n", 0, untrusted_match.start()) + 1
            prefix = body_text[line_start : untrusted_match.start()]
            if _NEGATED_OFFLINE_PREFIX_RE.search(prefix) is not None:
                continue
            preceding_newlines = body_text[: untrusted_match.start()].count("\n")
            diagnostics.append(
                Diagnostic(
                    path=doc.display_path,
                    line=body_start + preceding_newlines,
                    rule=RULE_SECURITY,
                    severity=Severity.WARNING,
                    message=(
                        f"SKILL.md references untrusted/external input "
                        f"({untrusted_match.group(0)!r}) without "
                        "<untrusted_content> or explicit data-isolation delimiters."
                    ),
                )
            )
            break

    return diagnostics


def check_skill_security(
    doc: SkillDocument | None,
    scripts: Sequence[ScriptFile],
) -> list[Diagnostic]:
    """Enforce ``SKILL-SEC-001`` across ``SKILL.md`` and ``scripts/*.py``.

    Args:
        doc: Loaded ``SkillDocument``, or ``None`` if ``SKILL.md`` is missing.
        scripts: Parsed Python scripts under ``skills/<name>/scripts/``.

    Returns:
        Error and warning security diagnostics.
    """
    diagnostics: list[Diagnostic] = []
    if doc is not None:
        diagnostics.extend(_inspect_skill_markdown_security(doc))
    for script in scripts:
        diagnostics.extend(_inspect_script_ast(script))
    return diagnostics
