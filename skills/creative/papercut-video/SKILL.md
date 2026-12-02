---
name: papercut-video
description: "Papercut video: tactile stop-motion explainer reels."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [Video, Remotion, TTS, Papercut, Stop-Motion]
    related_skills: [ascii-video, open-source-launch]
---

# Papercut Explainer Video Production Pipeline

## When to use
Use when creating vertical reels, technical explainer videos, product feature showcases, or viral marketing animations using tactile layered papercraft, stop-motion aesthetics, dynamic camera movement, kinetic typography, and synchronized voice narration.

## Core Architecture
Videos follow an audio-driven pipeline where word-level timestamps control visual keyframes, camera zooms, and scene cuts.

```
SCRIPT (.json) -> TTS (Edge/ElevenLabs) -> WORD CUES -> REMOTION SCENES -> HEADLESS RENDER -> AUDIO MUX
```

### 1. Spoken Spine & Audio Production
Always generate the narration track first. Audio drives the visual timeline, not vice versa:
- **News / Story Narrative Arc**: Structure scripts as an investigative news story rather than an instructional pitch. Open with an urgent, high-stakes hook ("Your location can be revealed just from a voice clip, video, or livestream"), follow with the specific researcher/creator story and real-world reference, explain the technical mechanism, and close with clear CTA directions.
- **TTS Engine**: Use `edge-tts` (`en-US-ChristopherNeural` or `en-US-GuyNeural`) for zero-cost neural audio, or ElevenLabs API when an active key is present.
- **Dual-Voice Dialogue & Characters**: For high-retention explainers, pair an anxious question voice (e.g. `Charlie` / `IKne3meq5aSn9XLyUdCD`, or high-pitched youthful voice like `Sarah` / `EXAVITQu4vr4xnSDxMaL` pitch-shifted +1.5 semitones, stability 0.40) for the opening hook with an authoritative expert presenter (e.g. `Liam` / `TX3LPaxmHKxFdv7VOQHJ`, stability 0.55) as Claude explaining the technical solution.
- **Character Presentation & Clean Layout**: Use the tactile papercraft character (`Critter`) as the persistent presenter mascot. Keep characters clean: do NOT add text tags or labels like "CLAUDE MC" or "DEVELOPER" directly on the character puppets unless explicitly requested. Place characters on the far right (`x: 900–920`) so the lower-middle left caption band remains 100% unobstructed.
- **Papercraft Stop-Motion Default**: When the user requests animated explainers or character-driven stories, treat the Remotion tactile cut-paper stop-motion pipeline (`papercut-video`) as the default engine over raw 3D mesh geometries (Three.js primitives) or flat vector cel graphics, which feel unnatural or lack character charm.
- **ElevenLabs API Configuration**: When generating API keys in the ElevenLabs console, ensure **Text to Speech: Access**, **Voices: Read**, **Models: Access**, and **User: Access** are explicitly enabled. Keep **Restrict by IP address** empty/disabled so cloud VPS calls are not blocked with 401 Unauthorized.
- **Strict Audio Rules (Zero Background Music)**: When instructed to exclude music, eliminate background soundtrack beds entirely. Build the acoustic environment solely from spoken voiceover and rich, procedural Foley sound effects (paper rustles, tape tears, mechanical clicks, sonar pings, stamp impacts).
- **Audio Loudness & Ceiling Normalization**: Always verify delivered video loudness for mobile playback. Standard Remotion/TTS mixes often land quiet on phone speakers. When muxing the final audio track with ffmpeg, apply an explicit loudness booster (e.g. `-af "volume=5dB,alimiter=limit=0.98:level=false,loudnorm=I=-14:TP=-1.0:LRA=9"` or `volume=6dB`) so voiceovers are punchy, loud, and unclipped.
- **Safe Cue Helper Implementation**: Standard `cueOf()` implementations throw unhandled runtime errors during frame evaluation if a queried word is absent or normalized differently in `plan.json` (e.g. punctuation, hyphenation). Harden `src/scene.ts` so `cueOf()` falls back to `0` or a default timestamp rather than raising an uncaught exception (`return 0` instead of `throw new Error`), ensuring unexpected speech variations do not crash long rendering jobs mid-run.
- **Word Timings & Cue Synchronization**: Transcode speech to 48kHz mono WAV. Distribute word start/end timestamps proportional to syllable/character weight across the clip duration. Verify that any word referenced by `cue('word')` in a scene TSX exists verbatim in `plan.json` for that scene; missing cue words throw fatal runtime exceptions in Remotion during compilation.
- **Hook & CTA Pacing**: The first 3 seconds must open with a punchy problem or contrast question. For the closing call-to-action, explicitly instruct viewers to comment the trigger keyword and check pinned comments for the link or repository kit.
- **Avoid Delivering Partial Previews Unprompted**: When verifying scene layout, inspect single frames internally with `vision_analyze` or render stills; do not deliver a 2-second snippet to the user unless explicitly requested. The user expects the completed full-length video artifact.
- **Accompanying Playbook Artifact**: When the video includes an automated comment keyword CTA (e.g. "Comment REPO"), deliver the corresponding Claude release engineering prompt as a formatted, single-page PDF adhering to Anthropic design standards (Newsreader serif, warm cream `#FBF9F5`, terracotta `#D97757` accents, monospace code boxes).
- **External Links in Captions & Automation Copy**: In video descriptions, pinned comments, and auto-DM copy, always link directly to the official external research, tool, or product repository (e.g. `github.com/anomalyco/rune`), never the internal personal playbook repo, unless the user explicitly requests linking to their own fork or repository.
- **ElevenLabs Plan Tier Limits for Voice Cloning**: Instant Voice Cloning (`/v1/voices/add`) requires an ElevenLabs Starter subscription tier or higher. On `payg` (Pay As You Go) tiers, API cloning requests return `400 Payment Required (paid_plan_required)`. For custom character voices on `payg`, use `/v1/text-to-voice/create-previews` (Voice Design via descriptive prompts) or direct the user to upload voice clips via the web dashboard.
- **Reverse-Engineering Viral Reels**: When tasked to remake a reel from a link with 80%+ fidelity, inspect its DOM and fragmented media in headless browser. Remove login modals (`div[role="dialog"]`), seek the `<video>` element across timestamps (`v.currentTime = T`), and capture screenshots with CDP `Page.captureScreenshot` to extract the exact slide progression and story beats with `vision_analyze`.
- **Accurate Source Content Extraction via Agent Reach**: When a reel references an open-source project or repository, query it via `agent-reach github read <owner/repo>` or `agent-reach github search <query>` to retrieve exact repo names, real star counts, license types, and feature breakdowns. Feed this ground truth directly into HTML card templates (`cardN.html`) and capture high-DPI screenshots via Puppeteer (`deviceScaleFactor: 2`) so Remotion scenes display 100% authentic stats rather than generic placeholders.
- **Scene-Card Isolation Architecture**: For fast Remotion iteration and rendering stability, isolate rich information cards into clean HTML/CSS cards in an `assets/` folder, pre-render them to PNG with Puppeteer at 2x scale, and import them into Remotion scene components via `<Img src={staticFile('assets/cardN.png')} />`. This avoids heavy DOM calculations or missing CSS font assets inside Remotion's canvas renderer.
- **Audio Generation via Edge-TTS Fallback**: If ElevenLabs API returns authentication or quota errors, seamlessly fall back to `edge-tts` with high-quality neural voices (such as `en-US-ChristopherNeural` or `en-US-GuyNeural` at `--rate=+4%` or `+5%`). Compute proportional word timestamps dynamically (`make_timing`) to populate `timing_narrator.js` so Remotion kinetic word captions stay in lockstep without requiring third-party cloud transcription.
- **Full Video vs Snippet Deliverables**: When the user asks for the full video (or specifies "same length as the reel"), always scaffold, voice, and render the complete scene progression (e.g. 50–75 seconds across 6–7 scenes) rather than stopping at a short hook snippet. Use the background terminal runner with `notify=true` for long multi-scene renders.
- **6-Beat Remake Architecture**: Structure tech career/architecture explainers across 6 tight beats: (1) Anxious anti-pattern hook (e.g. generic portfolio clones), (2) Insider source (big tech engineering blogs writing in public), (3) Concrete resilient mechanism (e.g. Netflix Chaos Monkey), (4) Build the tiny version (30-line Claude Code script), (5) Outreach DM to the engineer who wrote the blog, and (6) High-converting keyword comment CTA.
- **ManimGX vs Remotion Engine Role**: ManimGX (`github.com/academa-labs/manimgx`, Python API on Rust + wgpu) renders 3D math and geometry 90x faster than traditional Manim, but lacks DOM/UI card and character animation. Keep Remotion Papercraft as the default social explainer reel engine, and use ManimGX as an asset generator when 3D formulas, vector fields, or algorithmic simulations need to be embedded as clips.
- **Remote Cloud GPU Offloading (Vultr / AWS)**: When 1080x1920 software rendering on 2-vCPU instances bottlenecks long videos (>40 mins), offload rendering to an hourly Cloud GPU node (e.g. NVIDIA A16 at $0.471/hr). On promotional Vultr accounts, submit a quick support ticket to raise the monthly fee cap before deploying GPU instances, pair via SSH public key, and invoke `npx remotion render` with hardware acceleration.

