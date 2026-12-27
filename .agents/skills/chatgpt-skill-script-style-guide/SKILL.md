---
name: chatgpt-skill-script-style-guide
description: "Use as passive reference for Python-only Global ChatGPT Skill scripts under skills/<name>/scripts/*.py and external unit tests under tests/skills/<name>/: offloading criteria, stdlib-first sandbox rules, CLI contract, and security-scanner hygiene."
selection:
  role: reference
  tags:
    actions: [reference]
    outputs: [Global ChatGPT Skill script guidance]
    topics:
      - Global ChatGPT Skill scripts
      - ChatGPT sandbox container
      - Python stdlib CLI contract
      - skill script security hygiene
      - external skill unit tests
    environments: [ChatGPT, skills directory]
    constraints: [Python-only, passive reference]
  use_when:
    - authoring, refactoring, or reviewing Python-only bundled scripts in skills/<name>/scripts/*.py
    - structuring external unit tests for Global ChatGPT Skill scripts in tests/skills/<name>/
  not_for:
    - SKILL.md or agents/openai.yaml prose in chatgpt-skill-style-guide
    - Node.js or Bash scripts
    - repo validators under scripts/chatgpt-lint/
    - OpenCode repo scripts under ~/.config/opencode/scripts/
    - executing active script editing or testing workflows directly
class: documentation
---

# ChatGPT Skill Script Style Guide

Passive reference for Python-only helper scripts bundled inside Global ChatGPT Skills
under `skills/<name>/scripts/*.py` and their external unit tests under
`tests/skills/<name>/`.

## Reference Files

- [Sandbox And Testing](reference/sandbox-and-testing.md) — Offloading criteria, strict
  Python-only stdlib-first policy, ephemeral network-isolated `/workspace` container
  assumptions, `argparse` CLI and exit-code contract, `SKILL-SEC-001` /
  `SKILL-SCRIPT-001` security-scanner hygiene, and external unit test layout under
  `tests/skills/<name>/`. Read when deciding whether to bundle a script, designing its
  CLI and path boundaries, or writing its tests.

## Scope And Precedence

- **Surface and runtime scope:** Applies exclusively to Python scripts under
  `skills/<name>/scripts/*.py` and their external test suites under
  `tests/skills/<name>/` for current frontier ChatGPT skill containers.
- **Companion references:** For `SKILL.md` frontmatter, `agents/openai.yaml`,
  progressive disclosure, and skill-level security posture, load
  `chatgpt-skill-style-guide` and read
  `chatgpt-skill-style-guide -> reference/security-and-portability.md`. For general
  Python source-code craft and pytest architecture, load global `python-style-guide`
  and `python-testing-guide`.
- **Ownership boundaries:** Repo validators under `scripts/chatgpt-lint/` belong to
  `enterprise-python-writer`, OpenCode repo helper scripts under
  `~/.config/opencode/scripts/` belong to `skill-script-python-writer`, and ChatGPT
  Projects under `projects/` belong to `chatgpt-project-style-guide`.
