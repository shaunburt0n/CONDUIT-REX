# Product lead contribution record

> [!NOTE]
> **Purpose and provenance:** A living record of the product lead's observable contributions to CONDUIT and its REX integration, initially prepared by ChatGPT and now maintained by the disclosed AI contributors (ChatGPT and Claude). Each entry states its origin and which AI recorded it. It is intended to support accurate attribution, development handovers and a possible future portfolio or case study. It is not an independent employment reference, a professional credential or an endorsement by OpenAI or Anthropic.

[Back to README](../README.md)

## Contributors and attribution

**Product creator and project lead:** [shaunburt0n](https://github.com/shaunburt0n). Responsible for product direction, requirements, priorities, review, approvals and release decisions.

**AI contributors:** ChatGPT (OpenAI) and Claude (Anthropic). Contribute proposals, research, documentation and, when authorised, implementation and validation support. Claude joined as a contributor on 28 November 2026 (see C-017).

This record distinguishes product-lead proposals and decisions from AI proposals and collaborative refinements. It does not attribute AI-generated code to the product lead as personally authored code. It records observable contributions rather than hidden reasoning or inferred personal characteristics.

### Reading the labels

- **Origin** — who the contribution came from: *Shaun* (product lead), *ChatGPT*, *Claude*, or *Joint* where the record describes a shared refinement. Where one party directed and another carried out the work, both roles are named. *Unclear* means the available evidence does not establish who did it.
- **Recorded by** — which AI wrote the entry. ChatGPT recorded C-001 to C-014 and the prose sections of the planning entry; Claude recorded C-015 to C-017 and added these labels. Origin labels for C-001 to C-014 are taken from the attribution text ChatGPT already wrote; Claude did not have access to the original discussion and has not independently verified them.
- AI contributors work under the product lead's direction; neither AI contributor's entries are more authoritative than the other's.

## 28 November 2026 — Product conception and planning

**Stage:** Pre-development. README and roadmap committed; no application implementation or performance results yet.

The following entries are retrospectively compiled from the project's discussion on 28 November 2026. The quotations are excerpts of the product lead's messages in that discussion, not independently published sources. Repository links establish the resulting documentation, not independent proof of who conceived each idea. The original conversation remains the primary evidence of attribution.

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-001 | Joint — Shaun initiated; ChatGPT proposed | ChatGPT | **Product lead initiated:** questioned whether a personally controlled API interface could be cheaper than a subscription. ChatGPT proposed a modular interface and cost measurement. | Established a practical economic question rather than assuming API billing would be cheaper. The product will collect usage evidence before drawing conclusions. |
| C-002 | Shaun | ChatGPT | **Product lead clarified:** challenged the description of infrastructure as virtually free, asking whether it could be literally free apart from usage and running the PC. | Established no mandatory paid infrastructure for the baseline personal deployment; external service charges and hardware/electricity remain separate. |
| C-003 | Shaun | ChatGPT | **Product lead proposed:** integrate a lightweight REX mechanism into the interface and export its logs to an existing subscription environment for review and reusable development. | Separated runtime instrumentation from optimisation analysis, avoiding mandatory extra metered inference for logging or review. |
| C-004 | Joint — Shaun and ChatGPT | ChatGPT | **Collaborative refinement:** ChatGPT proposed instrumenting application operations automatically; the product lead recognised the implications of owning the interface and execution boundary. | REX became foundational application telemetry rather than relying on the model to remember to produce logs. |
| C-005 | Joint — Shaun example and challenge; ChatGPT proposed | ChatGPT | **Product lead supplied concrete example and challenged the execution path:** repeated generation of Python for Word header edits; asked whether the API would still need to reason about which reusable to call. ChatGPT proposed a versioned registry and parameterised callable tools. | Clarified that local execution can avoid implementation generation without necessarily eliminating inference used for intent and parameter selection. |
| C-006 | Shaun | ChatGPT | **Product lead proposed simplification:** use memory of an existing capability to retrieve a reusable rather than defaulting to an elaborate routing hierarchy. | Established short capability references and locally retrieved definitions as an initial strategy; the underlying implementation need not enter model context. |
| C-007 | Joint — Shaun example; ChatGPT expanded | ChatGPT | **Product lead supplied direct-dispatch example:** ordinary weather queries need not call an LLM. ChatGPT expanded the concept into first-class non-model responses. | The conversation model must support local responses and structured results, with external data requests distinguished from paid language-model inference. |
| C-008 | Shaun decided; ChatGPT drafted docs | ChatGPT | **Product lead selected:** CONDUIT as the name; endorsed the modular chat-first approach, required accommodation of future capabilities, specified web → Windows executable → conditional hosted PWA, and required REX from the start. | Defined product sequencing and architectural constraints. ChatGPT drafted the README and roadmap under those requirements. |
| C-009 | Shaun | ChatGPT | **Product lead directed:** treat CONDUIT as a product with potential for wider individual and organisational use, and explicitly distinguish the human project lead from the AI contributor. | Added portability, identity and workspace boundaries, policy controls, potential managed deployment and release-readiness requirements without expanding the MVP. |
| C-010 | Joint — Shaun idea; ChatGPT trade-offs | ChatGPT | **Product lead identified potential commercial value:** a one-off fee for a capability that reduces token costs. ChatGPT raised support/maintenance trade-offs and proposed REX independence from CONDUIT. | Established a possible commercial hypothesis, not an agreed pricing model. Standalone REX remains a proposed architectural direction for evaluation, not implemented functionality. |
| C-011 | Shaun | ChatGPT | **Product lead prioritised validation:** continue developing CONDUIT and REX, collect clear numbers, then consider focusing on REX; requested competitor research before pursuing a business plan. | Established evidence-first commercial evaluation. Comparable products and research were discussed; their capabilities and findings have not been independently benchmarked by this project. |
| C-012 | Shaun | ChatGPT | **Product lead clarified:** REX is the primary prospective commercial proposition; CONDUIT is primarily personal utility, a delivery vector and an environment for testing REX. Defined two organisational customer profiles and a possible managed API tier; explicitly deferred expansion pending evidence from personal use. | Documented as unvalidated hypotheses, not a business plan or engineering scope change. See [commercial research](commercial/README.md). |
| C-013 | Shaun | ChatGPT | **Product lead directed:** split the roadmap into Part 1 (getting the product done and validating personal use) and Part 2 (business). | Preserved active engineering scope and introduced an explicit evidence-based go/no-go gate before commercial exploration. See [Part 1](ROADMAP.md) and [Part 2](commercial/ROADMAP.md). |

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

The discussion provides examples of product scoping, identification of avoidable computational expenditure, examination of execution boundaries, challenging assumptions, and prioritisation of measurable evidence over premature commercial conclusions. The product lead supplied the REX export/reuse proposal and specific examples that helped clarify the architecture; ChatGPT supplied implementation options, technical caveats and documented the resulting requirements.

The project is not yet evidence of shipping a working product, personally writing production code, achieving token savings or establishing market demand. Those claims must be supported by later implementation and measurement. Similar techniques exist elsewhere; no claim of novelty or research equivalence is made.

## 28 November 2026 — Initial shell

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-014 | Shaun directed; ChatGPT implemented | ChatGPT | **Product lead directed:** begin with an empty shell. ChatGPT implemented a limited local web prototype with a disabled composer and one real zero-inference execution check. | v0.0.1 is an incremental technical spike, not a completed MVP. Local backend tests passed; Windows and browser validation remain outstanding. [Shell implementation](https://github.com/shaunburt0n/conduit/commit/4785925632e7773d4183ced3772e4011e21d2cff). |

## 28 November 2026 — Design review and contributor instructions

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-015 | Shaun commissioned; ChatGPT reviewed | Claude | **Product lead commissioned:** a Sites interactive UI mockup after direct deployment of the repository shell proved unsuitable for Sites. ChatGPT reviewed product-lead-supplied screenshots against the v0.0.1 source and recorded design observations. | The mockup is retained as a design reference only; its scripted replies and simulated REX events are not implementation evidence. Recommendations are not approved work. [Design review](https://github.com/shaunburt0n/conduit/commit/5432e65fc1c7b92c06632dd1c4d733f0a7cf255e). The mockup source sits on the unmerged `preview/v0.0.1-ui` branch. |
| C-016 | Shaun directed; drafting AI unclear | Claude | **Product lead directed:** establish shared operating instructions for all AI contributors, imported into Claude Code via `CLAUDE.md`; then added a rule that changes to another contributor's work require lead approval and that equivalent working code is preserved. The drafting contributor is not recorded in the commits. | Single set of rules for ChatGPT and Claude covering inspection, scope coordination, protection of existing work, validation and attribution. [AGENTS.md](https://github.com/shaunburt0n/conduit/commit/f9caa7501998065f7c316c2a985f274696e4364d), [CLAUDE.md import](https://github.com/shaunburt0n/conduit/commit/e8376d1be5d79bb45fbfc1fed5991ba2f61504c3), [cross-contributor approval rule](https://github.com/shaunburt0n/conduit/commit/62a217aa5ba9ff5ac49c8d3d424b484b34b1b278). |
| C-017 | Shaun directed; Claude reviewed and edited | Claude | **Product lead directed:** added Claude (Anthropic) as a second AI contributor working alongside ChatGPT. Claude reviewed the repository read-only, reported that the README, roadmap and this record named only ChatGPT and that the contribution record lacked entries for C-015/C-016, and on the lead's instruction aligned the documents. | Attribution now reflects both AI contributors. Documentation-only change; no application code changed. Evidence: product-lead instruction in the project discussion and the commit adding this entry. |

## 28 November 2026 — Multi-contributor role alignment and handover baseline

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-018 | Shaun directed; ChatGPT documented | ChatGPT | **Product lead assigned:** Claude as technical lead and ChatGPT as deputy PM, whilst retaining overall product leadership. The lead values ChatGPT's accumulated product context and generally prefers Claude's engineering output and workflow. | Complementary primary responsibilities; shared approval safeguards remain in force. [Role instructions](../AGENTS.md) and [role decision commit](https://github.com/shaunburt0n/conduit/commit/53f62312c443db1ec7de13814a16a5552184b7ce). |
| C-019 | Claude implemented documentation changes; ChatGPT reviewed repository evidence | ChatGPT | **Cross-contributor handover:** Claude's two merged documentation PRs were reviewed against the last ChatGPT baseline. PR #1 updated attribution across README/roadmap/record, documented the existing data-directory override, and added C-015–C-017. PR #2 added origin/recording-AI labels and their evidence limits, labelled ChatGPT's observation and fixed table continuity. | Changes retained; no application code changed and no unmerged commits remained on Claude's branch at the observed baseline. See the evidence below. |

### Claude's merged changes — observed baseline

- [PR #1](https://github.com/shaunburt0n/conduit/pull/1) / [Claude commit](https://github.com/shaunburt0n/conduit/commit/eb74f6dc27590c696fb746d0353dbb43f0e70acf): README and roadmap identify both AI contributors; README documents the existing `CONDUIT_DATA_DIR` override; contribution record includes C-015–C-017.
- [PR #2](https://github.com/shaunburt0n/conduit/pull/2) / [Claude commit](https://github.com/shaunburt0n/conduit/commit/1e8b0a7fde2e599700ffa81c99e1d3fe062924c2): attribution columns, label definitions and limitations, explicit attribution of the observation section, and table rendering repair.
- [Comparison against previous ChatGPT baseline](https://github.com/shaunburt0n/conduit/compare/62a217aa5ba9ff5ac49c8d3d424b484b34b1b278...195341f70a678a0d48848f9d84d266ebf4f5b8bb): four commits (two authored changes and two merge commits); only `README.md`, `docs/ROADMAP.md` and `docs/CONTRIBUTION_RECORD.md` changed. No software changes. At the reviewed head `195341f`, the branch `claude/project-thread-n3z9jg` had zero commits ahead of main.

**Provenance clarification for C-016:** Claude correctly recorded that it could not establish the drafting AI from commit metadata. ChatGPT confirms from its direct participation in the original conversation that it drafted and committed the initial shared instructions and the subsequent cross-contributor approval rule, at the product lead's direction. This clarification does not alter the original record or imply that Claude had access to that conversation.

Scope of review: committed GitHub history and branch comparison, not Claude's private conversation, local work or uncommitted files. No technical tests were needed for this documentation-only handover.

## 28 November 2026 — v0.0.1 technical review and fixes

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-020 | Shaun commissioned and approved; Claude reviewed and implemented | Claude | **Product lead commissioned:** a technical review of ChatGPT's v0.0.1 shell, judged as an empty shell rather than for missing features. Claude found no blocking defects. It recommended four fixes ahead of Phase 1: a shared execution path with typed contracts; REX event gaps (no cost basis, no failure records, timing placement); returning the result when logging fails, so a completed (possibly paid) operation is never reported as failed and retried; and dependency pinning. **The product lead approved all four** and singled out the logging-failure fix as especially important. The product lead also directed that every change gets a changelog entry. | ChatGPT's shell retained as the baseline. The changes are additive: `backend/contracts.py`, `backend/execution.py`, REX schema 2, `constraints.txt`, Python 3.11+ and `docs/CHANGELOG.md`. Status: implemented and tested (8 backend tests, Linux); Windows and browser not verified. Correction: the review said timing "always reads close to zero" because it skipped logging. In fact a near-zero value is accurate for this trivial check; the fix moves the timer into the shared path so real operations are timed. Second correction, from Claude's self-review: logging refused requests (also suggested in the review) was implemented and then removed, because nothing runs for them and any website could otherwise fill the log. Evidence: project discussion and the [changelog](CHANGELOG.md). |
| C-021 | Shaun directed; Claude proposed and drafted | Claude | **Product lead directed:** start with strong foundational blocks to prevent backtracking, review both roadmaps with a focus on Part 1, and consider security to implement or lay foundations for now. Claude proposed seven pre-Phase 1 security requirements and four reserved seams, then drafted the Phase 0 threat model at the lead's request. | Draft only; requirements S1–S7 and open questions await approval. No code changed. [Threat model](THREAT_MODEL.md). |

## 29 November 2026 — Security foundations and Workbench UI

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-022 | Shaun decided and approved; Claude proposed and implemented | Claude | **Product lead approved** building the threat model's security requirements S1–S7 as v0.0.2, chose v0.0.2 over 0.1.0 (reserving 0.1.0 for the first usable chat), and decided that the browser opens automatically with the access link and that spending limits and the action at a limit are configurable. Claude implemented S1–S7. | Request gate, per-launch session token, security headers, owner/workspace fields, bounded metadata-only REX, OS credential store with log redaction, spending limits and request de-duplication. Status: implemented and tested (42 backend tests and a headless browser check, Linux; ten self-review findings fixed). Windows not verified. Budget defaults are placeholders awaiting the lead. [Changelog](CHANGELOG.md). |
| C-023 | Shaun chose and directed; Claude designed and implemented | Claude | **Product lead** said the v0.0.1 UI didn't suit them and the input was too tall, and asked for options. Claude drafted mockups (refined dark, light, Workbench, and two Workbench variants with old-terminal accents). The lead chose C2, the Workbench with subtle green-on-black terminal accents, and later asked for it to be built in a new PR. | v0.0.3 UI: icon rail, chats list, chat, REX execution and budget panel, growing one-line composer, responsive drawers. Adds a read-only budget endpoint and the REX event in the check result. Status: implemented and tested (44 backend tests and headless Chromium at three widths, Linux). Windows not verified. [Changelog](CHANGELOG.md). |

## 29 November 2026 — Project framing and identity

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-024 | Shaun directed; ChatGPT drafted | ChatGPT; amended by Claude | **Product lead clarified:** the overall project is CONDUIT/REX; REX is the primary interest, grounded in exploration of AI reasoning and compute. The lead identified that the existing README's initial emphasis on savings and repeated commercial framing made Part 2 feel more central than intended. | README revision proposed for review: foreground REX and research questions, position CONDUIT as the useful personal application and test environment, retain cost as a metric, and subordinate commercial exploration to Part 1. Refines the framing in C-012: REX is now the primary research and development interest, and commercial potential is a deferred hypothesis rather than its defining purpose. The product lead confirmed that REX stands for Reusable Execution, that DDP is REX's origin, and that the README should link the standalone REX protocol repository, which is private for now (sharing is deferred). No implementation or roadmap changes. Evidence: product-lead direction in the project discussion and [PR #7](https://github.com/shaunburt0n/conduit/pull/7). Amended by Claude at the lead's request (C-012 link, confirmations, PR evidence) when reconciling PR #7 with PRs #5 and #6. |
| C-025 | Shaun | Claude | **Product lead decided:** native apps (the Windows .exe and other native platforms) should come last, after the PWA, and expects them to be essentially PWA wrappers rather than separate applications. | Part 1 roadmap reordered: PWA is Phase 5 (conditional), voice is Phase 6, native apps are Phase 7. README and threat model references updated. Documentation only. Evidence: project discussion. |

## 29 November 2026 — Windows testing

| ID | Origin | Recorded by | Contribution and attribution | Significance / resulting decision |
|---|---|---|---|---|
| C-026 | Shaun | Claude | **Product lead overruled a Claude proposal on security grounds.** During Windows testing of v0.0.3, Claude suggested rewording the "Not signed in" message so that it mentions reusing the launch link as well as restarting. The product lead challenged this. Restarting issues a fresh per-launch code and invalidates the old one, so a leaked link (for example in an unredacted screenshot) becomes useless. That makes restarting the safer default to recommend, and reusing the link remains available to those who know about it. Claude agreed. | No change to the message. Test log issue I-5 closed. Evidence: project discussion and the [29 November test log](testing/2026-11-29-v0.0.3-windows.md). |

### AI contributor observation — Claude (not independent assessment)

Recorded by Claude at the product lead's request, from the messages exchanged during the v0.0.3 Windows test session ([test log](testing/2026-11-29-v0.0.3-windows.md)). They describe what the tester did, with the time (UK) of each message so they can be checked. They are one observer's notes from one session, not an assessment of skill. The product lead asked for them to be impartial, so routine steps and the places where the tester needed help are included alongside the rest.

**Context:** the product lead describes themselves as having little software-development experience. The setup guide and this session were written for a beginner.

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
| C-027 | Shaun directed; ChatGPT drafted | ChatGPT | **Product lead clarified:** the project also serves as a portfolio and practical learning opportunity, irrespective of eventual completion. The lead wants evidence of both known and previously unrecognised strengths, and to develop technical understanding through real problems. Required exclusive editorial ownership of the personal statement, continued recording of additional examples of previously demonstrated capabilities, descriptive contribution classifications (including corrective interventions), impartial recording of limitations and learning, and no numerical assessment of personal capabilities. | New contributor instructions establish these requirements. The author statement is reserved for the lead's own text; the repository contains only a placeholder. The separate portfolio report and AI-assisted statement draft remain outside the repository. Evidence: project discussion and the accompanying documentation PR. |

## Maintaining this record

Follow the cumulative, qualitative evidence and learning requirements in [AGENTS.md](../AGENTS.md#contribution-recording-and-professional-development). Continue recording substantive examples of previously demonstrated capabilities, cross-referencing related entries where useful. For example, C-026 is a corrective intervention and critical evaluation concerning session security; subsequent relevant observations should add evidence rather than replace it. Do not assign competency scores or proficiency ratings.

Add dated entries when a material contribution occurs: a new requirement, a consequential challenge to an AI proposal, a product or architectural decision, a test finding, a release decision or a measured improvement. Do not log every conversation or routine approval.

Each entry should identify:

- The contribution and its origin (product lead, AI contributor or collaborative).
- The problem, decision and resulting change.
- A verifiable evidence reference, ideally an issue, commit, test artifact or approved conversation excerpt.
- Status: proposed, decided, implemented, tested or measured, as applicable.
- Any uncertainty, limitations or evidence missing.

Distinguish contemporaneous entries from later reconstructions; retain material corrections rather than rewriting history silently. Quantitative claims must identify their baseline, method and limitations. Record failed experiments and trade-offs where relevant, not only successes. The product lead should review attribution and approve any external sharing. Do not include employer-confidential information, credentials, private user data or unrelated conversation details.

This record is maintained as part of development when relevant project work is being carried out with access to the repository. It does not imply continuous background monitoring.

[Back to README](../README.md)
