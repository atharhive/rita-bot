---
name: tech-motion-explainer
description: "Tech motion graphics reels: UI snaps, Foley, no music."
version: 1.2.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [Video, MotionGraphics, Storyboard, Puppeteer, Explainer, Tech, Remotion]
    related_skills: [papercut-video, bang-motion, lemo-opuscar, manim-video]
---

# Tech Motion Graphics Explainer Production Pipeline

## When to use
Use when producing high-retention vertical technical explainer reels (TikTok, Instagram Reels, YouTube Shorts) breaking down developer tools, open-source repositories, architectural trade-offs, and software benchmarks. Combines dark-mode motion graphics, real UI snapshots, dual-voice dialogue, procedural sound design, and rapid preview validation.

## Core Rules & Production Constraints
- **Zero Background Music**: Never use musical beds or background soundtracks. Build audio solely with high-clarity voiceovers and crisp, procedural Foley sound effects (mechanical key clicks, sub-bass card slides, tactile snaps, stamp thuds).
- **Dual-Voice Narrative Hook**: Open with an urgent developer/user pain point ("Hey Claude, I am so tired of shipping heavy Electron apps that eat 2 GB of RAM") voiced by an authentic, natural voice (Will / `bIHbv24MWmeRgasZH58o` or Charlie / `IKne3meq5aSn9XLyUdCD`), followed by Claude MC (Liam / `TX3LPaxmHKxFdv7VOQHJ`) delivering the technical solution and architecture.
- **Natural Developer Voice (No Shrill Pitch Shifts)**: Never pitch-shift voices up artificially (it sounds annoying and shrill). For developer hook lines, use an authentic, relaxed young developer voice like Will (`bIHbv24MWmeRgasZH58o`), Charlie (`IKne3meq5aSn9XLyUdCD`), or Liam (`TX3LPaxmHKxFdv7VOQHJ`) at 1.0x native pitch and casual cadence.
- **Real Snaps & High-Impact Benchmarks**: Do not rely on generic stock graphics. Capture or synthesize exact, authentic dark-mode UI cards representing:
  - Real GitHub repository header with live star counts, forks, and organization path.
  - Symmetrical side-by-side benchmark comparison cards (e.g. Legacy Stack in salmon-red with strikethrough vs Next Gen in neon green with proportional progress bars).
  - Code snippets highlighting clean, idiomatic implementation (Rust/TypeScript/Python).
