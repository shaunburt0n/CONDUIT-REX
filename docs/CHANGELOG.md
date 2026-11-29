# Changelog

Every change to CONDUIT is recorded here: what changed, why, and how it was tested. Newest first. Material decisions and attribution are recorded in the [contribution record](CONTRIBUTION_RECORD.md).

Status terms: **implemented** (code written), **tested** (automated tests pass, environment stated), **verified** (checked on the target Windows environment and in a browser), **stable** (released by the product lead).

## Unreleased — CONDUIT/REX project framing (29 November 2026)

Origin: the product lead directed a REX-first README, emphasising the investigation of AI reasoning, inference and computation rather than leading with cost savings, and selected CONDUIT/REX as the overall project name. ChatGPT drafted the revision. See C-024 in the [contribution record](CONTRIBUTION_RECORD.md).

### Changed

- README now introduces REX as the primary research and development interest and CONDUIT as the application and proving ground.
- Reframed the purpose around reasoning, conventional execution, reuse and empirical evaluation; retained cost as one practical measure rather than the project's defining objective.
- Removed prospective external and organisational adoption from the active scope table and consolidated commercial material into deferred references. No roadmap commitments or code changed.
- Retained existing AI attribution, installation instructions, implementation status and technical limitations.

### Checked

- Compared README against the current main baseline; checked local document links, roadmap anchors and preservation of installation and version-status sections. Documentation only; no application tests or inference calls performed.
- Open Claude PRs #5 and #6 also edit README, changelog and contribution record. Preserve their technical/status updates and reconcile overlapping documentation when integrating these changes.

## Unreleased — Draft threat model (28 November 2026)

Origin: the product lead asked for strong security foundations to avoid later rework; Claude proposed and drafted. See [C-021](CONTRIBUTION_RECORD.md). Documentation only; no code changed.

### Added

- [docs/THREAT_MODEL.md](THREAT_MODEL.md): assets, threat sources, trust boundaries, 18 threats with controls and status, seven proposed security requirements to build before the first provider call (S1–S7, each with an acceptance test), reserved seams for later phases, accepted risks and open questions. Linked from the README and the Phase 0 exit gate. **Status: draft, awaiting product-lead approval.**

- `.github/workflows/secret-scan.yml`: runs `gitleaks` 8.21.2 (pinned, checksum-verified) over the full git history on every push and pull request, with read-only permissions. Approved by the product lead on 29 November 2026. It costs nothing while usage stays within GitHub's free Actions allowance for private repositories.
- Product-lead decisions recorded in the threat model: the browser opens automatically with the access link (S3), and budget limits and the action at a limit are user-configurable (S4).

### Tested

- Links and the "implemented" statuses were checked against the current `main` source.
- `gitleaks` 8.21.2 run locally over all 49 commits: no leaks found. A throwaway repository containing a fake GitHub token was reported, confirming detection works. The binary's checksum matched the published value.
- The GitHub Actions workflow itself hasn't run yet; its first run on this PR is the test.

## Unreleased — v0.0.1 review fixes (28 November 2026)

Origin: Claude's technical review of ChatGPT's v0.0.1 shell; the product lead approved all four recommended fixes. Implemented by Claude. See [C-020](CONTRIBUTION_RECORD.md).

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
- Self-review with an automated code review. Fixed: rejection logging (removed, see above), an untested Starlette/httpx2 pairing, schema constants that could drift from the models, and missing Python version guidance in the README. Not changed: the content-type check is case-sensitive (`Application/JSON` is refused; ChatGPT's original code, harmless for the bundled UI); the failure response doesn't include the REX event id (the UI expects a plain-text error); and the `AGENTS.md` test command doesn't mention `-c constraints.txt` (`AGENTS.md` is maintained by the product lead).
- Manual server check with `curl` (repeated after the self-review fixes): success, cross-origin rejection, and logging failure (returned 200 with `rex_logged: false`, and the warning appeared in the server log).
- JavaScript syntax checked with `node --check`.
- **Not verified:** Windows, and the UI in a real browser.

## 0.0.1 — Development shell (28 November 2026)

Implemented by ChatGPT at the product lead's direction ([C-014](CONTRIBUTION_RECORD.md)). Local web UI, status endpoint, zero-inference execution check and JSONL REX telemetry. Four backend tests passed; Windows and browser validation outstanding.
