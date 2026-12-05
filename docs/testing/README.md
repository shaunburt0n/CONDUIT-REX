# Test logs

Manual test sessions on the target environment, mostly Windows. Each session gets its own log, named `YYYY-MM-DD-v<version>-<environment>.md`. Screenshots go in `screenshots/<log name>/`.

These logs are the "verified" evidence that the [changelog](../CHANGELOG.md) status terms refer to. Automated tests are recorded in the changelog itself.

The checks that Phase 1 must pass are in the [Phase 1 test plan](PHASE1_TEST_PLAN.md) (draft).

The machine used for testing is described in [Reference machine: Personal PC](REFERENCE_MACHINE.md).

**Before adding a screenshot**, check that it shows no API keys, launch links (`#launch=...`), personal file paths beyond the project folder, or private content.

| Log | Version | Environment | Tester | Result |
|---|---|---|---|---|
| [2026-11-29 v0.0.3 Windows](2026-11-29-v0.0.3-windows.md) | 0.0.3 (PR #8) | Windows, [Personal PC](REFERENCE_MACHINE.md) | Project lead | Pass: verified, 3 minor follow-ups |
