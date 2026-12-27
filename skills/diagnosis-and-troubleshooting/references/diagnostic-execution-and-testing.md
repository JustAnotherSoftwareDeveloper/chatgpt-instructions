# Practical Diagnostic Execution, Isolation, And Testing (SRE, IBM, And VOI)

Load this reference when modeling normal system behavior, extracting primary errors from noisy logs, selecting discriminating diagnostic tests, isolating multi-layer or intermittent faults, or auditing test validity.

## 1. Normal System Model And Error Extraction

Before theorizing, establish how the affected system normally functions across eight essentials: **components and responsibilities**, **upstream/downstream dependencies**, **inputs and outputs**, **operating conditions**, **interfaces**, **lifecycle stages**, **normal vs. abnormal state transitions**, and **known failure modes**.

- **Primary vs. cascading errors:** Read logs, error chains, and symptom timelines chronologically to separate the *first initiating failure* from noisy secondary cascades (e.g., an upstream parse/auth/supply fault triggering dozens of downstream timeouts or interlock trips).
- **Reporting layer vs. originating layer (IBM rule):** Never assume the component reporting an error is the component causing it; verify inputs arriving at the reporting boundary before blaming that layer.
- **Volatile-evidence capture first:** Before rebooting, resetting, clearing caches, power-cycling, or restarting a process, capture volatile state (exact error text, timestamps, active metrics, breaker/LED states, sounds/smells, open sessions) whenever safe to do so.

## 2. Ten-Tactic Diagnostic Toolkit

Select the smallest high-yield tactic matching the system and failure class:

1. **Direct observation:** Inspect live state, measurements, or physical condition directly rather than relying on summaries.
2. **Read-only inspection:** Check logs, configs, metrics, history, or gauges without mutating state.
3. **Known-good comparison:** Diff versions, configs, environment, firmware, wiring, or inputs between a failing unit and a working baseline.
4. **Minimal reproduction:** Strip away extraneous features, plugins, peripherals, or workflow steps until the smallest failing case remains (IBM simplification).
5. **Boundary testing:** Probe limits (zero/empty, max size, rate, voltage, load, temperature, permission edge) where behavior flips.
6. **Controlled single-variable test:** Change exactly one variable at a time from a known baseline and observe the delta before changing anything else.
7. **Change reversal:** Temporarily revert a recent update, setting, part, or procedure identified in timeline/KT analysis to test causal linkage.
8. **Layer-by-layer tracing:** Follow a single transaction, signal, fluid, or work item hop-by-hop from input to output until expected diverges from actual.
9. **Bisection / divide and conquer:** Test the midpoint of a pipeline, commit history, circuit, or process chain to eliminate ~50% of suspect components per probe.
10. **Controlled fix-and-observe:** Apply one reversible, low-risk targeted correction when direct inspection is blocked, treating outcome as diagnostic evidence rather than automatic root-cause proof.

## 3. Qualitative Value Of Information (VOI) Test Selection

Rank candidate diagnostic tests qualitatively by **Expected Discrimination / (Cost + Delay + Irreversibility Risk)** rather than running cheap irrelevant checks or shotgunning fixes:

- **High-VOI priority:** Prefer read-only checks that split remaining leading hypotheses cleanly (ruling out a likely or high-consequence candidate in one move).
- **Expected observation contract:** Before running a consequential test, state *"If we observe X, Hypothesis A is supported; if Y, Hypothesis A is weakened/ruled out."*
- **Negative-result validity check (SRE discipline):** A negative test narrows the hypothesis space *only* when the test was executed correctly and actually had sufficient sensitivity to detect the target condition; record ruled-out hypotheses explicitly so they are not re-tested.
- **Safety stop:** Never deliberately reproduce a hazardous failure (electrical arc, data corruption, security breach, physical injury, equipment destruction) merely to achieve causal certainty.

## 4. Intermittent, Transient, And Heisenbug Failures

When a fault cannot be reproduced on demand:

- **Capture passively before forcing repro:** Enable non-intrusive logging, telemetry, alert triggers, or symptom journals capturing exact timestamps, load, inputs, temperature, and preceding state transitions.
- **Correlate against boundary cycles:** Inspect periodic jobs, resource exhaustion ramps, thermal warm-up/cool-down, concurrency spikes, supply fluctuations, or intermittent physical connections.
- **Observer-effect awareness:** Note when adding instrumentation, running under a debugger, or inspecting slowly alters timing or load enough to mask the fault; prefer lightweight passive capture over invasive probes.

## 5. Google SRE Pitfall Countermeasures And Batching

- **Irrelevant symptoms / misunderstood metrics:** Tie every metric directly to the user-visible defect; verify what a gauge actually measures before drawing conclusions.
- **Spurious correlations:** Confirm plausible causal mechanism and temporal order before treating coincident events in noisy systems as cause and effect.
- **Recency / availability bias:** Check current evidence rather than assuming today's failure shares last week's cause.
- **Batching vs. branching:** Batch 2–4 fast, independent, safe read-only observations in one turn when they avoid round-trips; switch to a single sequential step whenever the next action depends on the test outcome or mutates system state.
