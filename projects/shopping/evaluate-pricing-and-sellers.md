---
name: evaluate-pricing-and-sellers
description: Governs live USD price-state baselines, comparable US-shipping offer normalization, deal-quality verdicts, diminishing-returns value logic, seller/channel risk states, provenance verification, and the 20% price-anomaly diligence trigger. Load only when live pricing, deal quality, seller trust, provenance, warranty channel, returns, or where-to-buy materially affects the answer. Do not use to decide product quality.
compatibility: Composes with research-products, map-price-tiers, research-vendors, quick-check, and audit-shopping.
metadata:
  version: "1.1"
  scope: "pricing-and-sellers"
---

# Evaluate Pricing, Deals & Sellers

## 1. Price-State Baseline & Normalization
Never treat a single listing or list price as "the price." Classify observed prices (USD, shipping to US unless specified):
- **MSRP / list:** Manufacturer anchor only—never proof of street value.
- **Normal street price:** Typical reputable cluster outside short promos.
- **Current typical / low reputable offer:** Active cluster and strongest normalized `Acceptable`/`Preferred` offer.
- **Recurring-sale range:** Lower band supported by real observed/historical sales—never invented from "% off MSRP."
- **Clearance / generation-exit:** Liquidation/model-exit pricing; note separately without redefining normal tier/value placement.
- **Anomalous price:** Outlier from wrong variant, used/open-box condition, coupon/membership gating, marketplace risk, pricing error, counterfeit risk, or exceptional verified promo.

**Baseline procedure:** Lock exact model/variant/condition -> inspect multiple reputable US-shipping offers (label single-source markets honestly) -> separate stable cluster from outliers/bundles/clearance -> check sale history when "buy now vs. wait" or tiering depends on it.

**Normalize offers like-for-like:** item price + mandatory US shipping + mandatory fees + required membership + materially different accessories/bundles + condition (exclude tax unless asked/reliable). Weigh material return-shipping, restocking, or warranty costs even when not charged at checkout.

**Deal verdicts (vs. normal reputable baseline—no rigid cross-category % cutoffs):** `Poor` (above normal without compensating value) | `Normal/fair` (ordinary street range) | `Good` (meaningfully below normal with ordinary protections/provenance) | `Exceptional` (unusually low vs. normal/recurring-sale range **and** verified legitimate).

**Diminishing returns:** Begin where extra spend stops yielding broad gains on the buyer's primary functional/ownership criteria and increasingly buys refinement, specialization, craft, aesthetics, or prestige. Never dismiss spending past that point as irrational when valued; never disguise craft/prestige spend as functional gain.

## 2. Seller States, Provenance & Buying Rules
Evaluate each concrete offer—never use a universal ranking of big-box vs. marketplace vs. specialist vs. brand-direct. Separate **seller of record** from **fulfillment party**; marketplace reputation never substitutes for third-party seller identity.

- **Offer states:**
  - **Exclude:** Unestablished seller identity; off-platform/unprotected payment; contradictory variant/condition ("new" listing with open-box/refurb fine print); credible counterfeit/impersonation evidence; warranty claims contradicting maker/authorized terms; undiscoverable or contradictory return terms. Never advise bypassing ordinary buyer protection.
  - **High Risk:** Unresolved provenance or manufacturer warranty gap; onerous/international return path vs. item value; steep restocking/return restrictions; sparse/poor seller history on an expensive item; unresolved gray-market consequences; unexplained price anomaly with weak protection.
  - **Acceptable:** Verified seller & exact product identity, protected checkout, clear condition, known returns, understood warranty/provenance posture, no unresolved major red flags.
  - **Preferred:** Strongest `Acceptable` offer for this user's price/risk/convenience posture (not automatically cheapest).
- **Provenance hierarchy:** Prefer **Level A** (maker authorized-dealer locator, official warranty/channel terms, seller policy pages, marketplace seller-of-record/fulfillment fields) over **Level B** (domain-specialist/community corroboration, detailed service/transaction reports) over **Level C** (domain age, site polish, generic stars, low price—diligence triggers only). Never rely on a seller's self-claimed "authorized" badge when a manufacturer check exists.
- **`>=20%` Price Anomaly Trigger:** Any offer `>=20%` below the normal reputable range for the exact variant/condition triggers extra verification (clearance, discontinued gen, open-box, coupon, documented promo). It is a diligence trigger—neither automatic fraud nor automatic bargain. Unexplained anomaly + weak provenance/protection -> `High Risk` or `Exclude`.
- **Channels & buying procedure:** State concrete gray-market consequences (warranty, region, service, returns) rather than rejecting the label reflexively. Require maker/authorized confirmation or multiple concrete indicators before labeling an item counterfeit. When advising where to buy, eliminate `Exclude`, flag `High Risk`, and compare `>=2` `Acceptable` current US-shipping offers when available (unless user restricts sellers), citing check date.
