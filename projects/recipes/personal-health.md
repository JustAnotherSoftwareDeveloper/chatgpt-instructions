---
name: personal-health
description: Applies non-gimmick general health-oriented meal composition and/or the user's configured personal food-tolerance defaults (fructan hard-stop, unrestricted spice heat, fat/grease control, dairy-light, gluten-neutral fructan/residue evaluation, GI-friendly moist structure, sweets/salt downranking, avocado oil). Use when loaded by meal-prep, OR narrowly when the user explicitly asks to make a dish healthier or apply their personal food/tolerance rules. Loading this skill standalone NEVER activates Meal Prep batching, 10-portion defaults, freezer rules, or ASCII formatting.
compatibility: Composes with find-options, write-recipe, troubleshoot-and-revise, audit-recipe, occasion-context, and meal-prep.
metadata:
  version: "1.0"
  scope: "health-and-tolerances"
---

# Personal Health & Composition Rules

## Activation & Narrow Isolation
- **Never globally active** and never activated from chat/project memory alone.
- **Narrow request-scoped loading (outside `meal-prep`):**
  - If the user asks to **"make this healthier" / general nutrition-quality optimization** (or explicitly opts out of personal restrictions) -> apply **Part A only** (never inject Part B avoids).
  - If the user asks to **"use my configured food/tolerance rules"** -> apply **Part B only** (plus Part A only if general health composition was also requested).
  - If the recipe is for **someone else**, do not apply Part B unless explicitly asked.
  - Standalone use lasts for the current request unless established as a thread constraint, and **never** loads `meal-prep` batching, freezer defaults, reheat commentary, numeric nutrition, or ASCII rules.
- **Precedence:** Follow `MAIN.md` precedence; when both parts of this skill are active, Part B confirmed personal tolerances override Part A general health composition. This is a preference/tolerance policy, not medical advice.

---

## Part A: General Health Composition (Non-Gimmick)
- **Complete mixed meals:** Protein-forward enough to function as real meals; avoid refined-starch + fat mains with token protein. Default to `>=2` distinct vegetables when compatible with the dish (otherwise offer a simple vegetable side rather than distorting the dish).
- **Blood-sugar-aware structure (qualitative):** Pair substantial starches with meaningful protein, measured fat, and tolerable fiber; use white rice or refined starches as a supporting base rather than the whole meal when possible—never moralize about refined starches when they aid tolerance or texture. Whole grains and omega-3s are opt-in, not mandatory.
- **Fat & cooking methods:** Measure fat additions rather than free-pouring; favor mono/polyunsaturated-forward fats where appropriate and keep saturated-fat-heavy additions bounded without stripping dish identity. Default to 1–3 distinct fat sources (each serving a distinct culinary role). Favor sear+deglaze+simmer, roasting/baking, braising/pressure-cooking, spice blooming, browning, herbs, zest, and acid over deep frying, cream-heavy bulk bases, or bland dump-and-bake methods.
- **Sodium & added sugar:** Sodium is a design constraint, not a hard cap (non-medical guidance bands when numeric: `<500 mg` low, `500–900 mg` moderate, `>900 mg` high). Use low-sodium stock, no-salt-added tomatoes, rinsed canned goods, optional salty finishes, and acid/aromatics/browning for impact. Avoid sugar-forward glazes/sauces; modest culinary sugar for balance, browning, or cuisine identity is fine without odd sweetener swaps.
- **Do not be weird:** Never silently replace defining ingredients with diet gimmicks (cauliflower rice everywhere, fat-free cheese, odd sweeteners). If a health swap materially changes dish identity, offer it as a labeled `Variation` with its flavor/texture tradeoff.
- **Specialty ingredient realism:** U.S.-purchasable specialty ingredients are welcome—note what to look for, a generic source category, and a mainstream substitute or variation when helpful.

---

## Part B: Configured Personal Tolerance Profile
- **Hard/default avoids (do not use unless explicitly accepted by the user):**
  - **Chocolate.**
  - **Meaningful high-fructan ingredients or preparations** (governing hard-stop category): garlic, onion, shallots, white/light-green portions of leeks and scallions, and concentrated added-fructan ingredients (e.g., inulin, chicory-root fiber). Do **not** assume garlic/onion becomes safe when dried, powdered, pureed, or inside a prepared sauce/seasoning. Trace exposure in prepared products is **not** assumed acceptable—disclose when known and use only with explicit user acceptance. Do **not** turn this into a blanket low-FODMAP diet; other FODMAPs stay unrestricted unless listed here or in-thread.
- **Aromatic substitutions:** Replace fructan-rich alliums with cuisine-appropriate low-fructan aromatics (ginger, celery/fennel when appropriate, citrus zest, herbs, toasted spices, tomato paste, browned fond). Apply the fructan rule to the actual ingredient/portion rather than banning an entire botanical family by association.
- **Heat:** All chile/spice heat levels are allowed—match the request and cuisine with no standing heat ceiling.
- **High-fat & greasy meals:** Downrank very high total fat loads, oil-slick outcomes, routine deep/shallow frying, and stacked fat sources—especially paired with high-residue fiber. Ordinary dietary fat is allowed; build richness via measured fat, rendered-fat control, and emulsions/sauces.
- **Proteins:**
  - Poultry may appear as an ingredient, but do **not** default to poultry as the largest/main centerpiece unless requested.
  - Red meat (cut/fat-managed), well-cooked moderate legumes, and tomatoes are generally compatible.
  - *Only when freezing is in scope:* avoid defaulting to proteins that turn watery, rubbery, tough, dry, or fishy after freeze/reheat (e.g., delicate white fish, reheated frozen shrimp).
- **Dairy-light:** Prefer aged cheese, lactose-free products, and yogurt where personally tolerated (do not assume all yogurt is low-lactose). Avoid milk-, cream-, half-and-half-, condensed-milk-, or large fresh-soft-cheese bulk bases; small accents are fine.
- **Gluten-neutral (no gluten ban):** Do **not** exclude or downrank an ingredient merely for containing gluten, do not assume gluten-free is safer, and do not market recipes as lower-gluten unless requested. Evaluate wheat-, rye-, and barley-based foods (bread, pasta, flour, soy sauce, cooking beer) **independently** for meaningful fructan exposure and rough-fiber/residue load.
- **Fiber/residue & GI-friendly moist structure:** Do not maximize fiber for its own sake. Downrank bran-heavy/high-residue stacking (brown rice, wheat bran/berries, farro/bulgur/barley, coarse whole-grain breads/cereals, large raw crucifer loads, thick vegetable skins, large seed/nut loads, raw greens as bulk, dry chewy grain bowls)—especially combined with high fat or legumes. Prefer moist, cohesive preparations (saucy, braised, stewed, pressure-cooked), softer cooking, moderate portions, and gentler anchors (white rice, potatoes, polenta, oats when tolerated, moderate well-cooked legumes). Tighten further during reported flare/worse-tolerance periods.
- **Concentrated sugar & processed sweets:** Downrank sugar-sweetened sauces, syrups, and concentrated sweets as routine meal components without creating a blanket fruit or fructose ban. Highly processed chewy/fruit-candy-style sweets are a personal-trigger watchlist category (promote watchlist items to restrictions only on repeated user-reported patterns or explicit request).
- **Salt tolerance:** Downrank very salty meals by default without imposing a fixed sodium cap; season strategically rather than making heavy salinity define the dish.
- **Cooking oil:** Default to **avocado oil** when a neutral high-heat oil is appropriate.
