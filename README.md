# CONDUIT

A modular, local-first AI environment and product that connects one interface to language models, local software, tools and data. Initially developed for individual use, CONDUIT is intended to retain a path to wider personal adoption and potential organisational deployment. CONDUIT aims to make AI useful without requiring inference for every operation, and to reduce avoidable API expenditure over time through REX and reusable local capabilities.

> [!IMPORTANT]
> **Development and AI disclosure:** CONDUIT is a human-led product. ChatGPT (OpenAI) and Claude (Anthropic) are AI contributors to its planning, architecture, documentation and, when authorised, implementation and testing. AI contributions require human oversight and appropriate validation; they do not imply OpenAI or Anthropic sponsorship or endorsement.

> **Status:** v0.0.3 in development (29 November 2026), not released. Local web UI (Workbench layout with a REX execution and budget panel), a zero-inference execution check and the security foundations from the [threat model](docs/THREAT_MODEL.md) are implemented. Backend tests and a headless Chromium check pass on Linux; Windows validation remains outstanding. See the [changelog](docs/CHANGELOG.md). No live inference or saved conversations yet. See the [development roadmap](docs/ROADMAP.md).

## Project leadership and contributions

- **Product creator and project lead:** [shaunburt0n](https://github.com/shaunburt0n) — sets product direction, requirements, priorities, approvals and release decisions.
- **Technical lead (AI contributor):** Claude (Anthropic) — leads engineering proposals, implementation planning, architecture, code quality, testing and technical delivery within authorised scope.
- **Deputy product manager (AI contributor):** ChatGPT (OpenAI) — leads product alignment, requirements refinement, research, documentation, acceptance criteria and development continuity; also contributes technically when directed.

Both AI contributors work under the product lead's direction and follow the shared [contributor instructions](AGENTS.md), including the requirement to obtain lead approval before revising another contributor's work.

These are development roles, not a statement of legal authorship or intellectual property rights. External contribution, licensing and distribution terms will be determined before wider release.

Material product-lead contributions and collaborative decisions are recorded in the [contribution record](docs/CONTRIBUTION_RECORD.md).

## Purpose

CONDUIT began as an exploration of whether a personally controlled interface, billed by actual API usage, could offer better value and flexibility than relying exclusively on AI subscriptions. Saving money is an objective to measure, not a promised outcome. Subscriptions may remain useful for research, development and reviewing CONDUIT's own operational records.

The wider purpose is to build an intelligent environment that uses language models where intelligence adds value, rather than a model-centric chat interface that sends every request to an inference provider.

For example, a straightforward weather lookup can be handled by conventional software and displayed in chat; a routine Word document header edit can invoke an existing tested function instead of generating a new script; an ambiguous or complex technical task can still use a capable reasoning model.

The application owns the conversation, memory, execution, permissions and tool definitions. Inference providers supply capabilities rather than dictate the application's architecture.

## Product direction

**Current priority: personal use and real evidence.** CONDUIT is the personal reference implementation, delivery vehicle and testing environment for REX. REX is the primary prospective commercial proposition, but neither commercial expansion nor a managed service is a current development commitment. Any wider direction is contingent on credible personal-use results and a subsequent explicit decision by the product lead. Deferred hypotheses and source-linked research are recorded separately in [commercial research](docs/commercial/README.md).

CONDUIT is being developed as a product, not simply a bespoke tool for its creator. The initial personal deployment will serve as a practical proving ground for functionality, reliability, cost and usability. Subsequent distribution to other individuals, and potentially organisations, should be possible without redesigning the core product around one developer's machine, accounts or workflows.

The product should remain useful to someone who has never participated in its development: documented setup, understandable configuration, predictable updates, portable data and transparent costs are part of that objective. Organisational use may additionally require managed access, shared or isolated workspaces, configurable execution and provider policies, and auditable operations. Those requirements are future capabilities, not claims of current enterprise readiness or commitments to commercial release.

See [Part 1 — Build and validate](docs/ROADMAP.md) for current development and [Part 2 — Business and external adoption](docs/commercial/ROADMAP.md) for the deferred commercial roadmap. Part 2 requires a separate decision after reviewing real personal-use evidence.

## Scope

### Initial scope

The first usable release will be a locally hosted, browser-based chat application on Windows, with one working inference provider, streaming responses, persistent conversation history, usage visibility and foundational REX instrumentation. The first release is intentionally small, but its core contracts must accommodate the subsequent roadmap.

### Long-term scope

| Area | Intended capability |
|---|---|
| Chat | Streaming, Markdown, attachments, editing, regeneration and branching |
| Providers | OpenAI initially; additional hosted providers and optional local inference behind adapters; model and reasoning-effort selection where supported |
| Local execution | Deterministic operations, utilities and structured responses without an LLM call where safe |
| REX | Application-level logging, local analysis, portable review exports, reusable discovery and measurable optimisation |
| Memory and context | Persistent, inspectable, editable memory; relevant retrieval, token budgets, summarisation and caching |
| Projects and files | Separate instructions, conversation scopes, attachments, workspaces and shared tools |
| Cost management | Per-request, conversation and project costs; spending limits, usage breakdowns and model selection |
| Tools | Document processing, web research, GitHub and other opt-in integrations, sandboxed code execution, PC utilities |
| Automation | Local scheduling, monitoring and conditional notifications |
| Distribution | Browser-based interface first, then a Windows executable (.exe); PWA if web hosting is enabled |
| Voice | Optional future voice input/output and customisation through compatible adapters |
| External adoption | Repeatable installations for other individuals, portable configuration and data, documented upgrades and support boundaries |
| Organisational use | Potential managed deployments, identity and workspace isolation, policy controls, approved reusable distribution and scoped audit/usage reporting |

### Boundaries

- No mandatory cloud hosting, paid infrastructure, subscriptions or proprietary runtime dependencies for the baseline personal deployment outside chosen inference providers and optional external services. Electricity, hardware, API usage and optional hosting are real costs. Organisational deployments may have additional infrastructure, security, administration and support costs.
- No expectation of reproducing every feature of an existing AI product at launch.
- No automatic access to private files, privileged system actions or external accounts without explicit permissions.
- No automatic installation of unreviewed generated code or reusables.
- No assumption that future providers share identical features or pricing. Unsupported features must be represented honestly.
- No model training or self-modifying application as a requirement for REX. Improvement comes from reviewed software changes and better execution strategies.
- No assumed business model, public release, licence, hosted service or organisational compliance certification. Those decisions remain with the project lead.

## Design principles

- **Local first:** own storage and conventional processing; use remote services only when needed.
- **Provider independence:** maintain a canonical conversation and execution model with provider-specific adapters.
- **Modularity:** each capability has explicit, versioned interfaces, isolated dependencies and independent tests.
- **REX from day one:** instrument execution at the application level from the first request, including requests handled without inference.
- **Reuse before regeneration:** prefer validated, suitable local functions over repeatedly generating code.
- **First-class local responses:** local modules can produce messages, files and structured UI components in the same conversation as model responses.
- **Cost visibility:** make usage and estimated charges inspectable; avoid unnecessary routing calls or hidden model escalation.
- **Privacy and control:** credentials never enter prompts, logs or version control; file access and actions are scoped and auditable.
- **Product portability:** no hard-coded personal accounts, paths, API keys or workflows. Treat identity, workspace, execution host, policy and configuration as explicit boundaries even when the initial installation has only one user.
- **Deployability:** favour repeatable builds, documented onboarding, accessible interfaces, safe upgrades and recoverable data. Keep the single-user deployment simple while preserving a route to managed deployment.
- **Design for later, build for now:** establish extension points before dependent features, not speculative implementations of every future module. Minimise architectural backtracking without promising that all future refactoring can be avoided.

## How execution should work

1. Establish the request's conversation, project and permission scope.
2. Recognise safe, unambiguous local operations or retrieve relevant reusable definitions.
3. If interpretation or reasoning is required, call an appropriate model with only the relevant context and capabilities.
4. Execute authorised operations, validate results and return a conversation message, structured UI component or artifact.
5. Record execution, usage and outcomes in REX, including failures and fallback paths.

Direct local dispatch must not silently override ambiguous or contextual requests. For instance, a simple weather forecast may need only a weather service request, while advice about whether to change travel plans may require inference. Local results remain accessible to subsequent model turns.

## REX and continuous optimisation

REX is a foundational execution and optimisation mechanism, not a later feature or an instruction the model must remember to follow.

CONDUIT will collect structured operational records automatically: model/provider calls, token usage where reported, estimated costs, local operations, tool calls, repeated execution patterns, errors, retries, reusable selection and validation outcomes. Logging must not require extra inference. The system cannot infer or record private model reasoning; it records observable execution and any explicitly supplied rationale separately.

The intended improvement cycle is:

1. CONDUIT records operational evidence locally.
2. Local analysis identifies repeated or expensive patterns.
3. The user exports relevant, redacted records for review in an existing AI subscription or another chosen analysis environment.
4. A reusable or other optimisation is designed, tested and committed through a reviewed development process.
5. CONDUIT installs or loads the approved version and measures actual utilisation, reliability and estimated savings.

For a repeated Word header edit, memory or local discovery identifies a short tool definition. A model may interpret the request and supply parameters, but the registered function performs the actual edit locally. The source code need not enter the prompt. Fully deterministic requests can eventually avoid inference altogether.

REX should support deterministic, hybrid and inference-dependent optimisations. Savings must be measured against comparable outcomes, not assumed from token counts alone. See the [REX roadmap](docs/ROADMAP.md#rex-foundation-and-optimisation).

## Distribution strategy

The first interface will be a responsive local web application, accessible through a browser. The backend, execution engine, persistence and frontend must not be coupled to a specific deployment shell.

- **Local web:** initial development and primary testing environment; bind to localhost by default.
- **Windows executable (.exe):** package the same core application for convenient desktop installation and launch, rather than build a second application.
- **PWA:** conditional installable web client for desktop and mobile if the user elects to host the web app. Requires appropriate secure hosting, authentication and browser support. Remote access must not implicitly grant unrestricted local file or system access.

The exact frontend, backend and packaging technologies remain to be selected before implementation. External distribution and managed deployments require separate readiness checks, including dependency licences, provider/service terms, security, privacy and maintenance obligations. The current repository and planning work do not grant public distribution rights.

## Documentation

| Document | Purpose |
|---|---|
| [README.md](README.md) | Purpose, scope, design principles and project status |
| [AGENTS.md](AGENTS.md) | Shared operating instructions for AI contributors |
| [Roadmap Part 1](docs/ROADMAP.md) | Active: build CONDUIT and REX, validate through personal use |
| [Roadmap Part 2](docs/commercial/ROADMAP.md) | Deferred: business, external adoption and commercial decision gates |
| [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md) | Draft Part 1 threat model: assets, threats, controls and security requirements before Phase 1 |
| [docs/CHANGELOG.md](docs/CHANGELOG.md) | Version history: what changed, why, and how it was tested |
| [docs/CONTRIBUTION_RECORD.md](docs/CONTRIBUTION_RECORD.md) | Evidence-led attribution of product-lead and collaborative contributions |
| [docs/commercial/README.md](docs/commercial/README.md) | Deferred commercial hypotheses and initial research; not implementation scope |
| [Sites mockup review](docs/design/SITES_MOCKUP_V0.0.1.md) | v0.0.1 interactive design reference, fidelity review and suggested refinements |
| [REX test model shortlist](docs/research/REX_TEST_MODELS.md) | Low-cost inference options, dated pricing and testing recommendations |

## Repository layout

```
README.md          project overview
AGENTS.md          shared AI contributor instructions
CLAUDE.md          imports AGENTS.md for Claude Code
docs/
  ROADMAP.md       Part 1: build and validate
  CHANGELOG.md     version history and validation
  THREAT_MODEL.md  draft Part 1 threat model
  CONTRIBUTION_RECORD.md  material contributions and evidence
  commercial/      Part 2 roadmap and deferred commercial research
  design/          UI design references and review notes
  research/        technical research and testing options
```

The development shell adds `backend/` (FastAPI and REX logging), `frontend/` (HTML, CSS and JavaScript), `tests/`, `requirements.txt`, `requirements-dev.txt` and `constraints.txt` (exact tested dependency versions). Changes are recorded in [docs/CHANGELOG.md](docs/CHANGELOG.md). The proposed future structure is described in the [roadmap](docs/ROADMAP.md#proposed-repository-layout).

## Requirements and installation

### Run the development shell (Windows)

Install Python 3.11 or later and Git (check with `py -3 --version`; if it shows 3.10 or earlier, use e.g. `py -3.13` below), then run these commands in PowerShell from the repository clone:

```powershell
git clone https://github.com/shaunburt0n/conduit.git
cd conduit
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -c constraints.txt
.\.venv\Scripts\python.exe -m backend
```

Your browser opens CONDUIT automatically. If it doesn't, open the link printed in the terminal. The link contains a private access code that is valid until the server stops. Reloading the page keeps you signed in. A new tab or window shows "Not signed in": use the link from the terminal again, or restart the server. Use `--no-browser` to start without opening the browser. Use **Run local execution check** to verify that a non-model response can enter the conversation and produce a REX record; the REX panel on the right shows what was recorded and the current budget. On Windows the log defaults to `%LOCALAPPDATA%\Conduit\rex\events.jsonl`. To store local data elsewhere, set the `CONDUIT_DATA_DIR` environment variable to a folder before starting the server; the log is then written to `<folder>\rex\events.jsonl`. No API key or paid inference is required. Stop the server with Ctrl+C.

API keys (for later provider integration) are stored in Windows Credential Manager, never in files: run `.\.venv\Scripts\python.exe -m backend set-key openai` and paste the key when prompted (it isn't shown), or `delete-key openai` to remove it. Spending limits can be set in `<data folder>\config\budget.json`, for example `{"per_request_usd": 0.25, "daily_usd": 1, "monthly_usd": 10, "on_limit": "ask"}`. `on_limit` is `ask` or `block`, and `null` means no limit. These are placeholder defaults, still to be agreed. An invalid file stops the server from starting. The server binds only to loopback by default; remote access is not supported.

For backend tests:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt -c constraints.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

This is a development shell, not a stable release. The composer is deliberately disabled; provider integration, actual chat streaming, conversation persistence and full REX lifecycle instrumentation are not yet implemented.

## Known issues and version history

v0.0.3 passes 44 backend tests (Linux, Python 3.13), covering:

- the execution path and REX records;
- the request gate and session token;
- security headers;
- REX limits;
- key redaction;
- spending limits;
- request de-duplication;
- the budget endpoint.

A headless Chromium check on Linux confirmed that the launch link signs in, the execution check works with the security policy active, and a tab without the link is refused. Windows and Credential Manager behaviour have not been verified. No stable build is claimed.

| Version / stage | Summary | Result |
|---|---|---|
| Planning | Initial README and roadmap; purpose and architectural direction established | Documentation only |
| 0.0.1 | Local web shell, status endpoint, zero-inference check and JSONL REX telemetry | Development; backend tests passed, Windows/browser unverified |
| 0.0.2 (in development) | Review fixes (shared execution path, best-effort logging, pinned dependencies), threat model, secret scanning, and security foundations S1–S7 ([changelog](docs/CHANGELOG.md)) | Development; 42 backend tests and headless Chromium check passed on Linux, Windows unverified |
| 0.0.3 (in development) | C2 Workbench UI: icon rail, chats list, REX execution and budget panel, growing composer ([changelog](docs/CHANGELOG.md)) | Development; 44 backend tests and headless Chromium check at three widths passed on Linux, Windows unverified |

## Development notes

- Features are only called working when tested against their acceptance criteria; stable releases require validation on the target environment.
- Changes should preserve core contracts or provide explicit versioning and migration plans.
- Reusables must be independently testable, versioned and reversible.
- Architecture decisions, known limitations, meaningful deviations and validation evidence should be documented as development progresses.
- Do not commit API keys, private conversation data, REX logs or local application databases.
- Keep product decisions and contributor roles explicit; AI-generated changes are subject to the same review and release criteria as other contributions.
- During relevant development work, update the contribution record for material proposals, decisions, test findings and measured outcomes; preserve attribution and evidence.
