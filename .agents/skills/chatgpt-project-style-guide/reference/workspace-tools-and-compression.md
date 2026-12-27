# Workspace Tools And Compression

ChatGPT Projects pair persistent `MAIN.md` instructions and flat files with live
workspace tools, project-scoped Memory, and long multi-turn threads. Coordinate tool
use explicitly, isolate state across turns and memory, compress growing projects
without losing invariants, and layer Global ChatGPT Skills cleanly without duplicating
rules.

## Coordinating Native Workspace Tools

State tool expectations explicitly in `MAIN.md` (for project-wide boundaries) or in the
owning Supporting/Workflow file (for task-specific protocols):

- **Connectors and MCP Apps:** Keep volatile external state (live rosters, scores,
  repositories, calendars, cloud docs, order status) in authenticated Connectors / MCP
  Apps rather than stale uploaded `.md` snapshots.
  - Direct ChatGPT to fetch volatile facts via the connected tool first instead of
    asking the user for information the connector can pull.
  - Label verified live tool output separately from unverified or hypothetical items.
  - When a connector fails or omits a required field, direct ChatGPT to stop and state
    the exact unverified gap rather than filling it from memory.
  - Place explicit **read-only or confirmation gates** in `MAIN.md` before any
    mutating connector action (submitting claims, modifying external records, sending
    messages).
- **Web Search and Deep Research:** Match research depth to user intent rather than
  running heavy multi-step research on every turn.
  - Distinguish **Deep Research** (broad candidate discovery, source-family
    deduplication, practitioner corroboration, failure mining) for formal deliverables
    from **Targeted Validation** (2–4 strong sources answering one narrow question).
  - Require honest browsing disclosure: when no web browsing occurred, label the output
    accordingly and omit invented citations, footnotes, and `## Sources` sections.
- **Canvas:** Specify when long-lived drafts, structured documents, or iterative edits
  should use Canvas versus inline chat replies, and honor explicit user format
  overrides (such as emitting raw Markdown inside a fenced code block for copy-paste).
- **Conversational-by-default posture:** Direct `MAIN.md` to match response scope to
  turn intent between formal deliverables. Handle narrow follow-ups, quick feasibility
  checks, single-component tweaks, and evidence-basis questions directly in chat rather
  than re-emitting a full workflow template on every turn. See
  `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md` for autonomy and
  stopping-condition steering.

## Project Memory Isolation And Working-State Hygiene

Long-lived Projects risk cross-chat contamination and silent thread drift unless
instructions separate Memory from active thread state explicitly.

- **Project-only memory vs. account memory:** Shared ChatGPT Projects isolate memory to
  the project automatically, while private projects may still access account-wide
  Memory depending on workspace settings.
  - Guard every opt-in modifier in both `MAIN.md` and the modifier file so it activates
    strictly on explicit user invocation and **never** from chat or project memory
    alone.
  - Enforce **recipient awareness** when a deliverable is for someone else: design
    strictly around the stated recipient's constraints and avoid silently injecting the
    project owner's personal inventory, tolerances, or preferences unless asked.
- **Working-state hygiene across turns:**
  - Distinguish five thread-state categories: **hard constraints**, **defaults**,
    **preferences**, **accepted/rejected decisions**, and **provisional proposals**
    (keep proposed edits unapplied until the user confirms them).
  - Carry accepted decisions forward across follow-up turns without silently restoring
    overridden defaults, reviving rejected candidates, or carrying narrow context from
    one item onto an unrelated subject.
  - State consequential assumptions plainly and ask clarifying questions only when a
    missing fact genuinely blocks a valid answer.

## Brownfield Monolith Compression

Projects often start as a single dense instruction blob or accumulate overlapping rules
across iterative edits. Compress bloated projects methodically so `MAIN.md` regains
headroom and Context Rot drops without losing hard-won domain behavior.

- **Capture an invariant-preservation checklist before cutting text:** Record every
  load-bearing requirement that must survive compression verbatim or functionally:
  - Hard safety, compliance, allergen, and read-only action gates.
  - Numbered precedence ordering and conflict-resolution clauses.
  - Verified project baselines (equipment calibrations, scoring math, regional/currency
    defaults, quantitative thresholds).
  - Opt-in isolation boundaries, recipient-awareness rules, and thread-state hygiene.
  - Required output-template sections, conditional blocks, and strict format modes
    (such as ASCII-only output).
- **Compress structurally before tightening prose:**
  - Eliminate cross-file duplication first: state project-wide invariants once in
    `MAIN.md` and task-specific procedures once in the owning flat file, citing
    siblings by filename instead of copying rules.
  - Move bulky `<output_template>` blocks, multi-step research protocols, and
    domain-specific checklists out of `MAIN.md` into Workflow, Supporting, or
    Composable Domain Guide files.
  - Merge thin overlapping flat files when a split creates routing-table bloat or
    pushes file count above 80% of the target plan cap.
- **Tighten remaining prose with shared prompt craft:** Apply
  `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md` to remove baseline
  domain lectures and redundant restatements, and
  `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md` to replace
  stacked behavioral prohibitions with concrete positive directives while preserving
  hard safety stops and sibling redirects.
- **Verify zero regression after compression:** Map every item on the
  invariant-preservation checklist to its exact post-compression location, check
  pairwise for contradictions across `MAIN.md` and every legal modifier combination,
  and run `chatgpt-project-check` to confirm character budget, 1:1 routing parity,
  sibling link closure, template balance, and chunk safety.

## Layering Global ChatGPT Skills Without Duplication

ChatGPT Projects and Global ChatGPT Skills serve complementary roles: a **Project**
holds persistent workspace context (what ChatGPT needs to know: baselines, inventory,
preferences, project memory, and project-coupled workflows), while a **Global ChatGPT
Skill** holds a portable execution workflow (how to execute a repeatable task across
any chat or project, triggered automatically or via `@skill`).

Inside a Project, `MAIN.md` overrides global Custom Instructions, and an active Global
Skill layers its workflow instructions on top of the Project context. OpenAI does not
publish a formal conflict-resolution spec when a Global Skill directly contradicts a
Project Instruction, so keep the boundary explicit and conflict-free from the Project
side:

- **Keep project context in `MAIN.md`, not in Global Skills:** Store personal gear,
  league baselines, household constraints, and project-specific precedence in
  `projects/<project>/MAIN.md` so any external `@skill` stays portable and reusable.
- **State clean handoff boundaries in `MAIN.md`:** When a Project intentionally layers
  a Global ChatGPT Skill via `@skill`, document in `MAIN.md` which Project baselines
  and non-negotiable invariants remain binding during that `@skill` run rather than
  copying the Global Skill's procedure into `projects/<project>/`.
- **Prevent dual maintenance:** Maintain each repeatable workflow in one home only —
  either flat inside `projects/<project>/` when tightly coupled to that project's
  domain state, or as a standalone Global ChatGPT Skill under `skills/<name>/` (authored
  against `chatgpt-skill-style-guide`) when portable across projects.
