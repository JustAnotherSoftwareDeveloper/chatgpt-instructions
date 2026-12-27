---
name: chatgpt-skill-reviewer
description: "Use when performing a read-only audit or conformance review of a Global ChatGPT Skill under skills/<name>/ or all skills under skills/, publishing severity-ranked findings and a disposition to .audit/."
selection:
  role: owner
  tags:
    actions: [audit Global ChatGPT Skill, review Global ChatGPT Skill]
    inputs: [Global ChatGPT Skill directory, SKILL.md, openai.yaml, bundled Python scripts]
    outputs: [skill audit report, severity-ranked findings, review disposition]
    topics: [Global ChatGPT Skills conformance, agentskills.io frontmatter, global triggers, sandbox scripts, security hygiene, prompt craft]
    environments: [Global ChatGPT Skills, skills directory, tests/skills directory]
    constraints: [read-only against skills and tests/skills, external audit report]
  use_when:
    - performing a read-only audit or conformance review of a Global ChatGPT Skill under skills/<name>/
    - auditing all Global ChatGPT Skills under skills/ for conformance, triggers, portability, scripts, security, and craft
  not_for:
    - editing Global ChatGPT Skill files or Python scripts (use chatgpt-skill-writer or chatgpt-skill-script-writer)
    - auditing ChatGPT Projects under projects/ (use chatgpt-project-reviewer)
    - auditing OpenCode or coding-agent skills under .agents/skills/ (use skill-reviewer)
    - planning or slicing Global ChatGPT Skill work (use chatgpt-skill-planning)
class: operation
---

# ChatGPT Skill Reviewer

Run a strictly read-only conformance, security, and prompt-craft audit of one Global
ChatGPT Skill under `skills/<name>/` or all skills under `skills/`, combining
deterministic `chatgpt-skill-check` diagnostics with semantic review, and publish one
report to repository-root `.audit/<epoch-ms>-<skill>-review.md`.

Never create, modify, rename, or delete any file under `skills/` or `tests/skills/`
during a review.

## Normalize Input

Identify these inputs from the request or delegation packet before inspecting files:

- **`target`** (required) — Path to one Global ChatGPT Skill directory
  (`skills/<name>`) or the parent `skills/` directory.
- **`strict`** (optional) — Boolean flag enabling `--strict` so validator warnings count
  as validation failures (defaults to `false`).

Load `chatgpt-skill-style-guide` and `chatgpt-prompt-style-guide` before evaluating
semantic criteria, and add `chatgpt-skill-script-style-guide` as the third guide
whenever bundled `scripts/*.py` or external `tests/skills/<name>/` are in scope. Load
`markdown-writing-guide` only when pre-declared or when fewer than three other
documentation guides are loaded, never exceeding three passive documentation guides
total (when `scripts/` is present, the three guides are `chatgpt-skill-style-guide`,
`chatgpt-prompt-style-guide`, and `chatgpt-skill-script-style-guide`).

Return `BLOCKED: <reason>` immediately without writing an `.audit/` report when:

- `target` is missing, ambiguous, outside `skills/`, or does not exist as a directory.
- `chatgpt-skill-check` fails to execute (missing `uv`/environment error, exit code
  `2`, or unparseable JSON stdout).

Reserve `.audit/<epoch-ms>-<skill>-review.md` `FAIL` disposition strictly for completed
validator runs that report error diagnostics (or warnings under `--strict`) or
`Critical` semantic findings.

## Procedure

1. **Freeze scope, capture baseline, and inventory files.** Confirm `target` resolves
   to one directory under `skills/<name>/` or `skills/`, capture the pre-audit
   read-only baseline via `git status --short -- skills/ tests/skills/`, and read
   `SKILL.md`, optional `agents/openai.yaml`, `references/`, `assets/`, `scripts/*.py`,
   and any matching external unit tests under `tests/skills/<name>/` in read-only mode.
2. **Run deterministic validation first in JSON mode.** Execute the validator against
   `target` (adding `--strict` when requested):

   ```sh
   uv run --project scripts/chatgpt-lint chatgpt-skill-check --json <target>
   ```

   Record the exact command, exit code, stderr, and parsed JSON payload (`summary`
   counts and `diagnostics` entries). Exit codes: `0` = no errors (warnings allowed
   unless `--strict`); `1` = one or more errors (or any warning under `--strict`);
   `2` = invalid CLI arguments or unreadable target.
   - **Rule IDs emitted by `--json`:**
     - `SKILL-FM-001` (Error): `SKILL.md` presence, `agentskills.io` YAML frontmatter
       bounds, string-map `metadata`, and zero OpenCode `selection`/`class` keys.
     - `SKILL-YAML-001` (Error): `agents/openai.yaml` schema, `interface` fields and
       relative icon paths, `policy` keys/booleans, and `dependencies.tools`.
     - `SKILL-LINK-001` (Error): relative `SKILL.md` link and backticked bundle-path
       closure without traversal or symlink escapes.
     - `SKILL-SCRIPT-001` (Error): Python-only `.py` scripts under `scripts/`, valid
       syntax/UTF-8, containment, and zero leaked tests (`tests/`, `test_*.py`,
       `*_test.py`, `conftest.py`).
     - `SKILL-SEC-001` (Error/Warning): hardcoded or CLI/env secrets, outbound network
       imports/commands, shell or dynamic execution (`eval`/`exec`/`importlib`), and
       untrusted-input isolation.
     - `SKILL-SIZE-001` (Warning): `SKILL.md` over 500 lines, or catchall/first-person
       `description` phrasing.
   - **Validator failure handling:** If the command exits `2`, fails to execute, or
     returns unparseable JSON, stop immediately and return `BLOCKED: <reason>` with the
     exact command and stderr without writing an `.audit/` report.
