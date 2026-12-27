# ChatGPT Project Workflow Routes

Concrete slice blueprints, pinned contracts, skill assignments, and verification gates
for ChatGPT Project workflows under `projects/<project>/`. Pair these routes with
`task-contract` for generic slicing and handoff structure. Every Family 1 slice assigns
strictly **1 operation (`chatgpt-project-writer` or `chatgpt-project-reviewer`) plus
1–2 passive documentation guides (`chatgpt-project-style-guide` and/or
`chatgpt-prompt-style-guide`)**.

## Default Verification Gate

Unless a route specifies a delta below, close every write slice with:

```sh
uv run --project scripts/chatgpt-lint chatgpt-project-check projects/<project>
```

Require exit `0` across all `PROJ-*` rules (`PROJ-LAYOUT-001`, `PROJ-ROUTE-001`,
`PROJ-REF-001`, `PROJ-TPL-001`, `PROJ-BUDGET-001`, `PROJ-CHUNK-001`, and
`PROJ-CRAFT-001`), passing `--plan <free|plus|pro>`, `--max-main-chars <N>`, or
`--strict` when pinned by the route.

## Greenfield Project Scaffold

Use when creating a new ChatGPT Project workspace from scratch under
`projects/<project>/`. Collapse Slices 1 and 2 into a single slice when the project
launches with 1–3 small flat files.

1. **Slice 1 — `MAIN.md` Foundation, Precedence, And Routing Skeleton:**
   - **Operation:** `chatgpt-project-writer`
   - **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Author `projects/<project>/MAIN.md` without YAML frontmatter, establishing
     the Developer-tier Instruction Hierarchy, numbered precedence stack, verified project
     baselines, conversational-by-default posture, memory-isolation defaults, and flat
     `/mnt/data/<file>.md` routing section
     (`chatgpt-project-style-guide -> reference/main-and-hierarchy.md`).
2. **Slice 2 — Initial Flat Project Files:**
   - **Operation:** `chatgpt-project-writer`
   - **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Author the planned flat `.md` files (Workflow, Supporting, Opt-In
     Modifier, or Composable Domain Guide) with portable YAML frontmatter, compact
     chunk-safe `##` sections, balanced `<output_template>` and `{{slot}}` blocks, and
     synchronized 1:1 `MAIN.md` routing entries
     (`chatgpt-project-style-guide -> reference/flat-files-and-chunking.md`).

- **Pinned contracts:** Target directory `projects/<project>/`, target plan cap on
  project `.md` files excluding `MAIN.md` (`free=5`, `plus=25` default, `pro=40`;
  warning > 80%), `MAIN.md` character envelope (`<= 8,000` chars; target 4,500–6,500),
  initial file roster and archetypes, explicit sibling negative redirects, and
  first-match routing priority when multiple workflows exist.

## Brownfield Monolith Compression

Use when a dense `MAIN.md` or sprawling legacy project needs headroom and lower active
rule count without losing hard-won domain behavior. Combine into one slice when the
project contains four or fewer files.

1. **Slice 1 — Invariant Inventory And Structural Decomposition:**
   - **Operation:** `chatgpt-project-writer`
   - **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Record a complete invariant-preservation checklist before editing (safety
     and read-only gates, numbered precedence stack, verified baselines, opt-in isolation
     and recipient-awareness rules, required output sections, and strict format modes);
     move bulky `<output_template>` blocks, research protocols, and domain checklists out
     of `MAIN.md` into flat `.md` files; remove cross-file duplication
     (`chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`).
2. **Slice 2 — Prose Compression And Invariant Regression Check:**
   - **Operation:** `chatgpt-project-writer`
   - **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Cut baseline-intelligence lectures and restatements
     (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`), replace stacked
     behavioral prohibitions with concrete positive actions while keeping hard safety
     stops and sibling redirects
     (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`), map every
     checklist invariant to its post-compression file, and verify zero pairwise
     contradictions across `MAIN.md` and every legal modifier combination.

- **Pinned contracts:** Written invariant-preservation checklist, post-compression
  `MAIN.md` character target (`<= 7,000` warning threshold; target 4,500–6,500), exact
  file split/merge map, incremented quoted `metadata.version` on edited flat files, and
  1:1 `MAIN.md` routing parity.

