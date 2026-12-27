---
name: chatgpt-skill-script-writer
description: "Use when creating, editing, refactoring, or locally testing Python-only bundled scripts under skills/<name>/scripts/*.py and external unit tests under tests/skills/<name>/."
selection:
  role: owner
  tags:
    actions: [create skill script, edit skill script, refactor skill script, test skill script]
    inputs: [script requirements, Global ChatGPT Skill bundle, existing Python script]
    outputs: [Python skill script, external skill unit tests, CLI contract handoff]
    topics: [Global ChatGPT Skill scripts, ChatGPT sandbox container, Python stdlib CLI, external skill unit tests]
    environments: [Global ChatGPT Skills, skills directory, tests/skills directory]
    constraints: [Python-only scripts, stdlib-first, external tests only, network-isolated sandbox]
  use_when:
    - creating, editing, refactoring, or locally testing Python scripts under skills/<name>/scripts/*.py
    - writing or updating external unit and CLI smoke tests under tests/skills/<name>/
  not_for:
    - SKILL.md, agents/openai.yaml, references/, or assets/ prose under skills/<name>/ (use chatgpt-skill-writer)
    - Bash, shell, Node.js, or TypeScript scripts (Global ChatGPT Skill scripts are strictly Python-only)
    - repo validators under scripts/chatgpt-lint/ (use enterprise-python-writer)
    - OpenCode repo scripts under ~/.config/opencode/scripts/ (use skill-script-python-writer)
    - ChatGPT Projects under projects/ (use chatgpt-project-writer)
class: operation
---

# ChatGPT Skill Script Writer

Author, refactor, and locally verify Python-only helper scripts under
`skills/<skill-name>/scripts/*.py` alongside external unit and CLI smoke tests under
`tests/skills/<skill-name>/`, then return a concrete CLI handoff contract for
`chatgpt-skill-writer`.

## Required Loads

Stay within the three-document passive budget:

- `chatgpt-skill-script-style-guide` — container, CLI, security, and external test
  contract: `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`.
- `python-style-guide` — general Python 3.11+ typing, structure, and error-handling
  craft (load explicitly when authoring or refactoring code).
- `python-testing-guide` — pytest isolation, fixture, and CLI testing craft (load
  explicitly when authoring or expanding tests).

## Normalize Input

Resolve inputs directly from the request or delegation packet and execute bounded edits
without pausing for edit approval:

- **`target_skill`** — exact bundle directory `skills/<skill-name>/`. Edit only
  `skills/<skill-name>/scripts/*.py` and `tests/skills/<skill-name>/`; leave
  `SKILL.md`, `agents/openai.yaml`, `references/`, `assets/`, `projects/`,
  `scripts/chatgpt-lint/`, and `.agents/skills/` untouched.
- **`script_intent`** — deterministic behavior, target script filename(s), CLI flags,
  `stdout` format, error conditions, or refactoring and security-remediation scope.
- **`strict` (optional)** — pass `--strict` to `chatgpt-skill-check` when warnings must
  fail validation.

Return a named blocker instead of guessing when a hard boundary fails:

- `BLOCKED: Required input missing — <reason>` when `target_skill` or `script_intent`
  cannot be resolved, or when the request targets `SKILL.md` prose, `projects/`,
  `scripts/chatgpt-lint/`, or `~/.config/opencode/scripts/`.
- `BLOCKED: Non-Python script requested — <reason>` when the request demands Bash,
  shell, Node.js, or TypeScript scripts under `skills/<skill-name>/scripts/`.
- `BLOCKED: Sandbox dependency unsupported — <reason>` when the requested capability
  requires runtime internet access or unavailable non-stdlib packages inside ChatGPT's
  network-isolated container without an agreed stdlib or documented-prerequisite
  fallback.

## Procedure

1. **Inspect existing context and lock the CLI contract.** Read existing scripts under
   `skills/<skill-name>/scripts/`, tests under `tests/skills/<skill-name>/`, and
   (read-only) `skills/<skill-name>/SKILL.md` so flags, paths, and error semantics align.
   Design one focused command per script per
   `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md` (explicit
   flags and defaults, deterministic `stdout`, `Error: ...` on `stderr`, exit codes
   `0`/`1`/`2`).
2. **Implement Python-only stdlib-first scripts under `skills/<skill-name>/scripts/*.py`.**
   - Write Python 3.11+ `.py` modules following `python-style-guide` and the container,
     security (`SKILL-SEC-001`), and CLI contracts in
     `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`.
   - Keep execution offline and stateless: omit outbound network modules (`urllib`
     except offline `urllib.parse`, plus the other forbidden network clients in
     `sandbox-and-testing.md`), shell or dynamic execution, and hardcoded secrets;
     derive bundled asset paths from `Path(__file__).resolve().parent`; enforce
     `Path.resolve()` + `is_relative_to()` path containment before every file read or
     write; and wrap any agreed preinstalled binary with `subprocess.run([...], check=True, capture_output=True, text=True)` and `shell=False`.
   - Expose a testable `main(argv: list[str] | None = None) -> int` using `argparse`
     with `--help`, flushed deterministic `stdout` (`flush=True`), `Error: ...` on
     `sys.stderr`, and non-zero exit codes on every failure path.
3. **Author external unit and CLI smoke tests under `tests/skills/<skill-name>/`.**
   - Keep every `test_<script>.py`, `conftest.py`, and fixture strictly under repo-root
     `tests/skills/<skill-name>/` (`SKILL-SCRIPT-001` rejects test files inside
     `skills/<skill-name>/`).
   - Because the repository root has no `pyproject.toml` `pythonpath`, load scripts via
     `importlib.util.spec_from_file_location` for unit-testing `main(argv)` and helpers,
     or invoke them via `subprocess.run([sys.executable, ...])` for CLI smoke tests.
   - Apply `python-testing-guide` craft to cover valid inputs, boundary values, `..`
     traversal and symlink-escape rejections, and malformed-input CLI calls asserting
     `Error:` on `stderr` and a non-zero exit code.
4. **Run local Python quality, test, and CLI smoke gates.** Run the repo-managed
   toolchain from repository root:

   ```sh
   uv run --project scripts/chatgpt-lint ruff format --config scripts/chatgpt-lint/ruff.toml --check skills/<skill-name>/scripts tests/skills/<skill-name>
   uv run --project scripts/chatgpt-lint ruff check --config scripts/chatgpt-lint/ruff.toml skills/<skill-name>/scripts tests/skills/<skill-name>
   uv run --project scripts/chatgpt-lint pyright skills/<skill-name>/scripts tests/skills/<skill-name>
   uv run --project scripts/chatgpt-lint pytest tests/skills/<skill-name> -q
   python3 skills/<skill-name>/scripts/<tool>.py --help
   ```

   Also verify at least one malformed-input CLI execution of
   `python3 skills/<skill-name>/scripts/<tool>.py ...` (directly or via `subprocess.run`
   in `pytest`) confirms `Error:` on `stderr` and a non-zero exit code. Fix every
   failure and rerun until all checks exit `0`.
5. **Run the conditional Global Skill validator gate.** Whenever
   `skills/<skill-name>/SKILL.md` exists on disk, run:

   ```sh
   uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<skill-name>
   ```

   Add `--strict` when requested, resolve every `SKILL-SCRIPT-001` or `SKILL-SEC-001`
   failure caused by scripts or leaked tests, and rerun until exit `0`. When
   `SKILL.md` does not yet exist (Slice 1 preceding `chatgpt-skill-writer`), record
   that explicitly so Slice 2 runs the full bundle gate.

## Gotchas

- **Missing root `pythonpath` in tests:** Plain `import <tool>` fails `pytest` and
  `pyright` from repository root; load `skills/<skill-name>/scripts/<tool>.py` with
  `importlib.util.spec_from_file_location` or invoke it with
  `subprocess.run([sys.executable, ...])`.
- **Dead-branch AST security triggers:** `SKILL-SEC-001` inspects every AST node,
  including dead helper branches and type-annotated constants (`API_KEY: str = "..."`);
  offline `urllib.parse` is allowed while outbound network imports, shell wrappers, and
  `eval`/`exec`/`importlib` fail validation.
- **Silent exit `0` on failure:** Printing an error without returning a non-zero exit
  code stops ChatGPT from detecting the failure and self-correcting on the next turn.
- **Symlink escape around string checks:** Checking `".."` in raw strings misses
  symlinks escaping `/workspace`; always resolve both root and target with
  `Path.resolve()` and check `is_relative_to()`.
- **Cross-boundary `SKILL.md` edits:** Modifying `SKILL.md` or `agents/openai.yaml`
  breaks Family 2 two-step slicing; return the verified CLI contract so
  `chatgpt-skill-writer` wires invocation and recovery prose in Slice 2.

## Self-Validation

- Edits touch strictly `skills/<skill-name>/scripts/*.py` and
  `tests/skills/<skill-name>/`, with zero test files or non-Python scripts inside
  `skills/<skill-name>/`.
- Every script satisfies the stdlib-first container, CLI, path-containment, and
  `SKILL-SEC-001` contract in `chatgpt-skill-script-style-guide`.
- `uv run --project scripts/chatgpt-lint` checks (`ruff format --config scripts/chatgpt-lint/ruff.toml --check`,
  `ruff check --config scripts/chatgpt-lint/ruff.toml`, `pyright`, `pytest -q`) and
  malformed-input CLI smoke tests all exited `0` after the final edit.
- `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<skill-name>`
  exited `0` when `SKILL.md` exists (or Slice 1 absence of `SKILL.md` is explicitly
  noted for Slice 2 handoff).

## Expected Output

Report concisely with:

- Target `skills/<skill-name>/scripts/*.py` and `tests/skills/<skill-name>/` files
  created or modified.
- Slice 1 CLI handoff contract for `chatgpt-skill-writer`: exact
  `python3 scripts/<tool>.py ...` flags and defaults, deterministic `stdout` format,
  `Error: ...` `stderr` conditions, exit codes (`0`/`1`/`2`), and any agreed non-stdlib
  prerequisite.
- Exact local verification commands (`uv run --project scripts/chatgpt-lint ...`,
  malformed-input CLI smoke test) and conditional `chatgpt-skill-check` command with
  observed exit codes.
