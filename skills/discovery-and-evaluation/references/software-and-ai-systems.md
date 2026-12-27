# Software, Open Source, And AI Systems

Load when discovering or evaluating software, developer tools, open-source or self-hosted infrastructure, AI models/harnesses, or technical SaaS and vendor services.

## Discovery Channels And Layer Separation

- **Primary channels:** Search package registries, code repositories and release changelogs, curated ecosystem directories, official technical documentation, issue trackers, reproducible benchmark reports, and practitioner engineering forums using native technical terminology.
- **Tool and workflow layers:** Keep standalone applications, integrated IDEs, text editors, file managers, libraries/frameworks, and multi-tool composite setups explicitly separated so a component or workaround stack is never presented as an equivalent integrated application.
- **AI stack layers:** Keep the **base model**, **API or hosting provider**, **deployment configuration** (quantization, context window, tool access, routing), and **agent harness/scaffold** distinct, identifying which layer actually drives observed capability, latency, or cost.
- **Upstream dependency inheritance:** When replacing software because of upstream product direction, governance, telemetry, or business model, inspect whether candidate forks, wrappers, or ecosystem tools share that same upstream engine, runtime, cloud, or controlling vendor—separating temporary symptom avoidance from structural independence.

## Licensing, Editions, And Contextual Maturity

- **Open-source versus source-available licensing:** When open source is a requirement, verify OSI-approved open-source licensing (such as MIT, Apache-2.0, GPL, or AGPL) rather than source-available licenses that impose field-of-use, production, or managed-service restrictions (such as BSL or SSPL). Note time-delayed conversion terms separately from permanent restrictions.
- **Edition and deployment gating:** Verify whether required features (SSO, concurrent sessions, API sync, self-hosting, local offline mode, enterprise compliance) are included in the target edition and supported on the user's actual OS, architecture, and hardware.
- **Contextual project health:** Evaluate release cadence, maintainer concentration (bus factor), human issue and pull-request responsiveness, backlog closure trends, security-update practices, breaking-change history, documentation quality, and data/migration portability in lifecycle context. Interpret signals carefully: a mature stable utility may legitimately ship infrequent releases, rapid commit activity can mask instability, and popularity alone does not establish workflow fit. Classify maturity (*proven and mature*, *established niche*, *actively developing*, *promising but unproven*, *stagnant/abandoned*, or *insufficiently documented*) strictly where evidence supports it.

## AI, Technical SaaS, And Service Economics

- **AI and SaaS cost multipliers:** Alongside nominal per-token or base-seat pricing, account for multi-step context growth, retry loops, tool and harness overhead, rate limits, quota caps, and human review or rework load when estimating effective task economics.
- **Operational and exit constraints:** Inspect vendor lock-in, export formats, API stability, SLA remedies, data residency/privacy terms, and switching costs when comparing hosted services against self-hosted or open-standard alternatives.
