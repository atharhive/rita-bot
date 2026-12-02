---
name: dark-keynote-video
description: "Dark Tech Keynote reels: Apple/Vercel UI, no music."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [Video, MotionGraphics, Keynote, Glassmorphism, Explainer, Tech, AppleDesign]
    related_skills: [papercut-video, bang-motion, lemo-opuscar, manim-video]
---

# Dark Tech Keynote Explainer Production Pipeline

## When to use
Use when producing high-retention vertical technical explainer reels (TikTok, Instagram Reels, YouTube Shorts) breaking down modern developer tools, design systems, UI frameworks, and AI workflows that demand an Apple Keynote, Linear, or Vercel product reveal aesthetic rather than papercraft.

## Core Rules & Production Constraints
- **Zero Background Music**: Never use musical beds or background soundtracks. Build audio solely with high-clarity voiceovers and crisp, procedural Foley sound effects (mechanical key clicks, sub-bass card slides, tactile snaps, stamp thuds).
- **Dual-Voice Narrative Hook**: Open with an urgent developer/user pain point voiced by an authentic, natural voice (Will / `bIHbv24MWmeRgasZH58o` or Charlie / `IKne3meq5aSn9XLyUdCD`), followed by Claude MC (Liam / `TX3LPaxmHKxFdv7VOQHJ`) delivering the technical solution and architecture.
- **Natural Developer Voice (No Shrill Pitch Shifts)**: Never pitch-shift voices up artificially (it sounds annoying and shrill). For developer hook lines, use an authentic, relaxed young developer voice like Will (`bIHbv24MWmeRgasZH58o`), Charlie (`IKne3meq5aSn9XLyUdCD`), or Liam (`TX3LPaxmHKxFdv7VOQHJ`) at 1.0x native pitch and casual cadence.
- **Dark Tech Keynote Aesthetic**:
  - Deep obsidian stage (`#060709`) with radial ambient lighting.
  - 48px hairline grid with 4th-line major accents (3% to 6% white opacity).
  - 3-step raised frosted glass cards with 1px specular borders, subtle reflections, and soft ambient glows.
  - Snap-grid color-coded feature tiles (e.g. Cyan `#38BDF8`, Mint `#10B981`, Amber `#F59E0B`, Purple `#A855F7`).
  - Bottom-center UI toast subtitles featuring a glowing active-speaker status indicator dot.
- **Mandatory Style Preview Verification**: Whenever proposing a new visual style, layout overhaul, or major aesthetic pivot, always render and deliver a 2–5 second preview video slice of the opening hook with muxed audio first. Wait for explicit user confirmation before committing to full multi-minute batch renders.
- **Avoid Uncanny Primitive Characters**: Never build characters out of untextured 3D geometric primitives (plain cones, spheres, cylinders) for human subjects. When the script calls for tech explainers, prefer high-end motion graphics with real interface snapshots, card slide animations, and storyboard flow over awkward procedural avatars.
- **Telegram Delivery Optimization (<15–20 MB)**: Large master renders (>30–40 MB) frequently time out or fail delivery on Telegram ('Couldn't deliver the video attachment'). Always transcode a lightweight delivery MP4 using `ffmpeg -i master.mp4 -c:v libx264 -crf 26 -preset fast -pix_fmt yuv420p -c:a aac -b:a 128k output_telegram.mp4` to keep the file under 15 MB while preserving 1080p visual sharpness.
- **External Links in Copy**: In video descriptions, pinned comments, and auto-DM copy, always link to the primary external product or open-source tool being showcased (e.g. `github.com/anomalyco/rune`, `openrouter.ai/ori`), not the personal playbook repository, unless explicitly asked.

## Step-by-Step Production Workflow

```
1. SCRIPT & DUAL VO -> 2. ASSET SNAPS (HTML->PNG) -> 3. FOLEY SFX -> 4. DARK KEYNOTE CANVAS -> 5. 3-5S PREVIEW -> 6. FULL MUX
```

### 1. Dual-Voice Narration & Script Structure
- **Scene 1 (0:00 - 0:08)**: The Problem Hook (Developer voice, red/cyan alert pill, relatable frustration).
- **Scene 2 (0:08 - 0:16)**: Feature 01 (Apple Look / HIG Guidelines).
- **Scene 3 (0:16 - 0:24)**: Feature 02 (Better Interface / Spacing & Typography).
- **Scene 4 (0:24 - 0:32)**: Feature 03 (Apple Design / Spring Physics Motion).
- **Scene 5 (0:32 - 0:40)**: Feature 04 (Superfuture Design Review / Senior Critique).
- **Scene 6 (0:40 - 0:46)**: Clear Keyword CTA ("Comment [TRIGGER] and check pinned comments for links").

Generate speech via ElevenLabs (`eleven_flash_v2_5`) at 48kHz mono. Boost speech audio +3dB to +5dB and normalize to EBU R128 (`-14 LUFS`, ceiling `-1.0 dBTP`).

### 2. Procedural Foley Sound Design
Synthesize custom SFX using pure FFmpeg lavfi filters (zero external audio dependencies):
- **Mechanical Tap (Key/Button Pop)**: `sine=f=1800:d=0.03,afade=t=out:st=0.01:d=0.02,volume=0.7`
- **Sub-Bass Whoosh (Card Slide)**: `anoisesrc=d=0.25:c=brown:r=48000,lowpass=f=240,afade=t=in:st=0:d=0.04,afade=t=out:st=0.15:d=0.1,volume=0.9`

### 3. Fast Hook Sample Generation & Validation
Render a 3.5-second preview video of Scene 1 using headless Chromium and mux with the hook voiceover:
```bash
ffmpeg -v error -y \
  -framerate 24 \
  -i /tmp/dark_keynote_preview_frames/frame_%04d.jpg \
  -i /path/to/preview_master.wav \
  -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest \
  out/dark_keynote_style_preview.mp4
```
Validate the sample visually with `vision_analyze` to check typography, alignment, and visual hierarchy before delivering.
