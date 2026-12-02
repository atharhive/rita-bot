# screen-demo-video

Films a real application, headlessly, and cuts it into a narrated demo: drive the app over CDP instead of recording pixels with a shaky cursor, record per task, edit honestly, and hand over the title, description, thumbnail and chapters with the file.

## When to use

- A launch or judged demo of an app that actually runs.
- Terminal demos, browser demos, WebGL apps, or a stills-and-pan cut when there is no recorder.
- When a demo video has to be verifiable: the link opens, the repo agrees, the timings are real.

## What's inside

- `SKILL.md` — film-level structure, headless launch flags, the CDP-over-pixels approach, per-task recording, honest edits, packaging, and post-publish verification.
- `scripts/cdp.mjs` — dependency-free CDP driver (Node, global WebSocket).
- `scripts/voiceover.py` — fits TTS clips into fixed windows, mixes and muxes them over the cut.
- `references/ffmpeg-edit-recipes.md`, `references/terminal-demos.md`, `references/headless-webgl-capture.md`, `references/voiceover-direction.md`.
- `.env.example` — optional `ELEVENLABS_API_KEY`; the default voice path uses `edge-tts`.

## Usage

```bash
node scripts/cdp.mjs --port 9222 --match "your-app"
python3 scripts/voiceover.py plan.json input.mp4 output-vo.mp4
```

## Install

```bash
./install.sh --skill screen-demo-video
```

## Requirements

- Node 18+, `ffmpeg`/`ffprobe`, `pip install edge-tts`.