3. **Evaluate semantic conformance across seven rubric dimensions.** Inspect every file
   in scope against the sibling style guides:
   - **Catchall trigger risk and ~2% global discovery budget (`chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`, `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`):**
     Verify `description` stays concise (aiming for ~150–350 chars, well inside 1,024),
     uses third-person dispatch wording ("Use when..."), front-loads the concrete
     action and deliverable, includes explicit negative boundaries ("Do not use
     for..."), and avoids broad catchall phrasing that hijacks unrelated chats or
     crowds sibling skills in the ~2% global catalog.
   - **`agents/openai.yaml` and `policy.allow_implicit_invocation` appropriateness (`chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`):**
     Confirm `interface` metadata (`display_name`, `short_description`,
     `default_prompt`) matches `SKILL.md`, `dependencies.tools` declares only minimal
     MCP tools with narrow descriptions, and `policy.allow_implicit_invocation: false`
     is set whenever strict house templates, specialized transforms, or common everyday
     phrasing risk accidental implicit activation.
   - **Hidden personal or project coupling — portability check (`chatgpt-skill-style-guide -> reference/security-and-portability.md`):**
     Flag personal facts, private names, household or team specifics, account
     identifiers, local host paths (`/Users/...`, `/home/...`, `C:\...`), hardcoded
     project preferences, or workspace assumptions that prevent clean reuse across
     arbitrary chats and ChatGPT Projects.
   - **Progressive-disclosure balance (`chatgpt-skill-style-guide -> reference/bundle-and-frontmatter.md`, `chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`):**
     Verify `SKILL.md` stays lean (at or below 500 lines) with core workflow rules,
     stopping conditions, output contract, and exact script invocations on the main
     path, while conditional branches, long schemas, catalogs, and extended examples
     move one hop away into `references/` or `assets/` with explicit load conditions
     and zero multi-sentence duplication between `SKILL.md` and `references/`.
   - **Container realism and Python-only CLI/exit-code contract quality (`chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`):**
     For bundled `scripts/*.py` (and cases where brittle deterministic math, parsing,
     or validation should be offloaded to Python), verify strict Python-only
     stdlib-first design without runtime `pip install`, unguarded third-party imports,
     persistent cross-session state, or hardcoded host paths; check `argparse` +
     `--help`, flushed deterministic `stdout`, actionable `Error: ` `stderr`, strict
     exit codes (`0` success, `1` runtime/validation failure, `2` CLI error),
     `Path.resolve()` + `is_relative_to()` path containment, exact
     `python3 scripts/<tool>.py` commands and `stderr` recovery in `SKILL.md`, and
     matching external unit and malformed-input CLI tests under `tests/skills/<name>/`.
   - **OpenAI automated security-scanner traps (`chatgpt-skill-style-guide -> reference/security-and-portability.md`, `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`):**
     Check beyond static `SKILL-SEC-001` matches for prompt-injection exposure lacking
     `<untrusted_content>` delimiters and inert-data directives, uncontextualized
     security or offensive terminology missing explicit authorized defensive framing,
     over-permissioned MCP or write/admin tool access lacking confirmation stops,
     secret passing via CLI flags or examples, and outbound exfiltration patterns.
   - **Model-agnostic prompt craft (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`, `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`):**
     Flag legacy reasoning or verification scaffolds, missing autonomy or
     stopping-condition steering, excessive rule density (`P_all ~ p^n`), internal rule
     contradictions or unranked priority collisions, baseline-intelligence lectures,
     stacked Pink Elephant behavioral prohibitions (distinct from hard safety stops and
     sibling negative redirects), decorative personas, and anti-sycophancy gaps.
4. **Separate findings, rank by severity, and compute disposition.** Keep deterministic
   validator output in its own section separate from semantic findings. Rank every
   finding by severity (`Critical`, `Major`, `Minor`, `Note`) with file path, line
   number or range, violated rule or criterion, observed evidence, and a concrete
   bounded fix:
   - **`Critical`:** Error-level `SKILL-*` violation, active security-scanner trap
     (hardcoded secret, shell execution, outbound network/exfiltration, or unisolated
     untrusted input on an injection-prone workflow), or broken `SKILL.md` / script
     runtime contract.
   - **`Major`:** High catchall cross-chat hijacking risk or missing
     `allow_implicit_invocation: false` on a high-overlap or template skill, hidden
     personal or project coupling breaking portability, missing path containment or
     broken exit-code/CLI contract in `scripts/*.py`, missing external tests under
     `tests/skills/<name>/` for bundled scripts, over-permissioned MCP dependency
     lacking a confirmation gate, or internal rule contradiction.
   - **`Minor`:** Warning-level `SKILL-SIZE-001` or `SKILL-SEC-001` findings,
     oversized `SKILL.md` needing a `references/` split, duplicated prose across
     `SKILL.md` and `references/`, stacked behavioral prohibitions, or
     baseline-intelligence bloat.
   - **`Note`:** Non-blocking hygiene observation, discovery-budget headroom
     recommendation, or coverage limit disclosure.
   - **Overall disposition (completed runs only):**
     - **`FAIL`:** Completed validator run exited `1` (any error-level `SKILL-*`
       diagnostic, or any warning under `--strict`), or any `Critical` semantic finding.
     - **`PASS WITH FINDINGS`:** Completed validator run exited `0` with zero `Critical`
       findings and one or more `Major`, `Minor`, or `Note` findings (or non-strict
       warnings).
     - **`PASS`:** Completed validator run exited `0` with zero diagnostics and zero
       semantic findings across all audited files.
5. **Publish the audit report without overwriting prior reports.** Create
   repository-root `.audit/` if absent and write one new file at
   `.audit/<epoch-ms>-<skill>-review.md` (use the target directory name for `<skill>`,
   or `all-skills` when auditing `skills/`). Verify the destination path does not
   already exist before writing; if it collides, generate a fresh millisecond timestamp.
6. **Confirm read-only integrity.** Re-run `git status --short -- skills/ tests/skills/`
   and confirm the output matches the Step 1 pre-audit baseline (zero reviewer-created,
   modified, renamed, or deleted files under `skills/` or `tests/skills/`).

## Gotchas

- **Multi-skill reviews (`skills/`):** Audit each skill bundle independently and also
  compare sibling `description` fields for cross-skill trigger collisions in the ~2%
  global catalog; report per-skill status in the summary.
- **External tests vs. bundle isolation:** Inspect `tests/skills/<name>/` read-only to
  verify unit and malformed-input CLI coverage when `scripts/*.py` exist, while
  flagging any test files placed inside `skills/<name>/` as `SKILL-SCRIPT-001` errors.
- **No silent remediation:** Record exact bounded fixes in the `.audit/` report for
  follow-up by `chatgpt-skill-writer` (Markdown, metadata, references, assets) or
  `chatgpt-skill-script-writer` (Python scripts and external tests); leave `skills/`
  and `tests/skills/` untouched.

## Self-Validation

- `git status --short -- skills/ tests/skills/` matches the Step 1 pre-audit baseline.
- Invalid targets or validator execution failures (`exit 2`, missing `uv`, unparseable
  JSON) returned `BLOCKED: <reason>` immediately without writing an `.audit/` file.
- For completed audits: `uv run --project scripts/chatgpt-lint chatgpt-skill-check --json <target>`
  ran first with command, exit code, and JSON results recorded; deterministic `SKILL-*`
  diagnostics and semantic findings across all seven dimensions appear in separate
  severity-ordered sections; disposition (`PASS`, `PASS WITH FINDINGS`, or `FAIL`)
  matches the highest verified severity and validator outcome; and the report was
  written to a brand-new `.audit/<epoch-ms>-<skill>-review.md` file without overwriting
  any existing report.

## Expected Output

For blocked runs, return `BLOCKED: <reason>` with the exact command and stderr (without
writing `.audit/`). For completed audits, return the relative path to
`.audit/<epoch-ms>-<skill>-review.md`, the overall disposition (`PASS`,
`PASS WITH FINDINGS`, or `FAIL`), exact `chatgpt-skill-check` command and exit code,
finding counts by severity (`Critical`, `Major`, `Minor`, `Note`), and confirmation
that `git status --short -- skills/ tests/skills/` matched the Step 1 baseline.
Structure the `.audit/` report with:

- **Metadata And Scope:** Target path, audited skills and files (including checked
  `tests/skills/<name>/` paths when applicable), timestamp, and flags.
- **Overall Disposition And Summary:** Disposition, deterministic error/warning counts,
  and semantic counts by severity.
- **Deterministic Validator Findings:** Exact `chatgpt-skill-check --json` command,
  exit code, `summary` counts, and sorted `SKILL-*` diagnostics.
- **Semantic Review Findings:** Severity-ordered findings across all seven rubric
  dimensions with path, line range, criterion, evidence, and bounded fix.
- **Coverage Limits And Read-Only Verification:** Any unchecked areas plus confirmation
  that `git status --short -- skills/ tests/skills/` matched the Step 1 baseline.