- **Avoid Uncanny Primitive Characters**: Never build characters out of untextured 3D geometric primitives (plain cones, spheres, cylinders) for human subjects. When the script calls for tech explainers, prefer high-end motion graphics with real interface snapshots, card slide animations, and storyboard flow over awkward procedural avatars.
- **Mandatory Style Preview Verification**: Whenever proposing a new visual style, layout overhaul, or major aesthetic pivot, always render and deliver a 2–5 second preview video slice of the opening hook with muxed audio first. Wait for explicit user confirmation before committing to full multi-minute batch renders.
- **Papercraft Draw Animation Default**: If the user asks for character animation or tactile story-driven explainers, default immediately to the proven tactile Remotion papercraft stop-motion pipeline (`papercut-video`). Never substitute vector-cel canvas drawings or primitive 3D meshes without explicit instruction.
- **Dark Tech Keynote Alternative**: When covering modern software tools, design systems, or AI capabilities that require an Apple/Linear/Vercel keynote aesthetic rather than papercraft, use the Dark Tech Keynote style (`lemo-opuscar/styles/dark-keynote`): deep obsidian stage (`#060709`), 48px hairline grid with 4th-line accents, 3-step raised frosted glass cards with 1px specular borders, snap-grid color-coded feature tiles, and bottom-center UI toast subtitles with an active glowing status dot.
- **Strict Character Labeling**: Never attach name badges, tags, or pills like "CLAUDE MC" or "DEVELOPER" directly onto character puppets unless explicitly requested. Keep the characters clean and place them on the right (`x: 900–920`) so lower-middle captions on the left have dedicated negative space.
- **Telegram Delivery Optimization (<15–20 MB)**: Large master renders (>30–40 MB) frequently time out or fail delivery on Telegram ('Couldn't deliver the video attachment'). Always transcode a lightweight delivery MP4 using `ffmpeg -i master.mp4 -c:v libx264 -crf 26 -preset fast -pix_fmt yuv420p -c:a aac -b:a 128k output_telegram.mp4` to keep the file under 15 MB while preserving 1080p visual sharpness.
- **External Links in Copy**: In video descriptions, pinned comments, and auto-DM copy, always link to the primary external product or open-source tool being showcased (e.g. `github.com/anomalyco/rune`, `openrouter.ai/ori`), not the personal playbook repository, unless explicitly asked.
- **Rendering Engine Trade-offs (raea vs ManimGX vs Remotion)**:
  - `raea` (Rust/Bevy/wgpu) and `ManimGX` (Python/Rust/wgpu) achieve 30-90x real-time speed on Apple Silicon or discrete GPUs, but fall back to software Vulkan (`lavapipe`/`llvmpipe`) on headless CPU VPS instances (rendering ~15s per second of video).
  - Remotion remains the most reliable engine for complex layered papercraft, SVG filter deckle edges, and headless cloud CPU rendering.
  - `ManimGX` excels as a modular asset generator: use it to generate mathematically precise 3D trajectories, rotating wireframe objects, and vector fields, then composite the resulting MP4/PNG into the Remotion papercraft canvas.
  - On cloud providers like Vultr, GPU instances (e.g. NVIDIA A16 at ~$0.47/hr) bill continuously while stopped; destroy instances when render batches finish to preserve credits.

## Step-by-Step Production Workflow

```
1. SCRIPT & DUAL VO -> 2. ASSET SNAPS (HTML->PNG) -> 3. FOLEY SFX -> 4. CANVAS/REMOTION STAGE -> 5. 3S PREVIEW -> 6. FULL MUX
```

### 1. Dual-Voice Narration & Script Structure
- **Scene 1 (0:00 - 0:06)**: The Problem Hook (Developer voice, red alert pill, urgent frustration).
- **Scene 2 (0:06 - 0:15)**: The Breakthrough (Claude MC introduces the tool, GitHub repo snap).
- **Scene 3 (0:15 - 0:24)**: The Technical Proof (Side-by-side architecture & benchmark metric cards).
- **Scene 4 (0:24 - 0:33)**: The Superpower (Agent-first, headless execution, or key feature depth).
- **Scene 5 (0:33 - 0:38)**: Clear Keyword CTA ("Comment [TRIGGER] and check pinned comments for links").

Generate speech via ElevenLabs (`eleven_flash_v2_5`) at 48kHz mono. Boost speech audio +3dB to +5dB and normalize to EBU R128 (`-14 LUFS`, ceiling `-1.0 dBTP`).

### 2. High-Fidelity UI Snaps (HTML/CSS to Image)
When live external websites return 504 gateway timeouts or bot blocks, generate clean HTML/CSS templates mirroring GitHub Primer dark mode (`#0d1117`) and render with headless Puppeteer/Chromium at `deviceScaleFactor: 2`:
```javascript
import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({
  executablePath: '~/.hermes/tools/chromium-1208/chrome-linux64/chrome',
  args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage']
});
const page = await browser.newPage();
await page.setViewport({ width: 1200, height: 760, deviceScaleFactor: 2 });
await page.goto('file://' + cardHtmlPath);
await page.screenshot({ path: outPngPath });
await browser.close();
```

### 3. Procedural Foley Sound Design
Synthesize custom SFX using pure FFmpeg lavfi filters (zero external audio dependencies):
- **Mechanical Click (Button/Tag Pop)**: `sine=f=1200:d=0.04,afade=t=out:st=0.01:d=0.03,volume=0.8`
- **Sub-Bass Whoosh (Card Slide)**: `anoisesrc=d=0.25:c=brown:r=48000,lowpass=f=280,afade=t=in:st=0:d=0.05,afade=t=out:st=0.15:d=0.1,volume=0.9`
- **Tactile Snap**: `anoisesrc=d=0.1:c=pink:r=48000,bandpass=f=3200:w=1600,afade=t=out:st=0.01:d=0.09,volume=0.7`

### 4. Fast Hook Sample Generation & Validation
Render a 3.5-second preview video of Scene 1 (84 frames at 24fps) using headless Chromium and mux with the hook voiceover:
```bash
ffmpeg -v error -y \
  -framerate 24 \
  -i /tmp/hook_frames/frame_%04d.jpg \
  -i /path/to/hook_sample.wav \
  -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest \
  out/hook_preview.mp4
```
Validate the sample visually with `vision_analyze` to check typography, alignment, and visual hierarchy before delivering.
