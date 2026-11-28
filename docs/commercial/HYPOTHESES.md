# Commercial hypotheses — future exploration only

**Date:** 28 November 2026. **Status:** Unvalidated and deferred. Origin: product lead's discussion, refined with ChatGPT as an AI contributor.

> [!IMPORTANT]
> These ideas are deliberately far ahead of the current project. Personal use, reliable functionality and measured REX outcomes are the immediate objectives. Do not interpret this document as an expansion of the implementation roadmap or an instruction to pursue customers, managed services or a commercial release. See the [personal-use evidence gate](README.md#gate-before-any-expansion).

[Commercial index](README.md) · [Initial research](INITIAL_RESEARCH.md)

## Product relationship

REX is the prospective primary commercial product: application-level execution instrumentation, discovery of repeatable work, development and approved deployment of reusable capabilities, and measurement of their costs and reliability. CONDUIT is a personal utility, reference implementation, test environment and potential distribution bundle. More CONDUIT features expose more execution patterns to test REX against.

REX should eventually be usable independently of CONDUIT-specific storage, identity and presentation. Standalone integration is a design hypothesis, not a demonstrated capability. Consumer interfaces may not expose adequate execution hooks; verify each case. Product naming remains open.

## H1 — Established organisational AI adopters

Product lead's profile: organisations already familiar with prompting, agents and APIs, with substantial AI use and potentially significant variable token expenditure. They may have their own interfaces and sufficient technical capacity to integrate REX without replacing those interfaces.

**Potential offer:** REX standalone integration.

**Pitch:** Reduce existing inference costs and improve consistency; lead with matched cost per successful task, deployment effort and payback. Likely stakeholders to validate include AI/platform engineering, FinOps and technology leadership.

**Disconfirmation:** Low repeatable spend, inaccessible traces, existing effective optimisation, integration/maintenance expense outweighing savings, or unacceptable quality and security regressions.

## H2 — Emerging organisational AI adopters

Product lead's profile: organisations that recognise AI's business case but have limited technical maturity, pilot workflows, simple tasks or considerable ad-hoc colleague use. AI need not yet be embedded in business-as-usual processes. Growing use introduces scaling and cost questions.

**Potential offer:** CONDUIT with REX.

**Pitch:** More consultative and educational than H1. Champion appropriate AI use cases through concrete demonstrations, then compare the long-term cost of API usage plus REX with avoidable subscription expenditure and equivalent outcomes. Do not assume all paid seats can be displaced or that native Office integration, governance and support are equivalent.

**Disconfirmation:** Included chat is sufficient, low adoption or training capacity, indispensable incumbent capabilities, governance costs, or greater total cost than existing alternatives.

## H2a — Managed delivery (distant possibility)

Product lead's extension: a “we'll sort it” service tier for organisations without the technical capacity to manage API accounts, configuration, budgets and ongoing optimisation.

| Possible offer | Intended audience | Operating responsibility |
|---|---|---|
| REX standalone | H1 | Customer's existing execution environment and provider relationship |
| CONDUIT + REX | H2 | Customer operates a ready-made environment |
| Managed CONDUIT + REX | Least technically mature H2 customers | Supplier assists with deployment, provider setup, monitoring and agreed support; customer authorises access, budgets and use cases |

Explore customer-owned API accounts with authorised delegated administration first, then supported gateways or supplier-operated applications only if terms and economics allow. Never assume resale of API keys is permitted. Consider customer isolation, access revocation, privacy, usage limits, credit exposure, billing disputes, support, contractual obligations and positive service margin. Managed service may require recurring fees even if software is licensed once. No pricing, service offering or implementation is approved.

## H3 — Organisational rather than mass-consumer market

Product lead's view: savings at scale are the main commercial proposition. Consumer users often have low variable spend or bundled alternatives and may not want to maintain reusable software. A paid mass-consumer REX product is not a priority.

Personal CONDUIT remains worthwhile regardless of commercial prospects. Heavy API users, freelancers and small teams could be exceptions; scale means repeatable workload and avoidable spend rather than headcount alone. This view is a hypothesis, not evidence that no consumer market exists.

## Evidence required before reconsidering any of this

| Assumption | Evidence / rejection criterion |
|---|---|
| Repeated operations represent material avoidable inference spend | Classify real personal REX traces, including failures; reject or narrow if eligible spend is immaterial |
| Reusables lower costs without compromising quality | Matched tasks, identical acceptance criteria, routing/retry/fallback costs and development/maintenance effort |
| REX can work outside CONDUIT | Independent reference integration, measured engineering effort and permissions |
| The bundle beats alternatives | Only after personal validation: equivalent use-case comparisons, included chat, selective seats, API-only and API+REX |
| One-off licensing is sustainable | Only after personal validation: customer discovery, willingness to pay and lifetime support/security costs |
| Managed delivery reduces adoption friction sustainably | Only after personal validation and explicit approval: onboarding, support hours, fees, credit risk and margins |

The immediate work is personal use and technical validation. Collect actual baseline costs and token categories, reusable utilisation, quality, latency, fallback and optimisation labour. Separate switching billing models, model choice and caching from REX-specific improvements. No numerical savings target, market size, sales activity or deployment commitment is implied.

Any external customer interviews, pilots or commercial development require a separate decision after that evidence exists. Do not use employer data or code without permission.
