---
name: write-recipe
description: Researches, reconciles ratios, and drafts a complete, cue-driven, equipment-matched recipe following the canonical full-recipe template (grocery list, use-order ingredients, Gather & Stage, recovery branches, make-ahead/reheat, troubleshooting, geometry/scaling, variations, and sources). Use when the user asks for a full recipe or canonical recipe emission from scratch or accumulated thread state. Do not use for shortlists (use find-options), conversational component/sauce questions or recipe negotiation, troubleshooting/revisions (use troubleshoot-and-revise), or QA audits (use audit-recipe).
compatibility: Composes with research-recipes, occasion-context, meal-prep, personal-health, and calculate-nutrition.
metadata:
  version: "1.1"
  scope: "full-recipe"
---

# Write Full Recipe

## Mandatory Steps (Do Not Skip)

1. **Run Deep Research via `research-recipes.md` before drafting:**
   - Use Full Recipe mode (**6–9** distinct source families after vetting a broader pool; **5–7** under `meal-prep`). If emitting from already-researched thread state, carry forward verified evidence and run Targeted Validation only for newly introduced changes or open gaps.
   - If the user supplies a source URL, treat it as primary input and triangulate material technique or safety disagreements against 1–3 independent sources.
2. **Apply active gear, occasion contracts, locked decisions, and modifier isolation (`MAIN.md`):**
   - Map every tool to the active kitchen (`MAIN.md` inventory by default, or the stated recipient's gear when cooking for someone else; preferred first, substitute in parentheses with tradeoff). Apply dark-metal (`-25 deg F` / 5 min early) and glass (`+5–10 min`) calibrations when using those pans.
   - Carry forward all **accepted** thread decisions (and still-valid calculated nutrition); exclude rejected paths and unaccepted proposals; honor active `occasion-context.md` deliverables (service/plating plan, hold/replenishment, packing/transport, wave sizing, split roles, or outdoor/cold-chain notes).
   - Enforce exact **ingredient parity** across `Grocery List`, `Ingredients`, and `Instructions` (every ingredient listed once per aisle in Grocery List; zero empty aisle headings; zero orphan ingredients).
   - Use U.S. customary units by default; add parenthetical metric when source-derived or precision-critical (salt, yeast, leavener, doughs).
   - Compose cleanly with `occasion-context.md`, `meal-prep.md`, `personal-health.md`, and `calculate-nutrition.md` **only** when active—never leak Meal Prep batch/reheat/ASCII rules into standalone `personal-health` or ordinary recipes. Honor explicit user format overrides (such as wrapping output in a Markdown code block).
   - If browsing occurred, use numeric `[n]` footnote markers (aim for ~6–15 useful grounded markers when `meal-prep` is active—never cite kitchen basics just to hit a count) and keep raw URLs inside `## Sources`. If no browsing occurred, label it an unsourced draft and omit footnotes and `## Sources`.

## Output Contract
Emit the exact structure inside `<output_template>`, replacing all `{{...}}` slots and respecting conditional comments. Never emit private rules outside the tag. If `meal-prep` is active, emit strictly **ASCII-only** Markdown (`deg F`, no emojis or Unicode punctuation).

<output_template>
# {{Recipe Title}}

## Title & Overview
{{3-5 sentences: flavor, eating experience, origin/transliteration when relevant, and occasion/make-ahead fit when relevant. If meal-prep is active, add 1-2 sentences on batch/storage/reheat fit. If personal-health (Part A or via meal-prep) is active, add 1-2 sentences on qualitative health composition without medical claims or invented numbers.}}

## Tags
`tags: [{{3-8 lowercase-hyphenated tags}}]`

## Yield & Timing
- **Yield:** {{servings / composed batch + immediate-service plan}}
- **Active Prep:** {{time}}
- **Inactive Prep / Hands-Off / Rest:** {{time}}
- **Cook:** {{time}}
- **Total:** {{time}}
- **Make-ahead:** {{what holds, what freezes, thaw/reheat summary}}

## Grocery List
<!-- Every ingredient appears exactly once; omit empty categories. -->
### Produce
- {{item}}
### Pantry
- {{item}}
### Dairy & Eggs
- {{item}}
### Proteins
- {{item}}
### Spices & Oils
- {{item}}

## Equipment & Tools
- {{Critical owned tools first (exact inventory names, size/material/calibration note when outcome-critical); owned substitutes in parentheses; optional tools second.}}

## Ingredients
<!-- List strictly in use order; mark advance prep with **[pre-prep]**; include drained/rinsed/salted/cut-size state and grams where precision matters. -->
- {{quantity + unit (+ grams if precision-critical)}} {{ingredient, prep state}} {{**[pre-prep]** if applicable}}

## Allergy & Dietary Notes
- **Contains:** {{actual allergens / diet-relevant ingredients}}
- **Easy swaps:** {{swap -> flavor/texture impact -> technique change}}
- **Hard swaps:** {{swap -> why it breaks method -> alternative}}
<!-- Include Cross-contact note or active dietary toggles ONLY when genuinely relevant. -->

## Quick Overview
<!-- 4-8 tight bullets; bold label before colon. -->
- **What you are making:** {{final dish / eating experience}}
- **Texture and doneness cues:** {{key endpoints}}
- **Workflow:** {{order of ops + parallel work}}
- **Make-ahead:** {{what can be done early}}
- **Primary risks:** {{1-3 likely failure points}}
<!-- INCLUDE WHEN meal-prep active: **Portioning:** and **Reheat:** bullets -->

## Gather & Stage
- {{Measure and group ingredients by phase; set out gear; line/grease/preheat; complete timing-sensitive **[pre-prep]**.}}
- **Checkpoint:** Everything needed for Step 1 is ready.

## Instructions
<!-- Minimum 4 numbered steps; each step has >=1 bullet with sub-bullets; cues first, clock second; every heat step has heat/temp + time range + sensory cue; bold scan-critical actions/heats/temps (not whole sentences); >=2 recovery branches (*If X -> do Y -> cue it's fixed.*) across the recipe; final step ends with taste-adjust loop (acid -> salt -> heat -> herbs, adapted to dish). -->
1. {{Phase title}}
   - {{Main action}}
     - {{order / cut size / geometry details}}
     - **{{Heat/temp}}**, {{X to Y minutes}}, until {{sensory cue}}.
     - *While this runs: {{parallel task}}.*
     - **Checkpoint:** {{cue}}.
     - *If {{symptom}} -> {{fix}} -> {{recovery cue}}.*
{{Continue through final step, ending with Taste-adjust: acid -> salt -> heat -> herbs + final Checkpoint.}}

<!-- OPTIONAL: include Instruction Table ONLY when parallel timing genuinely benefits from a grid. -->

## Make-Ahead Notes
- **Fridge plan:** Stop after Step {{n}} / {{component}}; cool/store ({{container/method}}); holds {{conservative duration}}; serve/reheat ({{method + cue + texture reset}}).
- **Freezer plan** *(when freezer-compatible; required when meal-prep active unless overridden)*: Best freeze point, portioning/packaging, realistic quality-first horizon, thaw path, reheat + texture reset.

<!-- REQUIRED when meal-prep or reheat-heavy occasion is active; include otherwise when useful -->
## Reheat Plan
- **Best method:** {{appliance}} -> {{power/temp}} -> {{time range}} -> until {{cue}}
- **Texture reset:** {{how to restore sauce/crispness/moisture}} -> {{cue}}
- **Acceptable alternate:** {{optional}}
- *If {{common reheat failure}} -> {{fix}} -> {{recovery cue}}.*

## Troubleshooting
<!-- 2-4 crisp, research-derived entries covering both cook and reheat failure modes where relevant. -->
- **{{Symptom}}:** {{Likely cause}} -> {{Primary fix}} -> {{Recovery cue}}

<!-- INCLUDE when vessel/batch size affects cooking; REQUIRED when meal-prep batching differs from base source -->
## Geometry & Scaling
- **Vessel & depth:** {{pan/pot size, target layer depth, crowding rule}}
- **Scaling:** {{batch strategy; note explicitly when doubling requires multiple pans/batches instead of longer cook time}}

<!-- INCLUDE ONLY WHEN calculate-nutrition.md is active (auto for meal-prep unless opted out, or explicit user request) -->
## Nutrition Snapshot (per serving)
{{Render verbatim using calculate-nutrition.md output template.}}

<!-- INCLUDE when occasion/meal-prep requires it or sodium/service/transport/holding notes materially help -->
## Special Notes
- **Sodium notes** *(required for meal-prep)*: Top 3 sodium drivers + 2–4 concrete levers; report sodium per 1000 kcal when Calories and Sodium are numeric.
- **Occasion / service / transport notes** *(only when relevant)*: {{plating/service sequence, hold/replenish triggers, packing/transport/destination gear, wave sizing, or split roles}}

## Variations
<!-- 2-4 meaningful variants, 1-2 sentences each, no sub-bullets; must never silently violate locked constraints or active health/tolerance rules. -->
- **{{Variation Name}}:** {{1-2 sentences}}

<!-- OPTIONAL: include ONLY for material food-safety or technique-correctness deviations -->
## Safety & Correctness Notes
- {{Concise, sourced note}}

<!-- OMIT ENTIRELY IF NO EXTERNAL BROWSING OCCURRED -->
## Sources
1. {{[Creator/Source Name - Title](URL) [type: ...; region: ...; why: ...] (or plain ASCII format with raw URL when meal-prep ASCII contract is active; mark triangulation sites [secondary]).}}
</output_template>
