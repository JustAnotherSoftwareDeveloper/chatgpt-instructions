# Bundle And Frontmatter

Structure every Global ChatGPT Skill as a self-contained `agentskills.io` directory
under repo-root `skills/<name>/`, keep frontmatter strictly within `SKILL-FM-001`
bounds, and isolate tests outside the bundle.

## Directory Layout

Keep one skill per top-level directory under repo-root `skills/<name>/`:

- `SKILL.md` (required): YAML frontmatter plus the core execution instructions loaded
  when the skill activates.
- `agents/openai.yaml` (optional): OpenAI-specific UI, invocation-policy, and MCP tool
  sidecar; see [OpenAI YAML And Triggers](openai-yaml-and-triggers.md).
- `references/` (optional): focused Markdown depth files loaded on demand for
  conditional branches, schemas, or extended examples.
- `scripts/` (optional): deterministic **Python-only** helpers (`*.py`). Read
  `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md` for sandbox
  CLI contracts, dependency rules, and testing standards.
- `assets/` (optional): static templates, data schemas, icons, or non-executable files
  referenced by `SKILL.md` or `agents/openai.yaml`.

Store all unit tests outside the bundle at repo-root `tests/skills/<name>/`. Keeping
test files (`test_*.py`, `*_test.py`, `conftest.py`, `tests/`) out of `skills/<name>/`
prevents test code from entering the skill bundle and satisfies `SKILL-SCRIPT-001`.

Maintain strict three-zone separation across the repository: repo-root `skills/<name>/`
holds Global ChatGPT Skills, repo-root `projects/` holds ChatGPT Projects, and
`.agents/skills/` holds OpenCode and Antigravity coding-agent skills.

## YAML Frontmatter Contract

Start every `skills/<name>/SKILL.md` with YAML frontmatter conforming to
`agentskills.io` and `SKILL-FM-001`:

- `name` (required): lowercase letters, digits, and single hyphens (`a-z`, `0-9`, `-`),
  maximum 64 characters, with no leading, trailing, or consecutive hyphens. Match the
  parent `skills/<name>/` directory name verbatim.
- `description` (required): non-empty single-line trigger statement written in third
  person ("Use when..."), maximum 1,024 characters. State the concrete user intent,
  artifact, and negative boundaries against near-miss tasks.
- `license` (optional): short license identifier (for example, `MIT`) when the skill
  requires explicit licensing metadata.
- `compatibility` (optional): concise runtime or environment note, maximum 500
  characters (for example, noting an optional MCP connector or input format).
- `metadata` (optional): flat YAML mapping of string keys to string values (for example,
  `version: "1.0.0"`). Keep every key and value a plain string rather than nested maps,
  lists, or bare booleans.
- `allowed-tools` (optional, experimental in `agentskills.io`): include only when a
  consuming runtime explicitly expects it; declare OpenAI MCP dependencies in
  `agents/openai.yaml` instead.

Exclude OpenCode-only frontmatter keys (`selection`, `class`) completely from
`skills/<name>/SKILL.md`. Those keys belong exclusively to coding-agent skills under
`.agents/skills/` and fail `SKILL-FM-001`.

Example (valid vs. invalid Global Skill frontmatter):

```yaml
# Valid: portable agentskills.io frontmatter passing SKILL-FM-001
---
name: release-notes-builder
description: "Use when turning a merged pull-request list into customer-facing release notes. Do not use for internal incident postmortems or raw commit logs."
compatibility: "Requires plain-text or Markdown PR summaries as input."
metadata:
  version: "1.0.0"
---

# Invalid: SKILL-FM-001 errors (uppercase name, OpenCode keys, non-string metadata)
# and SKILL-SIZE-001 warnings (first-person/catchall description)
---
name: Release_Notes
description: "I help you write release notes for anything."
selection:
  role: owner
class: operation
metadata:
  version: 1
  nested:
    owner: docs
---
```

## Progressive Disclosure And Size Target

Keep `SKILL.md` at or below **500 lines** (`SKILL-SIZE-001` warning threshold; roughly
under 5,000 tokens) so skill activation leaves ample room for conversation context and
user inputs.

- Keep on the main path (`SKILL.md`): outcome and scope, mandatory workflow rules,
  stopping conditions, output contract, and exact `python3 scripts/<helper>.py`
  invocation commands when bundled scripts exist.
- Move to `references/` or `assets/`: conditional branches, long schemas, reference
  catalogs, and extended examples that apply only in specific cases.
- State each binding requirement once in its owning file; avoid repeating rules between
  `SKILL.md` and `references/`. Follow
  `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md` for rule
  compression and outcome-led structure.

## Relative Path Closure

Reference supporting files from `SKILL.md` using clean relative paths anchored at the
skill root (`references/<file>.md`, `scripts/<helper>.py`, `assets/<file>`).

- Verify every relative path referenced in `SKILL.md` resolves to an existing file
  inside `skills/<name>/` (`SKILL-LINK-001`).
- Keep all links inside the skill directory without `..` parent traversal, absolute
  host paths, or symlinks pointing outside `skills/<name>/`.
- Keep disclosure flat at one hop from `SKILL.md` to `references/<file>.md`, naming the
  exact condition for loading each reference beside its path so ChatGPT opens it only
  when needed.
