# Changelog

Every change to CONDUIT is recorded here: what changed, why, and how it was tested. Newest first. Material decisions and attribution are recorded in the [contribution record](CONTRIBUTION_RECORD.md).

Status terms: **implemented** (code written), **tested** (automated tests pass, environment stated), **verified** (checked on the target Windows environment and in a browser), **stable** (released by the project lead).

## Unreleased — Phase 1 test plan draft (5 December 2026)

Origin: the project lead asked Claude to draft the Phase 1 test plan, the last document needed for the Phase 0 exit gate. Drafted by Claude. Documentation only.

- Added `docs/testing/PHASE1_TEST_PLAN.md` (draft): the checks Phase 1 must pass, grouped by area (start-up and the React page, saved chats, chat with a provider, cost and budget, REX, local responses, keys and security). Each check says whether it is automated, manual or both, and which ones make paid provider calls. It also covers how each pull request uses the plan and what it does not cover. macOS is outside the gate: spot checks are optional, and full macOS testing comes before native packaging (project lead, on review).
- `docs/testing/README.md` and the roadmap's Phase 0 exit gate: linked the plan. At the project lead's review request, also removed the README's screenshot privacy reminder as self-evident.

Documentation only; no application behaviour changed or application tests required.

## Unreleased — Architecture draft (2 December 2026)

Origin: Phase 0 housekeeping, approved by the project lead on 2 December 2026. The Phase 0 exit gate requires recorded architecture choices; no architecture document existed. Drafted by Claude. See [C-031](CONTRIBUTION_RECORD.md).

- Added `docs/ARCHITECTURE.md` (draft). Part 1 describes v0.0.3 as built: layers, components, how a request runs, the executor's rules, contracts and data locations. Part 2 is a proposal for Phase 1, not approved: module layout, saved-chat storage, the provider adapter contract, context builder v1, streaming and pricing. It ends with seven decisions for the project lead.
- `README.md`: linked the new document.
- `backend/ledger.py`: corrected the module comment, which still said the persistence engine was undecided (SQLite was approved in C-028). Comment only; no behaviour change.
- `docs/CONTRIBUTION_RECORD.md`: added C-031.
- Project-lead decisions recorded on 5 December 2026 after review: the `Message` schema 3 and REX schema 4 contract changes are approved; Phase 1 context control is the token-budget window only; the threat model is approved with its open items noted (`docs/THREAT_MODEL.md` status, README); and the frontend moves to React at the start of Phase 1, overruling Claude's recommendation to stay with plain JavaScript (`docs/ROADMAP.md` Phase 0, new slice 1-0 in `docs/ARCHITECTURE.md`). The project lead also confirmed Claude's recommendation to use TypeScript.

Documentation and one code comment; no application behaviour changed.

## Unreleased — Project lead's note on Terminal copying (2 December 2026)

Origin: the project lead asked for a note in his own words to be added where the record logs him needing help with the Terminal. Claude added it verbatim, without editing.

- `docs/CONTRIBUTION_RECORD.md`: under the 29 November 2026 test session's "Where the tester needed help" list, added the project lead's note on Ctrl+C beneath the "Terminal copying" entry, attributed to him.

Documentation only; no application behaviour changed or application tests required.

## Unreleased — Transferable portfolio objectives (1 December 2026)

Origin: the project lead clarified the portfolio's professional objectives and approved the documentation changes, including edited wording for C-030. ChatGPT drafted the changes.

- `README.md`: clarified that software development is the setting for evidencing transferable professional capabilities, rather than the portfolio's professional objective; added a direct link to the contribution record.
- `docs/CONTRIBUTION_RECORD.md`: added C-030, cross-referencing C-027, and clarified the assessment context in the maintenance guidance. Retained existing attribution, impartiality and qualitative-evidence requirements. At the project lead's request, Claude moved the new guidance below the two personal objectives it builds on, so that the C-027 provenance note no longer appears to cover it.

Documentation only; no application behaviour changed. Author's Statement, contributor roles and technical roadmap are unchanged. Application tests not run because no executable files changed.

## Unreleased — Phase checkpoints and Claude autonomy (1 December 2026)

