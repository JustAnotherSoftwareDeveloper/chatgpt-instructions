# Specialized Causal Methods For Non-Deviation, Multi-Factor, And Systemic Failures

Load this reference selectively when Kepner-Tregoe single-change deviation analysis does not fit—never stacking these methods as mandatory rituals or claiming unproven universal superiority for any framework.

## 1. Symptom-To-Method Routing Table

Choose strictly the method matching the observed failure structure:

- **Interacting concurrent failure paths or defeated redundancy** -> **Fault Tree Analysis (NASA NPR 8621.1)** (*Skip when:* one obvious local fault explains the failure).
- **Suspected interaction between 2+ tunable variables** (`A × B`) -> **Factorial Screening** (*Skip when:* variables act independently or testing combinations is unsafe).
- **Chronic, measurable underperformance or excess variation** -> **DMAIC / SPC (ASQ)** (*Skip when:* acute one-off outage or no measurable baseline exists).
- **Recurring socio-technical, organizational, or human-system failures** -> **Systems-Oriented RCA / RCA² (AHRQ PSNet)** (*Skip when:* isolated mechanical/syntax defect with no systemic pattern).
- **Overlapping symptoms with competing high-stakes explanations** -> **Structured Differential Diagnosis (National Academies NBK338593)** (*Skip when:* direct inspection already isolated one physical/code fault).

## 2. Special-Cause Vs. Common-Cause Switching Rule (ASQ SPC)

Before launching a break-fix hunt on performance or metric complaints, classify the variation:

- **Special-Cause Variation (Signal):** Discrete, assignable shift or spike outside normal operating range -> troubleshoot what changed using Kepner-Tregoe / SRE break-fix.
- **Common-Cause Variation (Chronic Noise):** Inherent baseline scatter of a stable yet underperforming process -> stop tweaking individual data points (**Deming tampering** increases variance and defects) and shift to **DMAIC**.

## 3. Fault Tree Analysis And Common-Cause Failure Screening (NASA)

Work deductively top-down from the exact **undesired Top Event** down to basic component, software, environmental, or human events connected by Boolean gates:

- **`OR` gate:** Any single input fault suffices to trigger the parent event (no redundancy).
- **`AND` gate:** All input faults must coincide (or occur in sequence) to trigger the parent event (safeguard/redundancy present).
- **Minimal Cut Sets (MCS):** Reduce branches to the smallest combinations of basic faults sufficient to cause the Top Event. A 1-element cut set exposes a **Single Point of Failure**; multi-element cut sets show which safeguards must fail together.
- **Common-Cause Failure (CCF) screening:** Audit every order-2 or order-3 `AND` cut set for hidden shared dependencies—shared power rail/breaker, shared DNS/certificate/library, identical thermal/vibration environment, or one common maintenance error—that collapse apparent redundancy into a hidden single point of failure. Convert dominant cut sets directly into targeted diagnostic checks or D7 fixes.

## 4. Factorial Screening Vs. One-Factor-At-A-Time (OFAT)

Use controlled single-variable tests (OFAT) for sequential non-interacting fault isolation. Switch to a compact **2×2 or fractional factorial matrix** when toggling Factor A alone and Factor B alone each fails to reproduce or fix the fault, suggesting an **`A × B` interaction** (e.g., failure occurs only when *high concurrency* AND *expired cache* coincide):

- Define clean high/low or on/off states for 2–3 suspect factors and run structured combinations safely.
- **Clean-state reset invariant:** Reset system state between runs to prevent **carryover / hysteresis** (Run 1 mutating state that contaminates Run 2) and note environmental drift (time, temperature, background load) across runs.

## 5. DMAIC For Sustained Process Underperformance (ASQ)

Apply five lightweight phases when an existing operational, technical, or manufacturing process chronically misses targets without a single broken part:

1. **Define:** Pin the concrete performance metric, target threshold, customer/user impact, and process boundaries.
2. **Measure:** Quantify current baseline performance AND **validate the measurement system first** (confirm the defect is in the process, not a noisy gauge, skewed log, or inconsistent definition).
3. **Analyze:** Isolate the vital few drivers (Pareto concentration, bottleneck timing, stratification across segments) rather than chasing trivial variation.
4. **Improve:** Pilot targeted structural changes (mistake-proofing, constraint removal, redesigned steps) before full rollout.
5. **Control:** Establish ongoing monitoring limits and clear response triggers so operators react to special causes without tampering with normal noise.

## 6. Systems-Oriented RCA (RCA²) And Structured Differential Diagnosis

- **Systems-Oriented RCA / RCA² (AHRQ PSNet):** Reject single-root-cause linear blame on complex socio-technical failures. Separate frontline **active errors** (immediate slip/trigger) from **latent conditions** (confusing interfaces, missing interlocks, conflicting incentives, brittle handoffs, resource bottlenecks), then map structural remedies through the D7 RCA² Action Hierarchy (strong engineering controls over administrative reminders).
- **Structured Differential Diagnosis (National Academies NBK338593):** Maintain a concise ranked differential combining (a) **most probable explanations** given base rates and evidence with (b) **must-not-miss high-consequence causes** even if less frequent. Assign explicit rule-in and rule-out tests to each active candidate and keep the differential open until verification closes it. Respect strict clinical, legal, electrical, and regulated-safety boundaries—supporting safe preparation and questions for qualified professionals without substituting for licensed examination.
