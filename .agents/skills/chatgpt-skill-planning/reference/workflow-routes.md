# Global ChatGPT Skill Workflow Routes

Concrete slice blueprints, pinned contracts, skill assignments, and verification gates
for Global ChatGPT Skill workflows under repo-root `skills/<name>/` and external unit
tests under `tests/skills/<name>/`. Pair these routes with `task-contract` for generic
slicing and handoff structure. Every Family 2 slice assigns strictly **1 operation
(`chatgpt-skill-writer`, `chatgpt-skill-script-writer`, or `chatgpt-skill-reviewer`)
plus 1–3 passive documentation guides**.

## New Global Skill Scaffold

Use when creating a new Global ChatGPT Skill bundle (`SKILL.md` plus optional
`agents/openai.yaml`) from scratch under `skills/<name>/`. If the new skill also bundles
deterministic Python helpers, insert the two-step Python Script Offloading slices below
instead of combining script creation and `SKILL.md` authoring into one slice.

- **Slice order:** Single cohesive slice for a prose-and-metadata bundle (add a second
  slice for optional `references/` or `assets/` only when initial supporting material
  exceeds ~3 files).
- **Operation:** `chatgpt-skill-writer`
- **Passive guides (2):** `chatgpt-skill-style-guide`, `chatgpt-prompt-style-guide`
- **Pinned contracts:**
  - Canonical directory `skills/<name>/` with matching lowercase hyphenated YAML `name`
    (`<= 64` chars), third-person non-catchall `description` (`<= 1,024` chars; target
    150–350 chars to protect the ~2% global discovery catalog budget), optional
    `compatibility` (`<= 500` chars), flat string-to-string `metadata`, and zero
    OpenCode `selection:` or `class:` keys
    (`chatgpt-skill-style-guide -> reference/bundle-and-frontmatter.md`).
  - Outcome-led `SKILL.md` body at or below 500 lines with clear stopping conditions,
    output contract, and positive behavioral framing
    (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`,
    `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`).
  - Optional `agents/openai.yaml` when custom UI labels, explicit-only `@<name>`
    gating, or MCP declarations are required
    (`chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`).
  - Project-agnostic portability with zero personal inventory, host paths, or hardcoded
    project baselines (`chatgpt-skill-style-guide -> reference/security-and-portability.md`).
- **Verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` exits `0`.

## Progressive-Disclosure Splits

Use when moving conditional branches, long schemas, reference catalogs, templates, or
extended examples out of `SKILL.md` into `references/` and `assets/` so Stage 2
activation stays lean.

- **Slice order:** Single cohesive vertical slice updating `SKILL.md` and the extracted
  `references/` and `assets/` files together so links never break mid-flight.
- **Operation:** `chatgpt-skill-writer`
- **Passive guides (2):** `chatgpt-skill-style-guide`, `chatgpt-prompt-style-guide`
- **Pinned contracts:**
  - Keep common-path scope, mandatory rules, stopping conditions, output shape, and
    script invocation commands in `SKILL.md` (`<= 500` lines); move optional depth to
    one-hop `references/<topic>.md` and static files to `assets/`
    (`chatgpt-skill-style-guide -> reference/bundle-and-frontmatter.md`).
  - State each binding requirement once in its owning file with zero duplicated rule
    blocks between `SKILL.md` and `references/`
    (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`).
  - Use clean skill-root-anchored relative paths (`references/<file>.md`,
    `assets/<file>`) paired with an explicit load condition beside each link, zero `..`
    traversal, and zero escaping symlinks (`SKILL-LINK-001`).
- **Verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` exits `0`.

## OpenAI Sidecar Setup

Use when adding or updating `skills/<name>/agents/openai.yaml` to configure ChatGPT UI
presentation, native opt-in invocation gating, or MCP tool dependencies while keeping
`SKILL.md` portable across `agentskills.io` runtimes.

- **Slice order:** Single cohesive slice modifying `skills/<name>/agents/openai.yaml`
  (plus matching relative icon files under `assets/` and trigger wording in `SKILL.md`
  when aligned together).
- **Operation:** `chatgpt-skill-writer`
- **Passive guides (1–2):** `chatgpt-skill-style-guide` (add
  `chatgpt-prompt-style-guide` when refining `default_prompt` or `SKILL.md` trigger
  boundaries).
- **Pinned contracts:**
  - `interface` schema: required `display_name` whenever `interface` is present,
    recommended `short_description` strictly 25–64 characters, existing relative
    `./assets/` paths for `icon_small` and `icon_large`, optional hex `brand_color`,
    and optional explicit `@<skill-name>` `default_prompt`
    (`chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`).
  - `policy.allow_implicit_invocation` boolean (`false` whenever a skill enforces a
    strict template, performs a specialized transform, or overlaps everyday phrasing).
  - `dependencies.tools` listing only minimal least-privilege MCP servers (`type`,
    `value`, narrow `description`, `transport`, and `url` when applicable), with
    explicit confirmation stops in `SKILL.md` for any state-changing external call
    (`chatgpt-skill-style-guide -> reference/security-and-portability.md`).
- **Verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` exits `0` (verifying `SKILL-YAML-001` and `SKILL-LINK-001`).

## Python Script Offloading With Mandatory Two-Step Slicing

Use whenever deterministic math, parsing, format validation, or repeatable transforms
belong in Python-only bundled helpers under `skills/<name>/scripts/*.py`. Always split
into two sequential slices so Python implementation/testing and `SKILL.md` wiring stay
within separate owners and inside the 3-doc worker budget.

1. **Slice 1 — Python Script Implementation And External Unit Tests:**
   - **Operation:** `chatgpt-skill-script-writer`
   - **Passive guides (2–3):** `chatgpt-skill-script-style-guide`, `python-style-guide`
     (optionally add `python-testing-guide` when designing complex CLI or fixture tests,
     staying `<= 3` docs)
   - **Scope:** Author Python 3.11+ stdlib-first script(s) under
     `skills/<name>/scripts/<tool>.py` and external unit plus CLI smoke tests under
     `tests/skills/<name>/test_<tool>.py` per
     `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`. Wrap any
     preinstalled Linux binary through `subprocess.run([...], check=True)` with
     `shell=False`. Keep zero test files inside `skills/<name>/`.
   - **Slice 1 handoff contract passed into Slice 2:** Exact script filename(s),
     `python3 scripts/<tool>.py ...` CLI flags and defaults, deterministic `stdout`
     schema, `Error: ...` `stderr` failure contract, exit codes (`0`, `1`, `2`), and
     any documented non-stdlib prerequisite.
   - **Slice 1 verification gate:** Run repo-managed quality and test gates from repo
     root: `uv run --project scripts/chatgpt-lint ruff format --config scripts/chatgpt-lint/ruff.toml --check skills/<name>/scripts tests/skills/<name>`,
     `uv run --project scripts/chatgpt-lint ruff check --config scripts/chatgpt-lint/ruff.toml skills/<name>/scripts tests/skills/<name>`,
     `uv run --project scripts/chatgpt-lint pyright skills/<name>/scripts tests/skills/<name>`,
     and `uv run --project scripts/chatgpt-lint pytest tests/skills/<name> -q`
     (including path-traversal and malformed-input CLI smoke tests asserting `Error:`
     on `stderr` and non-zero exit), plus
     `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` when
     `skills/<name>/SKILL.md` already exists.
2. **Slice 2 — `SKILL.md` Invocation Wiring And Error Recovery:**
   - **Operation:** `chatgpt-skill-writer`
   - **Passive guides (2):** `chatgpt-skill-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Wire the exact `python3 scripts/<tool>.py ...` command invocation,
     expected `stdout` handling, and `stderr` / non-zero exit self-correction rules
     into `skills/<name>/SKILL.md` (and `references/` if extended schema notes apply)
     without editing `.py` files under `scripts/`.
   - **Slice 2 verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` exits `0` (verifying `SKILL-LINK-001`, `SKILL-SCRIPT-001`, and `SKILL-SEC-001`).

- **Pinned contracts (across both slices):** Python-only `.py` files under
  `skills/<name>/scripts/` (`SKILL-SCRIPT-001`), ephemeral network-isolated `/workspace`
  assumptions, strict `Path.resolve()` + `is_relative_to()` path containment, zero
  secrets in CLI args or examples, zero outbound network imports or shell execution
  wrappers (`SKILL-SEC-001`), and tests strictly under `tests/skills/<name>/`.

## Security-Scanner Hardening

Use when remediating or proactively hardening a Global ChatGPT Skill against OpenAI
automated security-scanner triggers (*Needs Review* / *Blocked*) and local
`SKILL-SEC-001` checks (`chatgpt-skill-style-guide -> reference/security-and-portability.md`).
If only prose or `agents/openai.yaml` needs changes, run Slice 1 alone; if bundled
scripts also need code fixes, split script remediation into Slice 2.

1. **Slice 1 — Prose, Input Isolation, And MCP Hardening:**
   - **Operation:** `chatgpt-skill-writer`
   - **Passive guides (2):** `chatgpt-skill-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Wrap external or third-party inputs in `<untrusted_content>` XML
     delimiters treated strictly as inert data, tighten `agents/openai.yaml`
     `dependencies.tools` to least-privilege read-only scopes (with explicit
     confirmation stops for any state-changing tool call), state authorized defensive
     intent plainly for security or audit skills, and remove credential literals or
     outbound URL context-forwarding patterns from `SKILL.md`, `references/`, and
     `assets/`.
2. **Slice 2 — Bundled Script Security Remediation (only when `scripts/*.py` changes):**
   - **Operation:** `chatgpt-skill-script-writer`
   - **Passive guides (2–3):** `chatgpt-skill-script-style-guide`, `python-style-guide`
     (optionally add `python-testing-guide`, staying `<= 3` docs)
   - **Scope:** Remove outbound network clients, shell wrappers (`os.system`,
     `shell=True`), dynamic execution calls, or secret CLI parameters from
     `skills/<name>/scripts/*.py`, enforce workspace path containment, and add
     regression tests under `tests/skills/<name>/`
     (`chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`).

- **Pinned contracts:** Single clear `<untrusted_content>` isolation rule at the
  input-handling step, explicit least-privilege MCP scope, zero secret literals or
  outbound exfiltration patterns, and regression tests for any script change.
- **Verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` exits `0` (plus `uv run --project scripts/chatgpt-lint` `ruff format --config scripts/chatgpt-lint/ruff.toml --check`, `ruff check --config scripts/chatgpt-lint/ruff.toml`, `pyright`, and `pytest tests/skills/<name> -q` when Slice 2 runs).

## Refactoring Or Trimming An Oversized Global Skill

Use when a Global ChatGPT Skill exceeds the 500-line `SKILL-SIZE-001` threshold,
accumulates conflicting or duplicated rules, or misfires across unrelated chats.

- **Slice order:** Single cohesive slice for prose, frontmatter, and `references/`
  reorganization (insert a separate `chatgpt-skill-script-writer` slice first if
  deterministic logic is also being offloaded into `scripts/*.py`).
- **Operation:** `chatgpt-skill-writer`
- **Passive guides (2):** `chatgpt-skill-style-guide`, `chatgpt-prompt-style-guide`
- **Pinned contracts:**
  - Record an explicit behavior-preservation checklist before editing (required output
    contract, stopping conditions, `<untrusted_content>` guards, script invocations,
    and MCP confirmation gates).
  - Bring `SKILL.md` comfortably under 500 lines (`SKILL-SIZE-001`), tighten
    `description` into non-catchall third-person dispatch language with negative
    boundaries (`chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`),
    and set `policy.allow_implicit_invocation: false` if cross-chat misfires
    persisted.
  - Cut baseline-intelligence lectures, merge or delete superseded rules for net-lower
    rule density (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`),
    replace stacked behavioral prohibitions with concrete positive directives
    (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`), and
    increment quoted `metadata.version` when present.
- **Verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` exits `0`.

## Read-Only Global Skill Review

Use when performing an independent conformance, portability, security, and prompt-craft
audit of one Global Skill or all skills under repo-root `skills/`, publishing findings
under `.audit/`.

- **Slice order:** Single strictly read-only audit slice.
- **Operation:** `chatgpt-skill-reviewer`
- **Passive guides (2–3):** `chatgpt-skill-style-guide`, `chatgpt-prompt-style-guide`
  (add `chatgpt-skill-script-style-guide` as the 3rd doc when `skills/<name>/scripts/`
  is present, staying `<= 3` docs).
- **Pinned contracts:**
  - Zero edits inside `skills/<name>/` or `tests/skills/<name>/`; write output only to
    `.audit/<epoch-ms>-<skill>-review.md`.
  - Run the deterministic validator first in JSON mode and treat any validator error or
    execution failure as an audit blocker rather than issuing a clean pass.
  - Inspect cross-chat catchall trigger risk, `allow_implicit_invocation` posture,
    hidden personal or project coupling, Stage 1–3 progressive-disclosure balance,
    bundled script container realism and external test coverage, security-scanner traps,
    and model-agnostic prompt craft.
  - Emit severity-ordered findings (`Critical`, `Major`, `Minor`, `Note`) and an
    explicit `PASS`, `PASS WITH FINDINGS`, or `FAIL` disposition.
- **Verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check --json skills/<name>` (exits `0` on valid bundles; failures reported as blockers) and confirmed clean working tree under `skills/` and `tests/skills/`.

## Cross-Domain Extraction From A ChatGPT Project

Use when promoting a repeatable workflow out of `projects/<project>/` into a reusable,
project-agnostic Global ChatGPT Skill under `skills/<name>/` and handing project-side
cleanup back to `chatgpt-project-planning`.

1. **Slice 1 — Portable Global ChatGPT Skill (`skills/<name>/`, Family 2):**
   - **Operation:** `chatgpt-skill-writer`
   - **Passive guides (2):** `chatgpt-skill-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Author the extracted portable workflow under `skills/<name>/`
     (`SKILL.md`, optional `agents/openai.yaml`, `references/`, `assets/`), stripping
     every project-local baseline, personal preference, and `/mnt/data/` assumption
     (`chatgpt-skill-style-guide -> reference/security-and-portability.md`). If the
     extracted workflow also needs deterministic Python helpers, precede or pair this
     with the two-step Python Script Offloading slices above.
   - **Handoff contract passed into Slice 2:** Canonical `@<name>` identifier,
     `allow_implicit_invocation` setting, runtime input/output contract, and explicit
     list of project-local invariants that remain owned by `projects/<project>/MAIN.md`.
   - **Slice 1 verification gate:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` exits `0`.
2. **Slice 2 — Project-Side `@skill` Integration And Cleanup (`projects/<project>/`, Peer Domain):**
   - **Planning handoff:** Route Slice 2 through `chatgpt-project-planning` so Family 1
     (`chatgpt-project-writer` + `chatgpt-project-style-guide` +
     `chatgpt-prompt-style-guide`) documents the `@<name>` layering posture in
     `projects/<project>/MAIN.md`, retires any superseded flat `.md` file so the
     workflow has one home, and passes `chatgpt-project-check projects/<project>`.

- **Pinned contracts (Slice 1):** Complete removal of project-specific baselines and
  personal data from `skills/<name>/`, non-catchall global trigger wording, single-home
  workflow ownership across `skills/` and `projects/`, and verified `SKILL-FM-001`,
  `SKILL-YAML-001`, `SKILL-LINK-001`, `SKILL-SCRIPT-001`, and `SKILL-SEC-001` compliance.
