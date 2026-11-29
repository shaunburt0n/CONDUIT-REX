# CONDUIT / REX — Part 2: Business and external adoption

> [!IMPORTANT]
> **Status: Deferred — not authorised for execution.** This is a conditional exploration roadmap, not a business plan, release commitment or current development scope. Part 1 is the priority. The project lead explicitly considers commercial expansion distant and requires credible evidence from personal use first.

[Part 1 — Build and validate](../ROADMAP.md) · [Commercial research index](README.md) · [Hypotheses](HYPOTHESES.md) · [Initial research and sources](INITIAL_RESEARCH.md)

## Purpose

REX is the prospective primary commercial proposition. CONDUIT is initially a personal product, reference implementation, testing environment and possible distribution vehicle. Commercial activity must be justified by measured outcomes rather than by the attractiveness of the idea.

## Entry gate — explicit go/no-go decision

Part 2 cannot begin merely because a chat MVP exists, a feature is shipped or a given period has elapsed. The project lead must review the [Part 1 evidence gate](../ROADMAP.md#part-1-exit-gate--personal-use-evidence), including real usage, comparable before/after results, quality, fallback, costs and maintenance effort, and explicitly authorise the next scope. A decision to continue personal development without commercialisation is a valid outcome.

There are no dates, revenue targets, customer commitments or assumed launch. Optional personal features (such as voice or hosted PWA) need not all be complete to evaluate REX, provided the relevant evidence is sufficient.

## Conditional roadmap

| Stage | Focus | Decision gate |
|---|---|---|
| B0 | Review Part 1 evidence and commercial rationale | Explicit approval to investigate further |
| B1 | Validate customer and competitor hypotheses | Evidence of a meaningful, addressable problem and credible differentiation |
| B2 | Test standalone REX integration and bundled CONDUIT delivery feasibility | Integration effort, equivalent quality and economics support at least one offering |
| B3 | Evaluate distribution, governance, licensing, support and commercial model | Defined deployment, costs, risks and responsibilities; explicit approval before external pilots |
| B4 | Small, authorised pilot(s) if justified | Measured customer outcomes, security and operational readiness |
| B5 | Decide whether and how to launch or partner | Evidence supports sustainable value; project lead approves terms and release |

Every stage is deferred. The numbering denotes dependencies, not dates or a guaranteed path; stages may be revised, paused or abandoned.

## B1 — Validate the market hypotheses

Refer to [hypotheses](HYPOTHESES.md) for the customer profiles and [initial research](INITIAL_RESEARCH.md) for sourced background. The hypotheses remain unvalidated.

- Established organisational AI adopters: assess repeatable spend, execution access, existing optimisation and standalone REX integration friction.
- Emerging organisational AI adopters: investigate useful AI applications, adoption barriers, equivalent subscription versus API ownership costs, and a potential CONDUIT + REX bundle.
- Managed delivery: only a possible service tier for organisations with limited technical capacity; evaluate demand, provider terms, credential control, support and margins before considering implementation.
- Consumer market: not the present commercial priority; investigate exceptions only if evidence warrants it.

Do not mistake competitor research or illustrative pricing for customer evidence. No outreach or pilot is authorised by this roadmap alone.

## B2 — Test product and economic viability

Assess REX as an independently integrable capability, using the versioned interfaces and reference implementation established in Part 1. Compare standalone integration with the bundle where appropriate. Measure cost per successful task, repeatability, regression, adoption, engineering effort and maintenance. Separate savings caused by changing billing models or providers from REX-specific savings. Include implementation, infrastructure, support and ongoing optimisation costs; compare equivalent outcomes and governance.

## B3 — Evaluate delivery and readiness

Explore possible one-off licensing, partnerships or other sustainable commercial models without assuming a pricing structure. Evaluate licensing and intellectual property, dependency and provider terms, security, privacy, ongoing support and release obligations. Managed API delivery is a separate service decision, not a prerequisite for REX. Prefer investigating customer-owned accounts and authorised administration before supplier-funded usage; no billing infrastructure or service implementation is authorised here.

## Product adoption and organisational readiness

**Deferred direction, not current delivery scope.** Personal use and credible measured REX results are the first priority. Commercial expansion, standalone commercial delivery and managed API services are distant possibilities requiring a separate project-lead decision after personal validation. The [commercial research area](commercial/README.md) records these hypotheses without adding implementation commitments.

This is a cross-cutting product track, not a commitment to build an enterprise platform or a hosted SaaS. Establish the relevant boundaries during phase 0, exercise them in personal use, and schedule wider deployment only after the project lead approves the scope and readiness criteria. External individual releases need not wait for every optional feature.

### External individual use

- Repeatable installation and onboarding on supported systems, with user-supplied provider credentials where appropriate and clear cost estimates.
- Configurable data and storage locations, migration, export, deletion and backup/recovery; no reliance on the creator's personal accounts, machine or files.
- Documented dependencies, accessibility, known limitations, update integrity and support expectations.
- Before distribution: review dependency licences, provider and external service terms, product licensing, privacy disclosures and release/security maintenance responsibilities.

**Readiness gate:** independent users can install, configure, use, update and recover the product without developer intervention on the declared supported configuration. Distribution terms and security limitations are documented and approved.

### Potential organisational use

- Evaluate deployment modes separately: individual managed installations, organisation-hosted services and, only if explicitly chosen, shared or multi-tenant hosting. No SaaS or multi-tenancy requirement for the MVP.
- Scope identities, roles, workspaces, files, memory, provider credentials, budgets, REX and reusable execution to authorised users and resources. Default deny across boundaries; enforce authorisation on the server/execution side, not just in the UI.
- Allow centrally managed configuration and policies, including provider/model allowlists, approved connectors and reusable packages, access revocation and budget allocation.
- Support appropriately scoped audit and usage reporting with configurable retention, export, redaction and access controls. Operational telemetry must not become unrestricted employee monitoring or expose private prompts/files by default.
- Evaluate identity integration, data handling and residency, encryption, backups, incident response, dependency maintenance, update distribution and applicable organisational/legal obligations before deployment. Compliance, certification, scale and service levels are not assumed.
- Preserve the local-first personal edition and avoid imposing organisational infrastructure costs on individual users.

**Readiness gate:** the intended deployment model, security and privacy requirements are agreed; cross-user/workspace isolation, permission enforcement, revocation, recovery and audit access are independently tested; relevant organisational approvals and support arrangements are in place before operational use.

## B4 — External pilots (if separately approved)

Define scope, success criteria, baseline, data permissions, responsibilities, rollback and exit conditions before testing with any third party. Compare matched outcomes and measure total costs and quality. Do not use employer data, accounts or code without appropriate permission. A pilot is not a commitment to wider release.

## B5 — Commercial decision

Review the evidence and decide whether to continue personal use, pursue a partner, investigate licensing or offer a product/service. No obligation to proceed. Any public release, business model or operational commitments require approval by the project lead.

[Back to Part 1](../ROADMAP.md)
