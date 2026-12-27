---
name: chatgpt-project-style-guide
description: "Use as passive reference for ChatGPT Projects under projects/<project>/: MAIN.md budgets and Instruction Hierarchy, flat-file archetypes and chunking, workspace tools, monolith compression, and starter templates."
selection:
  role: reference
  tags:
    actions: [reference]
    outputs: [ChatGPT Project style guidance, project starter templates]
    topics: [ChatGPT Projects, MAIN.md routing, flat project files, File Search chunking, monolith compression]
    environments: [ChatGPT Projects, projects directory]
    constraints: [passive, flat-file layout]
  use_when:
    - authoring, structuring, compressing, or reviewing ChatGPT Project files under projects/<project>/
    - checking MAIN.md character envelopes, Instruction Hierarchy, /mnt/data/ routing tables, chunking, or workspace tool rules
  not_for:
    - Global ChatGPT Skills under skills/ (use chatgpt-skill-style-guide)
    - OpenCode or coding-agent skills under .agents/skills/ (use skill-authoring-guide)
    - model-agnostic ChatGPT prompting craft (use chatgpt-prompt-style-guide)
    - editing project files or executing a project review workflow directly
class: documentation
---

# ChatGPT Project Style Guide

Passive reference for authoring, compressing, and reviewing ChatGPT Projects stored
under `projects/<project>/`. Load only the reference file or starter template needed
for the current task.

## Reference Files

- [MAIN.md And Instruction Hierarchy](reference/main-and-hierarchy.md) — The ~8,000-char
  observed operational envelope for `MAIN.md`, Developer-tier Instruction Hierarchy
  over uploaded files, `/mnt/data/<file>.md` routing-table parity, sibling references,
  and flat-file metadata conventions. Read when authoring or auditing `MAIN.md` or
  deciding whether a rule belongs in always-on instructions or an uploaded file.
- [Flat Files And Chunking](reference/flat-files-and-chunking.md) — Flat directory
  layout, Workflow, Supporting, Opt-In Modifier, and Composable Domain Guide
  archetypes, 5/25/40 plan file caps, `/mnt/data/` Code Interpreter whole-file reads
  versus observed/API 800-token/400-overlap File Search chunking, and `<output_template>`
  with `{{slot}}` hygiene. Read when adding, splitting, merging, or structuring flat
  `.md` files.
- [Workspace Tools And Compression](reference/workspace-tools-and-compression.md) —
  Coordinating Connectors/MCP Apps, Canvas, Deep Research, and Web Search; project
  Memory isolation and working-state hygiene; invariant-preserving monolith compression;
  and layering Global ChatGPT Skills via `@skill` without duplicating rules. Read when
  orchestrating workspace tools, compressing bloated projects, or integrating external
  Global Skills.

## Starter Templates

- [MAIN.md Starter Template](templates/MAIN.md.tmpl) — Copy-ready `MAIN.md` scaffold
  with precedence stack, baseline defaults, conversational posture, and `/mnt/data/`
  routing table.
- [Project Workflow Template](templates/project-workflow.md.tmpl) — Flat workflow file
  scaffold with YAML frontmatter, mandatory execution steps, `<output_template>`, and
  `{{slot}}` placeholders.
- [Project Modifier Template](templates/project-modifier.md.tmpl) — Flat opt-in
  modifier scaffold with strict opt-in trigger, memory-isolation guard, and deliverable
  scope boundaries.

## Scope And Precedence

- General, surface-neutral instruction craft (outcome-led framing, autonomy steering,
  rule-density compression, zero-contradiction law, positive behavioral replacements,
  and trigger phrasing) lives in `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`
  and `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`. Load that
  guide alongside this reference rather than duplicating general prompt rules.
- Global ChatGPT Skills under repo-root `skills/<name>/` belong to
  `chatgpt-skill-style-guide` and `chatgpt-skill-script-style-guide`. Coding-agent
  skills under `.agents/skills/` belong to `skill-authoring-guide`.
- Deterministic repository validation for `projects/<project>/` runs through
  `chatgpt-project-check` (`PROJ-*` rules). Existing project domain contracts take
  precedence over template examples when updating a live project.
