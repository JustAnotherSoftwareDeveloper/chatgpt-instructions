# Sandbox Execution And Testing

Bundled helper scripts under `skills/<name>/scripts/*.py` run inside ChatGPT's
network-isolated Linux container and must stay Python-only, stdlib-first, deterministic,
and security-scanner clean. General Python idioms and pytest suite design live in
global `python-style-guide` and `python-testing-guide`; this document covers the
ChatGPT skill container contract and repository layout rules.

## When To Offload To Python

Bundle a script only when deterministic execution outperforms prose instructions.

- **Offload to `scripts/*.py`:** Exact math, schema or format validation, structured
  parsing (CSV, JSON, XML, Markdown AST), repeatable file transforms, and checksum or
  invariant verification where prose rules drift across turns.
- **Keep in `SKILL.md` or `references/`:** Judgment calls, synthesis, prose drafting,
  conversational orchestration, and lightweight formatting that a reasoning model
  handles directly without container startup overhead.
- **Wire invocation cleanly:** Expose a single focused command per script so `SKILL.md`
  can invoke `python3 scripts/<tool>.py ...` with explicit flags and recover from
  non-zero exits.

## Python-Only Stdlib-First Policy

Bundled scripts inside `skills/<name>/scripts/` are strictly Python-only (`.py` files
only; `SKILL-SCRIPT-001` rejects `.sh`, `.bash`, `.js`, `.ts`, `.mjs`, and `.cjs` files
as well as syntax errors parsed via Python `ast`).

- **Default to Python 3.11+ stdlib:** Build scripts with standard-library modules
  (`argparse`, `csv`, `dataclasses`, `decimal`, `json`, `math`, `pathlib`, `re`,
  `sqlite3`, `subprocess`, `xml.etree.ElementTree`, `zipfile`).
- **Preinstalled third-party packages are unguaranteed:** OpenAI does not publish a
  static list of preinstalled third-party Python packages across hosted ChatGPT skill
  containers. Stick to stdlib imports unless the skill explicitly documents the
  package prerequisite and handles `ImportError` with an actionable error message.
- **Wrap preinstalled Linux binaries from Python:** When a workflow depends on a
  preinstalled Linux CLI utility (such as `pdftotext` or `ffmpeg`), invoke it via
  `subprocess.run(["pdftotext", str(src), "-"], check=True, capture_output=True, text=True)`
  with an explicit `argv` list and `shell=False` rather than adding a shell script.

## Ephemeral Container Assumptions

Design every script for a stateless, network-isolated Linux container mounted at a
working directory such as `/workspace`:

- **Offline, self-contained execution:** Build scripts to run fully offline using
  Python 3.11+ stdlib modules and local `assets/`, accepting all required schemas and
  data from caller inputs rather than downloading dependencies or running `pip install`.
- **Stateless per-invocation lifecycle:** Treat every invocation as a fresh container
  run and write outputs solely to explicit caller-supplied paths inside the working
  directory.
- **Portable relative paths:** Accept input and output paths through CLI arguments
  (or `stdin`) and resolve bundled asset paths relative to
  `Path(__file__).resolve().parent`.

## CLI Contract And Self-Correction

ChatGPT inspects `--help`, parses `stdout`, and self-corrects from `stderr` and exit
codes. Make every script predictable at the CLI boundary:

- **Arguments and help:** Use `argparse.ArgumentParser` with concise flag descriptions
  so `python3 scripts/<tool>.py --help` documents every required option and default.
- **Deterministic `stdout`:** Emit compact, parseable JSON (`json.dumps(..., sort_keys=True)`)
  or deterministic plain text to `stdout`, and flush explicitly (`flush=True`) when
  emitting lines before exit. Keep progress chatter off `stdout`.
- **Actionable `stderr`:** Write clear failure diagnostics prefixed with `Error: ` to
  `sys.stderr` naming the failing argument, path, or invariant so ChatGPT can fix the
  call on the next turn without reading source code.
- **Strict exit codes:** Return `0` on success, `1` on validation or runtime failure,
  and `2` on CLI argument errors (standard `argparse` behavior), exiting non-zero on
  every error path.

Compact CLI pattern:

