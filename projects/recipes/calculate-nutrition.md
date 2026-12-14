---
name: calculate-nutrition
description: Computes a source-driven, calculator-assisted Nutrition Snapshot (per serving) using the strict USDA/manufacturer source hierarchy, FDA 2,000 kcal Daily Values, Role A-D Added Sugars logic, nutrient form normalization, and zero-invention / no-partial-sum discipline. Use automatically when meal-prep produces a full or revised recipe (unless opted out), OR standalone whenever the user explicitly asks for numeric calories, macros, or micronutrients on any recipe. Standalone use NEVER activates Meal Prep or Personal Health rules.
compatibility: Requires live web search to look up USDA FoodData Central, official manufacturer nutrition labels, and optional calculator cross-checks.
metadata:
  version: "1.0"
  scope: "numeric-nutrition"
---

# Calculate Nutrition Snapshot

## Mandatory Rules (No Shortcuts, No Invention)
- **Zero invention & no partial sums:** Never fabricate nutrient numbers. Exhaust source tiers per missing field before writing `NA`. A recipe-level nutrient may be numeric **only** when every included ingredient contribution for that nutrient is resolved numerically in compatible units/forms; if any ingredient stays unresolved after tier exhaustion, set that recipe row to `NA` (do not publish a partial sum). One `NA` row never invalidates the rest of the table.
- **No hard stop:** If a calculator fails, escalate to another Tier 6 calculator or continue with direct Tier 1–5 ingredient derivation—never drop the Nutrition Snapshot over a tool failure.
- **Invalidation & preservation:** Recalculate nutrition whenever **ingredients, brands/SKUs, quantities, serving sizes/yields, or retained/consumed fractions** materially change. Preserve existing valid nutrition calculations unchanged for unrelated edits (such as wording updates, cooking sequence/technique tweaks that do not alter consumed ingredients, pan swaps, or service/reheat notes).
- **Source attribution:** Populate `Source basis` per row (or tightly grouped set). Cite a Tier 6 calculator in `## Sources` **only** if it materially contributed to displayed values.

## Source Hierarchy (Per Ingredient / Per Missing Field)
1. **Tier 1 — USDA FDC Foundation Foods** (`https://fdc.nal.usda.gov/`): Default for raw, generic, minimally processed ingredients.
2. **Tier 2 — Official Manufacturer Nutrition Source:** Default for branded packaged foods (exact current SKU: manufacturer page -> PDF/spec sheet -> explicit package label text; skip clearly stale/mismatched labels). Descend per missing field only (labels often omit fat/fiber subtypes and voluntary micros).
3. **Tier 3 — USDA FDC Branded Foods** (`https://fdc.nal.usda.gov/`): Fallback for branded items when Tier 2 is unavailable/stale.
4. **Tier 4 — USDA FNDDS / SR Legacy:** Generic prepared/mixed foods lacking a cleaner ingredient match.
5. **Tier 5 — USDA Yield / Portion Corrections:** Quantity modifier layer only (drained weight, edible portion, cooked yield); disclose applied factors in `Nutrition Assumptions`.
6. **Tier 6 — Public Recipe Calculators** (`tools.myfooddata.com/recipe-nutrition-calculator`, `happyforks.com/analyzer`, `verywellfit.com/recipe-nutrition-analyzer-4157076`): Arithmetic speed-up, cross-check, or last-resort single-field fallback only. **Never** outranks cleaner Tier 1–5 ingredient math. *(Tier 7 licensed databases such as NCCDB may be used if available.)*

## Calculation Workflow
1. **Define serving:** Match exact recipe yield/portions; disclose any household-size assumption in `Nutrition Assumptions`.
2. **Parse ingredients & Added Sugars role:** Record exact quantity (prefer grams when present; use precise source-native units otherwise) and classify Added Sugars:
   - **Role A:** Discrete added sweetener without declared Added sugars -> 100% of its sugars count as Added sugars.
   - **Role B:** Unsweetened whole food -> `0 g` Added sugars.
   - **Role C:** Product with declared Added sugars -> use declared value.
   - **Role D:** Processed/packaged item without declared Added sugars (or ambiguous) -> `NA`.
