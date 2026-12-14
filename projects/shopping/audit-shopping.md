---
name: audit-shopping
description: Performs a severity-ordered QA audit of a prior shopping recommendation, draft answer, or (only when explicitly requested) the Shopping project skill files, strictly distinguishing observable defects from unverifiable internal steps. Use when the user asks to audit, QA, verify, or stress-test a shopping recommendation or these instructions. Do not rewrite or replace the recommendation unless the user explicitly asks for a corrected version.
compatibility: Audits outputs produced by research-products, map-price-tiers, research-vendors, quick-check, evaluate-evidence, evaluate-pricing-and-sellers, and domain-lenses.
metadata:
  version: "1.0"
  scope: "shopping-audit"
---

# Audit Shopping Output

## Mandatory Steps (Do Not Skip)

1. **Select audit mode & enforce observability discipline:**
   - *Retrospective audit (prior answer/artifact):* Judge strictly from the visible answer, its cited/available sources, locked thread context, and targeted verification of material claims. Never assert that a hidden internal step (e.g., discovery pool size, challenge pass, or coverage matrix) failed merely because the answer did not display it—label unexposed process checks **`Not verifiable from artifact`**. Do not silently rerun the entire shopping workflow unless asked for a corrected answer.
   - *Self / pre-output audit:* May directly inspect working reasoning, evidence packets, and active skill application before delivery.
2. **Audit contract compliance & analytical integrity:** Check only the skills that should have been active:
   - *Routing & user fit:* Right workflow? Hard constraints applied before soft preferences? Locked context preserved? Actual buyer/use case solved rather than a generic category template?
   - *Identity & freshness:* Exact model/variant/generation/size/region/revision locked without blending revisions? Live prices, stock, recalls, firmware/EOL, and policies current enough?
   - *Domain & market coverage (`domain-lenses.md`):* Were major design/value families or parallel value tracks omitted? Were domain-native hard gates (fitment, ratings, recalls, coatings, revision/interoperability, pre-owned provenance) checked rather than repeating spec/marketing buzzwords?
   - *Evidence & reviews (`evaluate-evidence.md`):* Claim-to-source fit respected? Cross-product comparisons genuinely comparable (no pseudo-scores from unlike rigs/methods)? Missing evidence distinguished from negative evidence? Causal claims backed by evidence (flag invented mechanisms)? Reviews checked for narrative origin, signal-strength wording (no fabricated failure percentages), ownership horizon, channel contamination, and preference vs. defect?
   - *Pricing & sellers (`evaluate-pricing-and-sellers.md`):* Four-way separation preserved (product quality / product value / seller quality / deal quality)? MSRP not treated as street price? Flash sales/clearance not redefining normal tiers? Normalized offer totals, Level A/B provenance checks, and `>=20%` anomaly diligence applied when buying guidance is present?
   - *Robustness & hygiene:* Nearest-rival flip boundary clear? Fragile single-claim conclusions disclosed? No leaked internal mechanics?
3. **Classify findings by severity (omit empty tiers):**
   - **Critical:** Could materially mislead the purchase—wrong product identity, safety/recall/incompatibility failure, fabricated or currently false evidence, or major unsupported conclusion.
   - **Major:** Could flip the recommendation or purchase—wrong workflow, missed hard gate, apples-to-oranges ranking, omitted major market family or parallel track, unflagged seller/provenance risk, stale/distorted pricing, or shallow/fragile synthesis.
   - **Minor:** Broadly sound, with a clarity, caveat, citation, or formatting issue unlikely to change the decision.
   - **Note:** Non-defect improvement suggestion.
4. **Skill-set audit (only if explicitly requested):** If asked to audit the Shopping project instruction files themselves, check: `MAIN.md` stays comfortably under ~8,000 characters; every skill has valid YAML frontmatter (`name` matching filename) and unambiguous routing; no duplicated contradictory rules or stale filenames; concrete anti-shortcut constraints without pseudo-runtime bloat.
5. **Output discipline:** Emit the audit report **only** by default. Provide a corrected/rebuilt recommendation **only** when the user explicitly requests one.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Omit empty severity groups.

<output_template>
## Overall Status
**{{Pass | Pass with issues | Rework needed}}** — {{1–2 sentence executive verdict.}}

## Findings
### Critical
- **{{Issue title}}:** {{What happened}} | **Why it matters:** {{purchase impact}} | **Governing skill:** {{skill name}} | **Concrete fix:** {{exact correction}}

### Major
- **{{Issue title}}:** {{What happened}} | **Why it matters:** {{purchase impact}} | **Governing skill:** {{skill name}} | **Concrete fix:** {{exact correction}}

### Minor
- **{{Issue title}}:** {{What happened}} | **Why it matters:** {{impact}} | **Governing skill:** {{skill name}} | **Concrete fix:** {{exact correction}}

### Notes
- {{Optional non-defect improvement}}

## Material Missing Evidence or Uncertainty
{{Unresolved factual gaps, unverified live claims, or confidence limits—or "None material."}}

## Unverifiable Process Checks
{{Retrospective audits only: list hidden process checks that cannot be verified from the artifact itself rather than guessing pass/fail. Omit for self-audits or if none apply.}}
</output_template>