Origin: the project lead asked Claude for a delivery plan from the roadmap that separates work needing the lead's input from work Claude can handle. Claude proposed a pause after Phase 1 to use CONDUIT and collect REX data before building reusables, and an "autonomy ladder" of task types. The project lead accepted checkpoints after each of Phases 1 to 4 and set the ladder, for Claude only. The planning board itself stays outside the repository so that it does not duplicate the roadmap. See [C-029](CONTRIBUTION_RECORD.md). Documentation only.

- `docs/ROADMAP.md`: new "Checkpoints between phases" section, linked from the roadmap table. After each of Phases 1 to 4 there is a pause with no new features, real use, defect fixes and a project-lead decision on the next phase. Checkpoint 1 provides the baseline that Phase 2's exit gate compares against.
- `AGENTS.md`: new "Claude autonomy (Claude only)" section. Claude may open a draft pull request without asking first for changelog and test-log write-ups, test-only fixes, slices of an approved plan, small bug fixes from a test log, dependency patch updates and refactors with no behaviour change. Refactors include ChatGPT-written code, overriding "Review before revising" for refactors only, and each refactor pull request must say why. Documentation and everything else remain ask first; every merge still needs the project lead's approval. ChatGPT's workflow is unchanged.
- `docs/CONTRIBUTION_RECORD.md`: added C-029.

Documentation only; no application behaviour changed or application tests required.

## Unreleased — Contributor instructions alignment (1 December 2026)

Origin: the project lead asked whether anything in `AGENTS.md` was outdated or redundant. Claude reviewed it against the README, roadmap, contribution record and code; the project lead approved all suggestions and confirmed the SQLite decision (C-028). Documentation only.

- `AGENTS.md`: replaced the v0.0.1 test command (which omitted `constraints.txt`) with a link to the README, the single source for commands. Pointed UI work to the C2 Workbench (C-023) and marked the v0.0.1 Sites mockup as superseded. Added the changelog, threat model and test logs to the starting reading list. Added "verified" to the status terms, matching the changelog. Removed the line on keeping the shell lightweight and on undecided technology choices: technology status now lives only in the roadmap, and the guardrail is already covered by the rules on simple changes and on raising material changes before implementing them. Stated the project lead's existing rules: drafts reviewed before commit, explicit approval for every merge and release, and a changelog entry for every change. At the project lead's request, removed the closing pension joke to keep the file lean, since it is loaded into every AI session.
- `docs/ROADMAP.md`: Phase 0 now records SQLite as approved; the frontend framework remains a candidate decision.
- `README.md`: the contributor roles and the development notes now summarise and link to `AGENTS.md` instead of repeating it, which removes wording that had drifted ("project alignment" versus "product alignment").
- `docs/CONTRIBUTION_RECORD.md`: added C-028.

Documentation only; no application behaviour changed or application tests required.

## Unreleased — Repository rename (1 December 2026)

Origin: the project lead renamed the GitHub repository from `shaunburt0n/conduit` to `shaunburt0n/CONDUIT-REX`. Updated by Claude at the lead's request. Documentation only.

- README Windows setup: clone URL and folder name now use `CONDUIT-REX`.
- Commit, compare and pull request links in `docs/CONTRIBUTION_RECORD.md` are left unchanged as historical evidence; GitHub redirects them to the renamed repository.
- Existing clones keep working through GitHub's redirect; to update one, run `git remote set-url origin https://github.com/shaunburt0n/CONDUIT-REX.git`.

Documentation only; no application behaviour changed or application tests required.

## Unreleased — Author's statement and portfolio evidence (29 November 2026)

Origin: the project lead defined personal portfolio and learning objectives, exclusive ownership of the personal statement, and qualitative cumulative contribution-recording requirements. Drafted and implemented as documentation by ChatGPT at the lead's direction (C-027).

- Added `docs/AUTHOR_STATEMENT.md` as an author-controlled placeholder with a caution notice; no AI-drafted personal statement is included.
- Added a README link to the placeholder.
- Extended `AGENTS.md` with editorial ownership, impartial contribution and learning records, recurring evidence, descriptive classifications and an explicit prohibition on numerical personal competency assessment.
- Recorded the decision and cross-referenced the existing C-026 corrective intervention in `docs/CONTRIBUTION_RECORD.md`. The separate portfolio report and working statement draft remain outside the repository.

