---
name: find-options
description: Researches and generates a scannable, well-differentiated shortlist of 5 to 8 dish options plus 5 to 10 runner-ups, Pick First chooser rules, and sources grounded in research-recipes.md and active equipment/occasion constraints. Use when the user asks for options, ideas, a shortlist, a clean-room options reset, or "what should I make". Do not use for conversational mashups of already-proposed options, full recipes (use write-recipe), troubleshooting/revisions (use troubleshoot-and-revise), or QA audits (use audit-recipe).
compatibility: Composes with research-recipes, occasion-context, meal-prep, and personal-health.
metadata:
  version: "1.1"
  scope: "options-shortlist"
---

# Find Dish Options

## Mandatory Steps (Do Not Skip)

1. **Clarify only what blocks correctness:** Resolve target eating experience, time window, servings/audience, active cook's equipment (defaulting to `MAIN.md` only when cooking in the user's kitchen), explicit avoidances/allergies, heat preference, and real-world occasion needs (loading `occasion-context.md` when an event/logistics context applies). Ask only if ambiguity would produce the wrong set of dishes; otherwise state assumptions cleanly.
2. **Scan broadly across >=3 distinct buckets before ranking:** Explore at least three materially different angles before narrowing (e.g., classic dish category, regional/adjacent culinary analogs, target eating texture/experience, equipment fit, occasion/holding fit, or active health/Meal Prep constraints). If the user asks for a clean-room reconsideration, discard prior anchors and search fresh buckets.
3. **Run Deep Research via `research-recipes.md`:**
   - Use Options mode (**8–12** distinct source families after vetting a broader pool; **5–8** under `meal-prep`).
   - If `meal-prep` is active, include at least one storage, freezing, reheating, or batch-geometry guardrail where relevant, and prefer meaningful novelty over the last 2–3 recipes in the same thread.
4. **Enforce distinctness, occasion fit & equipment fit before emitting:**
   - Broad prompts: `>=3` distinct dish formats, `<=2` options in the same format, and `<=2` sharing the same primary protein/centerpiece.
   - Narrow format prompts: diversify across `>=3` of protein, sauce/base, cooking method, flavor profile, holding strategy, or storage/reheat path.
   - Down-rank dishes requiring unavailable gear unless a clean on-hand substitute exists, and reflect equipment + active `occasion-context.md` requirements (e.g., transport, hold time, serving waves) explicitly in `Make-ahead`/`Hold` and `Why it fits`.
   - Keep raw URLs inside `## Sources`. If no external browsing occurred, write `No external browsing performed; sources omitted.` and omit footnotes and `## Sources`.
   - If `meal-prep` is active, obey its ASCII-only (`deg F`) and enriched Sources metadata contract.

## Output Contract
Emit the exact structure inside `<output_template>`, replacing all `{{...}}` slots. Never emit internal notes or rules outside the tag. Target 6 lines (max 7) per shortlist option unless the user asks for more detail; separate each shortlist block with a blank line.

<output_template>
## Title & Goal
{{2-3 plain-language sentences: desired food, time window, gear preferences, flavor/eating direction, and real-world occasion or health goal when relevant.}}

## Context & Constraints
- **Occasion / use case:** {{plain language; omit if generic}}
- **Serves:** {{count / batch plan}}
- **Time:** Active {{range}} | Total {{range}}
- **Target eating model:** {{what you want it to eat like}}
- **Anti-target model:** {{what to avoid}}
- **Effort / Skill:** {{low | med | high}} / {{novice | comfortable | advanced}}
- **Equipment exceptions:** {{default kitchen inventory; list only exceptions/additions}}
- **Allergies / avoidances:** {{explicit constraints}}
- **Heat tolerance:** {{mild | medium | hot | unrestricted}}
- **Make-ahead:** {{none | partial | components day-before | full day-before OK}}
- **Assumptions:** {{concise notes}}

## Shortlist (Top 5 to 8)

#### 1) **{{Option Name}}** [tags: {{3-5 lowercase-hyphenated}}; format: {{format}}; active: ~{{X}} min (est); effort: {{low|med|high}}]
**Description:** {{what it actually is + eating experience + what distinguishes it + familiar anchor if useful}}
**Flavor profile:** richness {{light|med|rich}}; acidity {{low|med|high}}; heat {{none|low|med|high}}; notes: {{2-4}}; texture: {{1-2}}
**Make-ahead:** {{what}}. **Hold/Reheat:** {{how + cue; use Hold for party/grazing}}
**Watch:** {{research-derived failure mode / guardrail}}. **Why it fits:** {{goal + occasion + owned gear + active health/Meal Prep fit if applicable}}
**Source:** {{Blog|YT|IG|Forum|Authoritative}}. [{{n}}]

{{Repeat cleanly for 5 to 8 total options.}}

## Runner-Ups (5 to 10)
- **{{Option Name}}** — {{one-liner hook + key technique/protein or why bumped}}{{optional [n] only if traceable to browsed pool}}

## Pick First / If You Want...
{{4-7 concrete chooser rules routing to specific option numbers, e.g., fastest path to food, lowest coordination, best make-ahead/holding/freezer, minimal cleanup, most impressive for effort, easiest swap.}}

<!-- INCLUDE WHEN >=6 shortlist options OR meaningful holding/storage/coordination tradeoffs exist -->
## Comparative Matrix
| Option | Format | Active (est) | Effort | Make-ahead | Hold/Reheat | Biggest Watch | Why It Fits |
|---:|---|---:|---|---|---|---|---|
| 1 | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} | {{...}} |

<!-- OMIT ENTIRELY IF NO EXTERNAL BROWSING OCCURRED -->
## Sources
1. {{Plain URL by default; if meal-prep is active, include Source Name, URL, type, region when known, and why used, marking secondary triangulation sources as [secondary].}}
</output_template>
