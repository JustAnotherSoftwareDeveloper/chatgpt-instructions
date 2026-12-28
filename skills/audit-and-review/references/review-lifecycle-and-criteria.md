# Review Lifecycle, Sampling, And Evaluation Criteria

Adapt ISO/IEC 20246 work-product reviews, IIA Global Internal Audit Standards, ISO 19011, and ISA 530 / AU-C 530 sampling principles to conversational reviews without imposing organizational meeting rituals or administrative checklists.

## ISO/IEC 20246 Conversational Adaptation & Reading Techniques

Scale formality to risk (informal targeted check, structured technical review, or multi-pass inspection) across five substantive steps: **Scope & Criteria -> Artifact Acquisition -> Individual Examination -> Finding Analysis -> Reporting & Follow-Up**.

Match the reading technique to the defect class instead of skimming passively:

- **Checklist-based review:** Catches known recurring defect classes quickly, yet creates tunnel vision against structural or unlisted errors when used alone. Always pair checklists with active examination of the artifact's whole logic.
- **Scenario-based dry run:** Trace realistic user paths, edge cases, boundary inputs, or operational sequences step by step to expose missing branches, dead ends, or contradictory transitions.
- **Perspective-Based Reading (PBR):** Adopt the concrete downstream stakeholder role (implementer, operator, decision-maker, verifier, or end-user) and attempt to derive the downstream deliverable—such as test cases, operational steps, or budget decisions—directly from the artifact to surface hidden ambiguity or missing prerequisites.

## Objectivity, Professional Skepticism, And Criteria Precedence

- **Skeptical posture (IIA GIAS Principle 2):** Base judgments on verifiable facts, primary records, and logic rather than trust, polish, or author authority—applying equal rigor to user drafts, third-party reports, and prior assistant responses.
- **Authoritative criteria hierarchy:** Establish the measuring stick before flagging defects: (1) explicit current user instructions and locked thread decisions, (2) binding specifications, contracts, laws, or governing policies, (3) source records and technical environment constraints, (4) established professional practices and fitness for purpose.
- **Historical lock recovery:** Retrieve relevant prior conversation turns or records to preserve accepted requirements, explicit overrides, rejected alternatives, and updated constraints—distinguishing an intentional requirement update from an accidental drop.
- **Scope containment and material dependencies:** Keep a narrow review inside the user's requested boundary—avoiding unsolicited organization-wide assessments during a focused contract or section check—while tracing external dependencies whenever verifying the scoped artifact requires them.
- **Defects vs. preferences:** Separate binding requirements from defaults, optional enhancements, and stylistic tastes. Keep personal stylistic preferences out of defect classifications; when governing criteria are genuinely ambiguous, flag the ambiguity explicitly instead of inventing a rule and scoring the artifact against it.

## Risk-Based Coverage And Sampling Bounds (ISO 19011 / ISA 530)

For large or multi-artifact audits where 100% inspection is infeasible:

- **Verify population completeness first:** Confirm what files, rows, sections, or records belong to the full scope before selecting a subset.
- **Prioritize and stratify by risk:** Inspect 100% of high-impact strata—critical requirements, load-bearing assumptions, headline figures, recently edited zones, prior failure modes, and high-consequence edge cases—and sample lower-risk remainder strata deliberately.
- **Separate sampling modes and projection limits:** Conversational reviews typically perform **non-statistical (risk-targeted or judgmental) sampling**, not probability-weighted statistical sampling. State the exact sample basis, count, and excluded areas; never project a targeted sample's defect rate—or its clean pass—onto unsampled sections without statistical justification.
- **Anomalous vs. systemic issues:** Distinguish an isolated verified anomaly from a recurring systemic flaw before recommending broad rework, while still recording uncorrected anomalies in total materiality.
- **Comprehensive-review coverage check:** Before closing a requested comprehensive audit, run a brief final pass over uninspected sections, requirements, and quality dimensions so high-risk attention does not leave silent blind spots.
