# OpenAI YAML And Triggers

Use optional `skills/<name>/agents/openai.yaml` to configure ChatGPT UI presentation,
native opt-in invocation gating, and MCP tool dependencies while keeping `SKILL.md`
portable across `agentskills.io` runtimes.

## Sidecar Purpose And Compatibility

Place OpenAI-specific metadata in `skills/<name>/agents/openai.yaml` rather than adding
proprietary keys to `SKILL.md` frontmatter. OpenAI demonstrates `agents/openai.yaml`
across ChatGPT and Codex skill interfaces, though OpenAI does not publish a unified
parity matrix for every visual sub-field across every client surface; treat
`interface.display_name`, `interface.short_description`,
`policy.allow_implicit_invocation`, and `dependencies.tools` as the primary contracts.

## Sidecar Schema

`agents/openai.yaml` supports three optional top-level namespaces validated by
`SKILL-YAML-001`:

- `interface` (UI presentation):
  - `display_name` (required whenever `interface` is present): short human-readable name
    shown in skill pickers and badges.
  - `short_description` (optional, recommended): concise summary strictly between 25 and
    64 characters for compact UI listings.
  - `icon_small` and `icon_large` (optional): relative paths into `./assets/` pointing
    to existing icon files inside the skill directory.
  - `brand_color` (optional): hex color string (for example, `"#1F6FEB"`).
  - `default_prompt` (optional): starter prompt referencing the skill explicitly (for
    example, `"Use @<skill-name> to ..."`).
- `policy` (invocation control):
  - `allow_implicit_invocation` (boolean, default `true`): controls whether ChatGPT may
    activate the skill automatically from semantic matching. Set `false` to require
    explicit user invocation (`@<skill-name>`).
- `dependencies` (external tool declarations):
  - `tools`: list of MCP tool definitions with `type: "mcp"`, `value` (server or tool
    identifier), `description` (narrow purpose statement), `transport` (for example,
    `"streamable_http"`), and `url` when applicable.

Example (`agents/openai.yaml` passing `SKILL-YAML-001`):

```yaml
interface:
  display_name: "Release Notes Builder"
  short_description: "Draft customer release notes from merged pull requests."
  icon_small: "./assets/icon-small.png"
  brand_color: "#1F6FEB"
  default_prompt: "Use @release-notes-builder to summarize these merged PRs."

policy:
  allow_implicit_invocation: false

dependencies:
  tools:
    - type: "mcp"
      value: "github-readonly"
      description: "Read merged pull-request titles and bodies."
      transport: "streamable_http"
      url: "https://example.com/mcp/github"
```

## Three-Stage Progressive Disclosure And Catalog Budget

ChatGPT loads Global Skills across three stages to protect context across every chat:

- **Stage 1 — Global discovery catalog:** At chat startup, ChatGPT loads only `name` and
  `description` from enabled skills inside a compact discovery budget (approximately 2%
  of context, roughly ~100 tokens per skill).
- **Stage 2 — Skill activation:** When invoked implicitly or explicitly via
  `@<skill-name>`, ChatGPT loads the full `SKILL.md` body (keep <= 500 lines).
- **Stage 3 — On-demand supporting files:** ChatGPT reads `references/`, opens
  `assets/`, or runs `scripts/*.py` only when the active workflow step calls for them.

Keep `description` compact and dense—well below the 1,024-character ceiling (aim for
150–350 characters when practical)—so each skill uses minimal catalog budget without
crowding sibling skills. Keep examples, long schemas, and reference material in
`references/` or `assets/` rather than inflating `description` or `SKILL.md`.

## Non-Catchall Global Trigger Precision

A Global ChatGPT Skill sits in the account-wide discovery index across every casual
chat and every ChatGPT Project, so overly broad descriptions misfire far more often
than workspace-scoped instructions.

- Write `description` as deterministic dispatch logic in third person ("Use when..."),
  front-loading the exact user action, input artifact, and deliverable. Follow
  `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md` for crisp
  positive triggers and negative-boundary phrasing.
- Include an explicit negative boundary ("Do not use for...") naming the closest
  general-chat or sibling requests the skill must ignore.
- Avoid generic catchall phrases (`"general-purpose helper"`, `"any task"`,
  `"anything related to..."`) and first-person phrasing (`"I can help..."`), which
  trigger `SKILL-SIZE-001` warnings and cause cross-chat hijacking.
- Set `policy.allow_implicit_invocation: false` whenever a skill enforces a strict
  house template, performs a specialized transform, or overlaps common phrasing in
  everyday chat so users activate it deliberately via `@<skill-name>`.

Example (global trigger precision):

```yaml
# Weak: catchall phrasing and first-person voice hijack unrelated chats
description: "I help you summarize, edit, or improve any technical document or notes."

# Strong: concrete input/output trigger plus explicit negative boundary
description: "Use when converting merged pull-request summaries into customer-facing release notes. Do not use for general editing, commit drafting, or internal postmortems."
```