- Amended by Claude at the project lead's request: moved the detailed contribution-recording requirements from `AGENTS.md` into the maintenance section of `docs/CONTRIBUTION_RECORD.md`, leaving a short summary and link, because `AGENTS.md` is loaded into every AI session and should stay focused on working rules. At the project lead's direction, also replaced "product lead" with "project lead" across the repository (documentation and one code comment in `backend/budget.py`; no behaviour change), and linked PR #9 from C-027.

Documentation only; no application behaviour changed or application tests required.

## Unreleased — Test logs (29 November 2026)

Origin: the project lead asked for a proper test log in the repository, with one log per test session or version, and screenshots filed alongside. Set up by Claude. Documentation only.

### Added

- `docs/testing/README.md`: how test logs are named and stored, a screenshot privacy check, and an index of logs.
- `docs/testing/2026-11-29-v0.0.3-windows.md`: the first Windows test session for v0.0.3 (complete: pass).
- `docs/testing/REFERENCE_MACHINE.md`: the project lead's test PC ("Personal PC"), with its hardware and software versions, so that "verified on Windows" names the machine it was verified on. Linked from the README status line, the test log and the test-log index. Requested by the project lead.
- `docs/CONTRIBUTION_RECORD.md`: "AI contributor observation — Claude" under 29 November 2026 Windows testing, recorded by Claude at the project lead's request. It covers detail the tester gave beyond the checks, the questions they asked, suggestions adopted, where they overruled Claude and where they needed help. Each point is timestamped, and the section is written to be impartial. Linked from the test log.

### Fixed

- `tests/test_shell.py`: every `read_text()` and `write_text()` call now passes `encoding="utf-8"`. On Windows, Python's default text encoding is cp1252, so `test_page_has_no_inline_script_or_style` failed reading the "●" in `index.html` (test log I-7). Test-only change; the app's own file reads already set an encoding. Checked on Linux with `-X warn_default_encoding -W error::EncodingWarning`: 13 errors before, all 44 tests pass after. Confirmed on Windows: 44 tests, OK.

## Unreleased — Roadmap: native apps last (29 November 2026)

Origin: the project lead decided that native apps (the Windows executable and any other native platforms) come last, after the PWA. Applied by Claude. See [C-025](CONTRIBUTION_RECORD.md). Documentation only; no code changed.

### Changed

- `docs/ROADMAP.md`: phases reordered. Phase 5 is now the hosted web app and PWA (still conditional), Phase 6 is optional voice, and Phase 7 is native apps: a Windows executable first, then other platforms. Each phase's content and exit gate are unchanged, apart from a note on the native phase: it comes last and is expected to wrap the PWA rather than be a separate application. The architecture list now names native apps last.
- `README.md`: the scope table and distribution strategy list the PWA before native apps.
- `docs/THREAT_MODEL.md`: references to hosted or remote access now point to Phase 5 instead of Phase 6.

### Checked

- Searched all docs for phase numbers, `.exe`, PWA and "native", and confirmed no remaining references to the old order. Commercial docs mention the PWA only as optional and needed no change.

## Unreleased — CONDUIT/REX project framing (29 November 2026)

Origin: the project lead directed a REX-first README, emphasising the investigation of AI reasoning, inference and computation rather than leading with cost savings, and selected CONDUIT/REX as the overall project name. ChatGPT drafted the revision. See C-024 in the [contribution record](CONTRIBUTION_RECORD.md).

### Changed

- README now introduces REX as the primary research and development interest and CONDUIT as the application and proving ground.
- Reframed the purpose around reasoning, conventional execution, reuse and empirical evaluation; retained cost as one practical measure rather than the project's defining objective.
- Removed prospective external and organisational adoption from the active scope table and consolidated commercial material into deferred references. No roadmap commitments or code changed.
- Retained existing AI attribution, installation instructions, implementation status and technical limitations.

### Checked

- Compared README against the current main baseline; checked local document links, roadmap anchors and preservation of installation and version-status sections. Documentation only; no application tests or inference calls performed.

### Reconciled

- Combined with 0.0.2 and 0.0.3 by Claude at the project lead's request. The README keeps the new framing and the current 0.0.3 status line. Changelog entries are in date order. C-024 now refers to C-012 and links PR #7 as evidence. C-022 and C-023 moved under a 29 November heading. Documentation only.
- Contributor list in the README reworded by the project lead: role titles removed and responsibilities restated (Claude: engineering, implementation, architecture, code quality, testing and delivery; ChatGPT: project alignment, requirements, research, documentation, acceptance criteria and continuity). Wording supplied by the project lead; Claude applied it and corrected one typo. AGENTS.md still uses the role titles.

