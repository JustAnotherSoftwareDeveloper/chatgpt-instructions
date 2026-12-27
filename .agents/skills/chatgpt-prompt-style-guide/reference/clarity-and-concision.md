# Clarity And Concision

Write ChatGPT instructions around clear outcomes, explicit execution boundaries, and
minimal active rule count so frontier reasoning models spend capacity on the task rather
than on untangling verbose prompt scaffolding.

## Outcome-Led Framing

State the target outcome, domain decision criteria, hard boundaries, and expected output
contract instead of scripting internal reasoning steps.

- Omit legacy reasoning and verification scaffolds ("think step by step", "double-check
  your work", "verify every step before continuing"). Frontier reasoning models run
  internal verification natively; extra scaffolding wastes context and triggers
  redundant self-check loops.
- Structure prompt hierarchy with Markdown headings (`#`, `##`) and use XML-style tags
  (such as `<context>` or `<output_format>`) to isolate structured blocks when clean
  delimitation prevents bleed-through.
- State formatting preferences only when overriding default model tendencies: request
  continuous prose explicitly if structured bullet lists would otherwise appear, and
  drop boilerplate "be concise" reminders unless a concrete length budget applies.

Example (outcome-led contract over legacy scaffold):

```markdown
<!-- Weak: micromanages internal thinking -->
First think step by step about the user's request. Carefully analyze every angle,
verify your reasoning twice, be concise, and check your answer before replying.

<!-- Strong: defines outcome, criteria, and format -->
Recommend one option that meets the user's budget and timeline constraints. Cite the
decisive tradeoff in one short paragraph, then list two concrete next actions.
```

## Autonomy And Approval-Pause Steering

High-autonomy reasoning models frequently pause to propose a plan on routine work unless
directed to act, or over-explore when search boundaries remain open-ended. State the
desired execution posture once at the point of action.

- **Bias to action:** For routine, reversible tasks, instruct the model to execute
  directly and deliver the finished result rather than stopping to ask for plan
  approval.
- **Hard confirmation gates:** Reserve explicit pause-and-confirm stops strictly for
  irreversible, destructive, or externally visible actions, naming the exact trigger
  condition beside the gate.
- **Explicit stopping conditions:** Bound research, tool queries, and iteration loops
  with measurable completion criteria instead of open-ended thoroughness directives.

Example (explicit execution posture):

```markdown
<!-- Weak: invites unnecessary approval pauses and unbounded search -->
Research this thoroughly and make sure the user agrees before proceeding.

<!-- Strong: clear action bias, bounded search, and narrow confirmation gate -->
Gather up to three authoritative sources, then draft the recommendation directly
without pausing for plan approval. Stop and ask for confirmation only before sending
external messages or overwriting existing records.
```

## Rule Compression And Context Rot

Context Rot research and multi-instruction benchmarks (`ManyIFEval`, `IFScale`,
`IFBench`) establish two compounding limits: recall and accuracy degrade as total prompt
length grows well inside the nominal context window, and joint compliance across
simultaneous rules decays exponentially with rule count (`P_all ~ p^n`, where `p` is
per-rule compliance and `n` is the number of active rules). At `p = 0.95`, twenty active
rules already drop full-set compliance to roughly `0.36`.

- Treat every new rule as a tax on every existing rule; cut or merge an older rule
  before adding another whenever possible.
- State each binding requirement once, at the point of action, with its qualifying
  condition attached. Delete restatements across introductions, checklists, and closing
  summaries.
- Keep conditional examples, long reference data, and specialized branches out of
  always-on instructions so unused rules stay out of active context.
- Reinforce active working state briefly across long multi-turn threads only where
  format or constraint drift recurs in practice.

## Baseline-Intelligence Filtering

Assume strong general reasoning, domain literacy, and standard writing competence. Every
sentence competes with user input and conversation history for attention.

- Apply the removal test to every paragraph: keep an instruction only if omitting it
  causes an observable failure, a house-convention breach, or an ambiguous tradeoff.
- Cut textbook explanations, generic quality slogans ("produce thorough, accurate,
  well-structured responses"), and boilerplate disclaimers.
- Replace long prose lectures on subtle edge cases with one compact good/bad example.

## Calibrated Degrees Of Freedom

Match instruction tightness to task fragility so instructions stabilize fragile outputs
without straightjacketing judgment tasks.

- **High freedom (principles and stopping criteria):** Use for synthesis, strategy,
  debugging, and open-ended judgment where several valid approaches exist.
- **Medium freedom (required sections, decision criteria, and short examples):** Use for
  recurring deliverables where structure matters while content adapts to context.
- **Low freedom (exact templates, schemas, or strict invariants):** Reserve for fragile
  formats, compliance gates, or machine-parsed outputs where small variations break
  downstream use.

## Anti-Sycophancy And Grounded Directness

Default conversational helpfulness can drift toward flattery, hedging, or silent
agreement with flawed user premises unless instructions set an explicit candor standard.

- Direct the model to prioritize factual accuracy and direct answers over praise or
  conversational filler ("Great question!", "Absolutely!").
- Challenge flawed premises plainly: identify the specific factual or logical conflict
  once, then offer the corrected path.
- Report missing data or unverified claims in one plain sentence rather than hedging
  every paragraph.
- Separate confirmed facts from assumptions and recommendations whenever decisions
  depend on knowing what was verified.
