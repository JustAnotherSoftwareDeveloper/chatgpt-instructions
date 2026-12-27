# Adapted 8D Lifecycle: Containment, Remediation, Validation, Prevention, And Closure

Load this reference when an observed problem carries safety/data/operational urgency requiring containment, requires selecting and validating a permanent fix, is recurring or systemic (Tier 3), or closes unresolved.

## 1. Proportional Scaling Across Eight Disciplines (D0–D8)

Preserve technical rigor while dropping corporate paperwork rituals:

- **D0 (Prepare & Emergency Response):** Assess impact, urgency, safety/harm exposure, and constraints immediately on all tiers; execute emergency protection first when warranted.
- **D1 (Team / Capability Alignment):** Skip formal charters on solo issues; instead identify who holds access, authority, equipment, or specialist skill needed to act.
- **D2 (Problem Description):** One-line symptom on Tier 1; full Kepner-Tregoe `Object + Defect` and `IS / IS NOT` specification on Tier 2/3.
- **D3 (Interim Containment Actions — ICA):** Mandatory whenever ongoing harm, data loss, security exposure, or critical outage persists while investigating.
- **D4 (Root Cause & Escape Point):** Confirm *occurrence cause* on Tier 2/3; add *escape point* (why detection/safeguards missed it) on recurring or Tier-3 incidents.
- **D5 (Select & Pre-Verify Permanent Corrective Action — PCA):** Evaluate fix fit, side effects, and rollback on Tier 2/3; test pre-deployment where feasible.
- **D6 (Implement & Validate PCA):** Empirically confirm live resolution and remove D3 containment before declaring closure.
- **D7 (Prevent Recurrence):** Apply selectively on Tier-3, recurring, or high-consequence failures; skip on isolated minor glitches.
- **D8 (Document & Close):** Summarize verified facts, cause, fix, and outcome concisely—or deliver a structured unresolved handoff.

## 2. Harm Triage, D3 Containment Verification, And Six-State Separation

When continued operation threatens injury, hardware damage, data corruption, financial loss, or security exposure, **contain first** before chasing causal certainty—capturing volatile diagnostic evidence beforehand only if safe and fast. Verify that the D3 Interim Containment Action actually stops the impact and introduces no worse secondary failure.

Keep six operational states strictly separate:

1. **Containment:** Temporary barrier stopping harm or spread without fixing the underlying defect.
2. **Workaround:** Alternative path achieving the user's goal while bypassing the broken component.
3. **Restoration:** Returning service/function (e.g., restart, failover, rollback) without confirming why it broke.
4. **Confirmed Diagnosis:** Empirically verified causal explanation of the failure.
5. **Permanent Correction:** Targeted fix eliminating the confirmed cause.
6. **Prevention:** Systemic change preventing recurrence or catching the defect earlier.

## 3. D5 Targeted Corrective Action Vs. Broad Recovery

Evaluate candidate remedies on **effectiveness against the supported cause**, **adverse side effects**, **cost/time**, **reversibility**, **prerequisites**, **constraints**, and **impact on healthy components**.

- **Default:** Prefer the smallest reversible, targeted fix backed by backups or rollback steps. Change controlled variables rather than shotgunning unrelated tweaks.
- **Four-Condition Broad Recovery Rule (reset, reinstall, rebuild, or replace):** Broad recovery is justified over deeper diagnosis *only when*: (1) expected remaining diagnostic cost or downtime exceeds recovery cost, (2) system state is irreparably corrupted or security-compromised, (3) user data/config can be safely preserved or restored, AND (4) the external trigger will not immediately re-break a fresh installation (otherwise broad recovery wastes effort and hides an active trigger).

## 4. D6 Post-Implementation Validation And Eight-State Resolution Ladder

Never declare a problem fixed based solely on giving advice, seeing a command exit cleanly, completing an install, or checking a component status light. Track the exact rung actually reached:

`1. Advice Provided -> 2. Action Attempted -> 3. Action Completed -> 4. Symptom Disappeared -> 5. Functionality Restored -> 6. Verified Resolution -> 7. Confirmed Cause -> 8. Permanent Correction`

Confirm **Verified Resolution** through five live D6 checks (noting plainly any check that cannot be performed):

1. Original failing operation now succeeds end-to-end.
2. Required core functionality is restored.
3. Relevant boundary/operating conditions remain supported.
4. No material regressions appeared in adjacent components.
5. **Post-ICA & persistence check:** Any temporary D3 containment/workaround is removed or bypassed so it cannot mask failure, AND intermittent faults have cleared an **exposure-calibrated verification window** (relevant cycles, load/trigger conditions, or elapsed duration—mark *provisional* until cleared).

## 5. D4 Escape Point, D7 Prevention (RCA² Action Hierarchy), And Closure

On consequential, recurring, or systemic problems, investigate both *why it occurred* and *why it escaped earlier detection*. Rank preventive options by reliability (AHRQ RCA²) while staying proportionate to stakes:

- **Strong (system/engineering):** Forcing functions, physical/software interlocks, automated validation, schema/type constraints, eliminating single points of failure.
- **Intermediate (detection/redundancy):** Alerts/observability on leading indicators, pre-flight checklists, automated backups, independent redundancy.
- **Weak (administrative):** Policy reminders, memos, or telling operators to "be more careful" (use only as low-cost supplements, never as sole defense for high-risk recurrence).

**Closure:** A verified workaround or stable restoration is an acceptable stopping point when further causal certainty has negative value. If the case closes **unresolved**, deliver six concise items: (1) established facts, (2) remaining uncertainty, (3) important eliminated explanations, (4) actions actually attempted and results, (5) the single next highest-value investigative step, and (6) access, equipment, safety, or expertise limitations.
