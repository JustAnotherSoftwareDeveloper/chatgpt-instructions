---
name: chatgpt-skill-planning
description: "Use as a passive planning router for Global ChatGPT Skills under repo-root skills/<name>/ and external tests under tests/skills/<name>/: maps scaffolds, progressive-disclosure splits, agents/openai.yaml setup, two-step Python script offloading, security hardening, trimming, audits, and project extraction handoffs to slice order, contracts, Family 2 owners, and passive style guides."
selection:
  role: reference
  tags:
    actions: [plan Global ChatGPT Skill, route Global ChatGPT Skill workflow, slice skill tasks]
    inputs: [Global ChatGPT Skill request, skill architecture goal]
    outputs: [Global ChatGPT Skill workflow route, slice plan, Family 2 skill assignments]
    topics: [Global ChatGPT Skills planning, agentskills.io bundles, openai.yaml sidecar, Python-only skill scripts, security-scanner hardening]
    environments: [Global ChatGPT Skills, skills directory, tests/skills directory]
    constraints: [passive planning reference, no side effects, Python-only bundled scripts]
  use_when:
    - planning or slicing Global ChatGPT Skill work under repo-root skills/<name>/ and tests/skills/<name>/
  not_for:
    - ChatGPT Projects under projects/ (use chatgpt-project-planning)
    - OpenCode or coding-agent skills under .agents/skills/ (use skill-architect)
    - editing Global ChatGPT Skill files or scripts directly (use chatgpt-skill-writer or chatgpt-skill-script-writer)
    - running read-only Global ChatGPT Skill audits (use chatgpt-skill-reviewer)
  supports: [breakdown-tasks, plan-writer, proposal]
class: planning
---

# Global ChatGPT Skills Planning Router

Passive planning router for slicing and architecting Global ChatGPT Skills stored under
repo-root `skills/<name>/` and their external unit tests under `tests/skills/<name>/`.
Pair this router with `task-contract` for generic vertical slicing and cross-task
handoffs, and with `planning-pipeline-architecture` for upstream stage selection.

## Three-World Boundaries

Keep repository zones strictly separated when planning work:

- **`skills/<name>/` and `tests/skills/<name>/` (Global ChatGPT Skills — owned here):**
  Portable `agentskills.io` skill bundles with `SKILL.md`, optional
  `agents/openai.yaml`, `references/`, Python-only `scripts/*.py`, and `assets/`, with
  unit tests isolated outside the bundle under `tests/skills/<name>/`.
- **`projects/<project>/` (ChatGPT Projects — route to `chatgpt-project-planning`):**
  Flat workspace containers combining always-on `MAIN.md` Project Instructions with
  flat `.md` Project Sources.
- **`.agents/skills/<name>/` (OpenCode And Antigravity Coding-Agent Skills — route to
  `skill-architect`):** Coding-agent skills governed by the five-class skill contract.

## Family 2 Ownership Map

Assign every Global ChatGPT Skill slice to **1 operation (`chatgpt-skill-writer`,
`chatgpt-skill-script-writer`, or `chatgpt-skill-reviewer`) plus 1–3 passive
documentation guides**, staying within `task-contract`'s 0–3 documentation budget:

- **`chatgpt-skill-writer` (`operation`):** Sole write owner for Markdown, metadata,
  and static bundle files under repo-root `skills/<name>/` (`SKILL.md`,
  `agents/openai.yaml`, `references/`, `assets/`). Wires `python3 scripts/<name>.py`
  invocation commands and `stderr` error recovery in `SKILL.md`, and leaves `.py`
  script files exclusively to `chatgpt-skill-script-writer`.
- **`chatgpt-skill-script-writer` (`operation`):** Sole write owner for **Python-only**
  bundled scripts under `skills/<name>/scripts/*.py` and external unit tests under
  `tests/skills/<name>/`. Leaves `SKILL.md` and `agents/openai.yaml` to
  `chatgpt-skill-writer`, repository validators under `scripts/chatgpt-lint/` to
  `enterprise-python-writer`, and OpenCode helper scripts under
  `~/.config/opencode/scripts/` to `skill-script-python-writer`.
- **`chatgpt-skill-reviewer` (`operation`, read-only):** Hybrid gate-plus-judgment
  auditor for `skills/<name>/` — runs `chatgpt-skill-check --json` first, checks
  catchall trigger risk, `allow_implicit_invocation`, portability, progressive
  disclosure, script container realism, security-scanner traps, and prompt craft, and
  publishes findings to `.audit/<epoch-ms>-<skill>-review.md` without modifying
  `skills/` or `tests/skills/`.
- **`chatgpt-skill-style-guide` (`documentation`):** Global ChatGPT Skill bundle and
  metadata rules — `agentskills.io` layout, frontmatter bounds, <= 500-line target, and
  path closure (`chatgpt-skill-style-guide -> reference/bundle-and-frontmatter.md`),
  `agents/openai.yaml`, three-stage progressive disclosure, and global trigger
  precision (`chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`),
  plus portability and security-scanner hygiene
  (`chatgpt-skill-style-guide -> reference/security-and-portability.md`).
