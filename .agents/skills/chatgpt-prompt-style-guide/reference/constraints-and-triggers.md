# Constraints And Triggers

Keep rule sets internally consistent, express behavioral norms positively, avoid
decorative personas, and write trigger boundaries as deterministic dispatch logic.

## Zero-Contradiction Law

Frontier reasoning models follow directives literally and spend reasoning capacity
trying to reconcile incompatible instructions (for example, pairing "keep replies under
100 words" with "explain every edge case exhaustively", or pairing "execute immediately"
with "confirm every assumption first"). Conflicting rules trigger latency spikes,
erratic alternation, and silent drops of lower-priority constraints.

- Check every new or edited rule pairwise against existing defaults and conditional
  branches before keeping it.
- Resolve intentional tensions with an explicit precedence clause attached directly to
  the affected rule (for example, "Keep summaries under 150 words; preserve full safety
  warnings even when they exceed the limit").
- Keep scope qualifiers beside the rule they restrict so conditional instructions never
  read as unconditional mandates.
- Delete or rewrite superseded rules during updates instead of appending counter-rules
  below stale directives.

## Positive-Replacement Discipline

Empirical studies on negation blindness (the "Pink Elephant" problem) show that raw
imperative prohibitions ("Do not mention X", "Never use Y") activate the forbidden
concept in attention and fail more frequently at inference time than positive behavioral
replacements specifying the desired action.

- Rewrite stacked behavioral prohibitions into concrete positive actions that tell the
  model what to produce instead.
- Reserve explicit negations strictly for two high-value boundaries:
  - **Hard safety, accuracy, or irreversibility stops:** Non-negotiable lines that must
    never be crossed (for example, "Never fabricate citations or invent missing figures;
    mark unavailable values explicitly").
  - **Sibling scope redirects:** Crisp exclusions routing near-miss requests to the
    right alternative ("Do not use for X — use Y instead").
- Keep hard negations sparse and declarative. When a section contains more behavioral
  prohibitions than positive instructions, reframe the section around the target output.

Example (positive behavioral replacement vs. stacked prohibitions):

```markdown
<!-- Weak: stacked behavioral prohibitions -->
Do not hedge, do not open with filler greetings, never use vague marketing adjectives,
and do not repeat the user's question back to them.

<!-- Strong: positive replacements with one narrow safety stop -->
Open directly with the concrete answer in plain language and cite the supporting fact.
Never invent missing metrics; state the gap in one sentence.
```

## Persona Limits

Empirical evaluations demonstrate that assigning static expert or demographic personas
("Act as a world-class strategist with 30 years of experience") does not reliably
improve objective reasoning or factual accuracy relative to neutral prompts. Personas
shift tone and register rather than analytical quality.

- Cut decorative role-play preambles and inflated credentials.
- Achieve analytical rigor through explicit decision criteria, evidence standards,
  required tradeoffs, and grounding rules.
- State target audience and register in one plain phrase only when tone materially
  changes usefulness (for example, "Write for a time-constrained operator deciding in two
  minutes").

Example (criteria over decorative persona):

```markdown
<!-- Weak: role-play preamble with no criteria -->
You are an elite, world-renowned financial analyst with decades of Wall Street mastery.
Give me your expert take on this budget.

<!-- Strong: neutral framing with explicit decision criteria -->
Evaluate this budget against three criteria: fixed-cost ratio, cash-buffer runway, and
single-vendor risk. Flag the highest-risk line item first in plain language.
```

## Crisp Trigger And Negative-Boundary Phrasing

Trigger descriptions and routing summaries function as dispatch code rather than
documentation. Vague or catchall wording causes false activations and collisions between
neighboring modes.

- Write trigger descriptions in concise third person ("Use when...") and front-load
  concrete user intents, actions, and artifacts.
- Include only distinguishing nouns or paraphrases that separate a target workflow from
  its nearest neighbors; avoid generic catchall phrases ("anything related to writing",
  "general assistance").
- Pair positive triggers with explicit **negative boundaries** that name concrete
  near-miss requests owned elsewhere ("Do not use for X — use Y instead"). Negative
  boundaries reliably prevent sibling misfires.
- Specify an explicit opt-in activation guard when a specialized workflow should run
  only on direct user request and remain inactive during routine conversation or
  recalled background context.

Example (crisp positive trigger plus negative boundary):

```markdown
<!-- Weak: catchall trigger with no boundary -->
Helpful workflow for anything involving trip planning, travel ideas, or packing.

<!-- Strong: concrete positive trigger and explicit negative redirect -->
Use when building a day-by-day travel itinerary from confirmed flight and lodging dates.
Do not use for destination brainstorming or visa research — handle those in general
discussion first.
```
