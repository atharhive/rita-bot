#!/usr/bin/env python3
"""Fit a voiceover to an existing cut and mux it in.

Each segment gets its own TTS clip, synthesized at an increasing rate until it
fits the gap between its start and the next start. Clips are placed with adelay
and mixed, then loudness-normalised and muxed over a copy of the video.

Edit VIDEO, VOICE and SEGMENTS below, or pass a plan.json with
[{start, end, text}]. Edge TTS must be installed (`pip install edge-tts`).
"""
import json
import os
import subprocess
import sys

VOICE = "en-US-BrianMultilingualNeural"
VIDEO = "input.mp4"
OUT = "output-vo.mp4"
EDGE = "edge-tts"  # absolute path if it lives in another venv
PAD_START, PAD_END = 0.0, 0.0  # freeze-frame padding, seconds
WORK = "voice_work"

SEGMENTS = [
    # (start_seconds, end_seconds, text)
    (0.6, 5.8, "Your product: one sentence that survives being read aloud."),
]


def duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]
    )
    return float(out)


def synth(text, rate, path):
    subprocess.run(
        [EDGE, "--voice", VOICE, "--rate", f"{rate:+d}%", "--text", text, "--write-media", path],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return duration(path)


def main():
    global VIDEO, OUT, SEGMENTS
    if len(sys.argv) > 1 and sys.argv[1].endswith(".json"):
        plan = json.load(open(sys.argv[1]))
        SEGMENTS = [(item["start"], item["end"], item["text"]) for item in plan]
    if len(sys.argv) > 2:
        VIDEO = sys.argv[2]
    if len(sys.argv) > 3:
        OUT = sys.argv[3]
    os.makedirs(WORK, exist_ok=True)

    clips = []
    for index, (start, end, text) in enumerate(SEGMENTS):
        window = end - start
        path = os.path.join(WORK, f"seg{index:02d}.mp3")
        rate = 0
        seconds = synth(text, rate, path)
        tries = 0
        # Raise the rate proportionally until the clip fits the window.
        while seconds > window and tries < 6:
            rate += max(4, int((seconds / window - 1) * 100) + 2)
            seconds = synth(text, rate, path)
            tries += 1
        clips.append({"index": index, "start": start, "window": round(window, 2),
                      "seconds": round(seconds, 2), "rate": rate, "path": path})
        print(f"seg{index:02d} start={start:6.1f} window={window:5.1f}s audio={seconds:5.1f}s rate={rate:+d}%")

    json.dump(clips, open(os.path.join(WORK, "plan.json"), "w"), indent=1)

    inputs, filters = [], []
    for clip in clips:
        inputs += ["-i", clip["path"]]
        delay = int(clip["start"] * 1000)
        filters.append(f"[{clip['index']}:a]aresample=48000,adelay={delay}|{delay}[a{clip['index']}]")
    mixed = "".join(f"[a{c['index']}]" for c in clips) + (
        f"amix=inputs={len(clips)}:normalize=0:dropout_transition=0[mix]")
    total = duration(VIDEO) + PAD_START + PAD_END
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", *inputs,
         "-filter_complex", ";".join(filters) + ";" + mixed,
         "-map", "[mix]", "-t", f"{total:.2f}", "-c:a", "pcm_s16le",
         os.path.join(WORK, "narration.wav")],
        check=True,
    )

    pad = f"tpad=start_duration={PAD_START}:start_mode=clone:stop_duration={PAD_END}:stop_mode=clone"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", VIDEO,
         "-i", os.path.join(WORK, "narration.wav"),
         "-filter_complex", f"[0:v]{pad}[v]", "-map", "[v]", "-map", "1:a",
         "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-shortest", OUT],
        check=True,
    )
    print("built", OUT, round(duration(OUT), 2))


if __name__ == "__main__":
    main()
