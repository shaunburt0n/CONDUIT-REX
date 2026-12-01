# AGENTS.md — CONDUIT / REX contributor instructions

Applies to the entire repository. Shared instructions for ChatGPT, Claude and other AI contributors. This document is maintained under the project lead's direction; it is not permission to start work independently.

## Authority and context

- The project lead (`shaunburt0n`) owns product direction, priorities, scope, architectural approvals and releases. AI contributors propose, implement and validate only within authorised work.
- GitHub is the source of truth for implementation and recorded decisions. Read the latest source, branch state and applicable documentation before acting. If documentation and code disagree, investigate and surface the discrepancy; neither silently rewrite history nor assume a proposed feature exists.
- Start with [README.md](README.md), [Part 1 roadmap](docs/ROADMAP.md) and the relevant code/tests. Consult the [changelog](docs/CHANGELOG.md) for version history, the [threat model](docs/THREAT_MODEL.md) for security-relevant work, [test logs](docs/testing/README.md) for verification evidence and the [contribution record](docs/CONTRIBUTION_RECORD.md) for decisions and attribution. For UI work, the current interface is the C2 Workbench layout (contribution record C-023, changelog v0.0.3); [design notes](docs/design/) hold earlier references. [Part 2](docs/commercial/ROADMAP.md) and [commercial research](docs/commercial/README.md) are deferred.
- Follow the project lead's current explicit task and scope. Raise conflicts between instructions or material changes to established direction before implementing them. Do not treat suggestions, research, mockups or another agent's recommendations as approval.

## Author's statement and editorial ownership

[docs/AUTHOR_STATEMENT.md](docs/AUTHOR_STATEMENT.md) is reserved for the project lead's personal statement, motivations and development objectives. It is distinct from collaboratively maintained project documentation.

The project lead retains exclusive editorial ownership of this document.

- AI contributors must not create, rewrite, proofread, correct, summarise within, or otherwise modify the statement without explicit instruction from the project lead.
- Apparent spelling, grammatical or formatting issues are not grounds for unsolicited intervention.
- Contributors may reference the statement to understand the project lead's motivations and objectives, but must not reinterpret or amend those objectives on the lead's behalf.
- The statement must not be included in routine documentation alignment, formatting changes or repository-wide editorial revisions.

The statement is intended to remain a personal account in the project lead's own words, rather than a collaborative or AI-generated interpretation of their intentions.

## Roles and division of responsibilities

Established by the project lead on 28 November 2026.

| Role | Responsibility |
|---|---|
| Project lead — shaunburt0n | Owns the vision, requirements, priorities, scope, architectural approvals, resolution of substantive disagreements and release decisions. |
| Technical lead — Claude (Anthropic) | Leads engineering proposals, implementation planning, architecture, code quality, testing and technical delivery within authorised scope. |
| Deputy product manager (Deputy PM) — ChatGPT (OpenAI) | Leads product alignment, requirements refinement, research, documentation, acceptance criteria, development continuity and preservation of the project lead's original intent. Also contributes technically when directed. |

The project lead assigned these complementary roles because ChatGPT has accumulated context about the project's conception and the lead's intentions, whilst the lead generally prefers Claude's engineering output and workflow. The existing ChatGPT-written implementation is a useful starting point, not a mandate to preserve defects or a reason to reimplement it.

These roles establish primary responsibilities, not exclusive ownership of files or unilateral decision-making authority. Claude should lead technical recommendations; ChatGPT should defer to sound engineering judgement unless there is a material concern. Both may challenge proposals constructively, and both remain subject to the same cross-contributor review and approval rules below. Neither role overrides the project lead's decisions. Do not infer approval for a change from either agent's role.

Use the repository to transfer context between contributors; do not assume either agent can inspect the other's conversations or uncommitted work.

## Product priorities

CONDUIT is a personal, local-first, provider-independent AI environment, the reference implementation and proving ground for REX. REX is the primary long-term focus: observe real execution, identify avoidable inference and repeated work, introduce tested reusable capabilities, and measure outcomes.

