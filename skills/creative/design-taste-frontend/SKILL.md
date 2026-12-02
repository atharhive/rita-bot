---
name: design-taste-frontend
description: "Anti-slop frontend and high-end Web3 UI design system."
version: 1.0.0
author: Rita Bot contributors
license: MIT
---

# Anti-Slop Frontend & High-End Web3 Design System

Synthesized from `Leonxlnx/taste-skill` (v2.5.1), `Nutlope/hallmark`, and modern top-tier fintech/Web3 interfaces (Linear, Stripe, Hyperliquid, Jupiter, Phantom).

## When to Use
Use when designing, building, or reviewing web applications, landing pages, Web3 interfaces, or SaaS developer tools where generic "AI-generated" looks (purple gradient blobs, floaty low-contrast cards, fake vanity stats, unearned buzzwords) must be eliminated in favor of production-grade, high-taste visual systems.

## Core House Rules

1. **Eliminate AI-Slop Tells:**
   - NO purple-to-pink generic blurred radial gradient blobs behind cards.
   - NO uniform floating `rounded-3xl` cards with identical `backdrop-blur-md` and 1px borders everywhere.
   - NO fake vanity metrics (`$93M+ locked`, `1k+ awards`, `3.2k agents`) or meaningless version pills (`v2.0`, `01 | Protocol Subtitle`). They read as low-effort AI placeholders.
   - NO generic placeholder illustrations or low-contrast gray-on-gray text.
   - NO center-aligned low-information hero sections with hollow buzzwords ("Revolutionizing the Future").

2. **Intellectual, High-Agency Copywriting:**
   - State the core thesis directly: identify what is broken in the status quo and why the architecture is technically necessary.
   - Open with contrast: e.g. "Signatures prove who signed. Not whether they should have."
   - Explain the exact threat vector (e.g. prompt injection, unauthorized drain, logic flaw) and the concrete mechanism that stops it.
   - **Default to the Paul Graham register** for theses, READMEs, landing copy, and launch posts: plain declarative sentences, contrast-first openings, zero marketing adjectives, concrete mechanisms instead of claims. "Tina coordinates parallel, economically metered intelligence purchases" beats "Tina revolutionizes AI verification."
   - **Use em dashes (`—`) as the default dash** in prose. Reserve colons for enumerations and parentheses for asides. Never let a hyphen do an em dash's job mid-sentence.

3. **Structural Separation (Landing vs. Application):**
   - Never mix marketing landing pages with dense operator dashboards on the same endless scroll.
   - Provide a distinct visual separation: marketing/protocol narrative on the landing page (`/`), dense telemetry, registries, and kill switches in the Control Center (`/app` or `/dashboard`).

4. **3D Interactive WebGL & Canvas Elements:**
   - Use procedural WebGL/Three.js particle spheres, orbital wireframes, or reactive canvas fields in the hero rather than flat stock vectors or 3D cartoon models.
   - Bound point counts (1,000–1,500 particles) for 60fps performance on mobile.
   - Tie particle color accents directly to theme tokens (e.g. electric coral `#FF532A` for active targets, emerald `#14F195` for verified consensus).

5. **Typographic Hierarchy & Tabular Numerical Discipline:**
   - Primary Headings: High-contrast, tight tracking (`tracking-tight`), crisp font rendering (`Geist Sans`, `Inter Display`).
   - Financial Data & On-Chain Addresses: Always use `font-mono tabular-nums` (e.g. `Geist Mono`, `JetBrains Mono`) so numbers never shift or jitter during live ticks.
   - Micro-copy: Monospace uppercase badges (`text-[10px] tracking-wider uppercase font-semibold text-emerald-400 bg-emerald-500/10 border border-emerald-500/20 px-2 py-0.5 rounded-full`).

6. **Color Palette & Atmospheric Contrast:**
   - Deep Obsidian Base: `#08090C` to `#0B0E14` (clean, ink-black depth; never washed-out slate gray).
   - Surfaces: High-contrast off-white/ice-gray (`#E8EEF2`) for physical bento cards, with labels and metadata situated below on the dark canvas.
   - Dark Glassmorphic Panels: `#101217` with hairline borders (`1px solid rgba(255, 255, 255, 0.08–0.12)`) and heavy backdrop blur (`backdrop-blur-xl`).
   - Semantic Signals:
     - Emerald / Mint (`#10B981` / `#14F195`): Verified, active, authorized, low-risk.
     - Electric Cyan (`#06B6D4`): Simulation, agent pulse, websocket stream.
     - Warning Amber / Coral (`#FF532A` / `#EF4444`): Policy violation, high risk, rate limit.

7. **Tactile Micro-Interactions & Mobile Density:**
   - Buttons: Step on hover (`hover:border-white/30 hover:bg-white/[0.04]`), compress on click (`active:scale-[0.98]`).
   - Interactive Cards: Lift subtly (`-translate-y-0.5`), inner highlight shift, instant keyboard shortcut triggers (`Cmd+K`).
   - Mobile: Keep mobile pages compact without endless vertical scroll. Collapse secondary navigation into sleek floating glass sheets.

8. **Direct Interactive Hero Principle:**
   - Never show a static mock screenshot when you can place an actual interactive component right in the hero (e.g., an interactive transaction evaluator, live simulation slider, or real-time policy debugger).

9. **Three.js & Pre-Packaged WebGL Library Integration Pitfalls:**
   - **Avoid Barrel Imports on Three.js Component Libraries:** Component libraries like `@designcodeio/threeui` often export dozens of scenes through a single root index. Importing from the package root pulls in legacy components referencing deprecated Three.js exports (`sRGBEncoding`, `LinearEncoding` removed in Three.js r152+), breaking modern Next.js/Turbopack builds.
   - **Isolate the Exact Component Source:** Extract only the targeted component, its frame, and its canonical assets into the project (verifying SHA-256 hashes of binary assets), or import from deep subpaths.
   - **Client-Only Dynamic Loading:** Always load WebGL/iframe scene runners with `next/dynamic(..., { ssr: false })` or wrap in `"use client"` components to prevent SSR hydration crashes.

10. **Backend-Ready Component Modularity:**
   - Separate domain contracts (`types.ts`), mock seed states (`mockData.ts`), and views (`components/`) cleanly from route entry points (`page.tsx`).
   - UI views should accept typed props and state mutation callbacks (`onToggleAgent`, `onCreatePolicy`), so switching from local state to live REST or WebSocket API hooks requires zero layout or styling changes.

11. **Source the Design System, Never Invent It:**
   - When a task calls for a visual system, pull tokens and patterns from a curated reference set instead of improvising colors, spacing scales, and component specs. Preferred inputs: the `styles.refero.design` catalogue for the base token language, `curated.design` for full-page art direction, and premium component vocabularies (`aceternity`, `watermelon`, `magicui`, `schandnc`) for individual components.
   - Verify a component actually exists in the source before importing it, and check its license and install path.
   - Anchor every color, radius, and border to a named token rather than a one-off hex, so the palette stays coherent when new components land.
