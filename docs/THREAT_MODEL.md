# Threat model — Part 1 (personal deployment)

> **Status:** Approved by the project lead on 5 December 2026, with these items still open: the Markdown sanitiser (arrives with Phase 1 rendering), redaction of REX exports (arrives with the export feature) and Windows credential persistence (test log I-6, decision before a real key is stored). Proposed by Claude (technical lead) on 28 November 2026 at the project lead's request. Its decisions are recorded below. The project lead authorised building S1–S7 as v0.0.2 on 29 November 2026; their status is updated below. Nothing in the "planned" or "reserved" columns is implemented. A threat model is required for the [Phase 0 exit gate](ROADMAP.md#phase-0--foundation-design).

[Back to README](../README.md) · [Roadmap Part 1](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Purpose and scope

This document lists:

- what CONDUIT must protect;
- who or what could cause harm;
- which controls exist now, which must exist before the first real provider call (Phase 1), and which only need a design seam now.

The aim is to lay foundations early so later phases don't force rework.

**In scope:** the Part 1 personal deployment. That is one person, one Windows PC, a browser UI on `localhost`, a local Python backend, a hosted inference provider, a local data folder and REX logs.

**Out of scope for now:** hosted or remote access (Phase 5), multiple users, and organisational deployment ([Part 2](commercial/ROADMAP.md)). The roadmaps require these to stay possible, so the relevant seams are listed under [Reserved seams](#reserved-seams-design-now-build-later).

Status terms used below:

- **Implemented:** in `main`, with tests.
- **Planned:** proposed for the stated phase.
- **Reserved:** a design seam only.
- **Accepted:** a known risk deliberately not addressed.

## What we protect (assets)

| ID | Asset | Why it matters |
|---|---|---|
| A1 | Provider API keys | Direct financial loss if stolen or misused; provider account suspension. |
| A2 | Money: provider spend | A bug, retry loop or abuse can spend real money quickly. |
| A3 | Conversations, memory, attachments | Personal and possibly sensitive content. |
| A4 | Local files and PC capabilities (Phase 2+) | Tools that read or edit files or run commands can cause damage beyond CONDUIT. |
| A5 | REX telemetry and exports | Evidence base for REX. It must be accurate (not polluted) and must not leak A1 or A3. |
| A6 | Reusables and application code | Code that runs with the user's permissions. A tampered reusable is equivalent to malware. |
| A7 | Integrity of results | A wrong "success" (for example, a document edit that silently failed) misleads the user and corrupts REX evidence. |

## Who or what could cause harm

| ID | Source | Realistic for Part 1? |
|---|---|---|
| T1 | **Malicious website** open in the user's browser, sending requests to `localhost` (cross-site requests, DNS rebinding). | Yes. This is the most common attack on local web apps. |
| T2 | **Untrusted content** reaching the model: documents, web pages, tool output, pasted text containing instructions ("prompt injection"). | Yes, from Phase 2–4 onwards, when tools and files exist. |
| T3 | **Model output** that is wrong or contains active content (for example, HTML or script in Markdown). | Yes, from Phase 1 (Markdown rendering). |
| T4 | **CONDUIT's own bugs:** retries, loops, failed logging and wrong success reports. | Yes. Most likely in practice. |
| T5 | **Other software on the same PC** calling the local API, or another Windows user account. | Possible. Software running *as the same user* can usually read the user's files anyway (see accepted risks). |
| T6 | **Supply chain:** a compromised Python/JS package, or an unreviewed reusable. | Possible. Low frequency, high impact. |
| T7 | **Accidental disclosure:** secrets or personal data committed to git, written to logs, or included in a REX export shared for review. | Yes. |
| T8 | **Physical access or theft** of the PC. | Possible. Mitigated by OS disk encryption, outside CONDUIT. |
| T9 | **Network attacker** reaching the server from the LAN or the internet. | No, while the server binds only to loopback. It becomes relevant at Phase 5. |

## Trust boundaries

```
 Browser tab (untrusted origin unless it is CONDUIT's own page)
      │  HTTP on 127.0.0.1 only
      ▼
 ┌────────────────── CONDUIT backend (trusted) ──────────────────┐
 │  Request gate → Orchestration → Executor → REX recorder        │
 │                                  │   │                         │
 │                 Provider adapter ┘   └ Local tools (Phase 2+)  │
 └──────┬──────────────────────┬───────────────────┬─────────────┘
        │ HTTPS                │ OS keyring        │ Data folder (%LOCALAPPDATA%\Conduit)
        ▼                      ▼                   ▼
   Inference provider     API keys (A1)      Conversations, REX logs (A3, A5)
   (external; output is untrusted)
```

Everything that crosses into the backend (browser requests, model output, file contents, tool results) is treated as untrusted input. The executor is the single choke point where permissions, budgets, idempotency and REX recording are enforced.

## Threats and controls

| ID | Threat | Source | Control | Phase | Status |
|---|---|---|---|---|---|
| R1 | A website drives the local API (cross-site request) | T1 | `Origin` must match; JSON content type required, which forces a browser preflight. | 0 | **Implemented** (v0.0.2: for all `/api/*`, see R2) |
| R2 | A new endpoint forgets R1's check | T1, T4 | Move the checks into one middleware that applies to every state-changing `/api/*` request by default (**S2**). | Before 1 | **Implemented** (v0.0.2, `backend/security.py`) |
| R3 | DNS rebinding (a site points its domain at 127.0.0.1) | T1 | `TrustedHostMiddleware` allows only `localhost` / `127.0.0.1`. | 0 | **Implemented** |
| R4 | Network exposure | T9 | Bind to `127.0.0.1` only; no option to change this until Phase 5 adds authentication. | 0 | **Implemented** |
| R5 | Other local software calls the API and spends money or reads history | T5 | Per-launch random access token, required on every `/api/*` request. The app opens the browser automatically with a launch link that carries the token in the URL fragment, which is never sent to the server or written to access logs. The page keeps it in `sessionStorage`, which is private to CONDUIT's own origin, sends it as an `X-Conduit-Token` header, and removes it from the address bar. A cookie is deliberately not used, because browsers share cookies across all ports on 127.0.0.1. The link stays valid until the server stops (**S3**). | Before 1 | **Implemented** (v0.0.2) |
| R6 | API key stolen from a file, log, error message or the browser | T5, T7 | Store keys in Windows Credential Manager (via the free `keyring` library), never in the repo or the browser. Redact key-shaped strings from logs and errors. Test that a key never appears in any response or log (**S1**). | Before 1 | **Implemented** (v0.0.2, `backend/credentials.py`; Windows Credential Manager not yet verified) |
| R7 | Runaway spend from bugs, loops or retries | T4 | Server-side budget checked *before* each provider call, against user-configurable limits (per request, day and month), with a configurable action at the limit (block or ask). Reserve the worst-case cost (input estimate plus `max_tokens` at a recorded price); unknown pricing follows the same configurable action (**S4**). | 1 | **Implemented** in the executor with a fake provider (v0.0.2, `backend/budget.py`, `backend/ledger.py`); applies to real providers once added |
| R8 | A retry repeats a paid call or side effect | T4 | Client-supplied request ID; the executor returns the stored result for a repeated ID instead of re-running (**S4**). Logging failure never turns success into an error. | 1 | **Implemented** (logging in PR #3; request IDs in v0.0.2) |
| R9 | Script injection through rendered model output or file names | T3 | Render Markdown through a sanitiser; strict `Content-Security-Policy` (`default-src 'self'`, no inline script) and related security headers on every response (**S5**). | Before 1 | Headers **implemented** (v0.0.2). The sanitiser arrives with Markdown rendering in Phase 1; the current UI uses `textContent`, so it is safe today |
| R10 | Telemetry leaks content or secrets | T7 | REX events are metadata only, enforced by the typed `RexEvent` contract. Add a test that no content field exists, a bounded log size and rotation, and redaction before export (**S6**). | 1 | **Implemented** (v0.0.2: field allow-list test, 10 MB rotation keeping 5 files). Export redaction comes with the export feature |
| R11 | Telemetry polluted by outsiders | T1 | Refused requests are not logged. | 0 | **Implemented** (PR #3) |
| R12 | Later multi-user or hosted modes need isolation that the stored data can't express | — | Every stored record and event carries `principal_id` and `workspace_id`, set to a single local default for now (**S7**). | Before 1 | **Implemented** for messages, REX events and the ledger (v0.0.2) |
| R13 | Prompt injection makes the model misuse tools | T2 | Tools declare permissions and are denied by default. Side-effecting actions need user confirmation unless pre-approved. Untrusted content is labelled and never promoted into instructions or memory automatically. | 2–4 | Reserved |
| R14 | A tool damages files or the PC | T2, T4 | Scoped file access (allow-listed folders), copy-first editing, timeouts, and sandboxed code execution with no unrestricted host access. | 2, 4 | Reserved |
| R15 | Tampered or unreviewed reusable | T6 | Versioned packages with a recorded hash, explicit approval before install, pinning and rollback. | 2 | Reserved |
| R16 | Compromised dependency | T6 | Exact versions in `constraints.txt`; periodic `pip-audit` (free); review new dependencies before adding them. | 0–1 | Pinning **implemented**; audit planned |
| R17 | Secrets or personal data committed to git | T7 | `.gitignore` covers `.env`, logs, databases and `local-data/`. A `gitleaks` scan of the full history runs on every push and pull request (`.github/workflows/secret-scan.yml`). A local pre-commit hook is optional. | 0 | **Implemented** (ignore rules; CI scan added, first run pending) |
| R18 | Data read from a stolen or shared PC | T5, T8 | Data folder lives under the user's profile (per-user Windows permissions). Recommend BitLocker. No app-level database encryption for Part 1. | — | Accepted (see below) |

## Security requirements before the first provider call

These are the proposed "build now" items (S1–S7). Each one is cheap now and would mean rework or data migration if added later. Each needs a test that proves it.

| ID | Requirement | Acceptance test |
|---|---|---|
| S1 | API keys only in the OS credential store; never in responses, logs, REX or the browser | A fake key is configured; a test greps every response, log line and REX event for it and finds nothing. |
| S2 | One request gate (origin, host, content type, token) applied to all `/api/*` routes by default | A new route added without any per-route code is still protected (test with a dummy route). |
| S3 | Per-launch access token required on `/api/*` | Requests without the token or with a wrong one get 401 and do not execute. |
| S4 | Budget check before each provider call; idempotent request IDs | A call over budget is refused before any network request (mock provider). Repeating a request ID returns the same result and makes one provider call. |
| S5 | Sanitised rendering, CSP and security headers | Responses carry the CSP header. Rendering `<img src=x onerror=…>` from a mocked model reply produces no script execution. |
| S6 | REX metadata-only, bounded and export-redacted | A schema test fails if a content field is added. The log rotates at its size limit. |
| S7 | `principal_id` / `workspace_id` on all stored records and events | Schema tests; default values set; a migration is not needed when a second workspace is introduced. |

## Reserved seams (design now, build later)

- **Permissions in the executor:** every operation declares what it may access; the executor checks this before running (Phase 2). S2 and the executor are where this plugs in.
- **Reusable install pipeline:** hash, approval record, version pin, rollback (Phase 2).
- **Sandboxed execution** for generated or untrusted code (Phase 4).
- **Authentication** for any remote access, replacing or extending the S3 token (Phase 5). Remote clients never gain unrestricted access to the host PC's files.
- **Organisational controls** (Part 2): server-side authorisation per principal and workspace (built on S7), scoped audit, retention and export policies.

## Accepted risks (Part 1)

- **Malware running as the same Windows user** can read the data folder, and can usually read the user's stored credentials. CONDUIT can't defend against a compromised user account. It relies on the OS and antivirus.
- **No database encryption at the application level.** Use Windows BitLocker or Device Encryption. Revisit before any distribution to others.
- **The provider sees what is sent to it.** This is inherent to hosted inference. It is mitigated by sending only relevant context (Phase 3) and by the user's choice of provider.
- **Single user, no login** for the localhost UI beyond the S3 token.

## Project-lead decisions and open questions

1. **Access token delivery (S3): decided 29 November 2026.** The app opens the browser automatically with the launch link.
2. **Budget limits (S4): decided 29 November 2026.** Limits are configurable, as the [Phase 1 roadmap](ROADMAP.md#phase-1--local-web-chat-mvp) requires ("configurable spending safeguards and explicit treatment of unknown usage"). The user sets per-request, daily and monthly limits, and chooses whether hitting a limit blocks or asks for confirmation. Default values are still to be agreed during implementation.
3. **Secret scanning (R17): decided 29 November 2026.** A free scan of every push and pull request with the open-source `gitleaks` tool in GitHub Actions, so commits from every contributor are checked. A manual run over all 49 existing commits found no leaks. A local pre-commit hook is optional.

## Review triggers

Revisit this document when:

- a new external service, tool type or file access is added;
- network exposure changes (Phase 5);
- a security bug is found;
- before any distribution to other people.

Record changes in the [changelog](CHANGELOG.md).
