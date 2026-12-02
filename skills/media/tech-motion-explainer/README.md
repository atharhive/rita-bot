# tech-motion-explainer

Production pipeline for short tech motion-graphics explainers: dual-voice narration, HTML/CSS UI snaps instead of screen recordings, procedurally generated Foley, and a render path that works headless.

## When to use

- A 30-90 second product or concept reel that has to look designed.
- A launch clip where real UI is either unavailable or too messy to film.

## What's inside

`SKILL.md` covers scripting and narration, the UI-snap workflow, Foley design, fast hook sampling, and rendering constraints. No music by design; the soundtrack is narration plus generated hits.

## Install

```bash
./install.sh --skill tech-motion-explainer
```

## Requirements

- `ffmpeg`, a headless browser for HTML-to-image snaps, and a TTS voice.
