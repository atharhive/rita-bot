---
name: executive-proposals
description: "Use when authoring executive proposals and pitch decks."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [proposals, pitch-decks, concept-papers, pdf-export, technical-pitch, storytelling]
    category: productivity
    related_skills: [pdf, claude-design]
---

# Executive Proposals & Pitch Decks

Produce publication-grade concept proposals, competition pitch decks, and technical whitepapers that balance field-level storytelling with deep architectural and economic rigor.

## Narrative Architecture (Founder-Level Pitch)

High-stakes competition juries and executive reviewers evaluate both emotional grounding and engineering feasibility. Follow this 6-stage structure:

1. **Classroom / Field Lived Reality (Storytelling First):**
   - Open with an empathetic field vignette (a named frontline persona encountering the real system failure) rather than dry policy or corporate jargon.
   - Ground the reader in physical constraints (e.g. 40-minute periods, multigrade rooms, low-bandwidth environments).
2. **The Scorecard vs. Reality Gap (Empirical Grounding):**
   - Contrast official macro metrics (enrolment, infrastructure coverage) against independent micro reality (competency clearance, usage rates) in high-contrast KPI cards.
3. **Ecosystem Failure Matrix:**
   - Tabulate incumbent tools and why they stall on the ground (hardware maintenance, cognitive overload, post-mortem data latency) before introducing the proposed system.
4. **Progressive Technical Depth:**
   - Transition from an intuitive end-to-end dataflow diagram into concrete edge models, mathematical formulas, and algorithmic state updates. Avoid abrupt jargon drops.
5. **Operational Rhythm & Field Personas:**
   - Map the minute-by-minute day-in-the-life operating rhythm for frontline workers, proving zero added administrative burden.
6. **Governance, Unit Economics & Founder's Close:**
   - Detail per-user annual economics, statutory privacy compliance (DPDP/GDPR), a phased pilot roadmap, and a closing philosophical principle on adapting technology to human habits.

## Pixel-Perfect Print Formatting (Chromium CDP Engine)

When compiling proposals to PDF via headless browser:

- **Strict Sheet Dimensions:** Wrap each page in `.sheet` with `width: 210mm; height: 296.5mm; max-height: 296.5mm; page-break-after: always; overflow: hidden; display: flex; flex-direction: column;`. Constraining height to `296.5mm` prevents sub-pixel rounding from spawning empty trailing pages.
- **Header & Footer Pinning:** Place `margin-top: auto;` on the page footer container to pin it securely to the bottom margin without using `position: absolute` (which clips during print pagination).
- **Typography Sizing Budget:**
  - Body text: `8pt` to `8.5pt` with `line-height: 1.45`.
  - Tables & lists: `7pt` to `7.5pt`.
  - Section titles: `10pt` to `11pt` bold.
  - KPI Callouts: `15pt` to `18pt` stat values with `6.8pt` uppercase labels.
- **Zero Raw Emojis:** Headless Linux environments lack emoji font sets; raw emoji characters render as empty square boxes (`▯`). Use inline SVGs or CSS shapes for icons and status pills.
- **Print List Spacing:** Avoid `display: flex` on `<li>` containing inline bold tags; Chromium rasterization introduces unnatural word gaps in print. Use standard block list items with `::before` pseudo-element bullets.
- **Verification:** Inspect generated PDFs via binary regex for page object count and verify page 1 visual rendering with `vision_analyze` before delivery.