## Adding, Splitting, Or Merging Flat Project Files

Use when introducing a new Workflow, Supporting, or Opt-In Modifier file, splitting an
oversized file to prevent chunk splits, or merging thin overlapping files to recover
plan file-cap headroom. Default to one cohesive slice; split into Slice 1 (flat-file
edits) and Slice 2 (`MAIN.md` routing and sibling cross-reference updates) only when
reshaping five or more files at once.

- **Slice order:** Single cohesive vertical slice (or two slices for 5+ reshaped files).
- **Operation:** `chatgpt-project-writer`
- **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
- **Pinned contracts:**
  - Single explicit archetype per file (`Workflow`, `Supporting`, or `Opt-In Modifier`)
    per `chatgpt-project-style-guide -> reference/flat-files-and-chunking.md`.
  - Lowercase hyphenated filename matching YAML `name`, third-person `description` with
    explicit sibling redirects, accurate `compatibility`, and quoted `metadata.version`
    plus `scope`.
  - Self-contained `##` sections sized well under 800 tokens, atomic `<output_template>`
    and `{{slot}}` contracts, and explicit opt-in memory-isolation plus deliverable-only
    boundaries on every Opt-In Modifier.
  - Project `.md` file count excluding `MAIN.md` kept at or below 80% of the target plan
    cap (`free=5`, `plus=25` default, `pro=40`), exact 1:1 `MAIN.md`
    `/mnt/data/<file>.md` routing parity, and zero dangling backticked `<file>.md`
    sibling references.

## Composable Domain Guides

Use when authoring or expanding a multi-domain reference file (such as
`domain-guides.md`) whose `##` sections compose simultaneously for hybrid subjects
without duplicating generic workflow or vetting procedures.

- **Slice order:** Single cohesive slice updating the domain guide file and, when new,
  its Supporting-role entry in `MAIN.md`.
- **Operation:** `chatgpt-project-writer`
- **Passive guides (1–2):** `chatgpt-project-style-guide` (add
  `chatgpt-prompt-style-guide` when compressing dense criteria prose or refining trigger
  boundaries).
- **Pinned contracts:**
  - Flat filename and `MAIN.md` Supporting-role routing entry.
  - Uniform, self-contained `## <Domain>` section structure (assessment criteria,
    authoritative source types, practical tradeoffs, and misleading claims) sized to
    survive mechanical 800-token chunking
    (`chatgpt-project-style-guide -> reference/flat-files-and-chunking.md`).
  - Explicit non-mandatory research-aid posture allowing multiple `##` sections to load
    together while citing sibling workflow or vetting files instead of copying their
    rules.

## Workspace Tools And Memory Orchestration

Use when adding or tightening rules for Connectors/MCP Apps, Canvas, Deep Research, Web
Search, conversational-by-default posture, or Project Memory and working-state hygiene
(`chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`). Omit
Slice 2 when all changes reside in `MAIN.md`.

1. **Slice 1 — `MAIN.md` Tool Boundaries, Confirmation Gates, And Memory Hygiene:**
   - **Operation:** `chatgpt-project-writer`
   - **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Place project-wide read-only or confirmation gates for mutating
     Connectors/MCP Apps, Canvas vs. inline and raw-Markdown override posture,
     conversational-by-default routing between deliverables, project-vs-account Memory
     isolation, recipient awareness, and five-category working-state tracking inside
     `MAIN.md`.
2. **Slice 2 — Task-Specific Tool And Research Protocols:**
   - **Operation:** `chatgpt-project-writer`
   - **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Author connector-first lookup rules, explicit missing-field stop
     conditions, and tiered Deep Research vs. targeted 2–4 source Web Search protocols
     with honest no-browsing disclosure in the owning Supporting or Workflow files.

