# CONDUIT / REX — Part 1: Build and validate

> **Status:** v0.0.3 published as a pre-release (29 November 2026); no stable release. The project lead authorised an initial runnable shell, review fixes, the security foundations S1–S7 from the [draft threat model](THREAT_MODEL.md) and the Workbench UI. Phase 0 remains open; the shell is a limited technical spike, not completion of Phase 0 or the chat MVP. Backend tests pass on Linux and Windows, and the project lead verified v0.0.3 on Windows ([test log](testing/2026-11-29-v0.0.3-windows.md)). See the [changelog](CHANGELOG.md).

[Back to README](../README.md) · [Part 2 — Business and external adoption (deferred)](commercial/ROADMAP.md)

## Purpose and delivery approach

The project exists to build a provider-independent AI product, initially for personal use, that can combine language-model inference with local software, retain control over data and execution, and reduce unnecessary API costs through measured reuse. See the [purpose and scope](../README.md#purpose) for the full motivation.

The creator's personal installation is the first proving ground, not a permanent limit on the intended audience. External individual use and potential organisational deployment are product directions; they do not require a multi-user or hosted service in the initial MVP. Product direction, approvals and release decisions remain with the project lead; the AI contributors, ChatGPT (OpenAI) and Claude (Anthropic), contribute under that direction. See [project leadership and contributions](../README.md#project-leadership-and-contributions).

**Part 1 is the active development roadmap.** Its objective is a useful personal product and credible evidence of REX effectiveness. Commercial investigation and external delivery are explicitly separated into Part 2; they are not requirements to complete Part 1. Preserve future integration seams without building commercial infrastructure prematurely.

Chat is the first user-facing capability. REX is a foundational requirement, not a post-launch module. Later capabilities should attach to established interfaces rather than require a different application, storage model or conversation format.

Phase order indicates dependencies and priorities, not delivery dates. A phase may be split into smaller releases. New requirements may justify documented changes to the architecture; the goal is to minimise avoidable rework, not guarantee zero refactoring.

## Roadmap at a glance

| Phase | Scope | Status |
|---|---|---|
| 0 | Architecture, contracts, security and acceptance criteria | In progress; initial shell spike |
| 1 | Local web chat MVP, first provider, persistence, REX and usage | Planned |
| 2 | Local execution, reusable registry implementation and REX review workflow | Planned |
| 3 | Memory, projects, files and context optimisation | Planned |
| 4 | Additional providers, local inference, tools and automation | Planned |
| 5 | Optional hosted web app and PWA | Conditional |
| 6 | Optional voice and further capability expansion | Future |
| 7 | Native apps: Windows executable (.exe), then other platforms; packaging and desktop integration | Planned, last |
| Evidence gate | Personal-use validation and decision whether to consider Part 2 | Planned |

A [checkpoint](#checkpoints-between-phases) follows each of Phases 1 to 4.

## Checkpoints between phases

After each of Phases 1 to 4 passes its exit gate, development pauses at a checkpoint before the next phase starts (project lead decision, 1 December 2026). At a checkpoint, no new features are built: the project lead uses what exists, defects found in use are fixed, and the project lead decides whether the next phase is still the right step. A checkpoint has no fixed duration; it ends when the project lead decides.

| Checkpoint | After | Purpose |
|---|---|---|
| 1 | Phase 1 | Use CONDUIT for real work and collect REX data. Summarise it locally to find repeated tasks, costly calls, failures and retries, and choose Phase 2's first reusables from that evidence. This provides the recorded baseline that Phase 2's exit gate compares against. |
| 2 | Phase 2 | Use the reusables in practice; confirm they are used and reliable before adding memory and projects. |
| 3 | Phase 3 | Confirm that long conversations keep critical context and projects stay isolated in daily use. Narrow Phase 4 to the parts that actual use calls for. |
| 4 | Phase 4 | Decide whether the evidence is already sufficient to go to the [Part 1 exit gate](#part-1-exit-gate--personal-use-evidence); Phases 5 to 7 are not required for it. |

## Phase 0 — Foundation design

Before substantive provider, persistence and execution implementation, document the core boundaries, data ownership, threat model, selected technology stack and initial acceptance tests. v0.0.1 uses a dependency-light HTML/CSS/JavaScript frontend with FastAPI/Uvicorn and a local JSONL REX event writer. This is a reversible shell decision. SQLite is the approved persistence engine for Phase 1 (project lead decision, C-028). The frontend moves to React with TypeScript at the start of Phase 1, before the page grows (project lead decision, 5 December 2026, C-031); the backend stays Python/FastAPI. Architecture is recorded in [ARCHITECTURE.md](ARCHITECTURE.md). Choose components that are free to self-host for the baseline personal deployment, suitable for Windows packaging and viable for potential redistribution. Evaluate dependency and provider licensing/terms before external release, without selecting a product licence or business model prematurely.

The logical architecture must support:

- Presentation clients (local browser, later a hosted/PWA client and, last, native apps) using a stable application API.
- A conversation and orchestration core responsible for message lifecycles, permissions, context, dispatch and cancellation.
- Provider adapters exposing capabilities rather than assuming identical APIs; normalised streaming, usage and error events.
- A local operation registry and execution boundary, including a common response model for model-generated and non-model responses.
- Persistence for conversations, projects, files, memory references, settings, usage and REX records, with versioned schemas and migrations.
- An application-level event and instrumentation boundary that observes both provider and local operations.
- An optional integration/scheduling layer that uses the same permissions, execution and REX interfaces.
- Explicit installation, identity, workspace, configuration, execution-host and policy boundaries that can support later managed deployments. The MVP may use a single local identity and workspace without implementing accounts, organisational administration or shared tenancy.

The dependency direction is clients → application core → declared service contracts → replaceable implementations. Provider SDKs, filesystem details and desktop or web-shell specifics must not leak into the conversation core.

### Future-proofing commitments

| Future requirement | Contract or design reservation required from phase 1 |
|---|---|
| Multiple providers and local models | Provider adapter interface, capability flags, normalised usage and streaming events, provider/model IDs |
| Local responses and utilities | Canonical messages with origin, typed content (text, structured data, artifact reference), version and execution reference; no assumption every assistant message originates from an LLM |
| Reusables | Stable tool IDs, parameter/result schemas, versions, discovery and invocation boundary, permission and validation metadata |
| REX | Structured correlated events, execution IDs, timestamps, versioned schema and export path |
| Memory and retrieval | Context assembly interface, provenance, token budgets, scoped retrieval and replaceable storage |
| Projects and attachments | Stable workspace scope, optional project identifiers, artifact IDs and scoped storage; avoid embedding absolute local paths in portable records |
| Editing and branching | Stable message IDs, parent/branch references, immutable execution links; regeneration produces a new response |
| Cost limits | Provider-reported usage, price snapshots, preflight budgets, configurable enforcement and unknown-cost handling |
| Background workflows | Shared execution IDs, lifecycle states, cancellation and event reporting independent of a browser session |
| Desktop distribution | Explicit local configuration and data paths, shell-independent client/core API, isolated platform services |
| Hosting/PWA | Network boundary, authenticated sessions when remote, scoped permissions, portable client API; no client-side provider keys |
| Voice | Typed input/output and streaming/event contracts that can accommodate audio later without implementing audio now |
| External individual adoption | Installation-independent configuration, documented setup, portable data, migration/backup contracts and no hard-coded creator-specific dependencies |
| Potential organisational use | Explicit principal and workspace/tenant scope, server-side authorisation and policy checks at resource/execution boundaries, scoped credentials and telemetry, host identity, and replaceable identity/storage services; single-user implementation is sufficient initially |
| Managed reusables | Versioned package provenance, approval and trust metadata, permission declarations, distribution and rollback contracts independent of personal GitHub accounts |

Do not build empty modules just to satisfy a diagram. Specify the seams and verify the MVP does not foreclose them.

**Exit gate:** architecture choices and trade-offs recorded; contracts and storage design reviewed against the roadmap; threat model ([approved](THREAT_MODEL.md) 5 December 2026, with open items noted) and MVP test plan agreed ([draft](testing/PHASE1_TEST_PLAN.md)). No application code is required in the documentation stage.

## Phase 1 — Local web chat MVP

Deliver a responsive browser-based application running on the user's Windows PC.

- One initial provider adapter (OpenAI); configurable model selection where supported, API credentials stored on the backend.
- Streaming chat with Markdown/code rendering, conversation creation, reopening and persistence.
- Canonical conversation/message records that can later support branches, attachments, local modules and different providers.
- User-visible errors, cancellation and safe retry behaviour; avoid duplicate execution when retries occur.
- Per-request usage and estimated cost, a basic cumulative usage view, configurable spending safeguards and explicit treatment of unknown usage.
- Automatic REX instrumentation and export from the first real request, including provider calls, cancellation, errors, usage and timing.
- A common execution and response contract for future local operations. Include a test proving a non-provider response can enter the same conversation without invoking an LLM.
- Localhost binding by default; no public hosting, remote file access, or browser-exposed API credentials.

**Exit gate:** a user can create a conversation, stream a response, cancel a request and reopen history after restart. Reported token counts are recorded where available, costs are traceable to pricing assumptions, and logs can be exported without exposing credentials. A local response passes through the same message pipeline. Test on the target Windows environment before calling a build stable.

## Phase 2 — Local execution and reusable tools

Implement the reusable registry and execution layer using the contracts established earlier. Start with a small set of practical, deterministic capabilities rather than a large speculative library.

- Versioned reusable definitions with identifier, description, parameter and result schemas, permissions, limitations, dependencies, validation tests and implementation reference.
- Local discovery of relevant capabilities. Only short, relevant definitions should enter model context, not the full library or source code.
- Safe direct dispatch for explicit or unambiguous utilities; use model interpretation when ambiguity or conversational context requires it.
- Local execution with parameter validation, scope checks, controlled timeouts, cancellation and structured results.
- Structured UI components for suitable local responses, such as a calculation or forecast; external data sources may still require a network request.
- Read-only or copy-first document tooling; preserve originals by default and verify changes before reporting success.
- REX analysis and export workflow, approved reusable installation, version pinning and rollback.

**Example:** a model identifies a registered Word header tool and passes a document reference, section and replacement text. The application executes a tested local function without generating Python again. Direct execution is optional when intent and parameters are fully determined. Preserve formatting where supported and reject or flag unsupported cases.

**Exit gate:** demonstrate one zero-inference local utility and one model-dispatched reusable. Both return normal conversation results and produce correlated REX records. Test invalid parameters, ambiguous requests, execution failure, permissions, validation and rollback. Compare repeated operations against a recorded baseline.

## Phase 3 — Memory, projects and files

- Persistent user-editable memory with explicit provenance, retrieval controls, deletion and export. Avoid silently promoting tool outputs or untrusted documents into instructions.
- Project-scoped instructions, memory, files, conversations, costs and permissions.
- Attachments, document extraction, local indexing and artifact management, using scoped file references.
- Conversation branching, message editing and regeneration with traceable history.
- Context assembly that retrieves relevant memory and tool definitions locally, budgets tokens and supports summarisation and provider caching where available.
- Cross-provider portable conversation history and selective context sharing.

**Exit gate:** memory and project isolation are verified; editing/deletion behave as documented; a file can be attached, referenced and retrieved without sending unnecessary content; long conversations can respect context limits without silently losing critical context.

## Phase 4 — Providers, integrations and automation

- Add at least one additional hosted provider (e.g. Anthropic) through the existing adapter contract; support model switching within a conversation where feasible.
- Optional local inference adapter using compatible hardware and a separately selected runtime; measure quality, latency and resource usage.
- Configurable model selection and escalation, with user control. Add automatic routing only where REX evidence supports it; avoid unnecessary extra routing calls.
- Expand tools: document operations, research, GitHub, PC utilities, external connectors and sandboxed code execution, subject to explicit permissions.
- Local scheduling, monitoring and conditional notifications using the same execution engine; jobs persist across client disconnects, record failures and avoid duplicate side effects.
- Usage dashboard: provider/model/project breakdowns, comparable costs, REX utilisation, error rates and estimated savings.

**Exit gate:** demonstrate provider switching without changing the core data model, permission-scoped tool use, safe cancellation and a scheduled task that generates auditable results. No arbitrary model-generated code should run with unrestricted host access.

## Phase 5 — Hosted web app and PWA (conditional)

Only proceed if the user elects to make CONDUIT accessible beyond its host PC. A PWA is an installable web client, not a replacement for a backend or a guarantee of offline inference.

- Choose a secure hosting/remote-access approach; do not introduce a mandatory paid hosting service.
- HTTPS, authentication, session management, origin controls, rate limits and secret isolation.
- PWA manifest, service worker, installable responsive UI and appropriate offline behaviour; do not indiscriminately cache private conversation data.
- Distinguish the browser device from the execution host. Local files and PC capabilities remain scoped to their authorised host or an explicitly connected agent; remote access does not imply unrestricted desktop control.
- Mobile-browser compatibility, connection recovery, migration and access revocation.

**Exit gate:** demonstrate installation and normal use on supported target devices, confirm unauthenticated access is denied, verify local-host permissions do not expand remotely, and document hosting costs and platform limitations.

## Phase 6 — Optional voice and expansion

- Voice input/output, streaming audio and optional custom voices through suitable adapters.
- Explicit activation, interruption/cancellation, session lifecycle and separate voice usage measurement.
- Integrate voice with the same conversation, permission, tool and REX contracts; no parallel implementation of core execution.
- Evaluate further modules based on actual use, reliability, cost and REX evidence.

**Exit gate:** voice sessions are controllable, their costs and limitations are visible, and existing text/local workflows continue functioning. Voice is not a dependency of earlier releases.

## Phase 7 — Native apps: Windows executable (.exe) and other platforms

Native apps come last, after the PWA (project-lead decision, 29 November 2026). Package the existing application as a convenient Windows desktop distribution first, using the same core, data model and interface contracts. Other native platforms are considered only after that, on the same basis. Expected approach: native apps are thin wrappers around the PWA client and the same backend, not separate applications (project-lead view; the packaging choice remains open).

- Choose an appropriate packaging/shell approach after validating dependencies and distribution size.
- Installer or portable executable, explicit data directory, startup/shutdown lifecycle and migration/backup support.
- Secure credential access, local service lifecycle management and desktop-specific integration behind platform adapters.
- Retain browser-based development and testing; desktop packaging is not a second codebase.
- Document installation, upgrades, compatibility, recovery and any unsigned-binary warnings.

**Exit gate:** install or launch on a clean target Windows environment, use chat and local operations, preserve existing data across upgrade, and verify REX export and permission behaviour. No mandatory paid signing or infrastructure dependency for personal use.

## Part 1 exit gate — personal-use evidence

Personal use is the proving ground. Gather evidence progressively from the first real API call; do not wait until all optional modules are complete.

- A useful, reliable personal CONDUIT installation, with REX instrumentation and an approved reusable execution path.
- Real workload observations, including task frequency, eligible inference spend, model selection, errors, retries and fallback.
- Repeatable matched comparisons of baseline execution versus reuse on representative personal tasks, using comparable acceptance criteria. Measure input/output tokens, monetary cost, latency, quality and success rates.
- Account for discovery, routing, validation, implementation and maintenance effort. Separate REX-specific improvements from caching, model changes and billing-model changes.
- Evidence of reusable portability and documented integration seams; assess whether REX could operate outside CONDUIT without requiring a commercial deployment.
- Record limitations, counterexamples and unresolved risks; no predetermined savings threshold or duration is assumed.

The project lead reviews the evidence and decides whether to continue improving the personal product, narrow the REX scope or authorise investigation under Part 2. Completion of optional voice or PWA functionality is not required if the relevant evidence is sufficient. Completion of Part 1 does not automatically authorise Part 2.

## Product adoption and organisational readiness

The detailed external adoption and commercial roadmap has moved to [Part 2 — Business and external adoption](commercial/ROADMAP.md#product-adoption-and-organisational-readiness). Future-proofing contracts remain in Part 1; organisational functionality, commercial pilots and managed services are deferred.

## REX foundation and optimisation

### Minimum instrumentation

REX is application-level telemetry, not a model-generated narrative. The core must emit structured events even when no LLM is called. Use an append-oriented local record store with a versioned schema, stable correlation IDs and bounded retention.

Capture where applicable:

- Request/execution ID, conversation/project reference, authorised principal/workspace scope and execution host where applicable, parent event, timestamps and event schema version.
- Execution route (local, provider, hybrid), provider/model, tool/reusable ID and version.
- Status, latency, failures, retries, validation outcome and fallback route.
- Input/output/cached/reasoning usage as reported by the provider, without double-counting nested token categories.
- Price snapshot, currency, estimated cost and whether usage/cost is measured, estimated or unavailable.
- Reusable candidates, selected capability, utilisation and outcome where observable.
- Optional redacted task summaries, operation signatures and references to approved artifacts or generated scripts when useful for review.

Never equate instrumentation with access to hidden reasoning. Do not store API keys, authentication headers or sensitive content in standard logs. Raw prompts, tool parameters, generated scripts and outputs can contain secrets or personal data; default to metadata and redacted summaries, with explicit opt-in for fuller diagnostics. Exports must be reviewable, filterable and redacted before sharing. In managed deployments, access, retention and export destinations must also respect organisational policy; external AI review is optional and requires appropriate permission. Logging failures should be surfaced without silently duplicating side effects.

### Review and deployment cycle

1. Export an appropriate time range or task category from the local REX store in a portable, machine-readable format (e.g. JSONL plus optional summary).
2. Use local queries to surface repeated sequences, unnecessary calls, high-cost tasks, failures and unused reusables.
3. Review relevant records in an existing AI subscription or another selected analysis environment; no mandatory paid API call for review.
4. Design the improvement as a deterministic reusable, hybrid workflow, or inference-dependent optimisation.
5. Test against representative inputs, edge cases, safety constraints and prior task outcomes; record limitations.
6. Publish a reviewed, versioned change through GitHub or an approved local package. Require explicit approval before installing executable updates, validate integrity and support rollback.
7. Measure adoption, fallback rate, quality, latency and comparable inference cost after deployment.

Savings are estimates unless supported by matched before/after evidence. Include routing calls, failures, retries, provider prices and external tool costs. Track success and quality alongside savings to avoid rewarding incorrect execution.

## Proposed repository layout

The repository now contains the initial shell, tests and planning documentation. The following is a proposed future layout; not all listed directories exist.

```
README.md
docs/
  ROADMAP.md            Part 1: build and validate
  commercial/           Part 2 roadmap and deferred research
  CONTRIBUTION_RECORD.md  contribution attribution and evidence
  ARCHITECTURE.md       core contracts and dependency boundaries
  decisions/            architecture decision records
  CHANGELOG.md          version history and validation
  modules/              capability specifications and limitations
frontend/               shared web interface
backend/                application API and orchestration
  providers/            provider-specific adapters
  execution/            local and hybrid execution contracts
  rex/                  instrumentation and export
  persistence/          storage and migrations
reusables/              approved versioned local tools
tests/                  unit, integration and acceptance tests
packaging/              future desktop and web distribution
```

Local data, secrets, logs, caches and user files must live outside committed source or be explicitly ignored. The final directory structure and technology choices will be decided in phase 0.

## Release and change discipline

- Define acceptance criteria before implementing each phase; distinguish planned, implemented, tested and stable in documentation.
- Prefer small, reversible changes with tests at each interface boundary.
- Document architectural deviations and migrations; do not hide breaking changes behind a version bump.
- Maintain a changelog, issue references, reproducible setup instructions and known limitations once implementation begins.
- No mandatory paid infrastructure for the baseline personal deployment; assess any optional service's terms, costs and privacy implications before adoption. Wider deployment costs and obligations must be evaluated separately.
- Record contributor responsibilities, project lead approvals and external release readiness; do not assume that internal validation establishes suitability for third-party or organisational use.
- Review the roadmap when actual usage or REX evidence warrants a change.

[Back to README](../README.md)
