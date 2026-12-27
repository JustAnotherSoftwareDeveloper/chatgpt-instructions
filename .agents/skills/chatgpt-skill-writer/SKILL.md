---
name: chatgpt-skill-writer
description: "Use when creating or updating Global ChatGPT Skill Markdown, metadata, references, or assets under repo-root skills/<name>/."
selection:
  role: owner
  tags:
    actions: [create Global ChatGPT Skill, edit Global ChatGPT Skill, configure openai.yaml, split skill references, harden skill security, trim oversized skill]
    inputs: [Global ChatGPT Skill requirements, skills directory, bundled script CLI contract]
    outputs: [validated Global ChatGPT Skill bundle, SKILL.md, agents/openai.yaml]
    topics: [Global ChatGPT Skills, agentskills.io frontmatter, openai.yaml sidecar, progressive disclosure, security-scanner hygiene]
    environments: [Global ChatGPT Skills, skills directory]
    constraints: [single skills directory only, no Python script edits, validated skill bundle]
  use_when:
    - creating or updating SKILL.md, agents/openai.yaml, references/, or assets/ under repo-root skills/<name>/
    - splitting references/ or assets/, hardening security hygiene, or trimming oversized Global ChatGPT Skills
    - wiring existing scripts/*.py CLI invocations and stderr recovery into skills/<name>/SKILL.md
  not_for:
    - writing Python scripts under skills/<name>/scripts/ or tests under tests/skills/<name>/ (use chatgpt-skill-script-writer)
    - ChatGPT Projects under projects/ (use chatgpt-project-writer)
    - OpenCode or coding-agent skills under .agents/skills/ (use skill-factory)
    - read-only Global ChatGPT Skill review or auditing (use chatgpt-skill-reviewer)
    - planning or slicing Global ChatGPT Skill work without editing files (use chatgpt-skill-planning)
class: operation
---

# ChatGPT Skill Writer

Create, update, split, harden, trim, or wire one Global ChatGPT Skill strictly inside
repo-root `skills/<skill-name>/` (`SKILL.md`, `agents/openai.yaml`, `references/`,
`assets/`), leave Python script code to `chatgpt-skill-script-writer`, and pass
`chatgpt-skill-check` before returning.

## Required Loads

Stay within the three-document passive budget:

- `chatgpt-skill-style-guide` — bundle layout, frontmatter, sidecar, triggers,
  portability, security hygiene, and starter templates:
  `chatgpt-skill-style-guide -> reference/bundle-and-frontmatter.md`,
  `chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md`,
  `chatgpt-skill-style-guide -> reference/security-and-portability.md`, plus
  `chatgpt-skill-style-guide -> templates/SKILL.md.tmpl` and
  `chatgpt-skill-style-guide -> templates/openai.yaml.tmpl` for new files.
- `chatgpt-prompt-style-guide` — model-agnostic instruction craft:
  `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md` and
  `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`.
- `chatgpt-skill-script-style-guide` — load
  `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md` only when
  `scripts/*.py` exist and no Slice 1 CLI handoff contract is provided (staying within
  the three-document cap).
- `markdown-writing-guide` — apply when authoring or revising prose only if already
  loaded in the session or packet without exceeding three passive docs.

## Normalize Input

Resolve the target skill and workflow directly from the request or delegation packet,
then execute bounded edits without pausing for edit approval:

- **`target_skill`** — exact kebab-case directory under repo-root
  `skills/<skill-name>/`. Edit strictly `SKILL.md`, `agents/openai.yaml`,
  `references/`, and `assets/` inside this single directory; leave `scripts/*.py`,
  `tests/skills/`, `projects/`, and `.agents/skills/` untouched.
- **`workflow`** — classify the edit into one (or a bounded combination) of seven
  workflows:
  - **Creating a Global Skill:** scaffold `SKILL.md` (and optional `agents/openai.yaml`,
    `references/`, `assets/`) from `chatgpt-skill-style-guide` starter templates.
  - **Editing an existing Global Skill:** refine instructions, triggers, references, or
    sidecar metadata while preserving portability and lean rule density.
  - **Progressive-disclosure splitting (`references/` and `assets/`):** move conditional
    branches, schemas, or static templates one hop away into `references/` or `assets/`
    with explicit load conditions in `SKILL.md`.
  - **`agents/openai.yaml` sidecar setup:** configure `interface`, `policy`, and
    least-privilege `dependencies.tools` without adding proprietary keys to `SKILL.md`.
  - **Security-scanner hardening:** isolate external input inside `<untrusted_content>`,
    state authorized defensive intent, constrain MCP scope, and remove secret literals
    or exfiltration patterns.
  - **Trimming oversized skills:** bring `SKILL.md` under the `SKILL-SIZE-001` threshold
    and tighten `description` for the ~2% global discovery budget without dropping
    load-bearing invariants.
  - **Wiring existing bundled Python scripts:** wire exact `python3 scripts/<name>.py`
    invocations and `stderr` recovery rules into `SKILL.md`.
- **`strict` (optional)** — pass `--strict` to `chatgpt-skill-check` when warnings must
  fail validation.
- **`output_json` (optional)** — pass `--json` to `chatgpt-skill-check` when
  deterministic JSON diagnostics are requested.

Return a named blocker instead of guessing when a hard boundary fails:

- `BLOCKED: Required input missing — <reason>` when `skills/<skill-name>/` or scope is
  ambiguous, or when the request targets `projects/` or `.agents/skills/`.
- `BLOCKED: Script ownership handoff required — <reason>` when the request asks to
  create, edit, or test Python code under `skills/<skill-name>/scripts/` or
  `tests/skills/<skill-name>/` (hand off to `chatgpt-skill-script-writer`).
- `BLOCKED: Unresolved validation failure — <reason>` when `chatgpt-skill-check`
  reports errors originating inside `scripts/*.py` or otherwise outside this writer's
  scope.

## Procedure

1. **Inspect the workspace and read applicable references.** Read existing `SKILL.md`,
   `agents/openai.yaml`, and relevant `references/` or `assets/` files (or start from
   `chatgpt-skill-style-guide -> templates/SKILL.md.tmpl` and `templates/openai.yaml.tmpl`
   for new skills). When `scripts/*.py` exist and no Slice 1 CLI handoff contract was
   supplied, inspect their CLI flags, `stdout`, `stderr`, and exit codes read-only
   alongside `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`.
2. **Author or update `SKILL.md` frontmatter and instructions.**
   - Apply the `agentskills.io` frontmatter contract (`SKILL-FM-001`) and `SKILL-SIZE-001`
     bounds from `chatgpt-skill-style-guide -> reference/bundle-and-frontmatter.md` and
     `reference/openai-yaml-and-triggers.md`.
   - Apply outcome-led framing, bias-to-action posture, positive behavioral directives,
     and zero-contradiction rules from `chatgpt-prompt-style-guide`.
   - Enforce portability and security-scanner hygiene (`SKILL-SEC-001`) per
     `chatgpt-skill-style-guide -> reference/security-and-portability.md`: omit personal
     or project-local coupling, isolate external inputs once inside `<untrusted_content>`
     beside the input step, state authorized defensive intent where applicable, and omit
     secret literals or outbound exfiltration URLs.
3. **Configure `agents/openai.yaml`, `references/`, and `assets/`.**
   - Author or update `agents/openai.yaml` per
     `chatgpt-skill-style-guide -> reference/openai-yaml-and-triggers.md` (`SKILL-YAML-001`),
     setting `policy.allow_implicit_invocation: false` whenever strict templates or
     everyday phrasing risk cross-chat hijacking.
   - Move conditional depth one hop into `references/<topic>.md` and static files into
     `assets/`. State each rule once in its owning file with an explicit load condition
     beside each path in `SKILL.md`.
4. **Wire existing bundled Python scripts (when `scripts/*.py` exist).**
   - Document exact skill-root-anchored `python3 scripts/<name>.py <flags>` commands
     matching the Slice 1 CLI handoff contract or verified `argparse` interface.
   - Specify `stdout` parsing and non-zero exit recovery (`1` runtime/validation error,
     `2` CLI error): read `Error:` on `stderr`, fix invalid flags or paths, retry once
     when recoverable, or report the failure plainly without inventing values.
5. **Verify path closure and bundle isolation.**
   - Confirm every relative path in `SKILL.md` (`references/`, `scripts/`, `assets/`)
     resolves inside `skills/<skill-name>/` without traversal or escaping symlinks
     (`SKILL-LINK-001`), and every `agents/openai.yaml` icon path resolves inside the
     bundle (`SKILL-YAML-001`).
   - Confirm no test files or non-Python scripts sit inside `skills/<skill-name>/`
     (`SKILL-SCRIPT-001`); return `BLOCKED:` for `chatgpt-skill-script-writer` if a
     pre-existing script triggers an error.
6. **Run the closing verification gate.** After the final edit, run:

   ```sh
   uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<skill-name>
   ```

   Add `--strict` or `--json` when requested. Fix every in-scope schema, link, size, or
   prose security diagnostic and rerun until exit `0` (return `BLOCKED:` if an error
   originates inside `scripts/*.py`). Resolve `SKILL-SIZE-001` and `SKILL-SEC-001`
   warnings whenever achievable without dropping load-bearing invariants.

## Gotchas

- **OpenCode keys and unquoted `metadata`:** Adding `selection:`/`class:` or unquoted
  non-string values under `metadata:` fails `SKILL-FM-001`; quote every string value
  (for example, `version: "1.0.0"`).
- **Realistic secret examples:** Placeholder API keys or `--api-key <value>` snippets
  in `SKILL.md` trip `SKILL-SEC-001` and OpenAI's automated scanner.
- **Unreferenced template links:** Leaving the starter template's `references/<topic>.md`
  line in a single-file skill fails `SKILL-LINK-001`; remove unused reference lines.
- **Cross-boundary script edits:** Modifying `scripts/*.py` or `tests/skills/` breaks
  Family 2 two-step slicing; hand off Python changes to `chatgpt-skill-script-writer`.

## Self-Validation

- Edits touch strictly `SKILL.md`, `agents/openai.yaml`, `references/`, or `assets/`
  inside one repo-root `skills/<skill-name>/` directory.
- Bundle metadata, triggers, portability, security hygiene, sidecar paths, and wired
  `python3 scripts/<name>.py` commands match the active style guides and Slice 1
  handoff contract (when present).
- Final `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<skill-name>`
  completed after the last write with an observed exit `0`.

## Expected Output

Report concisely with:

- Target `skills/<skill-name>/` path and workflow performed.
- Files created, modified, split, or removed (including `agents/openai.yaml` invocation
  policy and wired `python3 scripts/<name>.py` commands when present).
- Exact `chatgpt-skill-check` command executed, observed exit code (`0`), and any
  non-blocking warnings noted.