- **Pinned contracts:** Named Connectors/MCP Apps and exact read-only vs. confirm-before-write
  boundaries, verified-live vs. unverified data labeling, Deep Research vs. targeted
  validation depth tiers, the same opt-in memory-isolation boundary enforced in
  `MAIN.md` (project-wide rule) and each Opt-In Modifier (modifier-specific trigger
  guard) using concise, non-duplicated wording so `PROJ-CRAFT-001` stays clean, and
  measurable stopping conditions
  (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`).

## Failure-Driven Patching

Use when correcting an observed ChatGPT failure — trigger misfire, rule contradiction,
instruction drift, unnecessary approval pause, or format bleed — while preventing rule
creep.

- **Slice order:** Single surgical slice targeting the exact owning file(s).
- **Operation:** `chatgpt-project-writer`
- **Passive guides (1–2):** `chatgpt-prompt-style-guide` (add
  `chatgpt-project-style-guide` whenever the patch moves rules across `MAIN.md` vs. flat
  files, changes routing or modifiers, or touches template/chunk boundaries).
- **Pinned contracts:**
  - Concrete observed failure symptom and root cause (hierarchy misplacement, rule
    conflict, stacked negation, open-ended search, or catchall trigger).
  - Net-neutral or reduced rule count: rewrite, merge, or delete superseded directives
    rather than appending counter-rules
    (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`).
  - Pairwise contradiction check against `MAIN.md` and every compatible modifier
    (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`), plus an
    incremented `metadata.version` on edited flat files.

## Read-Only Project Review

Use when performing an independent conformance and prompt-craft audit of one project or
all projects under `projects/`, publishing findings under `.audit/`.

- **Slice order:** Single strictly read-only audit slice.
- **Operation:** `chatgpt-project-reviewer`
- **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
- **Pinned contracts:**
  - Zero edits inside `projects/<project>/`; write output only to
    `.audit/<epoch-ms>-<project>-review.md`.
  - Run the deterministic validator first in JSON mode; halt with `BLOCKED:` without
    writing `.audit/` on execution failure (`exit 2`, missing `uv`, or unparseable JSON).
  - Review Developer-tier Instruction Hierarchy placement, pairwise cross-file
    contradictions across `MAIN.md` and every legal modifier combination, 800-token
    chunk-boundary exposure, opt-in memory-isolation guards, conversational-vs-deliverable
    scope, and model-agnostic prompt craft.
  - Emit severity-ordered findings (`Critical`, `Major`, `Minor`, `Note`) and a clear
    `PASS`, `PASS WITH FINDINGS`, or `FAIL` disposition.
- **Verification gate delta:** Run with `--json` first
  (`uv run --project scripts/chatgpt-lint chatgpt-project-check --json projects/<project>`)
  and confirm `git status --short -- projects/` matches the pre-audit baseline.

## Cross-Domain Handoff For Layering A Global ChatGPT Skill

Use when extracting a portable workflow from `projects/<project>/` into a Global ChatGPT
Skill under `skills/<name>/` or wiring an existing Global Skill via `@skill` inside a
ChatGPT Project without duplicating workflow rules
(`chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`).

1. **Slice 1 — Portable Global ChatGPT Skill (`skills/<name>/`, Peer Domain):**
   - **Planning handoff:** Route Slice 1 through `chatgpt-skill-planning` so the Global
     ChatGPT Skills family authors or updates `skills/<name>/` and passes
     `chatgpt-skill-check`.
   - **Handoff contract passed into Slice 2:** Exact canonical `@skill` name,
     `allow_implicit_invocation` posture, expected inputs and outputs, and confirmation
     that zero project-specific baselines or personal inventory were copied into
     `skills/<name>/`.
2. **Slice 2 — Project-Side `@skill` Integration (`projects/<project>/`, Family 1):**
   - **Operation:** `chatgpt-project-writer`
   - **Passive guides (2):** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Scope:** Document inside `projects/<project>/MAIN.md` which Project baselines,
     precedence rules, and non-negotiable invariants remain binding during `@skill` runs,
     remove any duplicated workflow procedure or retired flat `.md` file from
     `projects/<project>/` so the workflow lives in one home, and update the `MAIN.md`
     routing table and sibling references to match the remaining flat files.

- **Pinned contracts (Slice 2):** Exact `@skill` invocation identifier from Slice 1,
  explicit list of Project invariants that stay in `MAIN.md`, zero duplicated procedure
  steps copied from `skills/<name>/SKILL.md`, and 1:1 `MAIN.md` routing parity after
  retiring any superseded flat file.
- **Verification gate delta:** Slice 1 closes via `chatgpt-skill-check` under
  `skills/<name>/`; Slice 2 closes via the default `chatgpt-project-check` gate on
  `projects/<project>`.
