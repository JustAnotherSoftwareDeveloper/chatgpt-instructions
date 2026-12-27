---
name: chatgpt-project-writer
description: "Use when creating, editing, compressing, splitting, merging, or patching ChatGPT Project files under projects/<project>/."
selection:
  role: owner
  tags:
    actions: [create ChatGPT Project, edit ChatGPT Project, compress MAIN.md, patch project files, split or merge project files]
    inputs: [ChatGPT Project requirements, projects directory, failure report or edit scope]
    outputs: [validated ChatGPT Project files, synchronized MAIN.md routing]
    topics: [ChatGPT Projects, MAIN.md routing, flat project files, monolith compression, composable domain guides]
    environments: [ChatGPT Projects, projects directory]
    constraints: [single projects directory only, flat-file layout, validated project contract]
  use_when:
    - creating, editing, compressing, splitting, merging, or patching files under projects/<project>/
    - authoring composable domain guides or wiring @skill handoff boundaries under projects/<project>/
  not_for:
    - Global ChatGPT Skills under skills/ (use chatgpt-skill-writer)
    - OpenCode or coding-agent skills under .agents/skills/ (use skill-factory)
    - read-only ChatGPT Project review or auditing (use chatgpt-project-reviewer)
    - planning or slicing ChatGPT Project work without editing files (use chatgpt-project-planning)
class: operation
---

# ChatGPT Project Writer

Author, compress, refactor, or patch one ChatGPT Project under `projects/<project>/`
and pass `chatgpt-project-check` before returning.

## Required Loads

Load only the passive guides relevant to the active edits:

- `chatgpt-project-style-guide` — surface rules and starter templates:
  `chatgpt-project-style-guide -> reference/main-and-hierarchy.md`,
  `chatgpt-project-style-guide -> reference/flat-files-and-chunking.md`,
  `chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`, plus
  `chatgpt-project-style-guide -> templates/MAIN.md.tmpl`,
  `chatgpt-project-style-guide -> templates/project-workflow.md.tmpl`, and
  `chatgpt-project-style-guide -> templates/project-modifier.md.tmpl` for new files.
- `chatgpt-prompt-style-guide` — model-agnostic instruction craft:
  `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md` and
  `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`.
- `markdown-writing-guide` — apply when authoring or revising prose if already loaded
  in the session or packet.

## Normalize Input

Resolve the target project and workflow directly from the request or delegation packet,
then execute bounded edits without pausing for edit approval:

- **`target_project`** — exact directory under `projects/<project>/`. Edit strictly this
  single project directory; leave `skills/` and `.agents/skills/` untouched.
- **`workflow`** — classify the edit into one (or a bounded combination) of seven
  workflows:
  - **Greenfield scaffold:** create `projects/<project>/MAIN.md` and initial flat `.md`
    files from the project starter templates.
  - **Brownfield monolith compression:** slim a dense `MAIN.md` or sprawling legacy
    project using an invariant-preservation checklist captured before cutting or
    extracting text.
  - **Adding flat files:** introduce a new Workflow, Supporting, or Opt-In Modifier
    file with portable YAML frontmatter and chunk-safe sections.
  - **Failure-driven patching:** fix an observed misfire, rule conflict, drift,
    approval pause, or format bleed while keeping net active rule count flat or smaller.
  - **Splitting or merging files:** decompose an oversized file to clear chunk splits
    or merge thin overlapping files to stay within plan file-cap headroom.
  - **Composable domain guides and `@skill` handoffs:** author or expand multi-domain
    `##` sections (such as `domain-guides.md`) or wire project-side `@skill` handoff
    boundaries in `MAIN.md` without duplicating Global ChatGPT Skill procedures.
  - **Workspace tools and memory orchestration:** configure Connectors/MCP Apps
    confirmation gates, Canvas vs. inline overrides, tiered Web/Deep Research protocols,
    conversational posture, and Project Memory or working-state hygiene.
- **`plan` (optional)** — target ChatGPT tier for uploaded project `.md` files
  excluding `MAIN.md` (`free`: 5, `plus`: 25 default, `pro`: 40; warning > 80%).
- **`max_main_chars` (optional)** — `MAIN.md` character ceiling (default `8000`; target
  4,500–6,500 for headroom).
- **`strict` (optional)** — fail on validator warnings when requested.

Return `BLOCKED: Required input missing — <reason>` when `target_project` or editing
intent cannot be resolved, or when the request targets `skills/` or `.agents/skills/`.
Return `BLOCKED: Scope cut required — <reason>` when fitting `MAIN.md` within
`--max-main-chars`, staying inside `--plan`, or resolving a routing or precedence
conflict requires dropping a load-bearing user invariant.

## Procedure

1. **Inspect the workspace and read applicable references.** For an existing project,
   read `MAIN.md` and every flat `.md` file in `projects/<project>/` so existing domain
   baselines, precedence rules, and naming conventions stay intact. For a greenfield
   project, confirm no unrelated workspace is overwritten and pull matching starter
   templates from `chatgpt-project-style-guide`.
2. **Lock invariants or root cause before editing.**
   - For **brownfield monolith compression** or structural splits/merges, write down an
     invariant-preservation checklist covering hard safety and read-only connector
     gates, the numbered precedence stack, verified project baselines, opt-in
     memory-isolation and recipient-awareness guards, required output sections, and
     strict format modes.
   - For **failure-driven patching**, identify the exact root cause (hierarchy tier,
     rule conflict, stacked negation, open-ended search, or catchall trigger) and
     rewrite, merge, or delete superseded directives instead of appending counter-rules.
