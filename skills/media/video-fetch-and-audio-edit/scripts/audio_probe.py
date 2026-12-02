#!/usr/bin/env python3
"""Report whether a media file's audio looks like music, narration, or voice-over-music.

Usage:
    <python-with-numpy> audio_probe.py FILE [--speech]

Prints: duration, mean/peak/mid/side level, per-100ms energy stats, channel
correlation, longest gap, and with --speech a faster-whisper verdict.
Run with the interpreter whose site-packages has numpy (see `pip -V`); `python3`
on PATH may be an unrelated venv.
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

SR = 48000


def decode(path, channels=2):
    fd, tmp = tempfile.mkstemp(suffix=".raw")
    os.close(fd)
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", path,
           "-vn", "-ac", str(channels), "-ar", str(SR), "-f", "f32le", tmp]
    subprocess.run(cmd, check=True)
    data = np.fromfile(tmp, dtype=np.float32)
    os.remove(tmp)
    return data.reshape(-1, channels)


def db(x):
    return 20 * np.log10(float(np.sqrt(np.mean(x ** 2))) + 1e-12)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 1
    want_speech = "--speech" in sys.argv
    path = args[0]

    a = decode(path)
    left, right = a[:, 0], a[:, 1]
    mid, side = (left + right) / 2, (left - right) / 2
    out = {
        "duration_s": round(len(a) / SR, 2),
        "mean_dbfs": round(db(mid), 1),
        "peak_dbfs": round(float(20 * np.log10(np.abs(a).max() + 1e-12)), 1),
        "mid_dbfs": round(db(mid), 1),
        "side_dbfs": round(db(side), 1),
        "channel_correlation": round(float(np.corrcoef(left, right)[0, 1]), 3),
    }

    win = SR // 10
    frames = np.array([np.sqrt(np.mean(mid[i:i + win] ** 2))
                       for i in range(0, len(mid) - win, win)])
    fdb = 20 * np.log10(frames + 1e-12)
    out["frames"] = int(len(fdb))
    out["frames_below_-45db_pct"] = round(100 * float((fdb < -45).mean()), 1)
    out["frames_below_-35db_pct"] = round(100 * float((fdb < -35).mean()), 1)
    out["energy_range_db"] = [round(float(fdb.min()), 1), round(float(fdb.max()), 1)]

    longest = run = 0
    for q in fdb < -35:
        run = run + 1 if q else 0
        longest = max(longest, run)
    out["longest_gap_s"] = round(longest / 10, 2)

    if want_speech:
        try:
            from faster_whisper import WhisperModel
            model = WhisperModel("small", device="cpu", compute_type="int8")
            segs, info = model.transcribe(mid.astype(np.float32), beam_size=5,
                                         vad_filter=False,
                                         condition_on_previous_text=False)
            segs = list(segs)
            out["speech"] = {
                "language_probability": round(float(info.language_probability), 2),
                "segments": len(segs),
                "max_no_speech_prob": round(max([s.no_speech_prob for s in segs], default=1.0), 2),
                "text": " ".join(s.text.strip() for s in segs)[:200],
            }
        except Exception as exc:  # noqa: BLE001 - probe degrades, never fails
            out["speech"] = {"error": str(exc)[:160]}

    likely_music = (out["channel_correlation"] > 0.5
                    and out["frames_below_-45db_pct"] < 5
                    and out["longest_gap_s"] < 0.5)
    if "language_probability" in out.get("speech", {}):
        likely_music = likely_music and out["speech"]["language_probability"] < 0.6
    out["verdict"] = "music-only" if likely_music else "check manually"

    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
