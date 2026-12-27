---
name: chatgpt-prompt-style-guide
description: "Use as passive reference for model-agnostic ChatGPT instruction craft: outcome-led framing, autonomy steering, rule compression, zero-contradiction constraints, positive directives, and crisp trigger boundaries."
selection:
  role: reference
  tags:
    actions: [reference]
    outputs: [prompt craft guidance]
    topics: [ChatGPT instruction craft, prompt concision, constraint framing, trigger phrasing]
    constraints: [model-agnostic, surface-neutral]
  use_when:
    - authoring, compressing, or reviewing ChatGPT instruction prose across any ChatGPT surface
    - tightening rule density, autonomy posture, positive constraints, or trigger boundaries in ChatGPT instructions
  not_for:
    - ChatGPT Project layout, file budgets, or workspace runtime rules under projects/
    - Global ChatGPT Skill packaging, metadata, or bundled code under skills/
    - OpenCode or coding-agent skill authoring under .agents/skills/
    - executing a writing or review workflow directly
class: documentation
---

# ChatGPT Prompt Style Guide

Passive reference for model-agnostic instruction craft targeting current frontier
ChatGPT reasoning models. Load only the reference file relevant to the prose being
authored, compressed, or reviewed.

## Reference Files

- [Clarity And Concision](reference/clarity-and-concision.md) — Outcome-led framing
  without legacy verification scaffolds, explicit autonomy and approval-pause steering,
  Context Rot and rule-density compression (`P_all ~ p^n`), baseline-intelligence
  filtering, calibrated degrees of freedom, and anti-sycophancy. Read when drafting,
  trimming, or tightening instruction bodies.
- [Constraints And Triggers](reference/constraints-and-triggers.md) — Zero-contradiction
  law, Pink Elephant positive-replacement discipline (separating hard safety stops and
  sibling redirects from stacked prohibitions), persona limits, and crisp trigger and
  negative-boundary phrasing. Read when writing guardrails, scope boundaries, or
  dispatch descriptions.

## Scope And Precedence

- Model-agnostic and surface-neutral: applies across ChatGPT instruction prose without
  pinning guidance to a specific model generation or release name.
- Surface contracts take precedence: runtime layout, file limits, metadata schemas, and
  execution tooling live in surface-specific guides — ChatGPT Project rules under
  `projects/` belong to `chatgpt-project-style-guide`, Global ChatGPT Skill packaging
  and bundled code under `skills/` belong to `chatgpt-skill-style-guide` and
  `chatgpt-skill-script-style-guide`, and coding-agent skills under `.agents/skills/`
  belong to `skill-authoring-guide`.
