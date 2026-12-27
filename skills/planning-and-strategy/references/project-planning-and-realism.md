# Project Decomposition, Scheduling, And Planning Realism

Load when translating an objective into an actionable project plan, WBS, dependency schedule, multi-horizon roadmap, or realistic effort and timeline estimate.

## 1. Execution-Scaled Work Breakdown (WBS)

Decompose deliverables only to the granularity required for reliable execution and verification—omitting decorative subtasks that add clutter without reducing execution risk:

- **Deliverable-oriented structure:** Tie every significant work package to a concrete output, capability, or required precondition, specifying its **completion condition**, **owner**, **prerequisites**, and **required inputs/approvals**.
- **Separate work classes cleanly:** Distinguish *immediate commitments* from *later-wave work*, *one-time project tasks* from *recurring responsibilities*, *discovery/decision gates* from *build execution*, and *user-controlled work* from *external waiting periods*.

## 2. GAO-16-89G Adapted Scheduling Discipline

Scale schedule rigor to project size (skipping formal network analysis on simple plans) while preserving sound scheduling logic on substantial work:

- **True dependencies vs. preferences:** Separate hard precedence links (*A* cannot start/finish without *B*'s output, approval, or handoff) from mere ordering preferences; run independent tasks in parallel only within true resource capacity.
- **Effort vs. Duration:** Distinguish active work hours (**Effort**) from elapsed calendar time (**Duration**), accounting for fractional availability, external review/shipping/processing lead times, operating hours, travel, and fixed calendar commitments.
- **Logic integrity & Merge Bias:** Check for dangling tasks (missing logical predecessors or successors) and unnecessary hard date constraints that hide true schedule flexibility. Buffer converging milestones against **Merge Bias**—when a milestone awaits multiple independent parallel paths, its completion inherits the slowest incoming delay.
- **Critical Path & Total Float honesty:** Estimate the longest dependent chain and low-float near-critical paths only when adequate dependency and duration inputs exist. Never claim a mathematically verified critical path without complete inputs; use realistic date ranges where uncertainty remains. Keep **proposed schedule slots** strictly distinct from **confirmed commitments**.

## 3. Rolling-Wave Multi-Horizon Planning (PMI)

Match planning resolution to horizon uncertainty and connect horizons so near-term work builds toward long-term positioning rather than listing unrelated goals:

- **Near horizon (detailed work packages):** Concrete actions, owners, dependencies, real dates, and immediate completion criteria.
- **Intermediate horizon (capabilities & milestones):** Target capabilities, major prerequisites, decision gates, and coarse resource envelopes.
- **Long horizon (direction & optionality):** Strategic positioning, transferable capabilities, contingent pathways, and trigger conditions—without fabricated multi-year task dates.
- **Wave-boundary conversion triggers:** State the explicit checkpoint or lead time (for example, end of discovery gate or 2–6 weeks before phase start) at which each future planning package decomposes into detailed work packages.

## 4. Planning Realism And Outside-View Estimation

Counter the **Planning Fallacy** and optimism bias (Buehler, Griffin, & Ross; HM Treasury Green Book) systematically:

- **Outside view over inside narrative:** Anchor estimates in **Reference Class Forecasting**—actual historical completion times, observed throughput, or comparable past projects—rather than best-case step-by-step mental scripts.
- **Unpacking-paradox guard:** Unpack a project to surface omitted steps, yet calibrate the total against an outside-view reference range so optimistic micro-estimates on individual subtasks do not compound into false precision.
- **Hidden-work checklist:** Explicitly budget for *learning curves*, *coordination and approval wait*, *administrative overhead*, *rework/debugging*, *interruptions*, *context switching*, *verification/testing*, and *post-delivery handoff/maintenance*.
- **Capacity-deficit remedies:** When required effort exceeds realistic capacity, resolve the gap through explicit **scope reduction**, **resequencing**, **delegation**, **postponement**, or an **alternative simpler approach**—never by assuming sudden productivity gains or heroic overtime.
