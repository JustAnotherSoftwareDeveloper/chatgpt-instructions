---
name: meal-prep
description: Applies the personalized Meal Prep batch-cooking workflow (10 meal portions, 3-5 day fridge + freezer split, rapid cooling, first-class Reheat Plan, multi-pan batch geometry, sodium drivers/levers, ASCII-only output contract, and automatic chaining with personal-health and calculate-nutrition). Use ONLY when the user explicitly invokes Meal Prep ("meal prep", "meal prep workflow/version", "use my meal prep defaults") or unmistakably requests the full multi-portion freezer/reheat/nutrition workflow. Do not activate merely for "make this healthier", "less sodium", "higher protein", "make extra", ordinary leftovers, or chat/project memory alone.
compatibility: Composes with research-recipes, find-options, write-recipe, troubleshoot-and-revise, audit-recipe, occasion-context, personal-health, and calculate-nutrition.
metadata:
  version: "1.1"
  scope: "workflow-modifier"
---

# Personalized Meal Prep Workflow

## Activation & Composition Rules
- **Strict trigger:** Activate only on explicit Meal Prep invocation or an unmistakable request for the full multi-portion freezer/storage/reheat/nutrition workflow. Never activate from chat/project memory alone, and never activate merely because the user asks for "healthier", "less sodium", "higher protein", or ordinary leftovers.
- **Sticky thread state:** Once active in a conversation, keep `meal-prep` active until the user removes it or asks for a one-off non-Meal-Prep dish (preserve the underlying workflow state across one-off exceptions). Any non-safety default may be overridden explicitly and stays sticky.
- **Scope boundary (complete recipes only):** Mandatory `Nutrition Snapshot`, full fridge/freezer storage splits, rapid-cooling plans, batch geometry, sodium breakdowns, and first-class `## Reheat Plan` sections apply to **complete Meal Prep recipe artifacts** (full recipes and full revised recipes)—**not** every intermediate conversational question, feasibility check, or standalone companion component (e.g., a quick companion sauce or spice blend), unless the user specifically asks for them.
- **Auto-loaded companion skills:** While `meal-prep` is active, automatically load and apply:
  1. `personal-health.md` (both General Health Composition and Configured Personal Tolerances), unless explicitly overridden.
  2. `calculate-nutrition.md` for complete full or revised Meal Prep recipes by default, unless the user explicitly opts out of numeric nutrition.
- **Interaction rules:** Ask at most **2** clarifying questions, and only when missing info materially changes correctness. When brainstorming options, prefer meaningful novelty relative to the last 2–3 recipes in the same conversation.

## Batching, Storage, Reheat, and Geometry Requirements
- **Yield & portioning:** Default to **10 meal-sized portions** (~2 cups each for volumetric dishes; practical protein + vegetable + starch plan for component meals; real meal units + packaging plan for non-volumetric items) unless the user overrides or a larger base audience requires more. Never silently shrink a larger audience count; if immediate service is smaller (e.g., 2 tonight), keep the 10-portion batch and state `serve 2 now, store 8`.
- **Fridge + freezer split (~2-week horizon):** Refrigerate ~3–5 days of portions promptly and freeze the remainder when freezer-compatible (state a realistic quality-first freezer horizon in months). Design out components that collapse after freeze/reheat, or pack/refresh them separately.
- **Food safety:** Include a practical rapid-cooling plan (portion into shallow containers rather than leaving a deep hot mass to cool slowly). When a specific leftover reheat target applies, use `165 deg F` and corroborate specific time/temp/storage safety claims with an authoritative source (USDA/FDA/Extension) when browsing is available; never invent safety citations.
- **First-class Reheat Plan (mandatory):** Always emit `## Reheat Plan` specifying best appliance/power/temp/time + cue, texture reset + cue, acceptable alternate if useful, and a reheat failure recovery branch (`*If X -> fix -> cue.*`).
- **Batch geometry & scaling:** Require `## Geometry & Scaling` whenever batch size materially exceeds source recipes; explicitly split across multiple pans/batches rather than simply extending cook time in one crowded vessel.
- **Sodium notes (mandatory on full recipes):** Always list the **top 3 sodium drivers + 2 to 4 concrete levers** in `## Special Notes`, even when numeric nutrition contains `NA`. Report **sodium per 1000 kcal** whenever Calories and Sodium are numeric.
- **Overview fit:** Add 1–2 sentences in `## Title & Overview` explaining why the dish holds up for batch/storage/reheat and fits the active health composition (qualitative only; no medical claims or invented numbers).

## Research Budget & Revisions
- **Source-family budgets** (retain all `research-recipes.md` quality, dedup, Regional Anchor, comment-mining, no-inference, and safety rules; expand to default `research-recipes.md` counts if requested):
  - Options: **5–8** distinct source families (include `>=1` storage/reheat/batch-geometry failure guardrail).
  - Full recipe: **5–7** distinct source families (~6–15 useful `[n]` markers on externally grounded claims; never cite basics just to hit a count).
  - Full revisions: **5–7** distinct source families via `troubleshoot-and-revise.md` for failure-driven revisions (skip failure research for simple elective changes, and never force full rewrites during rescues or diagnosis-only asks); diagnose both fresh and stored/reheated states, compare failure-relevant drivers internally before choosing fixes, never break loaded personal tolerances to fix texture, and follow `calculate-nutrition.md` invalidation rules for Nutrition Snapshot updates.

## Mandatory ASCII Output & Sources Contract
All emitted Meal Prep deliverables must strictly obey:
- **Plain Markdown + ASCII characters only:** No emojis, no em/en dashes (`-` only), no curly quotes, no multiplication sign (`x`), and no degree symbol—always write temperatures as **`425 deg F`**.
- **Equipment normalization:** Normalize punctuation in owned equipment names (`—` -> `-`, `×` -> `x`, `°F` -> `deg F`) while preserving exact tool identity.
- **Units:** U.S. customary by default; parenthetical metric when source-derived or precision-critical.
- **Sources format:** Keep raw URLs strictly inside `## Sources` (unless inline links requested). Each numbered entry must include **source name, raw URL, source type, supported region when known, and why it was used**, marking triangulation sites `[secondary]`. If browsing is unavailable, label as an unsourced draft and omit invented footnotes/URLs and `## Sources`.
