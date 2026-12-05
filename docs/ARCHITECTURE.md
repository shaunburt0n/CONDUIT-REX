# Architecture

> **Status:** Drafted by Claude (technical lead) on 2 December 2026; reviewed by the project lead on 5 December 2026. Part 1 of this document describes what exists in v0.0.3 and is checked against the code. Part 2 is the Phase 1 design. The project lead decided four of its open questions on 5 December 2026 (see [decisions](#decisions-from-the-project-lead)); the rest of Part 2 is a proposal. Nothing in Part 2 is implemented. This document is one of the [Phase 0 exit gate](ROADMAP.md#phase-0--foundation-design) items.

[Back to README](../README.md) · [Roadmap Part 1](ROADMAP.md) · [Threat model](THREAT_MODEL.md) · [Changelog](CHANGELOG.md)

## Purpose

This document records how CONDUIT is put together: its layers, the contracts between them, where data lives and the rules each part follows. The roadmap says *what* gets built and when. This document says *how* the pieces fit, so that each Phase 1 pull request can be reviewed against an agreed design instead of introducing one.

## Layers and dependency direction

```
Browser page (frontend/)
   │  HTTP + JSON, per-launch token
   ▼
Request gate (security.py)          checks origin, host, content type and token on every /api/* call
   ▼
API routes (app.py)                 thin: parse the request, call the executor, shape the reply
   ▼
Executor (execution.py)             the single path every operation runs through
   ├── Ledger (ledger.py)            request de-duplication and spend reservations (SQLite)
   ├── Budget policy (budget.py)     user-configurable limits
   ├── REX log (rex.py)              metadata-only execution events (JSONL)
   └── Operation                     local function today; provider adapter from Phase 1
Contracts (contracts.py)            Message, RexEvent, Scope: shared, versioned shapes
Credentials (credentials.py)        OS credential store and log redaction
```

Dependencies point downwards only. The rule from the roadmap applies: provider SDKs, file-system details and browser specifics must not leak into the executor or contracts. Routes never call a provider or the ledger directly; they go through the executor.

## Part 1: as built (v0.0.3)

### Components

| Component | File | Responsibility | Origin |
|---|---|---|---|
| Launcher and key commands | `backend/__main__.py` | Starts the server on `127.0.0.1:8765`, opens the browser with the launch link, and stores or deletes API keys | ChatGPT (v0.0.1), extended by Claude (v0.0.2) |
| App factory | `backend/app.py` | Builds the app, chooses the data folder, wires the executor and mounts the page | ChatGPT (v0.0.1), extended by Claude |
| Request gate | `backend/security.py` | One middleware for all `/api/*` routes: same-origin and JSON for state-changing calls, per-launch token on every call; security headers on every response (threat model S2, S3, S5) | Claude (v0.0.2) |
| Contracts | `backend/contracts.py` | `Message` (schema 2), `RexEvent` (schema 3), `Scope` (principal and workspace) | Claude (v0.0.1 fixes, v0.0.2) |
| Executor | `backend/execution.py` | Runs every operation, times it, checks the budget, de-duplicates by request ID and records one REX event per attempt | Claude (v0.0.1 fixes, v0.0.2) |
| Ledger | `backend/ledger.py` | SQLite store for request claims and spend reservations | Claude (v0.0.2) |
| Budget policy | `backend/budget.py` | Per-request, daily and monthly limits and the action at a limit (block or ask) | Claude (v0.0.2) |
| REX log | `backend/rex.py` | Appends events to a bounded JSONL file (10 MB, 5 old files kept) | ChatGPT (v0.0.1), bounded by Claude (v0.0.2) |
| Credentials | `backend/credentials.py` | API keys in the OS credential store; secrets stripped from every log line | Claude (v0.0.2) |
| Page | `frontend/` | Workbench layout; plain HTML, CSS and JavaScript with no build step (moving to React, Decision 2) | Claude (v0.0.3) |

### How a request runs

Using the execution check (`POST /api/shell/check`) as the example:

1. The page sends the request with its `X-Conduit-Token` header and a client-generated `request_id`.
2. The request gate refuses it if the origin, content type or token is wrong. Refused requests are not recorded in REX, because nothing ran and any website could otherwise fill the log.
3. The gate sets the scope (the single local principal and default workspace). The client never chooses its own scope.
4. The route calls the executor. The executor claims the request ID in the ledger. If that ID already finished, the stored result is returned without running anything again.
5. The operation runs. For a provider call, the executor first reserves the worst-case cost against the budget and refuses before any network request if a limit would be exceeded.
6. The executor records one REX event and stores the result against the request ID.
7. The route returns the message, the REX event and whether logging succeeded.

### Rules the executor enforces

- **Fail closed before running.** If the ledger or budget check is unavailable, nothing runs. This protects against duplicate or unbudgeted paid calls.
- **Never fail after running.** Once an operation has run, a failure to write REX or the ledger is logged, never raised. A completed, possibly paid, call is never reported as failed, so a retry cannot repeat it (project lead's critical rule).
- **One event per attempt.** Success, failure and "blocked by a limit" each produce exactly one REX event.
- **Metadata only.** REX events hold no prompt, reply or key. A test fails if a content field is added.

### Contracts in force

| Contract | Version | Key fields |
|---|---|---|
| `Message` | 2 | `id`, `principal_id`, `workspace_id`, `origin` (local or provider), `kind` (text), `execution_id`, `text` |
| `RexEvent` | 3 | `event_id`, `execution_id`, `request_id`, scope, `timestamp`, `route`, `operation`, `status` (success, failure, blocked), `duration_ms`, `provider_calls`, `inference_cost_usd`, `cost_basis` (actual, estimated, unavailable, simulated), `error` |
| `Scope` | — | `principal_id`, `workspace_id`; set by the server only |
| `ProviderOutcome` | — | `text`, `cost_usd` (None if the provider did not report usage), `provider_calls` |

Changing a field means bumping the version and its matching type annotation; a test checks they agree.

### Where data lives

The data folder is `%LOCALAPPDATA%\Conduit` on Windows, or the folder in `CONDUIT_DATA_DIR` if set. Nothing in it is committed.

| Path | Contents |
|---|---|
| `rex/events.jsonl` (+ `events.1.jsonl` … `events.5.jsonl`) | REX events |
| `ledger/ledger.sqlite3` | Request claims and spend |
| `config/budget.json` | Optional spending limits; an invalid file stops start-up |
| Windows Credential Manager, service `CONDUIT` | API keys (never in the data folder) |

## Part 2: Phase 1 design (partly decided)

This is the design Claude proposes to build Phase 1 on. Each item marked **Decision** refers to the table at the end; decisions 1, 2, 3 and 7 are made, and 4 to 6 are still open.

### Module layout

```
backend/
  providers/
    base.py            adapter contract: capabilities, normalised stream events, usage, errors
    openai_compat.py   OpenAI-format adapter (OpenAI, and other services using the same format)
  persistence/
    db.py              SQLite connection and numbered migrations
    conversations.py   conversation and message storage
  context.py           context builder: chooses which stored messages are sent
  pricing.py           price snapshots used for cost estimates
```

Branch 2 adds `providers/anthropic.py` and `providers/gemini.py` against the same contract.

### Saved chats (slice 1a)

- A new database file, `data/conduit.sqlite3`, separate from the ledger. The ledger guards money and duplicates and keeps its own failure rules; keeping it apart means a problem in chat storage can't weaken those guards.
- Tables: `conversations` (id, title, scope, created, updated) and `messages` (id, conversation_id, `parent_id`, role, origin, kind, text, execution_id, scope, created, schema_version). `parent_id` is stored from the start so that Phase 3 branching and editing need no data migration.
- Full history is stored verbatim, as agreed for context control.
- Numbered migrations run at start-up, with a schema-version table. A backup copy is made before any migration runs.

**Contract change:** `Message` needs `conversation_id`, `parent_id` and `role` (user, assistant, system), which makes it schema 3. **Decision 1** (approve the contract change).

### Provider adapter contract (slice 1b)

- An adapter declares its capabilities (streaming, usage reporting, model list) and turns the provider's stream into common events: text delta, usage, finished, error.
- The executor gains a streaming path. The budget reservation and REX recording rules stay exactly as they are; only the delivery of text changes.
- Cancellation: the page stops the stream and tells the server, which closes the provider connection. A cancelled call may still be charged, so its reservation stays until usage is known.
- `RexEvent.status` gains `cancelled`, which makes REX schema 4. **Decision 1** covers this too.
- All tests use a fake provider. No paid call is made until **Decision 5**.

### Context builder v1 (slice 1c)

- Sends the newest messages that fit a token budget (the model's limit minus room for the reply). The system prompt is never dropped.
- Token counts come from the provider's tokeniser where one is available locally, otherwise a stated estimate, recorded as estimated.
- REX records the strategy used, how many messages were included and left out, and the estimated input tokens. It never records message content.
- Pinning, keyword retrieval and summaries wait for Phase 3. **Decision 3** confirms this split.

### Frontend move to React and TypeScript (slice 1-0)

The project lead decided on 5 December 2026 to move the page to React before Phase 1 grows it (**Decision 2**). The reason: a framework move only gets more expensive as the page grows, and the setup cost of a build step is best paid now, on a small page. This overrules Claude's recommendation to stay with plain JavaScript until checkpoint 3.

- A first Phase 1 slice rebuilds the current Workbench page in React with TypeScript, using Vite as the build tool. TypeScript was Claude's recommendation, confirmed by the project lead on 5 December 2026: it runs in the same build step and catches mistakes before the page runs. It keeps the same look and behaviour, and adds no new features, so it can be checked against the v0.0.3 test log.
- The built files are served by the backend from the same origin, so the strict security policy (`script-src 'self'`) stays unchanged.
- This adds Node.js as a development requirement on Windows and macOS, and a set of npm dependencies pinned with a lockfile. Setup instructions in the README change accordingly.
- Open detail for the slice's pull request: whether the built files are committed or built locally after each update.

### Streaming to the page (slice 1d)

- The reply streams over the existing `fetch` connection (server-sent events format), so the token header and request gate apply unchanged.
- Model replies are shown as Markdown through a sanitiser, as the threat model requires (S5), using React components.

### Pricing (slices 1b and 1e)

- Prices are kept in a local, user-editable file with the date each price was recorded, because provider prices change. Every cost estimate records which price snapshot it used. **Decision 4** covers the default limits and where prices come from.

## Decisions from the project lead

Recommendations are Claude's. Decisions 1, 2, 3 and 7 were made by the project lead on 5 December 2026.

| # | Decision | Recommendation and outcome | Blocks |
|---|---|---|---|
| 1 | Approve the contract changes: `Message` schema 3 (conversation, parent, role) and REX schema 4 (`cancelled` status) | Approve. Both are needed for saved chats and cancellation, and adding them now avoids a data migration later — **Approved.** | Slices 1a and 1b |
| 2 | Frontend for Phase 1: stay with plain JavaScript, or move to React and TypeScript | Claude recommended plain JavaScript (no build step). — **Decided: React with TypeScript now** (project lead overruled the recommendation; see slice 1-0). | Slice 1d |
| 3 | Context control in Phase 1: token-budget window only, with pinning, retrieval and summaries in Phase 3 | Window only, as recorded on 29 November — **Agreed.** | Slice 1c |
| 4 | Real spending-limit defaults (currently placeholders of 0.25, 1 and 10 USD) and how prices are kept | Keep low defaults until checkpoint 1 shows real usage; prices in a local dated file | First real API call |
| 5 | First real API call: which provider, model and key, and a spend cap for testing | Your choice; one cheap model first | Live testing only |
| 6 | Credential persistence (test log I-6): keep `keyring`'s default "Enterprise" setting, or force local-machine only | Local machine only. It costs little and removes the roaming risk on work PCs | Storing a real key |
| 7 | Approve the threat model, noting what remains open (Markdown sanitiser, export redaction, I-6) | Approve with those noted — **Approved.** | Closing Phase 0 |

## Known discrepancies

- `backend/ledger.py`'s module comment says the conversation storage engine "remains open". SQLite was approved on 29 November (C-028). The comment is corrected in the same change as this document.
- The roadmap's Phase 1 still names one provider (OpenAI). The decision to bring Anthropic and Gemini forward is recorded in project discussion; as agreed, the roadmap amendment goes in the first Phase 1 pull request.
