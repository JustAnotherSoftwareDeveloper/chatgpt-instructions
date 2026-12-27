---
name: chatgpt-project-planning
description: "Use as a passive planning router for ChatGPT Projects under projects/<project>/: maps greenfield scaffolds, monolith compression, flat-file workflows, workspace tools, patching, audits, and @skill handoffs to slice order, contracts, Family 1 owners, and passive style guides."
selection:
  role: reference
  tags:
    actions: [plan ChatGPT Project, route ChatGPT Project workflow, slice project tasks]
    inputs: [ChatGPT Project request, project architecture goal]
    outputs: [ChatGPT Project workflow route, slice plan, Family 1 skill assignments]
    topics: [ChatGPT Projects planning, MAIN.md routing, flat project files, monolith compression, workspace tools]
    environments: [ChatGPT Projects, projects directory]
    constraints: [passive planning reference, no side effects, flat-file layout]
  use_when:
    - planning, slicing, or architecting ChatGPT Project work under projects/<project>/
  not_for:
    - Global ChatGPT Skills under skills/ (use chatgpt-skill-planning)
    - OpenCode or coding-agent skills under .agents/skills/ (use skill-architect)
    - editing ChatGPT Project files directly (use chatgpt-project-writer)
    - running read-only ChatGPT Project audits (use chatgpt-project-reviewer)
  supports: [breakdown-tasks, plan-writer, proposal]
class: planning
---

# ChatGPT Projects Planning Router

Passive planning router for slicing and architecting ChatGPT Projects stored under
`projects/<project>/`. Pair this router with `task-contract` for generic vertical
slicing and cross-task handoffs, and with `planning-pipeline-architecture` for upstream
stage selection.

## Three-World Boundaries

Keep repository zones strictly separated when planning work:

- **`projects/<project>/` (ChatGPT Projects — owned here):** Flat workspace containers
  combining always-on `MAIN.md` Project Instructions with flat `.md` Project Sources
  loaded via `/mnt/data/<file>.md` or File Search.
- **`skills/<name>/` (Global ChatGPT Skills — route to `chatgpt-skill-planning`):**
  Portable `agentskills.io` skill bundles with `SKILL.md`, optional `agents/openai.yaml`,
  `references/`, Python-only `scripts/`, and `assets/`.
- **`.agents/skills/<name>/` (OpenCode And Antigravity Coding-Agent Skills — route to
  `skill-architect`):** Coding-agent skills governed by the five-class skill contract.

## Family 1 Ownership Map

Assign every ChatGPT Project slice to **1 operation (`chatgpt-project-writer` or
`chatgpt-project-reviewer`) plus 1–2 passive documentation guides
(`chatgpt-project-style-guide` and/or `chatgpt-prompt-style-guide`)**, staying inside
`task-contract`'s 0–3 documentation budget:

- **`chatgpt-project-writer` (`operation`):** Sole write owner for `projects/<project>/`
  — handles greenfield scaffolds, monolith compression, adding/splitting/merging flat
  `.md` files, composable domain guides, workspace-tool and memory orchestration,
  failure-driven patching, and project-side `@skill` handoffs.
- **`chatgpt-project-reviewer` (`operation`, read-only):** Hybrid gate-plus-judgment
  auditor for `projects/<project>/` — runs `chatgpt-project-check --json` first, checks
  Instruction Hierarchy, pairwise cross-file contradictions, chunk boundaries, memory
  isolation, and prompt craft, and publishes findings to
  `.audit/<epoch-ms>-<project>-review.md` without modifying `projects/`.
- **`chatgpt-project-style-guide` (`documentation`):** ChatGPT Projects surface rules —
  `MAIN.md` character budgets and Developer-tier Instruction Hierarchy
  (`chatgpt-project-style-guide -> reference/main-and-hierarchy.md`), flat-file
  archetypes, plan caps, and chunking
  (`chatgpt-project-style-guide -> reference/flat-files-and-chunking.md`), plus
  workspace tools, monolith compression, and `@skill` layering
  (`chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`).
