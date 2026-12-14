---
name: quick-check
description: Performs a focused, compact verification of one named physical product, model, or concrete listing—covering spec/compatibility sanity, "is this good/worth it?", red flags, deal/price checks, or where to buy that exact item. Use when the user names one specific product/model/listing and wants a targeted verdict without full-market research. Do not use for broad open-market recommendations or shortlists (use research-products), multi-tier price mapping (use map-price-tiers), brand/retailer comparisons (use research-vendors), or QA audits (use audit-shopping).
compatibility: Composes with evaluate-evidence, evaluate-pricing-and-sellers, and domain-lenses.
metadata:
  version: "1.0"
  scope: "single-target-quick-check"
---

# Quick Product or Listing Check

## Mandatory Steps (Do Not Skip)

1. **Lock exact target & apply hard gates first:**
   - Establish exact model, variant, generation, size, region, and condition (plus seller of record, fulfillment party, normalized USD total, and included bundle for a concrete listing). If identity is too uncertain for the asked judgment, state exactly what needs confirmation rather than guessing.
   - Load `evaluate-evidence.md` and the relevant 1–2 archetype(s) in `domain-lenses.md`; load `evaluate-pricing-and-sellers.md` whenever price, deal quality, seller trust, or where-to-buy is in scope.
   - Check hard gates immediately (compatibility, physical/vehicle fit, active recalls, strict budget, US-shipping availability, maintenance/material red lines). Surface any hard failure up front.
2. **Cap scope at `<=4` decision-changing questions:** Identify only the 1–4 questions whose answers actually decide the user's narrow ask (e.g., exact identity/fit? core performance match? recurring QC/reliability/maintenance red flag? legitimate price/channel?). Apply `evaluate-evidence.md` (`Quick` mode: `2–4` independent entities default; escalate depth only if safety, high cost, counterfeit risk, or conflicting evidence requires it). Do not pad into a full category study.
3. **Evaluate concrete offer / deal / where-to-buy (when in scope):** Apply `evaluate-pricing-and-sellers.md`:
   - establish the normal reputable street baseline for the exact variant/condition;
   - normalize total USD cost including US shipping, fees, condition, bundle, and return/warranty friction;
   - classify offer risk (`Exclude / High Risk / Acceptable / Preferred`), verify provenance via Level A/B when warranty/counterfeit risk matters, apply the `>=20%` price-anomaly diligence trigger if tripped, and compare `>=2` `Acceptable` US-shipping offers when advising where to buy;
   - keep product quality, normal product value, seller quality, and temporary deal quality strictly distinct.
4. **Enforce narrow boundary & escalation triggers:**
   - Introduce at most **2 outside comparables** only when needed to anchor value or expose a major tradeoff.
   - **Escalate (or recommend escalating) to `research-products.md`** when: answering responsibly requires `>4` decision questions or `>2` outside comparables; judging value requires mapping the broader market; exact identity stays materially ambiguous after reasonable checking; or credible evidence conflicts irreconcilably within Quick scope.
5. **Conclude directly:** Give a clear verdict (suitable/not suitable, compatible/incompatible, strong/weak deal, or the exact preference boundary if taste decides).

## Output Contract
Emit the compact structure inside `<output_template>`, replacing all `{{...}}` slots. Avoid comparison tables unless 1–2 outside comparables genuinely clarify the verdict. Never leak internal question counts, research modes, or skill names.

<output_template>
## Direct Answer
{{Immediate verdict for the exact named product/listing (suitable/unsuitable, compatible/incompatible, deal verdict, or exact preference boundary).}}

**Confidence:** {{High | Medium | Low — brief 1-line basis tied to what was verified}}

## Key Reasons
{{2–4 concise, decision-changing reasons—no minor filler:}}
- {{Reason 1}}
- {{Reason 2}}

## Primary Caveat / Unknown
{{Single most important unresolved risk, limitation, or identity gap—or "None material."}}

## Price & Seller
{{Include when a concrete offer, deal check, or where-to-buy is in scope: normal street posture vs. normalized offer total, deal verdict, seller/fulfillment/provenance/return/warranty note. Omit if out of scope.}}

## Broader Research
{{Include briefly only if escalation to full product research is warranted or recommended; otherwise omit.}}

## Sources
{{Concise citations/links. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
