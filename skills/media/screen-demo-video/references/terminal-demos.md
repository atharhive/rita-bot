# Terminal demos: PTY capture and playback render

For CLI products there is no window to grab. Capture the real session in a pseudo-terminal
with timings, then render video frames from that capture. The output is a recording of a
real run, not a redraw of invented output.

## 1. Recorder

```python
import json, os, pty, select, time
from pathlib import Path

STEPS = [
    ("cd /repo && PS1='@@P@@ ' && clear", None),
    ("python -m app claims", None),
    ("python -m app ask 'question' --budget 0.25 --live", 240),
    ("python scripts/verify.py runs/demo.json", 30),
]

def record(out: Path) -> None:
    env = dict(os.environ, TERM="xterm-256color", PYTHONUNBUFFERED="1", COLUMNS="104", LINES="40")
    pid, fd = pty.fork()
    if pid == 0:
        os.execvpe("bash", ["bash", "--norc", "--noprofile", "-i"], env)

    start, chunks, seen = time.time(), [], ""

    def pump(marker: str, limit: float) -> None:
        nonlocal seen
        want = seen.count(marker) + 1
        end = time.time() + limit
        while time.time() < end:
            r, _, _ = select.select([fd], [], [], 0.25)
            if not r:
                if seen.count(marker) >= want:
                    return          # prompt seen AND output quiet
                continue
            data = os.read(fd, 65536)
            if not data:
                return
            text = data.decode("utf-8", "replace")
            chunks.append({"t": round(time.time() - start, 3), "d": text})
            seen += text

    pump("@@P@@", 6)
    for cmd, limit in STEPS[1:]:
        os.write(fd, (cmd + "\n").encode())
        pump("@@P@@", limit or 30)
        time.sleep(0.3)
    os.write(fd, b"exit\n")
    time.sleep(1.0)
    out.write_text("\n".join(json.dumps(c) for c in chunks))
```

Why the prompt counter: any marker you also print on the command line (`; echo DONE`)
matches its own echo and the waiter returns instantly. A `PS1` marker only appears when
the shell is actually ready, and requiring 250ms of silence after it stops the next
command being sent while output is still arriving.

## 2. Playback

- Split the session into scenes by known command boundaries, then map each real span onto
  its narration duration: `scale = (audio_duration - 0.6) / (t1 - t0)`.
- Sample frames on a fixed grid (`t0 + i/(n-1) * span`, ~0.2s of video each). Sampling per
  captured chunk makes several lines appear in one frame and reads as a jump cut.
- Screen buffer = everything printed up to the sampled time. Never reset on prompt lines;
  only an explicit `clear` should reset, and that happens once at the start.
- Soft-wrap: `while len(row) > COLS: emit(row[:COLS]); row = row[COLS:]`. The PTY passes a
  long line through untouched because wrapping is the terminal's job, not the shell's.
- Anchoring: for a long document scene, find the first row containing a stable heading and
  render `rows[hit: hit + VISIBLE]` for the whole scene.

## 3. Encoding a scene

Build a concat list of `file`/`duration` pairs from the frames, then:

```bash
ffmpeg -y -f concat -safe 0 -i list.txt \
  -vf "fps=30,scale=1280:720,format=yuv420p,fade=t=in:st=0:d=0.25,fade=t=out:st=<len-0.3>:d=0.3" \
  -t <scene_len> -c:v libx264 -crf 20 -preset veryfast silent.mp4

ffmpeg -y -i silent.mp4 -i narration.mp3 -map 0:v -map 1:a \
  -c:v copy -c:a aac -b:a 192k \
  -af "adelay=250|250,apad=pad_dur=<len-0.25>" -t <scene_len> scene.mp4
```

Then concat the scenes, re-encode once with `loudnorm=I=-14:TP=-1.5:LRA=11` and
`+faststart`, and confirm `mean_volume` around -15 dB and `max_volume` under -1 dB.

## 4. Banner GIF

Pick three moments that carry the argument (the decision, the verification pass, the
tamper catch), about 5s + 4s + 4s. Bake a title band so it reads as a banner:

```bash
ffmpeg -y -f concat -safe 0 -i clips.txt -vf "fps=11,scale=900:-1:flags=lanczos,\
crop=900:440:0:90,pad=900:530:0:90:color=0x0b0d12,\
drawtext=text='Product':fontfile=/path/DejaVuSans-Bold.ttf:fontsize=40:fontcolor=0xe6e9ef:x=38:y=16,\
drawtext=text='one line tagline':fontfile=/path/DejaVuSans.ttf:fontsize=19:fontcolor=0x7cc4ff:x=40:y=60,\
split[s0][s1];[s0]palettegen=max_colors=128[p];[s1][p]paletteuse=dither=bayer" banner.gif
```

Target under 600 KB at 900px wide, 10-12 fps. A terminal GIF without a title band gets
read as another code block in a README.

## 5. Pre-ship checks

- `ffprobe` duration and size; audio levels via `volumedetect`.
- Extract a frame at every scene boundary and at each key claim; read them back with a
  vision pass.
- Re-record rather than patch if the capture lost a command; the paid run in it is
  cheap compared with a video that lies about what happened.
