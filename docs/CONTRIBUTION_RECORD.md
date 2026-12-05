# Project lead contribution record

> [!NOTE]
> **Purpose and provenance:** A living record of the project lead's observable contributions to CONDUIT and its REX integration, initially prepared by ChatGPT and now maintained by the disclosed AI contributors (ChatGPT and Claude). Each entry states its origin and which AI recorded it. It is intended to support accurate attribution, development handovers and a possible future portfolio or case study. It is not an independent employment reference, a professional credential or an endorsement by OpenAI or Anthropic.

[Back to README](../README.md)

## Contributors and attribution

**Product creator and project lead:** [shaunburt0n](https://github.com/shaunburt0n). Responsible for product direction, requirements, priorities, review, approvals and release decisions.

**AI contributors:** ChatGPT (OpenAI) and Claude (Anthropic). Contribute proposals, research, documentation and, when authorised, implementation and validation support. Claude joined as a contributor on 28 November 2026 (see C-017).

This record distinguishes project-lead proposals and decisions from AI proposals and collaborative refinements. It does not attribute AI-generated code to the project lead as personally authored code. It records observable contributions rather than hidden reasoning or inferred personal characteristics.

### Reading the labels

- **Origin** — who the contribution came from: *Shaun* (project lead), *ChatGPT*, *Claude*, or *Joint* where the record describes a shared refinement. Where one party directed and another carried out the work, both roles are named. *Unclear* means the available evidence does not establish who did it.
- **Recorded by** — which AI wrote the entry. ChatGPT recorded C-001 to C-014 and the prose sections of the planning entry; Claude recorded C-015 to C-017 and added these labels. Origin labels for C-001 to C-014 are taken from the attribution text ChatGPT already wrote; Claude did not have access to the original discussion and has not independently verified them.
- AI contributors work under the project lead's direction; neither AI contributor's entries are more authoritative than the other's.

## 28 November 2026 — Product conception and planning

**Stage:** Pre-development. README and roadmap committed; no application implementation or performance results yet.

The following entries are retrospectively compiled from the project's discussion on 28 November 2026. The quotations are excerpts of the project lead's messages in that discussion, not independently published sources. Repository links establish the resulting documentation, not independent proof of who conceived each idea. The original conversation remains the primary evidence of attribution.

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-001 | Joint — Shaun initiated; ChatGPT proposed | ChatGPT | **Project lead initiated:** questioned whether a personally controlled API interface could be cheaper than a subscription. ChatGPT proposed a modular interface and cost measurement. | Established a practical economic question rather than assuming API billing would be cheaper. The product will collect usage evidence before drawing conclusions. |
| C-002 | Shaun | ChatGPT | **Project lead clarified:** challenged the description of infrastructure as virtually free, asking whether it could be literally free apart from usage and running the PC. | Established no mandatory paid infrastructure for the baseline personal deployment; external service charges and hardware/electricity remain separate. |
| C-003 | Shaun | ChatGPT | **Project lead proposed:** integrate a lightweight REX mechanism into the interface and export its logs to an existing subscription environment for review and reusable development. | Separated runtime instrumentation from optimisation analysis, avoiding mandatory extra metered inference for logging or review. |
| C-004 | Joint — Shaun and ChatGPT | ChatGPT | **Collaborative refinement:** ChatGPT proposed instrumenting application operations automatically; the project lead recognised the implications of owning the interface and execution boundary. | REX became foundational application telemetry rather than relying on the model to remember to produce logs. |
| C-005 | Joint — Shaun example and challenge; ChatGPT proposed | ChatGPT | **Project lead supplied concrete example and challenged the execution path:** repeated generation of Python for Word header edits; asked whether the API would still need to reason about which reusable to call. ChatGPT proposed a versioned registry and parameterised callable tools. | Clarified that local execution can avoid implementation generation without necessarily eliminating inference used for intent and parameter selection. |
| C-006 | Shaun | ChatGPT | **Project lead proposed simplification:** use memory of an existing capability to retrieve a reusable rather than defaulting to an elaborate routing hierarchy. | Established short capability references and locally retrieved definitions as an initial strategy; the underlying implementation need not enter model context. |
| C-007 | Joint — Shaun example; ChatGPT expanded | ChatGPT | **Project lead supplied direct-dispatch example:** ordinary weather queries need not call an LLM. ChatGPT expanded the concept into first-class non-model responses. | The conversation model must support local responses and structured results, with external data requests distinguished from paid language-model inference. |
| C-008 | Shaun decided; ChatGPT drafted docs | ChatGPT | **Project lead selected:** CONDUIT as the name; endorsed the modular chat-first approach, required accommodation of future capabilities, specified web → Windows executable → conditional hosted PWA, and required REX from the start. | Defined product sequencing and architectural constraints. ChatGPT drafted the README and roadmap under those requirements. |
| C-009 | Shaun | ChatGPT | **Project lead directed:** treat CONDUIT as a product with potential for wider individual and organisational use, and explicitly distinguish the human project lead from the AI contributor. | Added portability, identity and workspace boundaries, policy controls, potential managed deployment and release-readiness requirements without expanding the MVP. |
| C-010 | Joint — Shaun idea; ChatGPT trade-offs | ChatGPT | **Project lead identified potential commercial value:** a one-off fee for a capability that reduces token costs. ChatGPT raised support/maintenance trade-offs and proposed REX independence from CONDUIT. | Established a possible commercial hypothesis, not an agreed pricing model. Standalone REX remains a proposed architectural direction for evaluation, not implemented functionality. |
| C-011 | Shaun | ChatGPT | **Project lead prioritised validation:** continue developing CONDUIT and REX, collect clear numbers, then consider focusing on REX; requested competitor research before pursuing a business plan. | Established evidence-first commercial evaluation. Comparable products and research were discussed; their capabilities and findings have not been independently benchmarked by this project. |
| C-012 | Shaun | ChatGPT | **Project lead clarified:** REX is the primary prospective commercial proposition; CONDUIT is primarily personal utility, a delivery vector and an environment for testing REX. Defined two organisational customer profiles and a possible managed API tier; explicitly deferred expansion pending evidence from personal use. | Documented as unvalidated hypotheses, not a business plan or engineering scope change. See [commercial research](commercial/README.md). |
| C-013 | Shaun | ChatGPT | **Project lead directed:** split the roadmap into Part 1 (getting the product done and validating personal use) and Part 2 (business). | Preserved active engineering scope and introduced an explicit evidence-based go/no-go gate before commercial exploration. See [Part 1](ROADMAP.md) and [Part 2](commercial/ROADMAP.md). |

### Selected primary discussion excerpts

> “i’d also like to consider REX, i reckon we build in a very lightweight rex that we can pull into my subscription interface for review, to identify where we can MAKE the interface pull locally on any reusables”

> “it would still need to call the api to reason that the reusables should be called tho right”

> “yeah so i’m thinking say when editing word header, api knows from memory that it’s done that before, grabs the reusable. less tokens?”

> “for sure, like if i ask it the weather in chat, that would absolutely not need a call”

> “i agree with your modular approach, chat first, but everything we build needs to have space for everything on the roadmap so we aren’t ever backtracking.”

> “let’s consider this is creating a PRODUCT. you’re a contributor, i want that to be clear”

> “we’re gonna work on conduit and thus rex and once we have some clear numbers we can look at focusing in on rex.”

In the weather example, “call” refers to language-model inference in context, not a claim that live forecasts require no external data source.

### Repository evidence

- [Initial README — purpose, scope and design principles](https://github.com/shaunburt0n/conduit/commit/5b7bb7824759ef237b5a5776eb9a555ab141b4fe) (initial documentation).
- [Initial roadmap](https://github.com/shaunburt0n/conduit/commit/3ecd10576daecdbf3230fe7d92cde94703b868fa) (phase sequencing, foundational REX and future-proofing).
- [Product direction and contributor roles](https://github.com/shaunburt0n/conduit/commit/8249daf5e08587d437fe30f37af669ba829c01de).
- [External and organisational adoption requirements](https://github.com/shaunburt0n/conduit/commit/17852c044086b8d998a90d71708e1ced51ca879e).
- Current documents: [README](../README.md) and [roadmap](ROADMAP.md).

### AI contributor observation — ChatGPT (not independent assessment)

The discussion provides examples of product scoping, identification of avoidable computational expenditure, examination of execution boundaries, challenging assumptions, and prioritisation of measurable evidence over premature commercial conclusions. The project lead supplied the REX export/reuse proposal and specific examples that helped clarify the architecture; ChatGPT supplied implementation options, technical caveats and documented the resulting requirements.

The project is not yet evidence of shipping a working product, personally writing production code, achieving token savings or establishing market demand. Those claims must be supported by later implementation and measurement. Similar techniques exist elsewhere; no claim of novelty or research equivalence is made.

## 28 November 2026 — Initial shell

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-014 | Shaun directed; ChatGPT implemented | ChatGPT | **Project lead directed:** begin with an empty shell. ChatGPT implemented a limited local web prototype with a disabled composer and one real zero-inference execution check. | v0.0.1 is an incremental technical spike, not a completed MVP. Local backend tests passed; Windows and browser validation remain outstanding. [Shell implementation](https://github.com/shaunburt0n/conduit/commit/4785925632e7773d4183ced3772e4011e21d2cff). |

## 28 November 2026 — Design review and contributor instructions

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-015 | Shaun commissioned; ChatGPT reviewed | Claude | **Project lead commissioned:** a Sites interactive UI mockup after direct deployment of the repository shell proved unsuitable for Sites. ChatGPT reviewed project-lead-supplied screenshots against the v0.0.1 source and recorded design observations. | The mockup is retained as a design reference only; its scripted replies and simulated REX events are not implementation evidence. Recommendations are not approved work. [Design review](https://github.com/shaunburt0n/conduit/commit/5432e65fc1c7b92c06632dd1c4d733f0a7cf255e). The mockup source sits on the unmerged `preview/v0.0.1-ui` branch. |
| C-016 | Shaun directed; drafting AI unclear | Claude | **Project lead directed:** establish shared operating instructions for all AI contributors, imported into Claude Code via `CLAUDE.md`; then added a rule that changes to another contributor's work require lead approval and that equivalent working code is preserved. The drafting contributor is not recorded in the commits. | Single set of rules for ChatGPT and Claude covering inspection, scope coordination, protection of existing work, validation and attribution. [AGENTS.md](https://github.com/shaunburt0n/conduit/commit/f9caa7501998065f7c316c2a985f274696e4364d), [CLAUDE.md import](https://github.com/shaunburt0n/conduit/commit/e8376d1be5d79bb45fbfc1fed5991ba2f61504c3), [cross-contributor approval rule](https://github.com/shaunburt0n/conduit/commit/62a217aa5ba9ff5ac49c8d3d424b484b34b1b278). |
| C-017 | Shaun directed; Claude reviewed and edited | Claude | **Project lead directed:** added Claude (Anthropic) as a second AI contributor working alongside ChatGPT. Claude reviewed the repository read-only, reported that the README, roadmap and this record named only ChatGPT and that the contribution record lacked entries for C-015/C-016, and on the lead's instruction aligned the documents. | Attribution now reflects both AI contributors. Documentation-only change; no application code changed. Evidence: project-lead instruction in the project discussion and the commit adding this entry. |

## 28 November 2026 — Multi-contributor role alignment and handover baseline

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-018 | Shaun directed; ChatGPT documented | ChatGPT | **Project lead assigned:** Claude as technical lead and ChatGPT as deputy PM, whilst retaining overall project leadership. The lead values ChatGPT's accumulated product context and generally prefers Claude's engineering output and workflow. | Complementary primary responsibilities; shared approval safeguards remain in force. [Role instructions](../AGENTS.md) and [role decision commit](https://github.com/shaunburt0n/conduit/commit/53f62312c443db1ec7de13814a16a5552184b7ce). |
| C-019 | Claude implemented documentation changes; ChatGPT reviewed repository evidence | ChatGPT | **Cross-contributor handover:** Claude's two merged documentation PRs were reviewed against the last ChatGPT baseline. PR #1 updated attribution across README/roadmap/record, documented the existing data-directory override, and added C-015–C-017. PR #2 added origin/recording-AI labels and their evidence limits, labelled ChatGPT's observation and fixed table continuity. | Changes retained; no application code changed and no unmerged commits remained on Claude's branch at the observed baseline. See the evidence below. |

### Claude's merged changes — observed baseline

- [PR #1](https://github.com/shaunburt0n/conduit/pull/1) / [Claude commit](https://github.com/shaunburt0n/conduit/commit/eb74f6dc27590c696fb746d0353dbb43f0e70acf): README and roadmap identify both AI contributors; README documents the existing `CONDUIT_DATA_DIR` override; contribution record includes C-015–C-017.
- [PR #2](https://github.com/shaunburt0n/conduit/pull/2) / [Claude commit](https://github.com/shaunburt0n/conduit/commit/1e8b0a7fde2e599700ffa81c99e1d3fe062924c2): attribution columns, label definitions and limitations, explicit attribution of the observation section, and table rendering repair.
- [Comparison against previous ChatGPT baseline](https://github.com/shaunburt0n/conduit/compare/62a217aa5ba9ff5ac49c8d3d424b484b34b1b278...195341f70a678a0d48848f9d84d266ebf4f5b8bb): four commits (two authored changes and two merge commits); only `README.md`, `docs/ROADMAP.md` and `docs/CONTRIBUTION_RECORD.md` changed. No software changes. At the reviewed head `195341f`, the branch `claude/project-thread-n3z9jg` had zero commits ahead of main.

**Provenance clarification for C-016:** Claude correctly recorded that it could not establish the drafting AI from commit metadata. ChatGPT confirms from its direct participation in the original conversation that it drafted and committed the initial shared instructions and the subsequent cross-contributor approval rule, at the project lead's direction. This clarification does not alter the original record or imply that Claude had access to that conversation.

Scope of review: committed GitHub history and branch comparison, not Claude's private conversation, local work or uncommitted files. No technical tests were needed for this documentation-only handover.

## 28 November 2026 — v0.0.1 technical review and fixes

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-020 | Shaun commissioned and approved; Claude reviewed and implemented | Claude | **Project lead commissioned:** a technical review of ChatGPT's v0.0.1 shell, judged as an empty shell rather than for missing features. Claude found no blocking defects. It recommended four fixes ahead of Phase 1: a shared execution path with typed contracts; REX event gaps (no cost basis, no failure records, timing placement); returning the result when logging fails, so a completed (possibly paid) operation is never reported as failed and retried; and dependency pinning. **The project lead approved all four** and singled out the logging-failure fix as especially important. The project lead also directed that every change gets a changelog entry. | ChatGPT's shell retained as the baseline. The changes are additive: `backend/contracts.py`, `backend/execution.py`, REX schema 2, `constraints.txt`, Python 3.11+ and `docs/CHANGELOG.md`. Status: implemented and tested (8 backend tests, Linux); Windows and browser not verified. Correction: the review said timing "always reads close to zero" because it skipped logging. In fact a near-zero value is accurate for this trivial check; the fix moves the timer into the shared path so real operations are timed. Second correction, from Claude's self-review: logging refused requests (also suggested in the review) was implemented and then removed, because nothing runs for them and any website could otherwise fill the log. Evidence: project discussion and the [changelog](CHANGELOG.md). |
| C-021 | Shaun directed; Claude proposed and drafted | Claude | **Project lead directed:** start with strong foundational blocks to prevent backtracking, review both roadmaps with a focus on Part 1, and consider security to implement or lay foundations for now. Claude proposed seven pre-Phase 1 security requirements and four reserved seams, then drafted the Phase 0 threat model at the lead's request. | Draft only; requirements S1–S7 and open questions await approval. No code changed. [Threat model](THREAT_MODEL.md). |

## 29 November 2026 — Security foundations and Workbench UI

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-022 | Shaun decided and approved; Claude proposed and implemented | Claude | **Project lead approved** building the threat model's security requirements S1–S7 as v0.0.2, chose v0.0.2 over 0.1.0 (reserving 0.1.0 for the first usable chat), and decided that the browser opens automatically with the access link and that spending limits and the action at a limit are configurable. Claude implemented S1–S7. | Request gate, per-launch session token, security headers, owner/workspace fields, bounded metadata-only REX, OS credential store with log redaction, spending limits and request de-duplication. Status: implemented and tested (42 backend tests and a headless browser check, Linux; ten self-review findings fixed). Windows not verified. Budget defaults are placeholders awaiting the lead. [Changelog](CHANGELOG.md). |
| C-023 | Shaun chose and directed; Claude designed and implemented | Claude | **Project lead** said the v0.0.1 UI didn't suit them and the input was too tall, and asked for options. Claude drafted mockups (refined dark, light, Workbench, and two Workbench variants with old-terminal accents). The lead chose C2, the Workbench with subtle green-on-black terminal accents, and later asked for it to be built in a new PR. | v0.0.3 UI: icon rail, chats list, chat, REX execution and budget panel, growing one-line composer, responsive drawers. Adds a read-only budget endpoint and the REX event in the check result. Status: implemented and tested (44 backend tests and headless Chromium at three widths, Linux). Windows not verified. [Changelog](CHANGELOG.md). |

## 29 November 2026 — Project framing and identity

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-024 | Shaun directed; ChatGPT drafted | ChatGPT; amended by Claude | **Project lead clarified:** the overall project is CONDUIT/REX; REX is the primary interest, grounded in exploration of AI reasoning and compute. The lead identified that the existing README's initial emphasis on savings and repeated commercial framing made Part 2 feel more central than intended. | README revision proposed for review: foreground REX and research questions, position CONDUIT as the useful personal application and test environment, retain cost as a metric, and subordinate commercial exploration to Part 1. Refines the framing in C-012: REX is now the primary research and development interest, and commercial potential is a deferred hypothesis rather than its defining purpose. The project lead confirmed that REX stands for Reusable Execution, that DDP is REX's origin, and that the README should link the standalone REX protocol repository, which is private for now (sharing is deferred). No implementation or roadmap changes. Evidence: project-lead direction in the project discussion and [PR #7](https://github.com/shaunburt0n/conduit/pull/7). Amended by Claude at the lead's request (C-012 link, confirmations, PR evidence) when reconciling PR #7 with PRs #5 and #6. |
| C-025 | Shaun | Claude | **Project lead decided:** native apps (the Windows .exe and other native platforms) should come last, after the PWA, and expects them to be essentially PWA wrappers rather than separate applications. | Part 1 roadmap reordered: PWA is Phase 5 (conditional), voice is Phase 6, native apps are Phase 7. README and threat model references updated. Documentation only. Evidence: project discussion. |

## 29 November 2026 — Windows testing

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-026 | Shaun | Claude | **Project lead overruled a Claude proposal on security grounds.** During Windows testing of v0.0.3, Claude suggested rewording the "Not signed in" message so that it mentions reusing the launch link as well as restarting. The project lead challenged this. Restarting issues a fresh per-launch code and invalidates the old one, so a leaked link (for example in an unredacted screenshot) becomes useless. That makes restarting the safer default to recommend, and reusing the link remains available to those who know about it. Claude agreed. | No change to the message. Test log issue I-5 closed. Evidence: project discussion and the [29 November test log](testing/2026-11-29-v0.0.3-windows.md). |

### AI contributor observation — Claude (not independent assessment)

Recorded by Claude at the project lead's request, from the messages exchanged during the v0.0.3 Windows test session ([test log](testing/2026-11-29-v0.0.3-windows.md)). They describe what the tester did, with the time (UK) of each message so they can be checked. They are one observer's notes from one session, not an assessment of skill. The project lead asked for them to be impartial, so routine steps and the places where the tester needed help are included alongside the rest.

**Context:** the project lead describes themselves as having little software-development experience. The setup guide and this session were written for a beginner.

#### Detail beyond what the checks asked for

- **Width checks (11:12 to 11:18):** the guide asked only for "drawers appear, no sideways scroll". The tester reported the behaviour at three widths in order. They noted that the chat column resized smoothly with no jitter during a slow drag, that the REX rail highlight hides with its panel ("these should be connected"), that the drawers have a shade and close when you click outside, and that only one drawer opens at a time. They asked not to be interrupted with questions until all three sets of screenshots were sent.
- **Check 4 (11:03):** the tester reported the DevTools (F12) console as well as the on-screen result, and matched the favicon 404 in the console to the same 404 in the Terminal log.
- **Check 6 (11:05):** the tester tested the execution check again after the reload, not only whether the page stayed signed in.
- **Screenshots:** the tester offered a Terminal screenshot after launch before it was asked for (10:33), and redacted the launch code in the first screenshot themselves.

#### Questions that went past the test steps

- **Sign-in and the launch code (10:22 to 10:24):** asked what "signed in" means when there are no accounts, how the code works, and whether a Terminal launch is the only way in. They then asked whether a launcher should be `.bat` or `.py`. The explanations are in the test log's "Questions raised during testing".
- **Network and HTTPS (10:24 to 10:25):** asked about access from other devices, whether a trusted home network carries any extra risk, and whether to build on HTTPS from the start. These are reasonable security questions. The answers were that remote access is blocked by design and that HTTPS adds nothing while traffic stays on the PC. No change was made.

#### Suggestions that were adopted

- **A test log in the repository (10:28):** one log per session or version, with screenshots filed alongside, in place of the checklist in a personal guide. The [test log](testing/2026-11-29-v0.0.3-windows.md) and `docs/testing/` are the result.
- **A clean test browser (10:42):** the tester asked whether a second, extension-free browser was worth installing. This led to the Edge test profile and run 2. Run 1 in Firefox had shown extension noise in the console (N-1).
- **Reference machine (11:31):** the tester proposed recording their PC's specification and linking "Personal PC" from the verified status. This became [REFERENCE_MACHINE.md](testing/REFERENCE_MACHINE.md).
- **Guide formatting (10:18):** the tester asked for every command in its own block, so that each one copies cleanly.
- **Labelling (11:28 to 11:30):** the tester questioned whether one machine justified calling the build "stable", and chose "0.0.3 verified" instead.

#### Where the tester overruled or corrected Claude

- **I-5 (11:07 to 11:08):** Claude suggested rewording the "Restart CONDUIT" message to mention reusing the launch link. The tester argued that restarting is the more secure default, because it invalidates any leaked code. Claude agreed, and no change was made. They asked for the record to show that they had overruled the suggestion (C-026).
- **Process (10:56):** Claude had been committing test-log updates directly. The tester asked for drafts to be shown for review before each commit, and that has been followed since.

#### Where the tester needed help, or the session was held up

- **Terminal copying:** asked how to copy in the Terminal twice (10:20 and 11:33). Ctrl+C stops the server, so this is a common pitfall.
  - *Note from Shaun, added 2 December 2026 in his own words:* "In all fairness, why does Ctrl+C do that. Who designed that? Have a word."
- **The folder path in the guide (10:12):** asked whether they needed to type their own path.
- **`.gitignore` (10:30):** proposed creating a *folder* called `.gitignore`. It is a file. The guide was excluded with `.git/info/exclude` instead.
- **Lost Terminal (run 1):** the Terminal window was closed during run 1, which stopped the server and caused the failed check 4 (I-2). The tester reported this when asked, and it explained the failure.
- **Early 401s (run 2):** which tab sent them is not yet confirmed (see the test log's "Server log review").
- **Checkboxes (10:26):** the guide's checkboxes couldn't be ticked in the viewer, so the tester left comments instead. This is a limitation of the viewer, not a tester error.

#### Working habits

- The tester asked before optional changes, such as upgrading pip (10:19) and skipping straight to 0.0.3 (10:03).
- The tester kept to their own scope. They paused other work to test, split the Edge settings question into a separate thread (10:46), and checked that testing was being recorded as they had asked (10:55).
- The tester approved each fix and commit explicitly, and only after seeing the change.

## 29 November 2026 — Portfolio objectives and cumulative evidence

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-027 | Shaun directed; ChatGPT drafted | ChatGPT; amended by Claude | **Project lead clarified:** the project also serves as a portfolio and practical learning opportunity, irrespective of eventual completion. The lead wants evidence of both known and previously unrecognised strengths, and to develop technical understanding through real problems. Required exclusive editorial ownership of the personal statement, continued recording of additional examples of previously demonstrated capabilities, descriptive contribution classifications (including corrective interventions), impartial recording of limitations and learning, and no numerical assessment of personal capabilities. | New contributor instructions establish these requirements. The author statement is reserved for the lead's own text; the repository contains only a placeholder. The separate portfolio report and AI-assisted statement draft remain outside the repository. Evidence: project discussion and [PR #9](https://github.com/shaunburt0n/conduit/pull/9). Amended by Claude at the lead's request: moved the detailed recording guidance from AGENTS.md into this record's maintenance section, replaced "product lead" with "project lead" across the repository at the lead's direction, and linked PR #9. |

## 1 December 2026 — Persistence decision and contributor instructions alignment

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-028 | Shaun decided; Claude reviewed and drafted | Claude | **Project lead decided:** SQLite is the persistence engine for Phase 1 (saved chats). Agreed in the project discussion on 29 November 2026 while shaping Phase 1, but not recorded in the repository; the roadmap and `AGENTS.md` still listed it as a candidate. Claude found the gap when reviewing `AGENTS.md` for outdated content, and the lead confirmed the decision on 1 December 2026. The lead also approved all of Claude's other alignment suggestions from that review. | Roadmap Phase 0 now records SQLite as approved; the frontend framework remains undecided. `AGENTS.md` no longer tracks technology status (the roadmap is the single place for it) and now states the lead's existing working rules (drafts reviewed before commit, explicit approval for every merge and release, a changelog entry for every change), which other contributors could not otherwise see. Documentation only. Evidence: project discussion. |

## 1 December 2026 — Delivery plan, checkpoints and Claude autonomy

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-029 | Shaun decided; Claude proposed and drafted | Claude | **Project lead asked** for a delivery plan from the roadmap that shows what needs their guidance and testing and what Claude can handle, aiming for Claude to open pull requests relatively autonomously. Claude produced a phased planning board, proposed an autonomy ladder and challenged the sequencing: Phase 0's exit gate was unmet, the context-control plan risked growing Phase 1, Branch 1 was too large for one review, and Phase 2 had no baseline to measure against. **The project lead decided:** a checkpoint after each of Phases 1 to 4 (extending Claude's single proposed checkpoint); the ladder applies to Claude only; documentation stays ask first because it is the lead's voice (moved down from Claude's proposal); small bug fixes, dependency patches and refactors may go straight to a draft pull request (moved up from Claude's proposal); refactors may include ChatGPT-written code, overriding the existing review-before-revising rule, provided each pull request explains why. The lead also asked Claude to coach them and advise strongly when to slow down, noting this is their first project of this kind. | Roadmap checkpoints and an `AGENTS.md` autonomy section. The planning board is kept outside the repository to avoid duplicating the roadmap. Claude's other recommendations (close Phase 0 first, limit Phase 1 context control, split Branch 1) are not yet decided. Documentation only. Evidence: project discussion. |

## 1 December 2026 — Transferable process improvement capabilities

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-030 | Shaun clarified; ChatGPT drafted; Shaun edited and approved | ChatGPT | **Project lead clarified:** the portfolio’s professional objectives do not seek to highlight software development. The project serves as a practical environment in which to demonstrate the ability to enter an unfamiliar discipline, develop a functional understanding of its processes, identify improvement opportunities, critically evaluate specialist recommendations and coordinate actionable solutions. The project lead identified process improvement as a primary professional interest, with software development providing an accessible environment in which to exercise and evidence these transferable capabilities. **The distinction between human contributions and AI implementation is therefore integral to the portfolio’s purpose, rather than solely an attribution requirement.** | Clarifies C-027 without replacing its objectives. The README and contribution-recording guidance are aligned with this distinction. Assess contributions against the stated portfolio objectives, not conventional software engineering proficiency; record domain knowledge and gaps where relevant to the contribution or its evaluation. Evidence: project-lead clarification and approved wording in the 1 December discussion. Documentation only. |

## 2 December 2026 — Architecture draft

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-031 | Shaun approved the task and decided; Claude drafted | Claude | **Project lead approved** starting Phase 0 housekeeping after Claude advised closing Phase 0 before any Phase 1 code (C-029). Claude drafted `docs/ARCHITECTURE.md`: an as-built description of v0.0.3 checked against the code, a proposed Phase 1 design, and seven decisions for the project lead, each with a recommendation. | **On review (5 December 2026) the project lead** approved the contract changes, the Phase 1 context-control scope and the threat model, and **overruled Claude on the frontend**: Claude recommended staying with plain JavaScript until checkpoint 3 to avoid a build step; the project lead decided to move to React now, reasoning that the setup cost of dependency management is worth paying early and that a framework move anticipated now should not be deferred until it means rewriting more code. Claude agreed the reasoning was sound. The project lead then accepted Claude's recommendation to use TypeScript with React. Spending defaults, the first real API call and credential persistence remain open. Also corrected a stale code comment in `backend/ledger.py`. Documentation only. Evidence: project discussion and the pull request adding this entry. |

## Maintaining this record

Add dated entries when a material contribution occurs: a new requirement, a consequential challenge to an AI proposal, a product or architectural decision, a test finding, a release decision or a measured improvement. Do not log every conversation or routine approval.

Each entry should identify:

- The contribution and its origin (project lead, AI contributor or collaborative).
- The problem, decision and resulting change.
- A verifiable evidence reference, ideally an issue, commit, test artifact or approved conversation excerpt.
- Status: proposed, decided, implemented, tested or measured, as applicable.
- Any uncertainty, limitations or evidence missing.

Distinguish contemporaneous entries from later reconstructions; retain material corrections rather than rewriting history silently. Quantitative claims must identify their baseline, method and limitations. Record failed experiments and trade-offs where relevant, not only successes. The project lead should review attribution and approve any external sharing. Do not include employer-confidential information, credentials, private user data or unrelated conversation details.

### Recording the project lead's contributions and learning

Moved here from AGENTS.md (C-027); AGENTS.md keeps a short summary that links to this section.

Alongside its technical and research objectives, CONDUIT/REX serves as a personal development opportunity and prospective professional portfolio piece for the project lead.

The project lead has two principal personal objectives:

1. To establish tangible, inspectable evidence of capabilities that may not otherwise be reflected in their professional experience or formal qualifications, including strengths they may not yet have had the opportunity to discover.
2. To develop their understanding of the software development process, its underlying technologies and practical engineering considerations through engagement with genuine problems requiring resolution.

The professional development objectives are not confined to software engineering. Working within an unfamiliar technical discipline provides an opportunity to evidence transferable capabilities in process improvement, critical evaluation, problem identification and coordination of specialist contributors.

Where relevant, record the underlying approach demonstrated by a contribution, distinguishing it from the domain-specific knowledge required to implement the resulting solution. Preserve evidence of the project lead's existing knowledge, assistance received and subsequent independent application. Evaluate contributions against the stated portfolio objectives; limited software development proficiency is relevant where it contextualises unfamiliarity or materially affects a decision, not as a default benchmark for professional achievement.

The project lead recognises that they learn most effectively when presented with practical problems to solve. Contributors should therefore support the development of understanding alongside the delivery of technical work.

#### Recording contributions

The contribution record should capture meaningful evidence of the project lead's involvement throughout development, irrespective of the project's eventual completion, technical success or commercial viability.

Relevant contributions include:

- Original ideas, observations and identification of opportunities for improvement.
- Analytical approaches, systems thinking and problem decomposition.
- Requirements definition, prioritisation and product decisions.
- Questions that identify previously unconsidered technical implications.
- Constructive challenges to AI-generated proposals, including instances where recommendations are corrected or overruled.
- Testing observations, investigative approaches and improvements to validation methodology.
- Development governance, risk management and coordination of AI contributors.
- Newly acquired knowledge and subsequent evidence of its understanding or practical application.

Routine approvals and procedural activities need not be recorded unless they demonstrate a meaningful decision, learning outcome or change in approach.

#### Recording learning and development

Distinguish between capabilities already demonstrated by the project lead and knowledge or skills acquired during the project.

Where relevant, record:

- The problem or unfamiliar concept encountered.
- The assistance or explanation required.
- Any subsequent demonstration of understanding.
- Whether the acquired knowledge was applied independently, with guidance or not yet applied.

Exposure to a concept should not automatically be treated as evidence of understanding or proficiency.

There is no expectation that the project lead will acquire independent software engineering proficiency within a particular timeframe. Learning should be documented as it occurs, without imposing artificial development targets.

#### Cumulative evidence and recurring capabilities

The contribution record should build a cumulative evidence base rather than seek to record only the first demonstration of a particular capability or behaviour.

Where the project lead demonstrates a capability that has already been documented, further meaningful examples should continue to be recorded. Repeated demonstrations, particularly across different technical or operational contexts, may strengthen the evidence for an emerging or established capability.

Where appropriate, cross-reference previous entries that demonstrate similar approaches, behaviours or strengths. Do not omit a substantive contribution solely because a comparable contribution has already been recorded.

Contributors should distinguish between different forms of contribution, including:

- **Independent identification:** Recognising a problem, opportunity or implication without prior identification by an AI contributor.
- **Critical evaluation:** Assessing the validity, relevance or consequences of an existing proposal.
- **Corrective intervention:** Identifying an error, omission, overlooked implication or unsuitable recommendation made by an AI contributor.
- **Collaborative development:** Materially extending or refining an idea through discussion with an AI contributor.
- **Knowledge application:** Applying previously acquired knowledge to a new problem or context.
- **Guided execution:** Demonstrating understanding or capability whilst receiving technical assistance.

These classifications are descriptive rather than hierarchical. Multiple classifications may apply to a single contribution.

Where the project lead identifies a consideration that an AI contributor overlooked, record the original proposal, the project lead's intervention, its rationale and the resulting outcome. Equally, record instances where the project lead's own reasoning or proposals require correction.

Recurring evidence should be used to identify patterns over time, whilst avoiding premature conclusions based on isolated observations.

The objective is to establish an increasingly substantive account of the project lead's capabilities, their consistency across different contexts, and their development throughout the project.

#### Impartiality and evidential standards

The contribution record is not intended to be a promotional document or an exercise in affirming the project lead's abilities.

Contributors must maintain an impartial, evidence-led approach, recording substantive contributions alongside mistakes, unsuccessful proposals, knowledge gaps, corrected assumptions and instances where assistance was required.

Distinguish observed behaviour from interpretation. Any assessment of an apparent strength or emerging capability must be supported by specific examples and appropriately qualified.

Do not:

- Attribute AI-generated ideas, implementation or findings to the project lead.
- Exaggerate the significance of routine activities.
- Infer proficiency from isolated observations.
- Omit relevant limitations to create a more favourable account.
- Present AI contributor observations as independent professional assessments.

The value of the record lies in its accuracy, specificity and traceability, not the favourability of its conclusions.

The record should ultimately provide sufficient evidence for a third party to form their own informed assessment of the project lead's contributions, capabilities and development over time.

#### Qualitative assessment

Evidence of the project lead's capabilities and professional development must remain qualitative.

Contributors must not assign numerical competency scores, proficiency ratings or artificial measures of intelligence, aptitude or professional potential.

Repeated demonstrations of a capability should strengthen the supporting evidence, rather than increment a score or automatically establish a particular level of proficiency.

Observations concerning consistency, independence, complexity and application across different contexts should be supported by specific documented examples.

Quantitative measurements of project outcomes remain appropriate where supported by evidence, but must not be conflated with measurements of the project lead's personal capabilities.

The purpose of the record is to enable informed assessment, not to prescribe its conclusions.

Cross-reference related entries where useful. For example, C-026 is a corrective intervention and critical evaluation concerning session security; subsequent relevant observations should add evidence rather than replace it.

This record is maintained as part of development when relevant project work is being carried out with access to the repository. It does not imply continuous background monitoring.

[Back to README](../README.md)
