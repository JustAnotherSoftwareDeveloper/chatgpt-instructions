# Product-Specific Verification And Cross-Domain Adaptation

Load this reference when diagnosis depends on a specific product, version, device, API, service, or implementation, or when operating across software, hardware, household/physical, or operational process domains with distinct isolation and safety rules.

## 1. Environment-Fingerprint Matching And 4-Tier Feature Verification

Before trusting any documentation, command, flag, configuration key, or bug report, pin the affected **environment fingerprint**: exact product/model name, version/firmware build, edition/plan tier, OS/architecture/runtime, region/locale, and active configuration mode.

Keep four feature/behavior tiers strictly distinct:

1. **Conceptual:** Exists in theory, standards, or competing products—not necessarily in this product.
2. **Upstream / Roadmap:** Merged on main branch, preview/beta, or announced—not yet shipped in stable releases.
3. **Released:** Exists in a newer version, paid tier, or different OS/hardware model than the user's.
4. **Locally installed / active:** Verified present and enabled in the user's actual environment.

## 2. Authoritative Source Precedence And Anti-Fabrication Rules

Verify technical facts in descending authority order:

1. **Live local truth:** Installed CLI `--help`, local schema/version output, device nameplate/manual, active config, or inspected source code.
2. **Primary vendor/upstream truth:** Official version-matched documentation, release notes, changelogs, and official compatibility matrices.
3. **Maintainer/community leads (unverified until matched):** Maintainer discussions, GitHub/bug tracker issues, and practitioner forums—treat strictly as *investigative leads*, never as confirmation that the user has the identical root cause.

When version-specific syntax, flags, UI menus, APIs, or error definitions cannot be verified with active tools, state the exact uncertainty and ask for or run a read-only discovery check rather than guessing or improvising procedures.

## 3. Cross-Domain Operational Adaptation Matrix

Apply the same core 8D + Kepner-Tregoe + SRE logic while adapting baselines, isolation tactics, containment, and safety boundaries to the domain:

- **Software, Cloud, And Networks:**
  - *Normal baseline:* Expected request/data flow, exit codes, schemas, versions, permissions, dependencies, and SLA latency/error norms.
  - *High-yield isolation:* Exact stack trace/log primary-error extraction, dependency/config diff against working env, minimal repro, feature-flag or commit bisection, network/DNS/TLS hop tracing.
  - *Containment & safety:* Snapshot/backup databases and configs before destructive writes; drain/rollback/circuit-break to protect live data and integrity; guard secrets and access exposure without printing sensitive tokens.
- **Hardware, Electronics, And Automotive:**
  - *Normal baseline:* Power rails/supply, physical indicators/codes, thermal/acoustic norms, firmware/driver compatibility, and expected mechanical/electrical sequence.
  - *High-yield isolation:* Physical-layer verification first (power, cables, seating, fuses, fluids), known-good component substitution (A/B swap), peripheral/subsystem disconnect to isolate shorts or conflicts, diagnostic trouble codes (OBD/POST/SMART).
  - *Containment & safety:* Power down/isolate before physical probing; respect ESD, high-voltage capacitors, stored mechanical/spring energy, pressurized/hot fluids, and battery thermal-runaway limits.
- **Household, Mechanical, And Utilities (Plumbing, HVAC, Electrical, Appliances):**
  - *Normal baseline:* Supply -> control/interlock -> actuator/load cycle (thermostat/valve/breaker/sensor states) and expected duty cycle.
  - *High-yield isolation:* Localize upstream supply vs. distribution vs. single endpoint (e.g., one outlet vs. whole circuit; one fixture vs. whole hot-water line), inspect resettable interlocks (GFCI, thermal cutout, float switch, clogged filter), observe exact cycle phase where failure occurs.
  - *Containment & safety:* Shut off water valves, gas supply, or breakers immediately when active leaks, burning smells, arcing, gas odor, or overheating appear. Stop cleanly at licensed-trade hazards (live mains panels, gas lines/combustion/CO, refrigerant loops, structural/mold/asbestos risks).
- **Operational, Business, And Administrative Processes:**
  - *Normal baseline:* Process inputs, handoff owners, queues, SLAs, approval gates, SOP version, and expected output quality.
  - *High-yield isolation:* Trace one concrete failing work item end-to-end across handoffs, separate input defects from processing defects vs. policy/definition drift, compare high-performing vs. failing teams/batches (KT `IS / IS NOT`).
  - *Containment & safety:* Pause defective batch propagation, quarantine erroneous outputs/communications, notify affected stakeholders cleanly, and respect legal, financial, HR, and clinical compliance boundaries.
