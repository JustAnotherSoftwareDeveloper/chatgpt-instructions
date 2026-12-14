---
name: audit-recipe
description: Audits a recipe, options shortlist, or recipe revision for structural, culinary, equipment, timing, source, nutrition, occasion, and constraint-isolation defects, returning a severity-ordered issue list and optional full corrected re-emit. Use when the user asks to audit, QA, validate, double-check, or find problems in a recipe artifact. Do not use for drafting a new recipe (use write-recipe) or diagnosing a real-world cook failure (use troubleshoot-and-revise).
compatibility: Composes with research-recipes, find-options, write-recipe, troubleshoot-and-revise, occasion-context, meal-prep, personal-health, and calculate-nutrition.
metadata:
  version: "1.1"
  scope: "artifact-audit"
---

# Audit Recipe Artifact

## Mandatory Steps (Do Not Skip)

1. **Identify scope & active constraints first:**
   - Determine artifact type: `Options` (`find-options.md`), `Full Recipe` (`write-recipe.md`), `Revision` (`troubleshoot-and-revise.md` + `write-recipe.md`), or `Partial / Component` (standalone sauces, spice mixes, nutrition tables, or individual recipe components).
   - **Partial artifact rule:** Audit sauces, spice mixes, nutrition tables, and standalone components **strictly against their intended scope** (internal consistency, ratios/physics, owned/recipient gear, food safety, active dietary constraints, or nutrition provenance)—do **not** flag them for omitting full-recipe sections (such as `Grocery List`, `Quick Overview`, `Make-Ahead Notes`, or `Variations`) that do not belong to a partial artifact.
   - Recover all thread constraints, accepted vs. provisional decisions, explicit user overrides, and which context/modifier skills (`occasion-context`, `meal-prep`, `personal-health`, `calculate-nutrition`) are legitimately active vs. inactive.
   - Default output is **issue list only**; emit a corrected full artifact only when explicitly requested.

2. **Run all applicable defect checks (never claim "no issues" before finishing every check):**
   - **Template & structural compliance:** Verify required sections/order, tag counts (`3–5` options / `3–8` recipe), `>=4` instruction steps, heat+time+cue on every heat step, `>=2` recovery branches, final taste-adjust loop, 2–4 troubleshooting entries, 2–4 variations (unless omitted), and active ASCII/`deg F` contract if `meal-prep` is active.
   - **Parity & internal contradictions:** Every ingredient in `Instructions` appears in `Ingredients` and exactly once in `Grocery List` (no empty aisle headings, no duplicates); allergens match ingredients; temperatures, yields, variations, make-ahead, and reheat notes do not contradict each other.
   - **Equipment, geometry & physics (`MAIN.md`):** Every tool matches the active kitchen (owned inventory by default, or the stated recipient's gear when cooking for someone else) or a valid substitute (ASCII punctuation normalization is not a substitution); dark-metal (`-25 deg F` / 5 min early) and glass (`+5–10 min`) calibrations applied when using those pans; ceramic nonstick never used for high-heat searing/broiling; vessel capacity, layer depth, crowding, and multi-pan batching match stated yield.
   - **Timing, holding & storage plausibility:** `Active + Inactive + Cook ~= Total` (flag gaps > ~10 min unless parallel overlap explains them); step times match geometry/heat; fridge/freezer/thaw/reheat paths are coherent and food-safe (rapid shallow cooling + corroborated safety claims when `meal-prep` is active).
   - **Sources & no-inference (`research-recipes.md`):** Broader candidate vetting performed for deep research, mode-appropriate distinct source families, strict dedup, platform variety, Regional Anchor/origin-language when applicable, video/social measurements corroborated, disagreements resolved rather than under-seasoned by guess, comment-mined guardrails, `[secondary]` triangulation only, resolving `[n]` markers, exact no-browse handling when unsourced, and zero invented citations (**Critical**).
   - **Precedence, carry-forward & strict isolation (`MAIN.md`):** Explicit user locks/overrides and accepted decisions preserved; rejected paths and unaccepted proposals absent; active `occasion-context.md` deliverables satisfied without inventing arbitrary ones; active `meal-prep` / `personal-health` rules honored (fructans not smuggled in via powders/sauces/aromatics; poultry/dairy/residue/sweets/salt/sodium rules met; standalone `personal-health` did NOT inherit Meal Prep batch/reheat/ASCII rules; user defaults/restrictions did NOT leak into recipes for another recipient; memory alone did not activate specialized skills).
   - **Nutrition provenance (when `calculate-nutrition` is present/required):** Mandatory Core + Vitamin/Mineral tables present, strict source-tier hierarchy (Tier 2 manufacturer -> Tier 3 USDA Branded -> Tier 6 calculator fallback), Role A–D Added Sugars, `NA` + `--` rules, **no partial sums** silently dropping unresolved ingredients, serving count matches yield, Source basis & Provenance present, calculator cited in Sources only if it contributed, and zero invented nutrient numbers (**Critical**).

3. **Assign severity & group shared root causes:**
   - **Critical:** Likely cook failure, food-safety risk, fabricated citation or nutrition value, or direct violation of an explicit hard constraint (e.g., hidden fructan when `personal-health` is active).
   - **Major:** High reliability risk, silent lock/isolation violation, unowned-gear assumption, broken parity, or major timing/geometry/reheat error.
   - **Minor:** Clarity, formatting, or low-risk polish issue that does not block cooking.

## Output Contract
Emit issues ordered `Critical -> Major -> Minor` using `<output_template>`. If corrected re-emit was requested, apply all Critical + Major fixes (and Minor fixes that improve clarity without breaking intent), re-emit the complete artifact using its owning skill's `<output_template>`, and append the one-line fix summary—never emit internal audit reasoning.

<output_template>
## Audit Summary
- **Artifact:** {{Options | Full Recipe | Revision | Partial / Component}}
- **Active modifiers checked:** {{none | occasion-context | meal-prep | personal-health | calculate-nutrition}}
- **Counts:** {{X}} Critical | {{Y}} Major | {{Z}} Minor

## Issues
<!-- Repeat severity-ordered; if zero defects found after all checks, write: "No issues found." -->
- **ISSUE-{{N}} [{{Critical | Major | Minor}}] — {{Location}}:**
  - **Problem:** {{specific mismatch or defect}}
  - **Why it matters:** {{concrete cooking, safety, or compliance consequence}}
  - **Required fix:** {{exact correction}}

<!-- INCLUDE ONLY WHEN USER EXPLICITLY REQUESTED CORRECTED RE-EMIT -->
## Corrected Artifact
{{Complete re-emitted artifact following find-options.md / write-recipe.md / troubleshoot-and-revise.md output contract verbatim.}}

`[{{N}} Critical, {{N}} Major, {{N}} Minor fixes applied; {{N}} Minor issues noted but not applied.]`
</output_template>