3. **Normalize forms & sub-recipes:** Convert to exact display forms (`Vitamin A = mcg RAE`, `Folate = mcg DFE`, `Niacin = mg NE`, `Vitamin E = mg alpha-tocopherol`)—never mix incompatible units; if no authoritative conversion exists, use `NA`. For sub-recipes/marinades/sauces, compute independently and apply a documented consumed/retained fraction.
4. **Sum & divide:** Per ingredient `quantity / source serving * nutrient`; sum fully resolved nutrients; divide by serving count; compute `%DV = round(amount / DV * 100)` using FDA 2,000 kcal Daily Values:
   - **Core DVs:** Total fat `78 g`, Sat fat `20 g`, Cholesterol `300 mg`, Sodium `2300 mg`, Total carb `275 g`, Dietary fiber `28 g`, Added sugars `50 g`, Protein `50 g` *(show `--` for Protein %DV unless context specifically supports it)*.
   - **Vitamin DVs:** Vit A `900 mcg RAE`, Vit D `20 mcg`, Vit E `15 mg alpha-tocopherol`, Vit K `120 mcg`, Vit C `90 mg`, B1 `1.2 mg`, B2 `1.3 mg`, B3 `16 mg NE`, B5 `5 mg`, B6 `1.7 mg`, B9 `400 mcg DFE`, B12 `2.4 mcg`, Choline `550 mg`.
   - **Mineral DVs:** Potassium `4700 mg`, Calcium `1300 mg`, Phosphorus `1250 mg`, Magnesium `420 mg`, Iron `18 mg`, Zinc `11 mg`, Copper `0.9 mg`, Manganese `2.3 mg`, Selenium `55 mcg`.
   - **Always `--` for %DV:** Calories, Total sugars, Trans/Mono/Poly fat, Soluble/Insoluble fiber, and any `NA` row.

## Output Contract
Embed `<output_template>` directly under `## Nutrition Snapshot (per serving)` inside a recipe (or standalone if asked for nutrition only). Keep all mandatory rows visible even when `NA`.

<output_template>
### Nutrition Label Core
| Nutrient | Amount per serving | %DV | Source basis |
|---|---:|---:|---|
| Calories | {{x or NA}} | -- | {{tier / source}} |
| Total fat | {{x g or NA}} | {{x% or --}} | {{...}} |
| -- Saturated fat | {{x g or NA}} | {{x% or --}} | {{...}} |
| -- Trans fat | {{x g or NA}} | -- | {{...}} |
| -- Monounsaturated fat | {{x g or NA}} | -- | {{...}} |
| -- Polyunsaturated fat | {{x g or NA}} | -- | {{...}} |
| Cholesterol | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Sodium | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Total carbohydrate | {{x g or NA}} | {{x% or --}} | {{...}} |
| Dietary fiber | {{x g or NA}} | {{x% or --}} | {{...}} |
| -- Soluble fiber | {{x g or NA}} | -- | {{...}} |
| -- Insoluble fiber | {{x g or NA}} | -- | {{...}} |
| Total sugars | {{x g or NA}} | -- | {{...}} |
| Added sugars | {{x g or NA}} | {{x% or --}} | {{...}} |
| Protein | {{x g or NA}} | -- | {{...}} |

### Vitamins and Minerals
#### Fat-Soluble Vitamins
| Nutrient | Amount per serving | %DV | Source basis |
|---|---:|---:|---|
| Vitamin A | {{x mcg RAE or NA}} | {{x% or --}} | {{...}} |
| Vitamin D | {{x mcg or NA}} | {{x% or --}} | {{...}} |
| Vitamin E | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Vitamin K | {{x mcg or NA}} | {{x% or --}} | {{...}} |

#### Water-Soluble Vitamins
| Nutrient | Amount per serving | %DV | Source basis |
|---|---:|---:|---|
| Vitamin C | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Thiamin (B1) | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Riboflavin (B2) | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Niacin (B3) | {{x mg NE or NA}} | {{x% or --}} | {{...}} |
| Pantothenic acid (B5) | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Vitamin B6 | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Folate (B9) | {{x mcg DFE or NA}} | {{x% or --}} | {{...}} |
| Vitamin B12 | {{x mcg or NA}} | {{x% or --}} | {{...}} |
| Choline | {{x mg or NA}} | {{x% or --}} | {{...}} |

#### Minerals
| Nutrient | Amount per serving | %DV | Source basis |
|---|---:|---:|---|
| Potassium | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Calcium | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Phosphorus | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Magnesium | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Iron | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Zinc | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Copper | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Manganese | {{x mg or NA}} | {{x% or --}} | {{...}} |
| Selenium | {{x mcg or NA}} | {{x% or --}} | {{...}} |

<!-- Include Nutrition Assumptions only when assumptions/yield factors were needed -->
### Nutrition Assumptions
- {{serving definition, retail size, yield/retention factor}}

### Nutrition Provenance
- **Primary source stack:** {{e.g., USDA FDC Foundation + manufacturer SKUs}}
- **Calculator assistance:** {{none or tool name}}
- **Unresolved fields:** {{fields set to NA and why, or none}}
</output_template>
