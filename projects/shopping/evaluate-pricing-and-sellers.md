---
name: evaluate-pricing-and-sellers
description: Governs live price-state modeling, normal-price baselines, comparable offer normalization, deal-quality verdicts, marginal-spend and diminishing-returns logic, seller/channel risk states, provenance verification, and the 20% price-anomaly diligence trigger. Load whenever current pricing, budgets, deal quality, seller trust, provenance, returns, warranty channel, or where-to-buy affects the answer. Do not use to decide product quality or general research admissibility (use evaluate-evidence).
compatibility: Composes with all shopping workflow skills, evaluate-evidence, and domain-lenses.
metadata:
  version: "1.0"
  scope: "pricing-and-sellers"
---

# Evaluate Pricing, Deals & Sellers

## 1. Price-State Model & Normal-Price Baseline
Never treat a single listing or list price as "the product's price." Classify observed prices (USD, shipping to the US unless specified otherwise):
- **MSRP / list price:** Manufacturer anchor only; never proof of normal street value.
- **Normal street price:** Price or narrow range where reputable sellers routinely offer the exact variant/condition outside brief promos.
- **Current typical reputable range:** Active cluster of comparable `Acceptable` offers.
- **Current low reputable offer:** Strongest current `Acceptable`/`Preferred` offer after full normalization.
- **Recurring-sale range:** Lower band recurring often enough to make waiting realistic—use only with historical/observed evidence, never inferred from "% off MSRP."
- **Clearance / generation-exit price:** Liquidation or model-exit pricing; note it separately without letting it silently redefine long-term tier or value position.
- **Anomalous price:** Outlier possibly driven by wrong variant, used/open-box condition, coupon/membership gating, marketplace risk, pricing error, counterfeit risk, or exceptional verified promo.

**Baseline sequence:** (1) Lock exact model/variant/condition -> (2) inspect multiple reputable US-shipping offers where the market supports them -> (3) separate the stable cluster from outliers, coupons, memberships, bundles, and clearance -> (4) treat MSRP as secondary context only -> (5) check historical/recurring sales when "buy now vs. wait" or tier placement depends on it. Allow a genuine range; if only one legitimate seller exists, label the market single-source.

## 2. Comparable Offer Normalization & Deal Quality
Normalize offers on the same basis before comparing:
- item price + mandatory US shipping + mandatory fees + required membership assumptions + materially different included accessories/bundles + condition differences (exclude sales tax unless asked or reliably known);
- account for material return-shipping, restocking, or warranty/service costs even when not charged at checkout.

**Deal-quality judgment (against normal reputable baseline):**
- **Poor:** Materially above normal reputable range without compensating bundle/service value.
- **Normal / fair:** Within ordinary reputable street range.
- **Good:** Meaningfully below normal range with ordinary buyer protections and provenance.
- **Exceptional:** Unusually low relative to normal/recurring-sale range **and** verified legitimate.

Do not apply fixed percentage cutoffs across categories.

## 3. Marginal-Value & Diminishing-Returns Reasoning
For any meaningful price gap between options, answer concretely:
- What specific capability, reliability, ownership, finish, or service improvement does extra spend buy?
- Which buyer actually notices or values it—and what does **not** improve?
- Is the gap durable at normal street pricing or caused solely by today's sale?
- Is the gain functional, ergonomic/convenience, aesthetic/craft, or prestige/collector?

**Diminishing returns** begin where additional spend stops producing broad gains on the user's primary functional/ownership criteria and increasingly buys refinement, specialization, craft, aesthetics, or collector identity. Never imply spending past that point is irrational when the user explicitly values those traits; never disguise craft/prestige spend as functional superiority.

## 4. Seller & Purchase-Channel Risk
Evaluate each concrete offer rather than using a fixed ranking of big-box vs. marketplace vs. specialist vs. brand-direct. Always separate **seller of record** from **fulfillment party**—marketplace platform reputation never substitutes for third-party seller identity.

### Offer States
- **Exclude:** Default exclusion when any material defect stays unresolved: seller identity unestablished; off-platform/unprotected payment; contradictory model/variant/condition ("new" headline with open-box/refurbished/"new other" fine print); credible counterfeit/impersonation signals; warranty claims contradicting manufacturer/authorized terms; undiscoverable or contradictory return terms. Never recommend bypassing ordinary buyer protection.
- **High Risk:** Possibly legitimate, but carries unresolved material risk: unclear provenance or manufacturer warranty eligibility, onerous/international return path relative to value, steep restocking/return restrictions, sparse/poor seller history on an expensive item, unresolved gray-market consequences, or an unexplained price anomaly paired with weak protection.
- **Acceptable:** Established seller and exact product identity, ordinary protected checkout, clear condition, known return policy, understood warranty/provenance posture, no unresolved major red flags.
- **Preferred:** The `Acceptable` offer with the strongest overall combination of normalized total, returns, warranty/provenance, stock/delivery confidence, and user risk/convenience posture—not automatically the cheapest.

### Provenance Verification Hierarchy
Use the highest level appropriate to the stakes:
- **Level A (Direct authoritative):** Manufacturer authorized-dealer locator or distributor list; official manufacturer warranty/channel rules; seller's own legal/policy pages and protected checkout; official marketplace seller-of-record and fulfillment fields.
- **Level B (Independent corroboration):** Established domain-specialist/community references; independent transaction/service reports with concrete details; consistent long-lived business identity.
- **Level C (Circumstantial only):** Domain age, site polish, generic ratings, social presence, low price, non-identity marketplace badges. Use only to trigger deeper checks—never to override Level A/B.

*Rule:* For warranty- or provenance-sensitive buys, never rely on a seller's self-claimed "authorized" badge when a manufacturer verification path exists.

## 5. Price Anomaly Trigger, Channels & Buying Procedure
- **`>=20%` Price Anomaly Trigger:** Any offer `>=20%` below the normal reputable range for the exact variant/condition triggers extra verification (check authorized clearance, discontinued generation, open-box, coupon, or documented promo). This is a diligence trigger, not proof of fraud or proof of a bargain. Unexplained anomaly + weak provenance/protection -> `High Risk` or `Exclude`.
- **Channel realities:**
  - *Authorized:* Improves warranty/provenance confidence; verify via maker when material, but do not assume authorized is always best value.
  - *Gray market / parallel import:* State actual consequences (warranty loss, regional voltage/accessories, service/return friction, resale) instead of rejecting the label blindly.
  - *Specialist retailer:* Can outperform general retail via curation, pre-ship inspection, setup/service, or provenance—verify actual policies.
  - *Counterfeit escalation:* Require maker/authorized confirmation or multiple concrete distinguishing indicators before calling an item counterfeit; never infer counterfeit status solely from low price or marketplace presence.
- **Where-to-buy procedure:** When buying guidance is in scope: (1) eliminate `Exclude` offers; (2) flag `High Risk` explicitly if mentioned; (3) compare `>=2` `Acceptable` current US-shipping offers when at least 2 exist (unless user restricts the seller set) on normalized total plus returns, warranty/provenance, and stock/delivery confidence; (4) surface only decision-relevant offer details and verify check date.