3. **Author or update `MAIN.md` and flat `.md` files.**
   - Omit YAML frontmatter on `MAIN.md` (it pastes straight into the Project
     Instructions box, so start with `# <Project Name> — Project Instructions`) and place
     Developer-tier rules there: safety and confirmation gates, numbered precedence
     stack, verified baselines, conversational-by-default posture, workspace-tool and
     memory boundaries, and the `/mnt/data/<file>.md` routing section.
   - Keep every uploaded file directly inside `projects/<project>/` with zero nested
     Markdown subdirectories. Assign one clear archetype per file (Workflow,
     Supporting, Opt-In Modifier, or Composable Domain Guide), start it with portable
     YAML frontmatter (`name` matching filename stem, third-person `description` with
     explicit sibling negative redirects, `compatibility`, quoted `metadata.version`,
     and `metadata.scope`), and size `##` sections to stay self-contained under
     800-token / 400-overlap mechanical chunking.
   - For **composable domain guides**, keep each `## <Domain>` section uniform,
     non-mandatory, and safe to combine while citing sibling workflow or vetting files
     instead of copying their rules.
   - For **`@skill` handoffs**, document in `MAIN.md` only which project baselines
     and invariants remain binding during the `@skill` run, retire any superseded flat
     workflow file, and keep Global Skill procedure prose strictly out of
     `projects/<project>/`.
   - Apply outcome-led framing, explicit bias to action, positive behavioral
     directives, and zero-contradiction checks from `chatgpt-prompt-style-guide`.
4. **Synchronize routing, sibling links, templates, and versions.**
   - Align `MAIN.md`'s `/mnt/data/<file>.md` pipe routing table to exact 1:1 parity with
     all non-`MAIN.md` `.md` files on disk, keeping first-match tie-break priority
     accurate when 2+ workflows exist.
   - Confirm every backticked `<file>.md` reference, YAML `compatibility` entry, and
     negative redirect resolves to a live sibling file in `projects/<project>/`.
   - Confirm zero or one balanced `<output_template>...</output_template>` block and
     balanced `{{slot}}` delimiters per file, aligned opt-in memory-isolation guards in
     `MAIN.md` and each Opt-In Modifier, pairwise zero-contradiction across `MAIN.md`
     and every legal modifier combination, and an incremented quoted `metadata.version`
     on every substantively edited flat file.
   - For brownfield compression, map every checklist invariant from Step 2 to its
     post-edit file without loss.
5. **Run the closing verification gate.** After the final edit, run:

   ```sh
   uv run --project scripts/chatgpt-lint chatgpt-project-check projects/<project>
   ```

   Include `--plan <free|plus|pro>`, `--max-main-chars <N>`, and `--strict` when
   requested. Check the exit code: `0` passes; `1` fails validation (fix every error,
   plus warnings under `--strict`, and rerun until exit `0`); `2` signals bad CLI
   arguments or an invalid target path (correct and rerun). Clear `PROJ-BUDGET-001` or
   `PROJ-CHUNK-001` warnings whenever achievable without losing invariants; escalate
   with `BLOCKED:` only if clearing a failure requires dropping user-mandated scope.

## Gotchas

- **Lower-tier safety and opt-in gates:** Placing a safety, read-only connector, or
  opt-in memory guard solely inside an uploaded `.md` file leaves it below `MAIN.md` in
  Instruction Hierarchy. Enforce the project-wide opt-in isolation boundary in `MAIN.md`
  and the modifier-specific trigger guard in each Opt-In Modifier using concise,
  non-duplicated wording so `PROJ-CRAFT-001` stays clean.
- **`PROJ-REF-001` backticked `*.md` spans:** The validator checks every backticked
  `*.md` outside fenced code blocks against sibling files in `projects/<project>/`.
  Name external Global ChatGPT Skills by bare `@skill-name` rather than backticking
  `` `SKILL.md` ``.
- **`PROJ-ROUTE-001` pipe-table requirement:** Routing parity requires a live GFM pipe
  table (not a bullet list) plus `/mnt/data/` outside fenced code blocks.
- **`PROJ-TPL-001` inline code braces:** Slot validation scans inline code spans for
  `{{` and `}}`, so keep double braces balanced even inside inline code.
- **Rule creep on patches:** Appending a counter-rule below an existing directive
  increases active rule count and triggers literal-interpretation stalls; edit or
  remove the root rule instead.
- **Chunk-split templates:** An `<output_template>` block or Markdown table crossing an
  800-token chunk boundary triggers `PROJ-CHUNK-001`; trim template bloat or isolate
  the template in its own compact section.

## Self-Validation

- Changes stayed strictly within `target_project`, and any brownfield compression or
  `@skill` handoff preserved every Step 2 invariant without duplicating Global Skill
  procedures.
- Sibling references, YAML `compatibility`, negative redirects, template slots, opt-in
  guards, and incremented quoted `metadata.version` values are synchronized with zero
  cross-file contradictions.
- Final `uv run --project scripts/chatgpt-lint chatgpt-project-check projects/<project>`
  completed after the last write with an observed exit `0`.

## Expected Output

Report concisely with:

- Target `projects/<project>/` path and workflow performed.
- Files created, modified, renamed, or removed (including updated `metadata.version`
  values and, for compression, confirmation that every invariant was preserved).
- Exact `chatgpt-project-check` command executed, observed exit code (`0`), and any
  non-blocking warnings noted.
