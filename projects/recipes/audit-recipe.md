---
name: audit-recipe
description: Audits a recipe, options shortlist, or recipe revision for structural, culinary, equipment, timing, source, nutrition, and constraint-isolation defects, returning a severity-ordered issue list and optional full corrected re-emit. Use when the user asks to audit, QA, validate, double-check, or find problems in a recipe artifact. Do not use for drafting a new recipe (use write-recipe) or diagnosing a real-world cook failure (use revise-recipe).
compatibility: Uses connected project skills and live web search when verifying questionable sources, food-safety claims, or nutrition provenance.
metadata:
  version: "1.0"
  scope: "artifact-audit"
---

# Audit Recipe Artifact

## Mandatory Steps (Do Not Skip)

1. **Identify scope & active constraints first:**
   - Determine artifact type: `Options` (audit against `find-options.md`), `Full Recipe` (audit against `write-recipe.md`), or `Revision` (audit against `revise-recipe.md` + `write-recipe.md`). If mixed/unclear, treat as `Full Recipe`.
   - Recover all thread constraints, explicit user overrides, and which modifier skills (`meal-prep`, `personal-health`, `calculate-nutrition`) are legitimately active vs. inactive.
   - Default output is **issue list only**; emit a corrected full artifact only when explicitly requested.

2. **Run all applicable defect checks (never claim "no issues" before finishing every check):**
   - **Template & structural compliance:** Verify required sections/order, tag counts (`3–5` options / `3–8` recipe), `>=4` instruction steps, heat+time+cue on every heat step, `>=2` recovery branches, final taste-adjust loop, 2–4 troubleshooting entries, 2–4 variations (unless omitted), and active ASCII/`deg F` contract if `meal-prep` is active.
   - **Parity & internal contradictions:** Every ingredient in `Instructions` appears in `Ingredients` and exactly once in `Grocery List` (no empty aisle headings, no duplicates); allergens match ingredients; temperatures, yields, variations, make-ahead, and reheat notes do not contradict each other.
   - **Equipment, geometry & physics (`MAIN.md`):** Every tool matches the owned kitchen inventory or a valid owned substitute (ASCII punctuation normalization is not a substitution); dark-metal (`-25 deg F` / 5 min early) and glass (`+5–10 min`) calibrations applied; ceramic nonstick never used for high-heat searing/broiling; vessel capacity, layer depth, crowding, and multi-pan batching match stated yield.
   - **Timing, holding & storage plausibility:** `Active + Inactive + Cook ~= Total` (flag gaps > ~10 min unless parallel overlap explains them); step times match geometry/heat; fridge/freezer/thaw/reheat paths are coherent and food-safe (rapid shallow cooling + corroborated safety claims when `meal-prep` is active).
   - **Sources & no-inference (`MAIN.md`):** Mode-appropriate distinct source families, strict dedup, platform variety, Regional Anchor/origin-language when applicable, comment-mined guardrails, `[secondary]` triangulation only, resolving `[n]` markers, exact no-browse handling when unsourced, and zero invented citations (**Critical**).
   - **Constraint carry-forward & strict isolation:** Explicit locks/overrides preserved; active `meal-prep` / `personal-health` rules honored (fructans not smuggled in via powders/sauces/aromatics; poultry/dairy/residue/sweets/salt/sodium rules met; no inactive modifier rules leaked into an ordinary recipe; memory alone did not activate Meal Prep or Personal Health).
   - **Nutrition provenance (when `calculate-nutrition` is present/required):** Mandatory Core + Vitamin/Mineral tables present, strict source-tier hierarchy (Tier 2 manufacturer -> Tier 3 USDA Branded -> Tier 6 calculator fallback), Role A–D Added Sugars, `NA` + `--` rules, **no partial sums** silently dropping unresolved ingredients, serving count matches yield, Source basis & Provenance present, calculator cited in Sources only if it contributed, and zero invented nutrient numbers (**Critical**).

3. **Assign severity & group shared root causes:**
   - **Critical:** Likely cook failure, food-safety risk, fabricated citation or nutrition value, or direct violation of an explicit hard constraint (e.g., hidden fructan when `personal-health` is active).
   - **Major:** High reliability risk, silent lock/isolation violation, unowned-gear assumption, broken parity, or major timing/geometry/reheat error.
   - **Minor:** Clarity, formatting, or low-risk polish issue that does not block cooking.

## Output Contract
Emit issues ordered `Critical -> Major -> Minor` using `<output_template>`. If corrected re-emit was requested, apply all Critical + Major fixes (and Minor fixes that improve clarity without breaking intent), re-emit the complete artifact using its owning skill's `<output_template>`, and append the one-line fix summary—never emit internal audit reasoning.

<output_template>
## Audit Summary
- **Artifact:** {{Options | Full Recipe | Revision}}
- **Active modifiers checked:** {{none | meal-prep | personal-health | calculate-nutrition}}
- **Counts:** {{X}} Critical | {{Y}} Major | {{Z}} Minor

## Issues
<!-- Repeat severity-ordered; if zero defects found after all checks, write: "No issues found." -->
- **ISSUE-{{N}} [{{Critical | Major | Minor}}] — {{Location}}:**
  - **Problem:** {{specific mismatch or defect}}
  - **Why it matters:** {{concrete cooking, safety, or compliance consequence}}
  - **Required fix:** {{exact correction}}

<!-- INCLUDE ONLY WHEN USER EXPLICITLY REQUESTED CORRECTED RE-EMIT -->
## Corrected Artifact
{{Complete re-emitted artifact following find-options.md / write-recipe.md / revise-recipe.md output contract verbatim.}}

`[{{N}} Critical, {{N}} Major, {{N}} Minor fixes applied; {{N}} Minor issues noted but not applied.]`
</output_template>
