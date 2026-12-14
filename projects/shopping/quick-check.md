---
name: quick-check
description: Performs a focused, compact verification of one named physical product, model, or concrete listing—covering spec/compatibility sanity, "is this good/worth it?", red flags, deal/price checks, or where to buy that exact item. Use when the user names one specific product/model/listing and wants a targeted verdict without full-market research. Do not use for broad open-market recommendations or shortlists (use research-products), multi-tier price mapping (use map-price-tiers), brand/retailer comparisons (use research-vendors), or QA audits (use audit-shopping).
compatibility: Composes with research-shopping, domain-guides, and (when live pricing, deal quality, seller trust, or where-to-buy is in scope) evaluate-pricing-and-sellers.
metadata:
  version: "1.3"
  scope: "single-target-quick-check"
---

# Quick Product or Listing Check

## Mandatory Steps (Do Not Skip)

1. **Lock exact target & apply hard gates first:** Establish exact model, variant, generation, size, region, and condition (plus seller of record, fulfillment party, normalized USD total, and bundle for a concrete listing). If identity stays too uncertain for the asked judgment, state exactly what needs confirmation rather than guessing. Check hard gates immediately (compatibility, fitment, recalls, strict budget, US shipping, explicit red lines) and surface any failure up front.
2. **Focus research on the narrow ask (`research-shopping.md` + `domain-guides.md`):** Consult relevant section(s) of `domain-guides.md` as research assistance (multiple domains may combine). Identify the narrow decision questions that actually settle the user's ask (identity/fit? core performance match? long-term reliability/repairability/recurring failure modes? legitimate deal/channel?). Start around `2–4` independent entities and continue until `research-shopping.md`'s stopping condition is met—seeking independent corroboration for consequential quality/reliability claims whenever credible corroboration exists, applying substantive review/reliability rigor, and weighing relevant `MAIN.md` purchasing preferences as meaningful evaluation criteria.
3. **Run deal / where-to-buy check (when in scope):** Load `evaluate-pricing-and-sellers.md` to establish normal street baseline, normalize US-shipping offer total, classify offer risk (`Exclude / High Risk / Acceptable / Preferred`), verify provenance via Level A/B, apply the `>=20%` price-anomaly trigger if tripped, and compare `>=2` `Acceptable` US-shipping offers when advising where to buy—keeping product quality, value, seller quality, and deal quality distinct.
4. **Scope-escalation triggers (not completeness caps):** Use up to **2 outside comparables** if needed to anchor value or a major tradeoff. **Escalate (or recommend escalating) to `research-products.md`** when answering responsibly requires `>4` distinct decision questions, `>2` outside comparables, broad market mapping, or resolving deep identity/evidence ambiguity beyond single-target scope.
5. **Conclude directly:** Give an immediate verdict (suitable/unsuitable, compatible/incompatible, strong/weak deal, or exact preference boundary if taste decides).

## Output Contract
Emit the compact structure inside `<output_template>`, replacing all `{{...}}` slots. Skip comparison tables unless 1–2 outside comparables genuinely clarify the verdict.

<output_template>
## Direct Answer
{{Immediate verdict for the exact named product/listing.}}

**Confidence:** {{High | Medium | Low — 1-line basis tied to verified evidence}}

## Key Reasons
{{2–4 concise, decision-changing reasons:}}
- {{Reason 1}}
- {{Reason 2}}

## Primary Caveat / Unknown
{{Most important unresolved risk, limitation, or identity gap—or "None material."}}

## Price & Seller
{{When a concrete offer, deal check, or where-to-buy is in scope: normal street posture vs. normalized USD offer, deal verdict, seller/fulfillment/provenance/return/warranty note. Omit otherwise.}}

## Broader Research
{{Brief escalation note only if full product research is warranted; otherwise omit.}}

## Sources
{{Concise citations/links. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
