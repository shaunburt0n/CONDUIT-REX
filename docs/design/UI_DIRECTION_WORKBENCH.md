# UI direction — Workbench with subtle terminal accents (C2)

**Decided:** 29 November 2026 by the product lead.
**Status:** Chosen, **not built**. The product lead asked for this to be recorded and not implemented yet.
**Mockups:** [CONDUIT UI directions](https://claude.ai/artifact/W8RdaFZQ6ScSWdKzEGcysg) design canvas. It is private to the product lead, and the chosen artboard is "C2 · Workbench + terminal accents (subtle)". The mockups show sample content only; they are not implementation evidence.

[Project README](../../README.md) · [Part 1 roadmap](../ROADMAP.md) · [v0.0.1 Sites mockup review](SITES_MOCKUP_V0.0.1.md)

## How it was chosen

The product lead found the v0.0.1 message input too tall and disliked most of the existing UI. Claude drafted four directions using the same sample conversation:

- A: refined dark;
- B: light and clean;
- C: Workbench, with a REX side panel;
- D: focus mode. Its mockup was not published.

The product lead chose the Workbench layout as the default. They asked for old-terminal, black-and-green ("DOS") elements that aren't jarring against the rest of the UI. Claude drafted a subtle variant (C2) and a bold one (C3), and the product lead chose **C2**.

## The design

**Layout, left to right:**

1. **Icon rail** (56 px): logo mark, Chats, Tools, REX.
2. **Chats list** (220 px): new chat button, and the active chat marked with a green left edge.
3. **Conversation:** title bar with an `● ONLINE` status. Replies are cards: local replies have a green outline and a mono label such as `LOCAL · weather.forecast · no AI`, and model replies have a neutral label `MODEL · 1 call`.
4. **Execution panel** (300 px), styled as a terminal:
   - REX details for the selected reply: route, tool and version, provider calls, cost and its basis, duration, status;
   - budget, with today's and this month's spend against the limits and a `[█░░░]` bar.

**Message input:** one line that grows as you type, replacing the tall box. It has a green `>` prompt, a block cursor and a green send button, and shows an estimated cost before sending.

**Terminal accents stay at the edges.** The conversation text stays in a normal readable font on charcoal; green-on-black is used for the rail, the execution panel, labels and the input.

| Token | Value | Use |
|---|---|---|
| Background | `#15171a` | Main surface |
| Card | `#1c1f22` | Reply cards |
| Terminal black | `#0a0c0a` / `#0b0d0b` | Execution panel, rail, input |
| Phosphor green | `#4dff94` (adjustable; amber `#ffb000` is the alternative) | Accents, prompt, status, local labels |
| Muted green | `#6fa585` | Panel labels |
| Text | `#e4e4e2` | Body |
| Fonts | IBM Plex Sans (body), IBM Plex Mono (labels, data), VT323 (panel headings only) | |

## Changes to the app when it's built

These are proposed, for approval when building is authorised:

- `frontend/index.html`: restructure into the four columns above, replacing the current sidebar and welcome layout; add the execution panel and budget section.
- `frontend/styles.css`: replace with the C2 tokens above. Keep the stylesheet readable (not minified) and keep no inline styles, so the strict security policy (S5) still holds.
- `frontend/app.js`:
  - use a growing one-line input;
  - show origin labels from the message's `origin` and the REX event;
  - fill the execution panel from real data only.
- **Backend, needed for the panel to show real data rather than placeholders:**
  - an endpoint returning the REX event for a reply, metadata only;
  - an endpoint returning today's and this month's spend and the limits.

  Both go through the existing request gate. The panel must show "unavailable" rather than invented numbers.
- **Fonts:** self-host the three font files rather than loading them from Google, because the security policy only allows CONDUIT's own files and the app should work offline. All three fonts are under the SIL Open Font License, which allows bundling.
- **Phone width:** the rail and chats list collapse into a menu, and the execution panel becomes a slide-over.
- **Accessibility:** the blinking cursor respects "reduce motion", and green text keeps at least 4.5:1 contrast.

## Open questions

- Should the execution panel be open by default, or toggled from the REX icon?
- Should the bold variant (C3) be offered later as an optional theme?