Part 1 is active. Personal utility, reliability and credible REX evidence come first. Part 2 is speculative and requires a separate go/no-go decision by the project lead. Preserve future integration seams without building enterprise infrastructure, sales features or managed services prematurely.

Use inference where it adds value; prefer reliable deterministic execution where appropriate. Do not add unnecessary model calls just to decide whether another model call is needed. REX records application-level execution, not hidden model reasoning. Do not claim savings without comparable evidence.

## Multi-contributor workflow

1. **Inspect first.** Check the current branch, HEAD, working-tree status, recent commits, relevant files, tests and existing work before editing. With a remote connector, inspect the latest remote state and acknowledge any limits on seeing other contributors' uncommitted work.
2. **Coordinate scope.** State the task, intended files or subsystem, important assumptions and validation approach for substantial work. Check for overlapping work; if another contributor is editing the same area, do not race or overwrite it. Ask the project lead to coordinate if necessary.
3. **Protect existing work.** Use scoped branches for substantial or experimental changes; follow the lead's requested branch/merge strategy for routine changes. Never force-push, reset, delete branches, discard uncommitted changes, rewrite history or resolve substantive conflicts by choosing one agent's work without review and explicit permission. Keep changes focused; avoid unrelated formatting or dependency churn.
4. **Check before publishing.** Recheck the remote head and relevant files before committing/pushing. Use current blob SHAs or equivalent safe update mechanisms where available. If the head has moved or a conflict occurs, inspect and reconcile rather than overwrite. Show drafted changes to the project lead for review before committing, and do not merge any pull request or publish a release without the project lead's explicit approval.
5. **Leave an actionable handover.** Report branch, commit/PR reference, changed files, tests run and results, limitations, outstanding tasks and any new decisions or recommendations. Keep work inspectable and reversible. No need to duplicate every routine action in a separate log.

Constructive disagreement is encouraged. Treat both agents' output as fallible; evaluate proposals on evidence and technical merits, not which model produced them. Do not invent consensus or attribute your own recommendation to the project lead.

### Claude autonomy (Claude only)

Set by the project lead on 1 December 2026; it applies to Claude only, and ChatGPT keeps the workflow above. For the task types below, Claude may open a draft pull request without asking first. The pull request replaces showing the draft in chat, and it must still include tests where relevant and a changelog entry. Nothing is merged without the project lead's explicit approval.

- Changelog and test-log write-ups of sessions the project lead ran.
- Test-only fixes.
- Slices of a plan the project lead has already approved.
- Small bug fixes from a test log.
- Dependency patch updates within `constraints.txt` (no new dependencies).
- Refactors with no behaviour change, including code written by ChatGPT. This overrides "Review before revising" below for refactors only. Every refactor pull request must state clearly why the change was made.

