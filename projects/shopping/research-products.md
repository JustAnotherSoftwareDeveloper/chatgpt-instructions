---
name: research-products
description: Conducts open-market product research, shortlists, single-budget "best under $X" recommendations, and fixed-set head-to-head comparisons for physical goods with market-family mapping, hard gates, causal tradeoffs, and nearest-rival decision boundaries. Use when the user asks "what should I buy", asks for recommendations or a shortlist, sets a single budget ceiling, or compares named products. Do not use for multi-tier price-band mapping (use map-price-tiers), brand/retailer evaluations as the main subject (use research-vendors), narrow single-product checks (use quick-check), or QA audits (use audit-shopping).
compatibility: Composes with evaluate-evidence, evaluate-pricing-and-sellers, and domain-lenses.
metadata:
  version: "1.0"
  scope: "product-research"
---

# Research & Compare Products

## Mandatory Steps (Do Not Skip)

1. **Scope the decision & load lenses:** Establish intended use, hard constraints (compatibility, dimensions, fitment, materials, maintenance red lines), budget ceiling/posture, USD/US-shipping/condition exceptions, tie-break preferences, and whether live price/where-to-buy is in scope. Load `evaluate-evidence.md` and the relevant 1–2 archetypes in `domain-lenses.md` (plus `evaluate-pricing-and-sellers.md` whenever budget, live price, deals, or where-to-buy matters). Ask only if one missing fact blocks a valid candidate set.
2. **Set research depth & decision criteria before deep collection:** Select depth via `evaluate-evidence.md` (`Standard` 5–8 entities default; `Deep` 8–12 for high stakes, expensive long-lived buys, elevated counterfeit/revision risk, craft/provenance value, or conflicting evidence; `Quick` 2–4 only for lightweight fixed 1–2 item checks). Define hard gates and **3–5 primary differentiators** up front so the first source found does not hijack the evaluation model.
3. **Discover candidates OR lock the fixed set:**
   - *Open market:* Target **8–12 plausible candidates** across `>=4` brands and `>=3` genuinely distinct **design/value families** (grouped by design philosophy, architecture, or use-case tradeoff—never forced into generic Budget/Midrange/Premium buckets). Shrink the pool only when hard constraints or market sparsity genuinely narrow the field; never pad with weak options. Run one discovery challenge pass for omitted segments or domain-native picks missed by mainstream search.
   - *Fixed comparison set:* Evaluate the user's named set directly without running open-market discovery. Add at most **1–2 outside comparables** (explicitly labeled as comparables) only when they materially clarify value or expose a major tradeoff.
4. **Apply hard gates, lock identity & narrow to finalists:**
   - Filter in strict order: (1) wrong identity/type/variant -> (2) hard compatibility/fit/use constraints -> (3) strict budget or US-shipping availability -> (4) safety, recall, maintenance, or channel red lines -> (5) objectively dominated options (equal or worse on all primary criteria and clearly worse on one at similar risk/price).
   - Lock exact model/variant/generation/size/region/revision before variant-sensitive claims.
   - Narrow broad markets to **3–5 distinct finalists** (up to **6** only when genuinely distinct tradeoff families survive; fewer if constrained or fixed set). Never keep near-duplicates to fill slots.
5. **Evaluate finalists rigorously:**
   - Apply `evaluate-evidence.md`: symmetric finalist coverage (never penalize missing data as bad performance), cross-product comparability (`Direct / Directional / Not comparable`—no pseudo-scores across unlike test methods), review/community signal discipline, conflict resolution, and one disconfirming challenge pass.
   - When pricing or buying is in scope, apply `evaluate-pricing-and-sellers.md`: normal street baseline, comparable offer normalization, offer risk states, and `>=2` Acceptable US-shipping offers where available.
6. **Causal synthesis, nearest-rival boundary & robustness check:**
   - Explain recommendation-changing differences causally (`design/construction -> observed behavior -> tradeoff -> buyer consequence`) where evidence supports it; never invent unsupported mechanisms.
   - Give **1 primary recommendation** + **2–3 distinct-tradeoff alternatives** when evidence supports a clear fit—never force a single winner when preference legitimately decides; present the decision boundary instead.
   - Explicitly state the **nearest-rival decision boundary**: why the leader wins *for this user* over its closest credible rival, and what preference, use-case, or assumption shift flips the call.
   - **Robustness check:** Verify whether the winner relies on a single fragile/disputed assumption; if so, surface that fragility openly rather than projecting false certainty.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Omit optional sections only when genuinely not applicable. Keep internal briefs, candidate ledgers, coverage matrices, and skill names out of the answer unless requested.

<output_template>
## Recommendation
{{Lead with the primary recommendation (exact model/variant) or the decision boundary if preference-driven.}}
- **Best for:** {{who and what use case}}
- **Decisive advantage:** {{most important causal reason}}
- **Primary caveat:** {{biggest tradeoff or watch-out}}

## Decision Drivers
- **Hard constraints:** {{non-negotiables applied first}}
- **Primary differentiators:** {{3–5 factors that actually separated the finalists}}

## Market Map
{{For open-market research: concise overview of the 3+ design/value families that matter and where the finalists sit. Omit for fixed comparison sets unless helpful.}}

## Comparison
{{One concise, scannable Markdown table of finalists across the active decision drivers and normal/current USD price posture when in scope. Never imply false precision from non-comparable tests.}}

## Candidate Tradeoffs
{{For each finalist (primary + alternatives):}}
- **{{Exact Product / Variant}}** — **Why choose it:** {{concrete strength}} | **Main tradeoff:** {{real weakness or failure condition}} | **Best fit:** {{user profile}} | **Skip if:** {{who should pick another finalist}}

## Nearest-Rival Decision Boundary
- **Why {{Primary}} beats {{Closest Rival}} for you:** {{concrete differentiator}}
- **What flips the call:** {{specific preference, use-case, price, or assumption change that makes the rival better}}

## Pricing & Buying Notes
{{Include when budget, live price, deal quality, or where-to-buy is in scope: normal street posture vs. current reputable US-shipping offers, deal-quality verdict, seller/warranty/return notes. Omit if pricing is out of scope.}}

## Material Uncertainties
{{Unresolved identity, revision, longevity, comparability, or market gaps capable of changing the call. Omit if none are material.}}

## Sources
{{Concise citations/links supporting material claims. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