- **`chatgpt-skill-script-style-guide` (`documentation`):** Python-only skill script
  contract — offloading criteria, stdlib-first `/workspace` container assumptions,
  `argparse` CLI and exit codes, `SKILL-SEC-001` / `SKILL-SCRIPT-001` hygiene, and
  external `tests/skills/<name>/` layout
  (`chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`). Pair with
  global `python-style-guide` and `python-testing-guide` for general Python and pytest
  craft.
- **`chatgpt-prompt-style-guide` (`documentation`):** Shared model-agnostic instruction
  craft — outcome-led framing, autonomy steering, and rule-density compression
  (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`) plus
  zero-contradiction law, positive behavioral replacements, and crisp triggers
  (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`).
- **`chatgpt-skill-check` (deterministic validator CLI):** Read-only Python validator
  under `scripts/chatgpt-lint` invoked via
  `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` enforcing
  `agentskills.io` frontmatter (`SKILL-FM-001`), `agents/openai.yaml` schema
  (`SKILL-YAML-001`), internal relative path closure (`SKILL-LINK-001`), Python-only
  script and test-isolation rules (`SKILL-SCRIPT-001`), AST and prose security-scanner
  checks (`SKILL-SEC-001`), and size or trigger advisories (`SKILL-SIZE-001`).

## Quick Workflow Routing

Route each Global ChatGPT Skill workflow to one Family 2 operation and 1–3 passive
guides:

- **New Global Skill scaffold:** `chatgpt-skill-writer` + `chatgpt-skill-style-guide` +
  `chatgpt-prompt-style-guide`
- **Progressive-disclosure splits (`references/` and `assets/`):**
  `chatgpt-skill-writer` + `chatgpt-skill-style-guide` + `chatgpt-prompt-style-guide`
- **`agents/openai.yaml` sidecar setup:** `chatgpt-skill-writer` +
  `chatgpt-skill-style-guide` (add `chatgpt-prompt-style-guide` when tightening
  `default_prompt` or trigger descriptions)
- **Python script offloading (mandatory two-step slicing):**
  - Slice 1 (`skills/<name>/scripts/*.py` + `tests/skills/<name>/`):
    `chatgpt-skill-script-writer` + `chatgpt-skill-script-style-guide` +
    `python-style-guide` (optionally add `python-testing-guide`, staying `<= 3` docs)
  - Slice 2 (`SKILL.md` invocation and `stderr` error recovery):
    `chatgpt-skill-writer` + `chatgpt-skill-style-guide` + `chatgpt-prompt-style-guide`
- **Security-scanner hardening:** `chatgpt-skill-writer` + `chatgpt-skill-style-guide`
  + `chatgpt-prompt-style-guide` (split bundled script hardening into a separate
  `chatgpt-skill-script-writer` slice when `scripts/*.py` also changes)
- **Refactoring or trimming an oversized Global Skill:** `chatgpt-skill-writer` +
  `chatgpt-skill-style-guide` + `chatgpt-prompt-style-guide`
- **Read-only Global Skill review (`.audit/`):** `chatgpt-skill-reviewer` +
  `chatgpt-skill-style-guide` + `chatgpt-prompt-style-guide` (add
  `chatgpt-skill-script-style-guide` as the 3rd doc when `skills/<name>/scripts/` is
  present, staying `<= 3` docs)
- **Cross-domain extraction from `projects/<project>/`:** Two-step cross-domain
  handoff — Slice 1 under `skills/<name>/` via Family 2, then Slice 2 handed off to
  `chatgpt-project-planning` under `projects/<project>/`

## Planning Invariants

- **Strict Python-only script boundary:** Bundled scripts under `skills/<name>/scripts/`
  are strictly Python 3.11+ (`*.py`, stdlib-first) with zero alternative script
  runtimes. Always split script code/tests (`chatgpt-skill-script-writer`) from
  `SKILL.md` invocation prose (`chatgpt-skill-writer`) into two sequential slices so
  each writer owns its boundary cleanly inside the 3-doc budget.
- **External test isolation:** Keep all unit and CLI smoke tests under repo-root
  `tests/skills/<name>/` so zero test files enter `skills/<name>/`.
- **Portable, non-catchall global posture:** Keep every bundle free of project-local
  facts, personal inventory, and OpenCode `selection:`/`class:` keys; set
  `policy.allow_implicit_invocation: false` whenever strict templates or common phrasing
  risk hijacking unrelated chats.
- **Mandatory deterministic close-out:** Close every write slice targeting `skills/<name>/`
  with `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>`
  exiting `0`; run the same check with `--json` at the start of every review slice and
  leave `skills/` and `tests/skills/` unchanged.

## Reference Files

- [Workflow Routes](reference/workflow-routes.md) — Slice order, per-slice skill
  assignments, pinned contracts, and `chatgpt-skill-check` verification gates for all
  eight Global ChatGPT Skill workflows.
