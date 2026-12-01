# CONDUIT/REX

CONDUIT/REX is a personal research and development project exploring how AI reasoning, inference and conventional computation can work together more effectively.

**REX (Reusable Execution) is the primary interest:** an investigation into when AI-assisted work genuinely benefits from model reasoning, when it can reuse a previously validated operation, and when conventional software can perform the task without language-model inference.

**CONDUIT is the application:** a local-first, provider-independent AI environment that serves both as a useful personal tool and as a controlled, instrumented environment in which to develop and evaluate REX.

> [!IMPORTANT]
> **Development and AI disclosure:** CONDUIT/REX is a human-led project. ChatGPT (OpenAI) and Claude (Anthropic) are AI contributors to its architecture, documentation and, when authorised, implementation and testing. AI contributions require human oversight and appropriate validation; they do not imply OpenAI or Anthropic sponsorship or endorsement.

> **Status:** Phase 0 (foundation). v0.0.3 was published as a [pre-release](https://github.com/shaunburt0n/CONDUIT-REX/releases/tag/v0.0.3) on 29 November 2026; there is no stable release yet. Local web UI (Workbench layout with a REX execution and budget panel), a zero-inference execution check and the security foundations from the [threat model](docs/THREAT_MODEL.md) are implemented. Verified on Windows by the project lead on 29 November 2026 ([Personal PC](docs/testing/REFERENCE_MACHINE.md), Edge and Firefox; [test log](docs/testing/2026-11-29-v0.0.3-windows.md)); backend tests also pass on Linux. See the [changelog](docs/CHANGELOG.md). No live inference or saved conversations yet. See the [development roadmap](docs/ROADMAP.md).

## Portfolio purpose

CONDUIT/REX is both a personal technical pursuit and a portfolio project. Its secondary purpose is to demonstrate, through practical application, capabilities in:

- Logical and analytical reasoning.
- Problem-solving and technical judgement.
- Risk identification and awareness.
- Systems/process improvement.
- Quality control and assurance.
- Real-time learning and application of new knowledge.

Human contributions, decisions and interventions are documented throughout to allow these capabilities to be assessed on evidence rather than assertion.

*The project is not intended to demonstrate conventional software engineering proficiency, claim authorship of AI-generated code or present AI capabilities as human achievements.*

## Purpose

The project grew out of the project lead's interest in how AI systems reason, perform computational work and explain the decisions they make. What does a model actually need to work out afresh? Which parts of a task can be executed mechanically? How much repeated reasoning or generation can an application avoid without compromising the quality or reliability of its output?

An earlier, adjacent experiment, the Decision Documentation Protocol (DDP), explored the limits of contemporaneous decision records and retrospective explanations. That work led to REX, initially as a portable protocol for recording and reusing mechanical operations. CONDUIT extends the investigation by placing instrumentation, execution and reuse within an application rather than depending solely on instructions supplied to a model.

The central questions are:

- Which tasks require interpretation, judgement or novel reasoning, and which can be handled by deterministic operations?
- Can a model invoke an existing validated capability rather than regenerate its implementation?
- What does selecting, retrieving, adapting, executing and validating a reusable actually cost in time, context and inference?
- Where does additional model reasoning improve the outcome, and where does it introduce avoidable work?
- Can these behaviours be observed and evaluated consistently across tasks, models and providers?

For example, a straightforward weather lookup can be handled by conventional software and displayed in chat; a routine Word document header edit can invoke an existing tested function instead of generating a new script; an ambiguous or complex technical task can still use a capable reasoning model.

These are questions about the boundary between intelligence and execution, not a claim that all reasoning can or should be replaced. The project can observe application-level events, provider-reported usage, timing and outcomes; it cannot inspect private model reasoning or directly measure all internal provider computation. Token counts and charges are useful signals, not complete measures of compute or reasoning quality.

The possibility of paying for actual API usage rather than relying exclusively on subscriptions was also considered during CONDUIT's conception. Cost is a useful practical measurement and a potential benefit of successful optimisation, not the defining purpose of CONDUIT/REX or a promised outcome.

## Project direction

**Part 1 is the project in its current form:** build a useful personal AI environment, develop REX within it, and evaluate the results through genuine use. REX is the primary ongoing research and development interest; CONDUIT is both a worthwhile application in its own right and the reference implementation, delivery environment and proving ground for REX.

CONDUIT owns the conversation, context, memory, execution, permissions and tool definitions. Inference providers supply capabilities rather than dictate the application's architecture. Owning those boundaries makes it possible to examine what happens during a task, compare alternative execution strategies and improve the system on the basis of observed outcomes.

Success in Part 1 means a useful, reliable personal application and credible evidence about where REX helps, where it does not, and why. A negative result is valuable if it improves understanding. Commercial viability, a public release and external adoption are not success criteria.

See the [active development roadmap — Part 1](docs/ROADMAP.md). A separate, deferred exploration of potential external and commercial applications is retained under [Part 2](docs/commercial/README.md). It is not current implementation scope, and progressing it requires evidence from Part 1 and an explicit subsequent decision by the project lead.

## Project leadership and contributions

- **Project creator & lead:** [shaunburt0n](https://github.com/shaunburt0n) — sets product direction, requirements, priorities, approvals and build decisions.
- **Claude (Anthropic):** leads engineering, implementation, architecture, code quality, testing and technical delivery within scope, as defined by the project creator.
- **ChatGPT (OpenAI):** leads project alignment, requirements refinement, research, documentation, acceptance criteria and development continuity. Also contributes technically when directed by the project lead.

Both AI contributors work under the project lead's direction and follow the shared [contributor instructions](AGENTS.md), including the requirement to obtain lead approval before revising another contributor's work.

These are development roles, not a statement of legal authorship or intellectual property rights. No licence is granted: all rights are reserved (see [Licence](#licence)). External contribution and distribution terms will be determined before any wider release.

Material project-lead contributions and collaborative decisions are recorded in the [contribution record](docs/CONTRIBUTION_RECORD.md).

For the project creator's personal motivations and development objectives, see the [Author's Statement](docs/AUTHOR_STATEMENT.md) (awaiting the project lead's own text).

## Scope

### Initial scope

The first usable release will be a locally hosted, browser-based chat application on Windows, with one working inference provider, streaming responses, persistent conversation history, usage visibility and foundational REX instrumentation. The first release is intentionally small, but its core contracts must accommodate the subsequent Part 1 roadmap.

### Long-term scope

| Area | Intended capability |
|---|---|
| Chat | Streaming, Markdown, attachments, editing, regeneration and branching |
| Providers | OpenAI initially; additional hosted providers and optional local inference behind adapters; model and reasoning-effort selection where supported |
| Local execution | Deterministic operations, utilities and structured responses without an LLM call where safe |
| REX | Application-level logging, local analysis, portable review exports, reusable discovery and measurable optimisation |
| Memory and context | Persistent, inspectable, editable memory; relevant retrieval, token budgets, summarisation and caching |
| Projects and files | Separate instructions, conversation scopes, attachments, workspaces and shared tools |
| Usage and resource visibility | Per-request, conversation and project usage; timing, estimated charges, spending limits and model selection |
| Tools | Document processing, web research, GitHub and other opt-in integrations, sandboxed code execution, PC utilities |
| Automation | Local scheduling, monitoring and conditional notifications |
| Distribution | Browser-based interface first, then a PWA if web hosting is enabled; native apps (a Windows executable, then other platforms) last |
| Voice | Optional future voice input/output and customisation through compatible adapters |

### Boundaries

- No mandatory cloud hosting, paid infrastructure, subscriptions or proprietary runtime dependencies for the baseline personal deployment outside chosen inference providers and optional external services. Electricity, hardware, API usage and optional hosting are real costs.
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
- **Resource visibility:** make inference usage, latency, execution and estimated charges inspectable; avoid unnecessary routing calls or hidden model escalation.
- **Privacy and control:** credentials never enter prompts, logs or version control; file access and actions are scoped and auditable.
- **Portability:** no hard-coded personal accounts, paths, API keys or workflows. Treat identity, workspace, execution host, policy and configuration as explicit boundaries; make the personal installation reproducible and its data portable.
- **Maintainability:** favour repeatable builds, documented setup, accessible interfaces, safe upgrades and recoverable data. Keep the single-user deployment simple.
- **Design for later, build for now:** establish extension points before dependent features, not speculative implementations of every future module. Minimise architectural backtracking without promising that all future refactoring can be avoided.

## How execution should work

1. Establish the request's conversation, project and permission scope.
2. Recognise safe, unambiguous local operations or retrieve relevant reusable definitions.
3. If interpretation or reasoning is required, call an appropriate model with only the relevant context and capabilities.
4. Execute authorised operations, validate results and return a conversation message, structured UI component or artifact.
5. Record execution, usage and outcomes in REX, including failures and fallback paths.

Direct local dispatch must not silently override ambiguous or contextual requests. For instance, a simple weather forecast may need only a weather service request, while advice about whether to change travel plans may require inference. Local results remain accessible to subsequent model turns.

## REX and continuous optimisation

REX is the central investigation within CONDUIT/REX and a foundational execution and optimisation mechanism, not a later feature or an instruction the model must remember to follow.

CONDUIT will collect structured operational records automatically: model/provider calls, token usage where reported, estimated costs, local operations, tool calls, repeated execution patterns, errors, retries, reusable selection and validation outcomes. Logging must not require extra inference. The system cannot infer or record private model reasoning; it records observable execution and any explicitly supplied rationale separately.

The intended improvement cycle is:

1. CONDUIT records operational evidence locally.
2. Local analysis identifies repeated work, inference-dependent execution patterns, bottlenecks and potential candidates for reuse.
3. The user exports relevant, redacted records for review in an existing AI subscription or another chosen analysis environment.
4. A reusable or other optimisation is designed, tested and committed through a reviewed development process.
5. CONDUIT installs or loads the approved version and measures actual utilisation, resource consumption, reliability and output quality against an appropriate baseline.

For a repeated Word header edit, memory or local discovery identifies a short tool definition. A model may interpret the request and supply parameters, but the registered function performs the actual edit locally. The source code need not enter the prompt. Fully deterministic requests can eventually avoid inference altogether.

REX should support deterministic, hybrid and inference-dependent optimisations. Evaluate the full execution path: inference calls and reported tokens, local computation and latency, selection and retrieval overhead, validation, errors, quality and maintenance. Cost savings may follow, but lower token use alone does not establish a better outcome. Distinguish actual measurements, estimates, unavailable data and simulated results.

The [standalone REX protocol](https://github.com/shaunburt0n/AI-Ops-Optimisation/blob/rex-only/REX.md) (private repository, not publicly accessible) is maintained separately. CONDUIT's application-level implementation provides a way to test and extend the underlying approach through observable execution. See the [REX roadmap](docs/ROADMAP.md#rex-foundation-and-optimisation).

## Distribution strategy

The first interface will be a responsive local web application, accessible through a browser. The backend, execution engine, persistence and frontend must not be coupled to a specific deployment shell.

- **Local web:** initial development and primary testing environment; bind to localhost by default.
- **PWA:** conditional installable web client for desktop and mobile if the user elects to host the web app. Requires appropriate secure hosting, authentication and browser support. Remote access must not implicitly grant unrestricted local file or system access.
- **Native apps (last):** a Windows executable (.exe) first, then other native platforms if wanted. Each packages the same core application for convenient installation and launch, rather than being a second application.

The exact frontend, backend and packaging technologies remain to be selected before implementation. External distribution is outside current scope and would require a separate decision and readiness checks. The current repository and planning work do not grant public distribution rights.

## Documentation

| Document | Purpose |
|---|---|
| [README.md](README.md) | Purpose, scope, design principles and project status |
| [AGENTS.md](AGENTS.md) | Shared operating instructions for AI contributors |
| [Roadmap Part 1](docs/ROADMAP.md) | Active: build CONDUIT and REX, validate through personal use |
| [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md) | Draft Part 1 threat model: assets, threats, controls and security requirements before Phase 1 |
| [docs/testing/](docs/testing/README.md) | Manual test logs on the target environment, one per session, with screenshots |
| [docs/CHANGELOG.md](docs/CHANGELOG.md) | Version history: what changed, why, and how it was tested |
| [docs/CONTRIBUTION_RECORD.md](docs/CONTRIBUTION_RECORD.md) | Evidence-led attribution of project-lead and collaborative contributions |
| [Sites mockup review](docs/design/SITES_MOCKUP_V0.0.1.md) | v0.0.1 interactive design reference, fidelity review and suggested refinements |
| [REX test model shortlist](docs/research/REX_TEST_MODELS.md) | Candidate inference models, dated pricing and testing recommendations |
| [Standalone REX specification](https://github.com/shaunburt0n/AI-Ops-Optimisation/blob/rex-only/REX.md) | Separately maintained protocol underlying the REX investigation (private repository, not publicly accessible) |

Deferred material: [Part 2 commercial research and roadmap](docs/commercial/README.md) — separate from active development.

## Repository layout

```
README.md          project overview
LICENSE            all rights reserved; no licence granted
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
git clone https://github.com/shaunburt0n/CONDUIT-REX.git
cd CONDUIT-REX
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

v0.0.3 passes 44 backend tests on Linux and on Windows (Python 3.13), covering:

- the execution path and REX records;
- the request gate and session token;
- security headers;
- REX limits;
- key redaction;
- spending limits;
- request de-duplication;
- the budget endpoint.

A headless Chromium check on Linux confirmed that the launch link signs in, the execution check works with the security policy active, and a tab without the link is refused. On 29 November 2026 the project lead verified it on Windows: start-up, sign-in and refusal of tabs without the link, the execution check and REX panel, the budget, responsive drawers, Credential Manager key storage and removal, and the full test suite ([test log](docs/testing/2026-11-29-v0.0.3-windows.md)). Not checked with a screen reader. No stable build is claimed until the project lead releases one.

| Version / stage | Summary | Result |
|---|---|---|
| Planning | Initial README and roadmap; purpose and architectural direction established | Documentation only |
| 0.0.1 | Local web shell, status endpoint, zero-inference check and JSONL REX telemetry | Development; backend tests passed, Windows/browser unverified |
| 0.0.2 | Review fixes (shared execution path, best-effort logging, pinned dependencies), threat model, secret scanning, and security foundations S1–S7 ([changelog](docs/CHANGELOG.md)) | Development; 42 backend tests and headless Chromium check passed on Linux. Not released separately; included in the v0.0.3 pre-release |
| 0.0.3 (pre-release) | C2 Workbench UI: icon rail, chats list, REX execution and budget panel, growing composer ([changelog](docs/CHANGELOG.md)) | Pre-release published 29 Nov 2026; 44 backend tests pass on Linux and Windows; verified on Windows (Edge, Firefox) on 29 Nov 2026 |

## Development notes

- Features are only called working when tested against their acceptance criteria; stable releases require validation on the target environment.
- Changes should preserve core contracts or provide explicit versioning and migration plans.
- Reusables must be independently testable, versioned and reversible.
- Architecture decisions, known limitations, meaningful deviations and validation evidence should be documented as development progresses.
- Do not commit API keys, private conversation data, REX logs or local application databases.
- Keep product decisions and contributor roles explicit; AI-generated changes are subject to the same review and release criteria as other contributions.
- During relevant development work, update the contribution record for material proposals, decisions, test findings and measured outcomes; preserve attribution and evidence.

## Licence

Copyright © 2026 Shaun Burton. All rights reserved.

This repository is public so that it can be viewed. No licence is granted to use, copy, modify or distribute its code or documentation. See [LICENSE](LICENSE).