### 2. Scene Design, Camera & Visual Layout Rules
- **Camera Stabilization (No Shaky Cam)**: Avoid high-amplitude shakes, camera rolls, or heavy radial motion blur. In `camera.tsx`, set `SnapZoom` parameters to `to: 1.06–1.08`, `settle: 1.04`, `shake: 0`, `roll: 0`, and `blur: false`. Keep `OrbitCamera` yaw constrained to gentle drift (`yaw: 3–4`, `push: 1.02–1.04`).
- **Middle Caption Placement**: Never position captions at the top where they collide with title banners, or at the extreme bottom where mobile UI controls obscure them. Set captions in the lower-middle band (`top: 1920 * 0.62` / `bandY = 0.62`), constrained to a distinct column (`left: 60, width: 620px`) to prevent overlap with stage characters on the right.
- **Strict Element Collision Prevention**: Maintain generous negative space between stacked layers:
  - Top hook banners must be positioned high (`top: 140, size: 84`) so they never overlap the main information card below (`y: 540`).
  - Cards should not exceed `520px` in height.
  - Stage characters (Claude or personas) must be pushed to the right (`x: 920`) with arms lowered or angled downwards (`armLAngle: 15`) so they do not collide with or touch animated caption scraps.
  - Use `vision_analyze` on rendered stills across all key scenes (`npx remotion still --frame=N`) before starting full encodes to verify zero overlap.
