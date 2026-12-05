# Phase 1 test plan

> **Status:** Draft by Claude (technical lead), 5 December 2026, for the project lead's review. It is one of the [Phase 0 exit gate](../ROADMAP.md#phase-0--foundation-design) items. It defines what must pass before Phase 1 can be called done. It does not authorise any build.

[Test logs](README.md) · [Roadmap Phase 1](../ROADMAP.md#phase-1--local-web-chat-mvp) · [Architecture](../ARCHITECTURE.md) · [Threat model](../THREAT_MODEL.md)

## How this plan is used

- Every Phase 1 pull request lists which checks below it affects, and adds or updates **automated tests** for them. Automated tests use a fake provider and a temporary database, so they cost nothing.
- Each slice that changes what you see gets a short **Windows check** by the project lead before merging, recorded in a test log as usual.
- At the end of Phase 1, the project lead runs the **gate session**: every manual check below, in one sitting, on the [reference machine](REFERENCE_MACHINE.md), in a clean Edge profile. That log is the evidence that Phase 1 passed.
- Checks marked **paid** make real provider calls. They run only after the project lead approves a provider, model, key and test spend cap (architecture decision 5). Everything else is free.

Result key, as in the test logs: **Pass**, **Fail**, **Partial**, **Not run**.

## Gate checks

Each check maps to a line of the Phase 1 exit gate or the threat model. "Auto" means an automated test must exist; "Manual" means the project lead checks it in the browser.

### A. Start-up, sign-in and the React page (slice 1-0, regression)

| # | Check | How | Expected |
|---|---|---|---|
| A1 | Setup from a clean clone | Manual | README steps work as written, including the Node.js build step |
| A2 | Launcher | Manual | Double-clicking `start-conduit.bat` starts CONDUIT and opens the browser |
| A3 | Sign-in | Manual + Auto | Launch link signs in; the code is removed from the address bar; a new tab without it shows "Not signed in" |
| A4 | Same look as v0.0.3 | Manual | Rail, chats list, chat and REX panel; growing composer; drawers at narrow widths. Compare with the [v0.0.3 screenshots](screenshots/2026-11-29-v0.0.3-windows/) |
| A5 | Security headers unchanged | Auto | Every response still carries the strict content security policy; the built page loads with no policy errors in the console |
| A6 | Earlier fixes still hold | Manual | Tab icon present (I-1); status updates when the server stops (I-3); plain "Can't reach CONDUIT" message (I-4), if those fixes have landed |

### B. Conversations and persistence (slice 1a)

| # | Check | How | Expected |
|---|---|---|---|
| B1 | Create a conversation | Manual + Auto | A new chat appears in the chats list |
| B2 | Reopen after restart | Manual + Auto | Stop CONDUIT, start it again: the chats list and every message are still there, in order |
| B3 | Data stays outside the repository | Manual | The database is in `%LOCALAPPDATA%\Conduit`; `git status` in the project folder shows nothing new |
| B4 | Migration safety | Auto | Starting on an older database upgrades it and makes a backup copy first; a failed migration leaves the original untouched |
| B5 | Records ready for later phases | Auto | Every message stores its conversation, parent message, author role, scope and schema version |

### C. Chat with a provider (slices 1b to 1d)

| # | Check | How | Expected |
|---|---|---|---|
| C1 | Streamed reply | Auto (fake provider); Manual **paid** | Text appears progressively, not all at the end |
| C2 | Markdown and code | Manual | Headings, lists and code blocks render; code is readable |
| C3 | No script from replies | Auto | A reply containing `<img src=x onerror=…>` or a `<script>` tag renders as text and runs nothing (threat model S5) |
| C4 | Cancel | Auto; Manual **paid** | Pressing Stop ends the reply within a second or two; the partial reply is kept and marked as stopped |
| C5 | Errors are plain | Auto; Manual | A provider error, a wrong key and a lost connection each show a plain message, not raw technical text |
| C6 | No duplicate calls on retry | Auto | Resending the same request ID makes one provider call and returns the same reply (S4) |
| C7 | Model choice | Manual **paid** | The chosen model is used and shown |

### D. Cost, budget and usage (slices 1b and 1e)

| # | Check | How | Expected |
|---|---|---|---|
| D1 | Per-request cost | Auto; Manual **paid** | Each reply shows its token counts where the provider reports them, and its cost, labelled actual, estimated or unavailable |
| D2 | Costs traceable to prices | Auto | Every cost records which dated price snapshot it used |
| D3 | Spending limit | Auto; Manual | With a tiny limit set, a request is refused (block) or asks first (ask) before any provider call |
| D4 | Unknown cost | Auto | A provider that reports no usage is treated as the configured limit action, never as free |
| D5 | Running totals | Manual | The budget panel's day and month totals match the sum of the replies |

### E. REX (all slices)

| # | Check | How | Expected |
|---|---|---|---|
| E1 | One event per attempt | Auto | Success, failure, blocked and cancelled each produce exactly one REX event |
| E2 | Context choices recorded | Auto | Each provider call records the context strategy, messages included and left out, and estimated input tokens |
| E3 | No content in REX | Auto | Events contain no prompt, reply or key (the existing field test, extended) |
| E4 | Export | Manual + Auto | Exporting REX produces a file you can open; it contains no keys, launch codes or message text |
| E5 | Logging failure is safe | Auto | If the REX log can't be written, the reply is still returned and not retried |

### F. Local response through the same pipeline

| # | Check | How | Expected |
|---|---|---|---|
| F1 | Local reply in a conversation | Auto + Manual | A local, zero-inference response appears in a conversation like any other reply, is saved, survives restart, and records a REX event with route `local` and cost $0.00 actual |

### G. Keys and security

| # | Check | How | Expected |
|---|---|---|---|
| G1 | Key never leaks | Auto | A test key never appears in any response, log line, REX event, export or the page (S1) |
| G2 | Key storage | Manual | `set-key` stores the key in Windows Credential Manager with the persistence chosen in decision 6 (I-6) |
| G3 | Local only | Auto | The server listens on 127.0.0.1 only; requests from another origin or without the token are refused |

## macOS spot check

Not part of the gate, while macOS is a spot-check platform. After the Windows gate passes, the project lead repeats A1, A3, A4, B2 and one free chat check on the MacBook and notes the result in a separate macOS log.

## What this plan does not cover

- Screen-reader and keyboard-only accessibility (not yet tested on any version).
- Load, long-running use and very long conversations: these belong to checkpoint 1 and Phase 3.
- Gemini and Anthropic adapters (Branch 2): each adds C1, C4, C5 and D1 for its provider when it lands.

## Passing the gate

Phase 1 passes when every check above is **Pass**, or the project lead accepts a **Partial** with a recorded reason. The paid checks need at least one approved provider. A **Fail** blocks the gate until it is fixed and rechecked.
