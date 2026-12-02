# papercut-video

A production pipeline for tactile, stop-motion-style "papercut" explainer reels: spoken spine first, scene design with real depth and camera moves, then a render path that runs on a headless Linux box.

## When to use

- An explainer that should feel handmade rather than motion-graphic.
- A short reel where texture and physicality carry the concept.

## What's inside

`SKILL.md` covers audio production, scene layout and camera rules, lighting and paper texture, and headless rendering constraints.

## Install

```bash
./install.sh --skill papercut-video
```

## Requirements

- `ffmpeg`, a headless browser or renderer, and a TTS voice.