- **Static Assets & Bundle Self-Containment**: Remotion headless renders fail if an `<Img>` component references missing assets (e.g. empty `src`, missing `grain.png`, `wall.png`, or font files). In `kit.tsx` and `sets.tsx`, replace external wallpaper/grain image dependencies with procedural CSS gradients (`radial-gradient`) and SVG paper filters (`#rough`, `#torn`) so bundles render self-contained without 404 network aborts.
- **Tactile Paper Palette**: Use physical paper textures (`cream`, `tape`, `wood`, `slate`, `board`). Layer realistic drop shadows to give 3D depth.
- **Real Visuals & Proof Cards**: When citing real-world tools, research, or creators (e.g. Colsto's OSINT discovery, GitHub repos), build dedicated SVG visual reference cards depicting the actual channel header, subscriber count, video player, and views, grounding the story with verifiable evidence.
- **Staging**: Place presenter characters (like Claude or the builder mascot) on the ground floor line with natural lean and arm-raising presentation gestures.
- **Component Vocabulary**:
  - `RepoCard`: Interactive GitHub preview card with real-time star and fork counter animators.
  - `Terminal`: Minimalist dark-mode code/CLI runner showing real-time prompt execution.
  - `StampMark`: High-contrast distressed stamps (`DEATH SENTENCE`, `VERIFIED`, `#1 SHOW HN`).
  - `CtaPhoneDM`: Mockup smartphone showing comment keyword triggers and DM flyouts.
- **Visual Contrast**: Ensure headers and stamps contrast sharply against background walls (e.g. distressed black on tan paper, white on terracotta).

### 3. Rendering on Headless VPS / Linux
Headless Chrome in Docker or Linux environments lacks hardware GPU acceleration and requires specific flags:
- **Chromium Launch Flags**: Always pass `--no-sandbox`, `--disable-setuid-sandbox`, and `--disable-dev-shm-usage`.
- **Concurrency**: Set `--concurrency=1` on 2-vCPU machines to avoid browser OOM crashes.
- **Render Expectations**: 1080x1920 software rasterization takes ~1.5s to 2.5s per frame. Run long renders in the background with `notify_on_complete=true`.
- **Fast Preview Strategy**: When testing animations or layouts, render single still frames (`npx remotion still --frame=N`) or short 2-3 second scene slices (`--frames=X-Y`) before initiating full episode renders.
