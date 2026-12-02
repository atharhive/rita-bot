# video-fetch-and-audio-edit

Downloads a video from a URL and does surgery on its audio: enumerate the real formats first, merge video and audio streams, verify the result before delivering, and inspect the audio track before promising a version without music.

## When to use

- Fetching a source clip that has to be re-cut or re-narrated.
- Someone asks for the same video "without the background music".

## What's inside

- `SKILL.md` — format enumeration, download and merge, verification, and the audio-inspection step that reveals whether a music-free version is even possible.
- `scripts/audio_probe.py` — reports stream layout, loudness and a music/speech heuristic before you commit to an edit.

## Usage

```bash
python3 scripts/audio_probe.py input.mp4
```

## Install

```bash
./install.sh --skill video-fetch-and-audio-edit
```

## Requirements

- `yt-dlp` and `ffmpeg`/`ffprobe`, `python3`.