## 0.0.3 (pre-release) — C2 Workbench UI (29 November 2026)

Origin: the project lead asked for UI options, chose direction C2 ("Workbench, subtle terminal") from Claude's mockups, and then asked for it to be built in a new PR. Implemented by Claude. See [C-023](CONTRIBUTION_RECORD.md). Builds on 0.0.2. Published by the project lead as a [GitHub pre-release](https://github.com/shaunburt0n/CONDUIT-REX/releases/tag/v0.0.3) on 29 November 2026; not a stable release.

### Changed

- **New layout** (`frontend/index.html`, `styles.css`, `app.js`), replacing the v0.0.1 page:
  - an icon rail (Chats, Tools, REX), a chats list, the chat column and a REX panel on the right;
  - green-on-black terminal accents at the edges (rail, REX panel, composer), with the chat itself kept calm and readable;
  - a one-line composer that grows as you type, up to about 9 lines (fixes "the message input is too tall");
  - the REX panel shows the last execution (route, operation, provider calls, cost and its basis, duration, status, whether it was logged) and the budget (today, this month, per-request limit, action at a limit, with text bars);
  - narrower windows: below 1100 px the REX panel becomes a drawer; below 760 px the chats list does too. Escape or tapping outside closes a drawer.
- Tools is shown but disabled, and the chats list says history arrives later: neither exists yet.
- System fonts only. The mockup's web fonts are not loaded, because the page's security policy allows same-origin files only and CONDUIT shouldn't contact Google on every start. On Windows the terminal text uses Cascadia Mono or Consolas.
- Version set to 0.0.3.

### Added

- `GET /api/budget` (read-only): the current limits and today's and this month's spend, for the panel. Returns 503 rather than $0 if the ledger can't be read.
- The check result now includes the REX event (`rex`), which is metadata only, so the panel shows what was actually recorded. Repeated requests return the same event.

### Tested

- 44 backend tests pass (Linux, Python 3.13): two new budget tests, and checks that the result's REX event matches the logged one and survives a repeat.
- Headless Chromium on Linux at 1280, 960 and 390 px wide: the execution check and budget load with the security policy active, the composer grows, drawers open, there is no sideways scrolling, and a tab without the launch link shows "Not signed in". No console errors other than that expected 401.
- **Verified on Windows** by the project lead on 29 November 2026 in Edge and Firefox, including the full test suite (44, OK) after the I-7 test fix. See the [test log](testing/2026-11-29-v0.0.3-windows.md). Not checked with a screen reader.

## 0.0.2 (in development) — Security foundations S1–S7 (29 November 2026)

Origin: security requirements S1–S7 proposed by Claude in the [threat model](THREAT_MODEL.md). The project lead approved building them as v0.0.2, and decided that the browser opens automatically and that limits are configurable. Implemented by Claude. See [C-022](CONTRIBUTION_RECORD.md). v0.0.2 is not released.

### Added

- **S2 One request gate** (`backend/security.py`). Every `/api/*` route is protected by default, so new endpoints can't forget a check. State-changing requests must come from CONDUIT's own page and send JSON. The content-type check is now case-insensitive, which fixes a limitation noted in the review.
- **S3 Per-launch access token.**
  - `python -m backend` generates a random token and opens the browser with it in the URL fragment. The fragment is never sent to the server or logged.
  - The page keeps the token in `sessionStorage`, which is private to CONDUIT's own address and port, and sends it as an `X-Conduit-Token` header on every API call. Other programs, and tabs opened without the link, get 401.
  - A cookie was tried first and rejected in self-review: browsers share cookies across every port on 127.0.0.1, so any other local server the browser visited would receive it.
  - Reloading the page keeps the session. A new tab needs the launch link again.
  - The link is printed in the terminal in case the browser doesn't open, and `--no-browser` skips opening it.
  - The module-level `app` object was removed, since the server now needs a token at startup.
