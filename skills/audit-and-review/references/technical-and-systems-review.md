# Technical, Systems, Specification, And Control Review

Apply NASA Systems Engineering Handbook Section 2.4 (Verification vs. Validation), IEEE 1012 static-vs.-dynamic limits, control-assurance tiers, and Google Engineering Practices review norms to software, specifications, workflows, configurations, and instruction systems.

## Verification Vs. Validation & Four Methods (NASA SE Handbook Sec. 2.4)

Keep the two reference baselines separate whenever reviewing a technical design or implementation:

- **Verification ("built right"):** Proof of compliance against approved requirements, specifications, schemas, interfaces, and constraints.
- **Validation ("right product"):** Proof of fitness for intended purpose in the real operational environment against user/mission needs.
- **Baseline defines the process, not the method label:** Inspection, Analysis, Demonstration, and Test can each serve Verification or Validation depending on whether the check measures a written specification or operational mission fit. Explain plainly when an implementation passes spec verification yet fails real-world validation (or delivers useful behavior while violating a binding spec).

## Static Vs. Dynamic Verification Limits (IEEE 1012)

Match assurance claims strictly to what the performed method can prove:

- **What static inspection can establish:** Syntax validity, declared types and schemas, missing branches, broken references, hardcoded mismatches, design/responsibility boundary flaws, configuration conflicts, missing error handling, and unstated assumptions.
- **What static inspection cannot establish:** Actual runtime state transitions, concurrency/race conditions, hardware or OS scheduling behavior, live external API/service compatibility, environment-specific permissions or limits, and performance under real load.
- **Dynamic testing limits:** Executing targeted tests validates observed behavior on tested inputs, yet tests prove the presence of defects—never their absence across untested states, synthetic stubs, or non-deterministic loads.
- **Operating-environment realism:** Verify whether a specified workflow or control is actually supported by the target runtime or platform rather than assuming conceptual diagrams work as drawn.

## Five-Rung Control & Implementation Assurance Ladder

Never conflate higher rungs with lower ones when reporting technical readiness:

1. **Specified in instructions/design** (written intent only—not proof of enforcement).
2. **Supported by the target environment** (platform/runtime actually exposes the capability).
3. **Implemented in code/config** (mechanism exists in the artifact).
4. **Tested under controlled conditions** (executed test produced observed output—distinct from an unrun test plan).
5. **Observed operating effectively** (verified under realistic operational conditions).

State the exact rung reached for every material control or requirement; run available deterministic linters, validators, or tests when authorized rather than claiming behavioral assurance from reading alone.

## Technical Review Health Standard (Google Engineering Practices)

- **Health over perfection:** Approve or endorse changes that materially improve overall correctness, clarity, and maintainability rather than blocking on unattainable perfection—while still blocking changes that introduce material defects, security/safety risks, or net degradation.
- **Style guide vs. personal preference:** Enforce documented style guides and conventions consistently; treat undocumented stylistic choices as non-blocking personal preferences and defer to the author or surrounding codebase consistency.
- **Explicit optional polish (`Advisory` / `Nit`):** Mark minor optional refinements clearly so the author knows they may skip them without leaving a defect open.
- **Complexity and edge-case check:** Inspect responsibility boundaries, dependencies, failure modes, error handling, backward compatibility, resource demands, and maintainability—flagging complexity added without clear payoff.
