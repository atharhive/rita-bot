---
name: video-fetch-and-audio-edit
description: "Download video from a URL; strip or edit its audio."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [Video, Audio, yt-dlp, ffmpeg, Download]
prerequisites:
  commands: [yt-dlp, ffmpeg, ffprobe]
---

# Video fetch and audio edit

Fetch a video from any page URL and produce variants of it (silent, muted, audio-only, trimmed). The fetch is mechanical; the part that gets wrong is acting on "remove the music" without knowing what is actually in the audio track.

## When to Use

- The user hands over a video link and wants the file back.
- The user wants a variant: no music, no audio, audio only, a clip, or a different size.
- A download tool must be chosen for a non-YouTube player (HLS page, kinescope, Vimeo embed, custom player).

Skip it for YouTube transcript or summary work, which belongs to `youtube-content`.

## 1. Enumerate formats

```bash
yt-dlp -F "<URL>"
```

HLS-backed players (kinescope.io, Vimeo embeds, custom players with a `master.m3u8`) resolve through yt-dlp's generic extractor: it warns about falling back, then lists one **video-only** rendition per quality plus a separate **audio-only** one. Video-only plus audio-only means audio must be merged, so `-f best` alone silently yields a file with no sound.

## 2. Download and merge

```bash
yt-dlp -f "bestvideo+bestaudio/best" --merge-output-format mp4 -o "clip.%(ext)s" "<URL>"
```

Progress output is long and per-fragment; tail it rather than reading it whole.

## 3. Verify before delivering

```bash
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height \
  -show_entries format=duration,size -of default=noprint_wrappers=1 clip.mp4
```

Check that both a video and an audio stream exist, the duration is plausible, and the size is non-trivial. A merge that lost the audio stream still exits 0.

Deliver with `MEDIA:/absolute/path`. Telegram video uploads cap near 50 MB; above that re-encode with `-c:v libx264 -crf 23 -preset veryfast` or send as a document.

## 4. "Give it to me without the music" — inspect the audio first

Never mute on assumption. The track is one of three things, and only the first two are safe to act on:

| Audio content | Correct action |
|---|---|
| Music only, no voice | Strip audio entirely: `ffmpeg -c:v copy -an -movflags +faststart out.mp4` |
| Voice/narration over music | Source separation (`demucs --two-stems=vocals`), keep the vocal stem, remux |
| Voice only | Do not mute; muting destroys the content, so confirm with the user |

Probe order, cheapest first:

```bash
ffmpeg -i in.mp4 -af volumedetect -f null -          # mean/max level
ffmpeg -i in.mp4 -af "silencedetect=noise=-30dB:d=0.3" -f null -
```

No silence events across a 30 s+ clip means continuous program material, which reads as music rather than narration. For real measurements run `scripts/audio_probe.py <file>`: mid/side level, channel correlation, per-100 ms energy, percentage below -45 dB, and, with `--speech`, a faster-whisper verdict.

How to read the numbers:

- Music mix: channel correlation roughly 0.6-0.8, under ~1% of frames below -45 dB, mid/side gap of a few dB.
- Narration or podcast: visible multi-hundred-ms gaps, many frames near silence, correlation often near 1.0.
- faster-whisper on music hallucinates one short word ("You", "Thank you") with `no_speech_prob` above ~0.7 and language probability near 0.4. Judge those probabilities, not the text; language probability under ~0.6 plus a single two-second segment means no speech.

Strip without touching pixels:

```bash
ffmpeg -y -i in.mp4 -c:v copy -an -movflags +faststart out.mp4
ffprobe -v error -show_entries stream=codec_type -of csv out.mp4   # audio stream must be gone
```

When delivering, state what the audio actually contained ("music with no voiceover, so the track is gone") instead of presenting the silent file as a guess at what was meant.

## Pitfalls

- `python3` on PATH is often a project venv, while `pip` belongs to the Hermes tool interpreter. When a package installs but will not import, read the site-packages path from `pip -V` and call that interpreter directly.
- faster-whisper's built-in file decode can fail on newer PyAV with `open() got an unexpected keyword argument 'metadata_errors'`. Decode with ffmpeg to raw f32 and pass a numpy array to `transcribe()`; this bypasses PyAV and costs nothing.
- ffmpeg cannot pick a muxer for unusual extensions such as `.f32`. Pass the format explicitly, e.g. `-f f32le`.
- The terminal tool `cd`s into `workdir` before running the command, so a command that both creates and uses a new directory fails at exit 126 with "No such file or directory". Create the directory in its own call first, or run from an existing `workdir`.

## Files

- `scripts/audio_probe.py` — loudness, silence, stereo-correlation and optional speech-verdict report for a media file.