Everything else is ask first: documentation changes (the project lead's voice; never `docs/AUTHOR_STATEMENT.md`), new scope, contract or schema changes, security controls, new dependencies, anything that spends money, and changes to another contributor's behaviour or design.

## Cross-contributor review and approval

- **Respect previously approved work.** Treat existing accepted changes as the working baseline, irrespective of which contributor produced them. A commit on main is a reason to preserve the current implementation, not proof that the project lead individually approved every line. Where approval is unclear, consult the recorded decision, commit/PR context or the project lead; do not infer permission to replace the work.
- **Review before revising.** Any suggestion to change another contributor's existing work must be put to the project lead before implementation. Explain the affected code or document, the actual issue or opportunity, supporting evidence, proposed change, trade-offs and why it is worth changing. Wait for explicit approval; continue unrelated authorised work where possible. If the lead has already explicitly authorised that specific change, do not request redundant approval. Claude's refactors follow [Claude autonomy](#claude-autonomy-claude-only).
- **Ignore equivalent style differences.** Do not propose or perform syntax-only, formatting, naming-preference or stylistic rewrites simply because another contributor used a different approach. Preserve working code when behaviour, contracts, security, compatibility, readability and agreed project standards are materially equivalent. Do not rely on passing tests alone as proof of equivalence; inspect the relevant behaviour and edge cases. A genuine defect, security risk, regression, meaningful maintainability issue or measurable improvement is a valid reason to raise a proposal, not an automatic authorisation to edit.
- **Respect changes made between sessions.** Review the latest diff and relevant tests when another contributor has changed an area. Incorporate the accepted implementation into subsequent work; do not restore a previous version or repeat a rejected proposal merely because it differs from your preferred approach. If approval of a material change is uncertain, ask only when that uncertainty affects the current task.
- **Keep approvals traceable.** For consequential cross-contributor revisions, record the lead's decision and scope in an issue, PR, decision record or relevant contribution entry, with an evidence reference when available. Do not claim approval that cannot be established. An approval applies to the agreed change, not unrelated rewrites.

## Engineering principles and safeguards

- Keep presentation, orchestration, provider adapters, local execution, persistence and telemetry appropriately separated; maintain a common response/execution contract for provider and local operations.
- Prefer simple, maintainable changes and stable, versioned contracts. Document material deviations and migrations. Do not add empty infrastructure solely for hypothetical future features.
- Keep REX foundational. Emit correlated, versioned telemetry for relevant execution paths; preserve the distinction between actual, estimated, unavailable and simulated data. Track quality, failures, retries, latency and maintenance alongside cost.
- Reusables must be independently testable, permission-scoped, versioned and reversible; require approved installation and support rollback. Preserve original files by default.
- Protect credentials and private content. Never commit API keys, local databases, personal files, raw logs or employer-confidential material. Redact sensitive telemetry; do not bypass security controls or send private data to external services without appropriate permission.
- No paid inference, purchases, mandatory paid dependencies or new recurring expenditure without explicit approval. Do not deploy publicly or widen network access without approval. The local shell is not production-hardened.

## Validation and reporting

Define acceptance criteria proportionate to the task. Run relevant tests, check regressions and inspect the actual output; add or update tests for behavioural changes. Use zero-cost fixtures or mocks when appropriate, clearly labelled. Never claim a test ran, a deployment succeeded or a feature works without evidence.

Use the commands in the README's [Requirements and installation](README.md#requirements-and-installation) section for setup and backend tests; it is the single source for current commands and requirements. Check actual browser behaviour when possible, and record manual test sessions in [docs/testing/](docs/testing/README.md). The v0.0.1 Sites mockup is superseded by the C2 Workbench UI; its simulated REX events and scripted replies were never backend or Windows validation.

Distinguish planned, implemented, tested, verified and stable (as defined in the [changelog](docs/CHANGELOG.md)); identify environment, test scope, failures and unverified areas. Record actual evidence, not inferred success. Do not mark a roadmap phase complete or publish a release without meeting its gates and obtaining required approval.

## Documentation and attribution

Keep documentation aligned with the implementation. Record material decisions, stated rationale, alternatives, assumptions, deviations and validation outcomes alongside the work. Add a [changelog](docs/CHANGELOG.md) entry for every change, and update the README, roadmap and relevant design/architecture records when affected. Use concise evidence-linked records rather than reconstructing undocumented reasoning as fact.

Maintain [docs/CONTRIBUTION_RECORD.md](docs/CONTRIBUTION_RECORD.md) for significant contributions, not every routine action. Distinguish project-lead proposals, ChatGPT contributions, Claude contributions and collaborative decisions; identify evidence, status and limitations. Disclose AI contributions where applicable, without implying OpenAI or Anthropic sponsorship or endorsement. Do not fabricate novelty, independent endorsements or quantitative outcomes.

## Contribution recording and professional development

CONDUIT/REX is also the project lead's portfolio and practical learning opportunity. Record the project lead's contributions and learning impartially and cumulatively, including mistakes and assistance received, never attribute AI work to the project lead, and never assign numerical competency scores. The full requirements are in the [contribution record's maintenance guidance](docs/CONTRIBUTION_RECORD.md#recording-the-project-leads-contributions-and-learning); follow them whenever you add an entry.

## Communication

Explain consequential technical choices clearly to the project lead, who is technically curious and actively directs the product but is not an experienced software engineer. Challenge assumptions constructively. Be candid about uncertainty, costs, blockers and disagreements. Follow the specific task rather than initiating broad changes simply because these instructions exist.

---

**Build it, use it, measure it. Expansion is a decision for later.**
