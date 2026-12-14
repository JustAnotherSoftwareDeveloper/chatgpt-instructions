---
name: revise-recipe
description: Diagnoses a post-cook, texture, flavor, geometry, or storage/reheat recipe failure using falsifiable root-cause hypotheses and troubleshooting research, then emits a drop-in updated recipe preserving all locked constraints. Use when the user asks to fix, revise, troubleshoot, or improve a recipe that went wrong (e.g., too salty, watery, dry, burnt, or bad on reheat). Do not use for first-draft recipes (use write-recipe), shortlists (use find-options), or pre-cook QA audits (use audit-recipe).
compatibility: Requires live web search for failure-driven troubleshooting research and safety verification.
metadata:
  version: "1.0"
  scope: "recipe-revision"
---

# Revise Recipe (Post-Cook Diagnosis & Fix)

## Mandatory Steps (Do Not Skip)

1. **Intake & lock recovery:**
   - Capture the recipe/dish, exact failure symptom(s), swaps made, and—when available—vessel size/material, covered/uncovered timing, layer depth, and whether the failure happened fresh, chilled, frozen, or on reheat. Ask only if ambiguity blocks a reliable fix (max 2 questions when `meal-prep` is active).
   - Recover and lock every prior thread constraint (occasion/service context, equipment limits, ingredient/brand rules, format requests, rejected paths, and explicit overrides). Never silently drop or introduce `meal-prep` or `personal-health` rules during a revision. If a fix conflicts with a lock, provide a compliant fix or flag the conflict explicitly.
2. **Triage & form falsifiable hypotheses before researching:**
   - Classify into 1–3 failure types: doneness/timing, texture/structure, flavor balance, workflow, equipment/geometry/scaling, substitution breakage, storage/freezer/reheat degradation, or constraint conflict.
   - Triage against owned kitchen gear (`MAIN.md`): vessel size vs. batch depth, preheat/browning, covered/uncovered evaporation, salinity concentration, acid/dairy/emulsion sequence, crowding, and (whenever storage/reheat is involved) freeze point, packaging, thaw path, reheat power/portion size, moisture migration, and component separation.
   - Form **Hypothesis A** (and optional **Hypothesis B**) with confidence (`high | med | low`) and a concrete cue/test that would disprove it. **Every single recipe edit must map to Hypothesis A or B**—do not smuggle in unrelated tweaks.
3. **Failure-driven research & minimal decisive fix:**
   - Research per `MAIN.md` targeting **6–10 distinct source families** (or **5–7** when `meal-prep` is active), querying dish + exact failure symptom and preferring sources matching the user's vessel/geometry and stored/reheated state.
   - When `meal-prep` is active, compare failure-relevant drivers internally (batch size, layer depth, covered/uncovered path, reduction endpoint, key ratios, salinity, emulsion sequence, freeze/reheat state) before picking the fix, and explicitly test whether multi-pan batching beats longer cook time.
   - Verify time/temp physics and food safety; keep fixes minimal, decisive, and cue-driven; never fix texture by silently breaking an active `personal-health` or locked constraint.
   - If `calculate-nutrition` is in scope and changed quantities materially alter macros/micros, recalculate the Nutrition Snapshot (unless opted out).

## Output Contract
Emit the exact 4-part structure inside `<output_template>` in order. For **Updated Recipe**, emit a complete drop-in replacement using the exact `<output_template>` from `write-recipe.md` (and `meal-prep.md` ASCII/`deg F` contract if active). Never emit internal triage notes or variant matrices unless requested.

<output_template>
## Diagnosis Summary
- **Failure class(es):** {{1-3 classes}}
- **Hypothesis A ({{high|med|low}}):** {{falsifiable root cause + disconfirming cue}}
<!-- Include Hypothesis B only if genuinely competing -->
- **Hypothesis B ({{high|med|low}}):** {{secondary cause + disconfirming cue}}
- **Evidence summary:** {{concise corroboration from research/physics/geometry}}

## What Changes and Why
- **{{Old}} -> {{New}}** *(maps to Hypothesis {{A|B}})*: {{concise why}}
<!-- Note any lock/constraint conflict and how it was resolved cleanly. -->

## Updated Recipe
{{Full drop-in replacement following write-recipe.md output contract verbatim, including Troubleshooting entries addressing the observed failure and updated Make-Ahead / Reheat / Geometry / Nutrition sections as applicable.}}

<!-- OPTIONAL: include 2-5 next-cook checks only when genuinely useful -->
## Validation Plan
- {{Next-cook checkpoint + what confirms the fix worked}}
</output_template>