```python
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def resolve_contained_path(raw_path: str, base_dir: Path) -> Path:
    root = base_dir.resolve()
    candidate = (root / raw_path).resolve()
    if not candidate.is_relative_to(root):
        raise ValueError(f"Path escapes workspace root: {raw_path}")
    return candidate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a workspace JSON payload.")
    parser.add_argument("--input", required=True, help="Relative path to input JSON.")
    parser.add_argument("--base-dir", default=".", help="Allowed workspace root.")
    args = parser.parse_args(argv)

    try:
        target = resolve_contained_path(args.input, Path(args.base_dir))
        payload = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr, flush=True)
        return 1

    print(json.dumps({"ok": True, "keys": sorted(payload)}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

## Security-Scanner Hygiene

OpenAI's automated security scanner and repository `chatgpt-skill-check` (`SKILL-SEC-001`
and `SKILL-SCRIPT-001`) inspect both `SKILL.md` and `scripts/*.py`. Pair these
script-level rules with skill-level guidance in
`chatgpt-skill-style-guide -> reference/security-and-portability.md`:

- **Zero hardcoded secrets:** Never place API keys, bearer tokens, passwords, private
  keys, session cookies, or realistic secret literals in script source (including
  type-annotated assignments), default CLI arguments, or usage examples. Never pass
  secrets via command-line flags.
- **Zero outbound network or exfiltration calls:** Omit outbound network imports
  (`urllib` outside offline `urllib.parse`, `requests`, `httpx`, `aiohttp`,
  `http.client`, `socket`, `ftplib`, `smtplib`) and omit `subprocess` calls to network
  utilities (`curl`, `wget`, `nc`, `ping`). Static Python `ast` analysis in
  `SKILL-SEC-001` flags those network imports plus `curl`/`wget` and shell wrappers
  (`sh`, `bash`, `zsh`, `dash`, `cmd`, `powershell`); omitting `nc` and `ping` is
  container hygiene.
- **Zero shell execution or dynamic evaluation:** Never call `os.system`, `os.popen`,
  `subprocess.*` with a non-`False` `shell=` flag, `eval`, `exec`, `importlib.import_module`,
  or `__import__`. Pass fixed argv lists with `shell=False` when invoking preinstalled
  binaries.
- **Strict path containment:** Resolve every user-supplied path against an explicit
  base directory with `Path.resolve()` and enforce `candidate.is_relative_to(root)`
  before reading or writing, blocking `..` traversal and symlink escapes outside the
  workspace.

## External Unit Testing

Keep test code strictly outside the Global ChatGPT Skill bundle so test scaffolding
never bloats or trips bundle validation (`SKILL-SCRIPT-001`):

- **Canonical test path:** Place unit and CLI tests under `tests/skills/<name>/` (for
  example, `tests/skills/<name>/test_<script>.py`).
- **Keep `skills/<name>/` clean:** Keep `test_*.py`, `*_test.py`, `conftest.py`, and
  `tests/` strictly inside `tests/skills/<name>/`; `SKILL-SCRIPT-001` fails when test
  files appear inside `skills/<name>/`.
- **Importing bundled scripts from tests:** Because the repository root has no
  `pyproject.toml` `pythonpath`, load `skills/<name>/scripts/<tool>.py` inside
  `tests/skills/<name>/test_<tool>.py` via `importlib.util.spec_from_file_location` for
  unit-testing `main(argv)` and helpers, or invoke the script via
  `subprocess.run([sys.executable, ...])` for CLI smoke tests.
- **Required test coverage:** Test valid inputs, boundary values, path-traversal and
  symlink-escape rejections, and malformed-input CLI invocations asserting clean
  `Error: ...` output on `stderr` and a non-zero exit code.
- **Python quality checks:** Apply global `python-style-guide` and
  `python-testing-guide` conventions and run the repo-managed toolchain from repo root
  alongside `chatgpt-skill-check`:

  ```sh
  uv run --project scripts/chatgpt-lint ruff format --config scripts/chatgpt-lint/ruff.toml --check skills/<name>/scripts tests/skills/<name>
  uv run --project scripts/chatgpt-lint ruff check --config scripts/chatgpt-lint/ruff.toml skills/<name>/scripts tests/skills/<name>
  uv run --project scripts/chatgpt-lint pyright skills/<name>/scripts tests/skills/<name>
  uv run --project scripts/chatgpt-lint pytest tests/skills/<name> -q
  ```
