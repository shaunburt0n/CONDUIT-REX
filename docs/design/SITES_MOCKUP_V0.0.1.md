# Sites interactive mockup — v0.0.1 design review

**Reviewed:** 28 November 2026  
**Status:** Design reference only; not an application release or validation of the backend.  
**Preview:** [CONDUIT v0.0.1 interactive mockup](https://conduit-v001.wintrybrioche1.chatgpt.site) (ChatGPT authentication required).

[Project README](../../README.md) · [Part 1 roadmap](../ROADMAP.md)

## Review basis

The project lead commissioned a Sites interactive UI mockup after direct deployment of the repository implementation proved unsuitable for Sites. ChatGPT reviewed four project-lead-supplied mobile screenshots (welcome screen, scripted conversation, expanded sample REX event, and status reply) against the actual v0.0.1 [HTML](../../frontend/index.html), [CSS](../../frontend/styles.css), [JavaScript](../../frontend/app.js), [backend](../../backend/app.py) and [REX logger](../../backend/rex.py).

Direct preview access returned an authentication gate, so the review is screenshot-based; live interaction, desktop layout and the mockup's implementation were not independently tested.

## Visual fidelity

The mockup closely reflects the source shell: dark charcoal palette, muted mint accents, diamond motif, typography, welcome screen, collapsible-navigation affordance and message composer. Mobile screenshots suggest a useful visual direction. Pixel-perfect matching is not required; the final visual identity has not been settled.

## Functional differences

| Feature | Repository v0.0.1 | Sites mockup |
|---|---|---|
| Message submission | Disabled; draft input available | Scripted demo replies |
| Conversation title | Static | First message appears as title |
| Execution check | Real local backend operation | Sample browser-demo event |
| REX storage | Local JSONL event log | Simulated event; no verified backend persistence |
| REX inspection | No event viewer | Expandable sample JSON viewer |
| Status | Local service API check | Scripted status response |
| Conversation history | No persistence | Demo chats described as lasting until refresh |

The mockup clearly labels itself an interactive preview, describes replies as scripted, says no AI requests are sent and marks sample REX data with `"simulated": true`. These are desirable distinctions. A simulated success, zero provider calls or zero inference cost is not evidence of REX effectiveness or a tested backend operation.

## Recommendations for future consideration

1. **Expandable REX event viewer.** Consider adopting the inline, collapsible event inspection pattern in the real application, potentially behind a developer-diagnostics toggle. This would expose useful execution metadata alongside the response during development. Use actual correlated backend records, not generated approximations; preserve redaction and avoid exposing secrets or sensitive task data.
2. **Mobile composer.** Reduce its default vertical footprint to give the conversation more room. Check viewport, keyboard, scrolling and touch behaviour on an actual mobile browser.
3. **Message origin labels.** Consider a subtler treatment of repeated labels while retaining clear distinctions between model, local and other response origins.
4. **Keep the demo honest.** Retain conspicuous simulation labels if using Sites as an interactive design reference.

## Disposition

Retain the Sites preview as a useful interactive design reference. GitHub remains the source of truth for implementation and documented feature status. These observations are recommendations, not approved implementation work or an expansion of Part 1. No application code was changed for this review. Browser/Windows validation of the actual shell remains outstanding.