- **`chatgpt-prompt-style-guide` (`documentation`):** Shared model-agnostic instruction
  craft — outcome-led framing, autonomy steering, and rule-density compression
  (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`) plus
  zero-contradiction law, positive behavioral replacements, and crisp triggers
  (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`).
- **`chatgpt-project-check` (deterministic validator CLI):** Read-only Python validator
  under `scripts/chatgpt-lint` invoked via
  `uv run --project scripts/chatgpt-lint chatgpt-project-check projects/<project>`
  enforcing flat layout (`PROJ-LAYOUT-001`), 1:1 `MAIN.md` routing parity
  (`PROJ-ROUTE-001`), sibling reference closure (`PROJ-REF-001`), template and
  `{{slot}}` balance (`PROJ-TPL-001`), character and plan file budgets
  (`PROJ-BUDGET-001`), chunk-boundary safety (`PROJ-CHUNK-001`), and
  duplication/negation advisories (`PROJ-CRAFT-001`).

## Quick Workflow Routing

Route each ChatGPT Project workflow to one Family 1 operation and 1–2 passive guides:

- **Greenfield project scaffold:** `chatgpt-project-writer` +
  `chatgpt-project-style-guide` + `chatgpt-prompt-style-guide`
- **Brownfield monolith compression:** `chatgpt-project-writer` +
  `chatgpt-project-style-guide` + `chatgpt-prompt-style-guide`
- **Adding, splitting, or merging flat project files:** `chatgpt-project-writer` +
  `chatgpt-project-style-guide` + `chatgpt-prompt-style-guide`
- **Composable domain guides:** `chatgpt-project-writer` +
  `chatgpt-project-style-guide` (add `chatgpt-prompt-style-guide` when tightening
  criteria density or trigger prose)
- **Connectors/MCP, Canvas, Deep Research, Web Search, and Memory orchestration:**
  `chatgpt-project-writer` + `chatgpt-project-style-guide` +
  `chatgpt-prompt-style-guide`
- **Failure-driven patching:** `chatgpt-project-writer` + `chatgpt-prompt-style-guide`
  (add `chatgpt-project-style-guide` when changing `MAIN.md` hierarchy, routing,
  modifiers, or chunk boundaries)
- **Read-only project review (`.audit/`):** `chatgpt-project-reviewer` +
  `chatgpt-project-style-guide` + `chatgpt-prompt-style-guide`
- **Layering a Global ChatGPT Skill via `@skill`:** Two-step cross-domain handoff —
  Slice 1 routed to `chatgpt-skill-planning` under `skills/<name>/`, then Slice 2 via
  `chatgpt-project-writer` + `chatgpt-project-style-guide` +
  `chatgpt-prompt-style-guide` under `projects/<project>/`

## Planning Invariants

- **Brownfield precedence:** Preserve an existing project's verified domain baselines,
  safety gates, numbered precedence stack, and filename conventions unless an explicit
  scope change overrides them.
- **Flat-file structural envelope:** Keep every `.md` file directly inside
  `projects/<project>/`, hold `MAIN.md` within the 8,000-character operational ceiling
  (targeting 4,500–6,500 characters for headroom), preserve exact 1:1 `/mnt/data/`
  routing parity, and stay at or below 80% of the target plan file cap (`5` Free, `25`
  Plus default, `40` Pro).
- **Single-home workflow ownership:** Maintain each repeatable workflow in one place —
  flat inside `projects/<project>/` when coupled to project state, or under repo-root
  `skills/<name>/` when portable across projects.
- **Mandatory deterministic close-out:** Close every write slice with
  `uv run --project scripts/chatgpt-lint chatgpt-project-check projects/<project>`
  exiting `0`; run the same check with `--json` at the start of every review slice and
  leave `projects/` unchanged.

## Reference Files

- [Workflow Routes](reference/workflow-routes.md) — Slice order, per-slice skill
  assignments, pinned contracts, and `chatgpt-project-check` gates for all eight
  ChatGPT Project workflows.
