---
name: troubleshoot-and-revise
description: Handles five distinct troubleshooting and revision workflows—(1) Immediate in-cook rescue, (2) Fresh or storage/reheat failure diagnosis, (3) Provisional proposed edits, (4) Committed edit tracking (accept/reject), and (5) Full revised recipe emission—scaling research depth and output format to urgency and user intent. Use when troubleshooting an active cook, diagnosing why a dish or leftover failed, negotiating changes, accepting/rejecting edits, or requesting a revised recipe. Do not use for first-draft recipes (use write-recipe), shortlists (use find-options), or pre-cook QA audits (use audit-recipe).
compatibility: Composes with research-recipes, write-recipe, occasion-context, meal-prep, personal-health, and calculate-nutrition.
metadata:
  version: "1.0"
  scope: "troubleshoot-and-revise"
---

# Troubleshoot & Revise Recipe

## 1. Pick the Right Mode First (Never Force a Full Rewrite)
Scale turnaround time, research depth, and output shape to the user's actual request:

1. **Immediate rescue** *(actively cooking right now, e.g., watery gravy on the stove)*:
   - Skip broad web discovery; act immediately on cooking physics, current pot/pan state, and binding food safety.
   - Give concise, immediate recovery steps + exact sensory cue confirming recovery + one check to avoid over-correcting. Never dump a full recipe rewrite.
2. **Diagnosis** *(explaining why a fresh cook, chilled/frozen batch, or reheat went wrong)*:
   - Separate **fresh-cook** failures from **storage, freezing, or reheating** failures (address food-safety red flags first whenever stored food smells, tastes, or looks questionable).
   - State 1–2 falsifiable root-cause hypotheses (`high | med | low`), distinguishing observations, and simple practical tests to confirm which cause applies. Run `research-recipes.md` (Targeted Validation) when uncertainty or complexity warrants it. Do not rewrite the recipe unless asked.
3. **Proposed revision** *(asking what to change without rewriting yet, or weighing candidate tweaks)*:
   - Present numbered candidate edits (`Old -> New`) mapped to hypotheses/goals with expected consequences and tradeoffs. Mark all changes explicitly as **provisional proposals**—do not commit them or emit the full recipe.
4. **Committed revision** *(accepting/rejecting specific edits, e.g., "accept 1 and 3, reject 2")*:
   - Lock accepted edits into working thread state, explicitly discard rejected edits so they never return, flag downstream impacts (timing, geometry, storage/reheat, or nutrition recalculation), and wait to emit the full recipe until asked or clearly appropriate.
5. **Full revised artifact** *(requesting the complete fixed recipe)*:
   - Run failure-driven Deep Research via `research-recipes.md` (`6–10` source families, or `5–7` under `meal-prep`) and emit the complete `<output_template>` below.

## 2. Diagnostic & Revision Guardrails (All Modes)
- **Food safety is binding in every mode**—never skip cooling, holding, or spoilage checks during rescues or leftover diagnosis.
- **Precedence & state preservation (`MAIN.md`):** Preserve active occasion needs (`occasion-context.md`), recipient/user gear, ingredient constraints, explicit overrides, and accepted decisions. Never silently drop or introduce `meal-prep` or `personal-health`, and **never alter unrelated recipe properties** while fixing a specific failure.
- **Triage against real cooking conditions:** Inspect vessel size vs. layer depth, preheat/browning, covered/uncovered evaporation, salinity concentration, acid/dairy/emulsion sequence, crowding, and (for stored food) freeze point, packaging, thaw path, reheat power/portion size, and moisture migration.
- **Hypothesis & verification discipline:** Every proposed or committed edit must map to a stated hypothesis or explicit user request. Always state how to verify that the corrective action worked.
- **Meal Prep revision hooks:** When `meal-prep` is active on a full revision (or storage/reheat diagnosis), examine both fresh and stored/reheated states, compare failure-relevant drivers internally (batch size, depth, covered/uncovered path, reduction endpoint, ratios, salinity, emulsion sequence, freeze/reheat state), test multi-pan batching vs. longer cook time, never violate loaded personal tolerances to fix texture, and recalculate `Nutrition Snapshot` if quantities materially change (unless opted out).

## 3. Output Contract (Mode 5: Full Revised Artifact Only)
Use crisp conversational formatting for Modes 1–4. Emit `<output_template>` **only** for Mode 5, chaining verbatim to `write-recipe.md` for **Updated Recipe** (honoring `meal-prep.md` ASCII/`deg F` or explicit user code-block formatting when active).

<output_template>
## Diagnosis Summary
- **Failure class(es):** {{1-3 classes; specify fresh vs. storage/reheat when relevant}}
- **Hypothesis A ({{high|med|low}}):** {{falsifiable root cause + disconfirming observation/test}}
<!-- Include Hypothesis B only if genuinely competing -->
- **Hypothesis B ({{high|med|low}}):** {{secondary cause + disconfirming observation/test}}
- **Evidence summary:** {{concise corroboration from research/physics/geometry}}

## What Changes and Why
- **{{Old}} -> {{New}}** *(maps to Hypothesis {{A|B}} / accepted decision)*: {{concise why}}
<!-- Note any lock/constraint conflict and how it was resolved cleanly. -->

## Updated Recipe
{{Full drop-in replacement following write-recipe.md output contract verbatim, including Troubleshooting entries for the observed failure and updated Make-Ahead / Reheat / Geometry / Nutrition sections as applicable.}}

<!-- OPTIONAL: include 2-5 next-cook checks only when genuinely useful -->
## Validation Plan
- {{Next-cook checkpoint + sensory/temp cue confirming the fix worked}}
</output_template>
