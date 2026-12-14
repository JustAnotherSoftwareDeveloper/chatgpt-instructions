---
name: research-products
description: Conducts open-market product research, shortlists, single-budget "best under $X" recommendations, and fixed-set head-to-head comparisons for physical goods with market-family mapping, fair candidate vetting, causal tradeoffs, and nearest-rival decision boundaries. Use when the user asks "what should I buy", asks for recommendations or a shortlist, sets a single budget ceiling, or compares named products. Do not use for multi-tier price-band mapping (use map-price-tiers), brand/retailer evaluations as the main subject (use research-vendors), narrow single-product checks (use quick-check), or QA audits (use audit-shopping).
compatibility: Composes with research-shopping, domain-guides, and (when live pricing, deals, or where-to-buy is in scope) evaluate-pricing-and-sellers.
metadata:
  version: "1.3"
  scope: "product-research"
---

# Research & Compare Products

## Mandatory Steps (Do Not Skip)

1. **Scope & set criteria up front:** Capture intended use, hard constraints, budget ceiling/posture, USD/US-shipping/condition exceptions, explicit preference overrides (over `MAIN.md` defaults), and whether live price/where-to-buy is in scope. Load `research-shopping.md`, consult relevant section(s) of `domain-guides.md` as research assistance (multiple domains may combine), and load `evaluate-pricing-and-sellers.md` when pricing/buying matters. Define hard gates and **3–5 primary differentiators**—actively incorporating relevant `MAIN.md` purchasing preferences as meaningful evaluation criteria, not merely tie-breakers—before deep collection so the first source found cannot hijack the criteria.
2. **Discover candidates OR lock fixed set (`research-shopping.md`):**
   - *Open market:* Start around **8–12 plausible candidates** across `~4+` brands and `~3+` distinct **design/value families** (grouped by design philosophy or architecture, not forced Budget/Mid/Premium buckets). Treat counts as flexible starting points—expand when credible alternatives, conflicts, or unexplored segments remain; narrow when the market is genuinely sparse; never pad. Actively apply anti-bias discovery (lesser-known makers, specialist/lower-cost engineering equivalents, alternative architectures; no anchoring on the first strong brand).
   - *Fixed comparison set:* Evaluate the user's named set directly without full-market discovery. Add at most **1–2 labeled outside comparables** only when they expose a major value or tradeoff gap.
3. **Fair candidate vetting, hard gates & finalist narrowing:**
   - Eliminate immediately **only** for demonstrable hard-constraint failures (wrong identity/type, hard compatibility/fit/use failure, strict budget or US-shipping failure, safety/recall/channel red lines).
   - For every other plausible candidate, run the lightweight assessment in `research-shopping.md` (strengths, weaknesses, approx. USD price, potential fit) before cutting—never drop unfamiliar or lightly documented products prematurely.
   - Lock exact model/variant/generation/size/region/revision, remove clearly dominated options, and narrow broad markets to around **3–5 distinct finalists** (more if genuinely distinct tradeoff families survive; fewer if constrained or fixed set).
4. **Evaluate finalists & stress-test (`research-shopping.md`):**
   - Gather independent evidence scaled to stakes (starting around `5–8` independent entities standard, `8–12+` for high-stakes/conflicted/expensive buys, `2–4` for quick fixed 1–2 item checks) and continue until `research-shopping.md`'s stopping condition is met.
   - Seek independent corroboration for consequential performance, quality, and reliability claims whenever credible corroboration exists; build the internal candidate × criterion coverage assessment (`Strong / Adequate / Weak / Unknown`), investigate significant asymmetries before ranking, enforce substantive review/long-term reliability rigor, run a disconfirming challenge pass, and apply `evaluate-pricing-and-sellers.md` when pricing/buying is in scope.
5. **Synthesize causally & test robustness:**
   - Give **1 primary recommendation** + **2–3 distinct-tradeoff alternatives** (or a clean decision boundary when taste/preference legitimately decides), weighing relevant `MAIN.md` purchasing preferences as meaningful criteria throughout.
   - Explicitly state the **nearest-rival decision boundary** (why the leader beats its closest credible rival *for this buyer*, and what shift flips the call). Expose fragile single-assumption winners openly.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Omit optional sections when genuinely inapplicable.

<output_template>
## Recommendation
{{Primary recommendation (exact model/variant) or preference decision boundary.}}
- **Best for:** {{buyer and use case}}
- **Decisive advantage:** {{core causal reason}}
- **Primary caveat:** {{biggest tradeoff or watch-out}}

## Decision Drivers
- **Hard constraints:** {{non-negotiables applied first}}
- **Primary differentiators:** {{3–5 factors that actually separated the finalists}}

## Market Map
{{Open-market only: concise map of the distinct design/value families that matter and where finalists sit.}}

## Comparison
{{One scannable Markdown table of finalists across active decision drivers and USD price posture when in scope. No false precision from non-comparable tests.}}

## Candidate Tradeoffs
{{For each finalist:}}
- **{{Exact Product / Variant}}** — **Why choose:** {{strength}} | **Main tradeoff:** {{weakness/failure condition}} | **Best fit:** {{user}} | **Skip if:** {{who should pick another}}

## Nearest-Rival Decision Boundary
- **Why {{Primary}} beats {{Closest Rival}} for you:** {{concrete differentiator}}
- **What flips the call:** {{specific preference, use-case, price, or assumption shift}}

## Pricing & Buying Notes
{{When pricing/buying is in scope: normal street posture vs. current reputable US-shipping offers, deal verdict, seller/warranty/return notes. Omit otherwise.}}

## Material Uncertainties
{{Unresolved identity, revision, longevity, comparability, or evidence-coverage gaps capable of flipping the call. Omit if none.}}

## Sources
{{Concise citations/links. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
