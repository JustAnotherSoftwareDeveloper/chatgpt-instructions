---
name: chatgpt-skill-style-guide
description: "Use as passive reference for Global ChatGPT Skills under repo-root skills/<name>/: agentskills.io bundle layout, YAML frontmatter, agents/openai.yaml sidecar, progressive disclosure, portability, and security-scanner hygiene."
selection:
  role: reference
  tags:
    actions: [reference]
    outputs: [Global ChatGPT Skill guidance]
    topics:
      - Global ChatGPT Skills
      - agentskills.io frontmatter
      - openai.yaml sidecar
      - skill progressive disclosure
      - skill security hygiene
    environments: [ChatGPT]
    constraints: [repo-root skills directory, passive reference]
  use_when:
    - authoring, structuring, or reviewing Global ChatGPT Skills under repo-root skills/<name>/
    - configuring SKILL.md frontmatter, agents/openai.yaml, global triggers, or security hygiene
  not_for:
    - ChatGPT Projects under projects/
    - OpenCode or coding-agent skills under .agents/skills/
    - Python script internals covered by chatgpt-skill-script-style-guide
    - general ChatGPT prompting craft covered by chatgpt-prompt-style-guide
    - executing an active editing, scripting, or review workflow directly
class: documentation
---

# ChatGPT Skill Style Guide

Passive reference for Global ChatGPT Skills stored under repo-root `skills/<name>/`.
Load only the reference file or starter template relevant to the skill being authored
or reviewed.

## Reference Files

- [Bundle And Frontmatter](reference/bundle-and-frontmatter.md) — `agentskills.io`
  directory layout (`SKILL.md`, `references/`, `scripts/`, `assets/`, external
  `tests/skills/<name>/`), YAML frontmatter bounds (`SKILL-FM-001`), <= 500-line
  progressive-disclosure target, and relative path closure. Read when scaffolding a
  bundle or checking metadata and links.
- [OpenAI YAML And Triggers](reference/openai-yaml-and-triggers.md) — Optional
  `agents/openai.yaml` sidecar (`interface`, `policy.allow_implicit_invocation`,
  `dependencies.tools`), three-stage progressive disclosure, ~2% global discovery
  catalog budget, and non-catchall global trigger precision. Read when configuring UI
  metadata, opt-in gating, MCP tool dependencies, or activation wording.
- [Security And Portability](reference/security-and-portability.md) — Project-agnostic
  portability, OpenAI automated security-scanner hygiene (*Active* / *Needs Review* /
  *Blocked*), `<untrusted_content>` data isolation, least-privilege MCP schemas,
  explicit defensive intent, and zero-secret discipline. Read when hardening a skill for
  cross-chat reuse.

## Starter Templates

- [SKILL.md Starter](templates/SKILL.md.tmpl) — Copy-ready `agentskills.io` `SKILL.md`
  skeleton conforming to `SKILL-FM-001`.
- [OpenAI Sidecar Starter](templates/openai.yaml.tmpl) — Copy-ready `agents/openai.yaml`
  skeleton conforming to `SKILL-YAML-001`.

## Scope And Precedence

- **Surface and model scope:** Applies exclusively to Global ChatGPT Skills under
  repo-root `skills/<name>/` and remains model-agnostic across current frontier ChatGPT
  reasoning models.
- **Companion references:** For model-agnostic instruction craft, load
  `chatgpt-prompt-style-guide` and read
  `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md` and
  `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`. For Python-only
  bundled script internals (`skills/<name>/scripts/*.py`) and external unit tests
  (`tests/skills/<name>/`), load `chatgpt-skill-script-style-guide` and read
  `chatgpt-skill-script-style-guide -> reference/sandbox-and-testing.md`.
- **Domain boundaries:** ChatGPT Projects under `projects/` belong to
  `chatgpt-project-style-guide`; coding-agent skills under `.agents/skills/` belong to
  `skill-authoring-guide`.
