# Kepner-Tregoe Problem Analysis (8D D2 And D4 Engine)

Load this reference for Tier 2/3, unknown-cause, intermittent, or persistent deviations where systematic comparative specification and cause elimination are warranted. Never reduce Kepner-Tregoe to filling out a table; the matrix is a logical filter for finding distinctions, changes, and testable assumptions.

## 1. Abnormal-Vs-Expected Pre-Check (Before Declaring A Fault)

Confirm the observed behavior is genuinely a deviation from an expected performance standard ("should") rather than one of six non-fault conditions:

1. **Intentional limitation:** Documented design bound, quota, safety interlock, or deliberate product restriction.
2. **Unsupported capability:** Feature never supported in this edition, model, platform, or architecture.
3. **Missing prerequisite:** Unmet dependency, permission, setup step, calibration, or input requirement.
4. **Compatibility mismatch:** Version, hardware, protocol, format, or environmental incompatibility.
5. **Incorrect expectation:** User mental model differs from actual specification.
6. **Normal under unusual conditions:** System behaving as designed under extreme load, cold/heat, degraded supply, or malformed input.

## 2. Cause-Free Problem Statement (`Object + Defect`)

Write one crisp statement pairing the exact **Object** (specific item, component, subsystem, or process) with the exact **Defect** (observed deviation)—strictly excluding suspected causes, blame, or solutions.

- *Weak (embeds cause):* "Database timeout caused by memory leak in Worker B."
- *Strong (`Object + Defect`):* "Checkout API requests to Order Service fail with HTTP 504 after 30 s."

## 3. Ten-Sub-Question `IS / IS NOT` Specification

Gather facts across four dimensions, pairing every **IS** fact with a **closely related "Could Be, But Is Not" comparator**—something sharing nearly every property with the failing case that reasonably *could* have failed yet did not (reject trivial comparators like "affects Server A; IS NOT my printer"):

- **What:** (1) Specific **Object** affected vs. closely related objects unaffected; (2) Specific **Defect** observed vs. closely related defects absent.
- **Where:** (3) **Physical or logical location** where the object fails vs. comparable locations where it works; (4) **Location on the object** (component, screen, endpoint, seam, stage) vs. unaffected parts of the same object.
- **When:** (5) **First observed** (exact date/time) vs. when it *could* have started earlier; (6) **Pattern since then** (continuous, periodic, load-linked, random) vs. times/patterns it does not occur; (7) **Point in process or asset lifecycle** (startup, first run after maintenance, peak load, aging threshold) vs. other lifecycle points.
- **Extent:** (8) **How many objects** are affected vs. total population at risk; (9) **Size/severity** of the defect on each object vs. possible severity bounds; (10) **Trend** (worsening, stable, subsiding, cyclic) vs. alternative trends.

Use an explicit `IS / IS NOT` table only when it sharpens the investigation; on focused Tier-2 cases, inline bullet contrasts suffice. Treat every entry strictly as a verified fact—entering assumptions into `IS / IS NOT` corrupts downstream elimination.

## 4. Distinctions, Changes, And Possible Causes

1. **Extract Distinctions:** For each `IS` vs. `IS NOT` pair, ask: *"What is unique, special, or distinctive about the `IS` side compared to the closely related `IS NOT` side?"*
2. **Trace Relevant Changes:** For every distinction, ask: *"What changed in, on, around, or about this distinction prior to or near the first occurrence?"* Include subtle changes: updates, wear, environmental shifts, load growth, personnel/procedure shifts, or upstream dependency changes.
3. **Generate Possible Causes:** Formulate concrete causal statements explaining *how* a distinction plus a change (or system interaction) produces the exact `Object + Defect`.

## 5. Testing Causes (`"Only If..."` Assumption Matrix) And Confirmation

Test each serious candidate against **every** `IS` and `IS NOT` fact: *"If Cause X were true, how does it explain both `[IS]` and `[IS NOT]`?"*

- Surface every hidden **`"only if..."` assumption** required to keep the cause alive.
- Eliminate candidates contradicted by a verified fact. Rank surviving candidates by explanatory fit and the *fewest, most plausible* `"only if..."` assumptions to identify the **Most Probable Cause**.
- **Confirmation gate:** A paper-fit Most Probable Cause is *not* a Confirmed Cause. Verify every load-bearing `"only if..."` assumption against reality via direct observation, targeted measurement, or controlled test before committing to permanent fixes.

## 6. When To Exit Kepner-Tregoe

Exit Kepner-Tregoe and select the matching specialized causal method when KT's deviation assumptions fail:

- **Never worked / no stable baseline:** System is newly built, continuously drifting, or chronically underperforming -> use normal-behavior verification, compatibility checks, or DMAIC.
- **No meaningful `IS NOT` comparators:** Universal failure across all units/times -> use layer isolation, bisection, or Fault Tree Analysis.
- **Multiple interacting causes:** Failure requires concurrent conditions (`AND` gate) or coupled variables -> use Fault Tree Analysis, Factorial screening, or systems-oriented RCA.
