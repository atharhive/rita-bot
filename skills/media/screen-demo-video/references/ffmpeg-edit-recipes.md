# ffmpeg recipes for demo cuts

All commands assume a 1440x900 Xvfb capture cut down to 1280x800, 20 fps, H.264.

## One-frame state check

```bash
ffmpeg -loglevel error -f x11grab -video_size 1440x900 -i :99 -frames:v 1 -y shot.png
```

Crop a panel for a closer look instead of re-grabbing:

```python
from PIL import Image
Image.open("shot.png").crop((40, 80, 420, 900)).resize((760, 1640)).save("panel.png")
```

Readers that accept images can then quote the panel verbatim; cheaper and more reliable than a full-screen read.

## Per-segment encode with trim, speed and caption

```bash
ffmpeg -y -loglevel error -i take-a.mp4 -vf \
  "trim=9:165.6,setpts=(PTS-STARTPTS)/18,scale=1280:800,fps=20,\
   drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:fontsize=22:\
   fontcolor=white:box=1:boxcolor=0x0b1220cc:boxborderw=10:x=24:y=h-56:\
   text='18x  ·  context assembled, one hunk proposed'" \
  -an -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p seg03.mp4
```

Rules of thumb:

- `trim=start:end` then `setpts=(PTS-STARTPTS)/N` for N-times speed. Speed factors on screen must match the factor used here.
- Keep instruction, diff and acceptance at 1x; speed only the waiting.
- One caption per segment, bottom-left, semi-transparent box so it never fights the app's own status bar.
- `-an` on every segment; audio is added once at the end.

## Burned captions: ASS instead of drawtext

`drawtext` cannot wrap, and one hand-written string per segment cannot re-time when the
voice changes. Generate an ASS file from the same structure that drives the cut, so the
captions move whenever the audio does.

```python
def ass_time(t):
    h, m, s = int(t // 3600), int((t % 3600) // 60), t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

STYLE = ("Style: Cap,DejaVu Sans,24,&H00F6F8FA,&H00FFFFFF,&H00000000,&H8C000000,"
         "0,0,0,0,100,100,0.2,0,3,1.2,0,2,70,70,30,1")
```

Field order in that style line ends with `...,BorderStyle,Outline,Shadow,Alignment,
MarginL,MarginR,MarginV,Encoding`. `BorderStyle=3` draws an opaque plate from
`BackColour`; `&H8C000000` is roughly 55% black, which reads over both a dark UI and a
white page. `MarginV=30` keeps the plate clear of the app's own footer line. 24-26 px at
720p is the working range; larger starts covering the panel the film is showing.

```bash
ffmpeg -y -i cut.mp4 \
  -vf "subtitles=captions.ass:fontsdir=/usr/share/fonts/truetype/dejavu" \
  -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a copy out.mp4
```

Rules:

- Wrap in Python at about 56 characters, two lines maximum. Three-line captions cover the
  metrics the narration is describing.
- Time each caption from its own shot span, `[start, start + dur - 0.2]`, where `dur` came
  from the voice clip. Never hand-write times: a re-cut with a different voice must
  re-time itself for free.
- **Dialogue fields are comma separated and Text is last.** Parse with
  `line.split(",", 9)[9]`. A plain `split(",")` truncates at the first comma inside the
  caption, so a healthy file prints as "clause by clause" and you go hunting a bug that
  does not exist.
- QA the captions on a strip, not the frame: crop `(0, h-180, w, h)` and read that. The
  full 1280x720 frame loses the type when it is downscaled for a vision pass.

## Title and end cards

Render a PNG with PIL (dark background, one accent bar, two type sizes), then loop it:

```python
img = Image.new("RGB", (1280, 800), (11, 18, 32))
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 10, 800], fill=(34, 211, 238))
d.text((80, 300), "Title", font=ImageFont.truetype(FONT_BOLD, 64), fill=(235, 245, 255))
```

```bash
ffmpeg -y -loglevel error -loop 1 -i card.png -t 3 -vf "scale=1280:800,fps=20" \
  -an -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p s01.mp4
```

## Concat

```bash
printf "file '%s'\n" seg*.mp4 > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy demo.mp4
```

Concat with `-c copy` only works when every segment shares codec, size, fps and pixel format. Encode all segments in one run with the same flags.

## Loudness and mux

```bash
ffmpeg -y -i demo-vo.mp4 -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11" \
  -c:a aac -b:a 192k demo-vo-norm.mp4
```

Target -16 LUFS integrated, -1.5 dBTP. Verify without listening:

```bash
ffmpeg -hide_banner -i demo-vo-norm.mp4 -map 0:a -af volumedetect -f null - 2>&1 \
  | grep -E "mean_volume|max_volume"
```

`max_volume` above -1 dB means clipping; re-run loudnorm with a lower TP.

## QA the cut before shipping

Sample frames at segment boundaries and read them:

```bash
for t in 2 8 35 70 120 160 190 210 231; do
  ffmpeg -loglevel error -ss $t -i demo.mp4 -frames:v 1 -y f$t.png
done
```

Check three things per frame: the caption matches the phase, the panel/terminal text is legible at 1280 wide, and no modal or toast is covering the evidence. Also confirm duration against the limit (`ffprobe -show_entries format=duration`).