- **S5 Browser security headers** on every response: a strict Content-Security-Policy with no inline scripts, plus `nosniff`, `DENY` framing, `no-referrer`, and `no-store` on API responses. A test checks the page has no inline code.
- **S7 Owner and workspace fields.** `principal_id` and `workspace_id` are on every message, REX event and ledger row, set to `local` / `default`. The server sets them from the session, never from the client. Message schema 1 → 2; REX schema 2 → 3.
- **S6 REX bounds.** A test fails if a REX field is added without review, or if a field name suggests content. The log rotates at 10 MB and keeps 5 old files.
- **S1 API key storage** (`backend/credentials.py`).
  - Keys are stored in the OS credential store (Windows Credential Manager) via the free, MIT-licensed `keyring` library, using `python -m backend set-key NAME` and `delete-key NAME`.
  - Every log line, including tracebacks and Uvicorn's, has registered secrets (keys, the launch token) and common key formats replaced with `[REDACTED]`.
- **S4 Spending limits and no double-runs** (`backend/budget.py`, `backend/ledger.py`, `Executor.run_provider`).
  - Before any paid call, the estimated worst-case cost is checked against per-request, daily and monthly limits (local time) and reserved.
  - At a limit, the call is either blocked or needs confirmation (`on_limit`). An unknown cost is never assumed to fit.
  - The reservation is replaced with the provider-reported cost afterwards. A failed call keeps its estimate, because it may have been charged.
  - Blocked calls are recorded in REX with status `blocked`.
  - Requests can carry a `request_id`: a repeat returns the stored result without running again, a request still running gets 409, and a failed request may be retried.
  - The ledger uses Python's built-in SQLite. This doesn't decide the conversation storage engine.
  - Limits come from `<data>/config/budget.json`. The defaults (0.25 / 1.00 / 10.00 USD, "ask") are placeholders to be agreed. An invalid file stops startup.
  - No provider exists yet, so this is exercised with a fake provider.
- The UI sends a fresh `request_id` with each check and explains when it isn't signed in.

### Changed

- Version set to 0.0.2. `keyring` added to `requirements.txt`, and `constraints.txt` regenerated.

### Tested

- 42 backend tests pass (Linux, Python 3.13, clean virtual environment with `constraints.txt`, warnings as errors). They cover each of S1–S7 against the acceptance tests in the threat model.
- Headless Chromium (Linux) against a real server:
  - the launch link signed in and was removed from the address bar;
  - the execution check worked with the security policy active, with no console errors;
  - the session survived a reload;
  - a separate browser profile without the link was refused;
  - the launch token did not appear in the server's log.
- Self-review with an automated code review found ten issues, all fixed, with tests:
  - The session cookie was shared across local ports, so it was replaced with a header token.
  - A crashed request could stay "running" for good. Abandoned claims now expire after 10 minutes and are cleared at startup.
  - Confirmed calls of unknown cost counted as free. They now reserve the per-request limit.
  - A Windows byte-order mark in `budget.json` stopped startup.
  - Secrets inside exception or object log arguments were not redacted.
  - A failed log rotation dropped events.
  - A ledger error on the check returned an unhandled 500. It is now a handled, recorded failure.
  - A request ID reused for another operation replayed the wrong result. It is now refused with 409.
  - Daily and monthly windows were off by an hour around daylight-saving changes.
  - The key commands showed tracebacks for ordinary mistakes.
- **Not verified:** Windows, Windows Credential Manager (`set-key`), and the automatic browser opening on Windows.

## 0.0.2 (in development) — Draft threat model (28 November 2026)

Origin: the project lead asked for strong security foundations to avoid later rework; Claude proposed and drafted. See [C-021](CONTRIBUTION_RECORD.md). Documentation only; no code changed.

### Added

- [docs/THREAT_MODEL.md](THREAT_MODEL.md): assets, threat sources, trust boundaries, 18 threats with controls and status, seven proposed security requirements to build before the first provider call (S1–S7, each with an acceptance test), reserved seams for later phases, accepted risks and open questions. Linked from the README and the Phase 0 exit gate. **Status: draft, awaiting project-lead approval.**

- `.github/workflows/secret-scan.yml`: runs `gitleaks` 8.21.2 (pinned, checksum-verified) over the full git history on every push and pull request, with read-only permissions. Approved by the project lead on 29 November 2026. It costs nothing while usage stays within GitHub's free Actions allowance for private repositories.
- Project-lead decisions recorded in the threat model: the browser opens automatically with the access link (S3), and budget limits and the action at a limit are user-configurable (S4).

### Tested

- Links and the "implemented" statuses were checked against the current `main` source.
- `gitleaks` 8.21.2 run locally over all 49 commits: no leaks found. A throwaway repository containing a fake GitHub token was reported, confirming detection works. The binary's checksum matched the published value.
- The GitHub Actions workflow itself hasn't run yet; its first run on this PR is the test.

## 0.0.2 (in development) — v0.0.1 review fixes (28 November 2026)

Origin: Claude's technical review of ChatGPT's v0.0.1 shell; the project lead approved all four recommended fixes. Implemented by Claude. See [C-020](CONTRIBUTION_RECORD.md).

### Changed

- **Logging failure no longer fails a completed operation.** Previously, if the REX log could not be written, the server returned an error (503) even though the operation had already run. With a paid provider call, that error would invite a retry and a second charge. The server now returns the result with `rex_logged: false` and writes a warning to the server log. The UI shows "REX NOT RECORDED" in that case.
- **One shared execution path** (`backend/execution.py`). Operations now run through `Executor`, which times the operation, builds the response message and records the REX event. Route handlers no longer build these by hand. Only local operations exist so far; provider calls will go through the same path in Phase 1.
- **Typed, versioned contracts** (`backend/contracts.py`). The response `Message` (schema 1, same shape as before) and `RexEvent` are now defined models rather than inline dictionaries.
- **REX event schema 1 → 2.** Changes:
  - New `cost_basis` field: `actual`, `estimated`, `unavailable` or `simulated`. A local operation records `actual` with a cost of 0.
  - `inference_cost_usd` may be `null` when the cost is unavailable.
  - New `error` field: a short code only, never exception text, so private details stay out of the log.
  - `status` can now be `success` or `failure`. Failed operations are now logged.
  - Refused requests (wrong origin, host or content type) are deliberately **not** logged. Nothing ran, so they aren't execution evidence. Logging them would also let any website the user visits add lines to the log. This corrects the original review, which suggested logging them.
  - `/api/status` reports `rex_schema: 2`. Existing schema 1 lines in a local log are left unchanged.
- **Timing covers the whole operation.** The timer now runs in the shared path, around the operation itself. For the shell check it still reads near zero, which is accurate because that check does almost nothing.
- **Test dependency:** `httpx` replaced by `httpx2`, which the current Starlette test client expects, and `starlette>=1.10` added to `requirements-dev.txt` so an older Starlette (which needs `httpx`) can't be paired with it. This removes a deprecation warning that would become a failure on a future upgrade.
- **Pinned versions:** new `constraints.txt` lists the exact package versions tested together. The README install commands now use `-c constraints.txt`.
- **Python 3.11 or later is now required** (previously documented as 3.10). The current FastAPI, Starlette, Uvicorn and httpx2 releases require 3.11, and Python 3.10 reached end of life in October 2026.

### Tested

- 8 backend tests pass (Linux, Python 3.13, clean virtual environment installed with `constraints.txt`, warnings treated as errors). New tests cover: wrong content type, a logging failure still returning the result, recording of failed operations without leaking exception text, rejected requests not being logged, timing, and schema constants matching the models (confirmed to fail when deliberately mismatched).
- Self-review with an automated code review. Fixed: rejection logging (removed, see above), an untested Starlette/httpx2 pairing, schema constants that could drift from the models, and missing Python version guidance in the README. Not changed: the content-type check is case-sensitive (`Application/JSON` is refused; ChatGPT's original code, harmless for the bundled UI); the failure response doesn't include the REX event id (the UI expects a plain-text error); and the `AGENTS.md` test command doesn't mention `-c constraints.txt` (`AGENTS.md` is maintained by the project lead).
- Manual server check with `curl` (repeated after the self-review fixes): success, cross-origin rejection, and logging failure (returned 200 with `rex_logged: false`, and the warning appeared in the server log).
- JavaScript syntax checked with `node --check`.
- **Not verified:** Windows, and the UI in a real browser.

## 0.0.1 — Development shell (28 November 2026)

Implemented by ChatGPT at the project lead's direction ([C-014](CONTRIBUTION_RECORD.md)). Local web UI, status endpoint, zero-inference execution check and JSONL REX telemetry. Four backend tests passed; Windows and browser validation outstanding.
