---
name: screen-demo-video
description: "Film and narrate a real app demo headlessly."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [screen-recording, demo-video, xvfb, cdp, ffmpeg, voiceover, hackathon]
    category: video-motion
    related_skills: [computer-use, inspecting-hermes-desktop-dom, motion-graphics-explainer]
---

# Screen demo video: real app, headless capture, narrated cut

Use this when the user needs a video of a **real running application** doing real work: a hackathon submission, a marketplace listing, a portfolio demo, a launch clip. The artifact is evidence, so every frame must come from a genuine run. This is not motion graphics; for synthetic animation use `motion-graphics-explainer` or `dark-keynote-video`.

## When to Use

- A judged or reviewed demo must show a real app doing real work: hackathon submission, marketplace listing, portfolio clip, investor walkthrough.
- The user asks to record, re-record, trim, speed up, or caption a screen demo.
- The user hands over an existing demo file and asks for narration, chapters, or a technical voiceover.
- A bug appeared only under real UI use and you need the reproduction on film.

Do not use for synthetic motion graphics, for editing unrelated footage, or when the honest output would be a mock: a demo video is evidence.

## Film-level structure for a launch or judged demo

Segment-level direction lives in `references/voiceover-direction.md`; this is the order of the film itself. It is the shape the user asks for whenever a demo doubles as a launch or submission video:

1. **Hook on the human problem**, not the product: one relatable decision, the two bad options available today, and what neither of them leaves behind.
2. **Why this exists**: the failure mode of the obvious alternative, in one sentence.
3. **How it works, technical and simple in the same breath**: the mechanism, then its consequence.
4. **Explain the platform underneath** in plain terms before the walkthrough. A judge outside the ecosystem cannot price what it does not understand, and this is the part the user most often has to ask for. State what the market is, what is bought, who serves it, how payment settles, and what comes back as proof.
5. **The live walkthrough**: real run, real output, including the failure and the recovery.
6. **Proof**: the verifier saying yes, then catching a deliberate edit.
7. **Where to check**: the repo, and the exact folder a reviewer should open first.
8. **Recap of why the mechanism matters**, four bullets at most.
9. **Outro**: end card with the author's identity and credit.

Rules for this shape:

- **Never refer to an earlier version or an earlier cut.** The film is a walkthrough, not a follow-up; lines like "the previous version had abrupt transitions" belong in the commit message, not the narration.
- **End card carries the author**, not just the product: circular avatar from `https://github.com/<user>.png?size=460` (fetch and crop to a circle in PIL), `Built by <Name>`, the credit line the user asked for word for word, and the repo URL underneath.
- **Credit wording is the user's, verbatim.** If they say "with love", write "with love", even when the repo itself is emoji-free elsewhere.

## Procedure

### 1. Confirm the app can run headless

```bash
which Xvfb ffmpeg
Xvfb :99 -screen 0 1440x900x24 -nolisten tcp &
```

An Electron or VS Code build is driveable over CDP. Launch it with an **isolated profile** so you never touch the user's real window:

```bash
DISPLAY=:99 ./<app> --no-sandbox --disable-gpu --disable-dev-shm-usage \
  --user-data-dir=~/.demo-profile --remote-debugging-port=9222 \
  --skip-welcome --skip-release-notes --disable-workspace-trust /path/to/project
```

Poll `http://127.0.0.1:9222/json/list` until a `page` target appears. Two seconds late is normal.

### 2. Drive it with CDP, not pixels

`scripts/cdp.mjs` is a self-contained driver (Node, global WebSocket, no deps):

```bash
node cdp.mjs targets
node cdp.mjs eval "document.title"
node cdp.mjs key ctrl+shift+p && node cdp.mjs type "Command Name" && node cdp.mjs key enter
node cdp.mjs typefile prompts/task-b.txt     # slow, human-looking typing
node cdp.mjs click 700 830                   # viewport coords when DOM is not enough
node cdp.mjs scroll 220 500 600              # x y deltaY
```

Prefer keyboard commands over clicking. Quick-open, go-to-line, command palette and extension keybindings are stable; pixel coordinates drift with theme and window size.

Check state with DOM text, not screenshots, while iterating (cheap and precise):

```bash
node cdp.mjs eval "document.body.innerText.slice(0,400)"
```

Use a one-frame grab only when you need to *see* the layout:

```bash
ffmpeg -loglevel error -f x11grab -video_size 1440x900 -i :99 -frames:v 1 -y shot.png
```

### 3. Record per task, not one long take

```bash
ffmpeg -loglevel warning -f x11grab -framerate 20 -video_size 1440x900 -i :99 \
  -c:v libx264 -preset ultrafast -crf 25 -pix_fmt yuv420p -y take-a.mp4
```

Start the recorder, drive the task, kill the recorder. Separate files per task survive a bad take and give clean edit boundaries. Keep one continuous take from instruction to result: reviewers treat a cut there as a fake.

### 3b. Terminal and CLI demos: capture in a PTY, render from the capture

A CLI app has no window to grab, and a screenshot-driven fake is what the user will call out as a mockup. Record the real session in a pseudo-terminal with timings, then render frames from that capture. Full recipe with working code shapes: `references/terminal-demos.md`.

Shape of it:

1. `pty.fork()` a `bash --norc --noprofile -i` with `COLUMNS=104`, then write commands and read output, appending `{t, chunk}` to JSONL.
2. Add a live progress line to the CLI before recording (`--live`) so the viewer sees work happening instead of a blank screen for forty seconds. That flag is a product feature, not a video hack; build it and test it.
3. Fit each scene's real span to its narration duration and sample frames on a fixed grid (about 0.2s), never on chunk boundaries.
4. Soft-wrap long lines at the column count before drawing them.
5. Fade 0.25s at every scene edge; hard cuts between terminal frames read as dropped frames.

Pitfalls specific to this path:

- **Never detect command completion by scanning for a string you also send.** `cmd; echo DONE1` puts `DONE1` in the echoed command line, so the waiter returns in under a second and the whole take is empty. Set a unique `PS1` and wait for the prompt count to increase **and** the output to go quiet for about 250ms.
- **A PTY does not insert newlines at the wrap width.** A 150-character command arrives as one line; truncating it at the column count looks like a cut-off command. Wrap it yourself, the way a terminal would.
- **Do not reset the screen buffer on every prompt line.** Prompt lines appear throughout a session; treating each as `clear` blanks the screen mid-document and the memo scene renders empty.
- **Anchor long documents.** For a memo or report scene, find the heading (e.g. `**Verdict`) and render from there for the whole scene, otherwise the key line scrolls off before the narration reaches it.
- **Check frames, not just duration.** Extract frames at each scene boundary and read them back with a vision pass. Clipped command lines, an empty pane after an anchor bug, and a banner that reads as a code block are all invisible in `ffprobe` output.

### 3c. Browser demos of a web app: drive the real pointer

A page-only CDP screencast or `element.click()` plus JS value injection produces footage where fields fill themselves and a frozen or duplicated cursor sits in the corner. Reviewers read that as a mock. Drive the actual X11 pointer and keyboard with xdotool so the capture contains real motion, then grab the screen.

- `apt-get install xdotool`; keep using `ffmpeg -f x11grab -draw_mouse 1` so the real pointer is in the frames.
- Convert each element to screen coordinates over CDP (`getBoundingClientRect()` plus the window/infobar offset), then move the pointer in about 28 eased steps of 10-20 ms with a couple of pixels of decaying jitter, pause 150-200 ms, and `xdotool click 1`. Never call `.click()` on the element.
- Type with `xdotool type --delay 60-90`, after `ctrl+a` and `BackSpace` when replacing a value. For a native `<select>`, click it, type the option label, press Return. Scroll with wheel clicks (`xdotool click 5`), not `window.scrollTo`.
- Never mix CDP `Input.dispatchMouseEvent` with XTEST: Chrome draws its own cursor for synthetic CDP input while X draws the real one, which is how two cursors end up in one frame. Pick XTEST and use CDP only for coordinates and page state.
- Verify on frames, not on faith: extract 2-3 stills mid-take and confirm one cursor, a plausible path, and real field content.


Run the real verifier while recording and let its `PASS`/`FAIL` output stay on screen. That output is the evidence; never retype it.

### 3d. No recorder, or no time: a stills-and-pan cut

When the app is a web page, there is no display to grab, or the deadline leaves an
hour for video, build the film from designed stills instead of live footage. It reads
as a product film rather than a slideshow when the type, palette and pacing match the
app, and it is repeatable because every frame is deterministic.

1. **Render the cards as HTML, not as images in an editor.** One page with every scene
as an absolutely positioned `<section>`, selected by `?s=N`, at exactly the output
viewport (1600x900 is a safe 16:9). Generous inset padding (about 110 px) is what makes
a scene safe to zoom later. Capture with the viewport forced:

   ```python
t   cdp("Emulation.setDeviceMetricsOverride", width=1600, height=900, deviceScaleFactor=1, mobile=False)
t   goto_url(f"file:///.../scenes.html?s={n}"); wait_for_load(); capture_screenshot()
   ```

2. **Capture the live app at the same viewport**, mid-run and at the result, by
clicking a preset and grabbing two stills a few seconds apart. Same engine, same run
shape as the demo, so the film cannot contradict the stage. When the UI changes once per
word or per event, do better than two stills: add a capture mode that paints the first N
events of a real run with no timers (`?shot=N` fetches the event stream, then replays
`events[0:N]` synchronously), and loop N with a screenshot each step. Capture costs about
1 fps, which is enough for a per-word UI and removes the jitter that ruins a
`setInterval` playback. Two frames per state give the overlap you need to play it back at
5-8 fps.

3. **Animate with `zoompan`, and only on card scenes.** Full-bleed app screenshots must
be scaled 1:1 with no zoom: a 6% push-in eats the panel headers and cuts the text at the
frame edge. Cards with inset padding can take a slow push.

   ```bash
   # card scene (zoomable)
   ffmpeg -y -loop 1 -i s3.png -t 13 -vf "scale=1760:990,zoompan=z='min(1.0+0.00035*in,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1600x900:fps=25,fade=t=in:st=0:d=0.45,format=yuv420p" -c:v libx264 -crf 20 -preset veryfast c3.mp4
   # live app frame (pixel-exact)
   ffmpeg -y -loop 1 -i live.png -t 13 -vf "scale=1600:900,fade=t=in:st=0:d=0.35,format=yuv420p" -c:v libx264 -crf 20 -preset veryfast c4.mp4
   # assemble
   ffmpeg -f concat -safe 0 -i list.txt -c copy film.mp4
   ```

4. **Cut to the narration, not to a timer.** Generate one clip per beat, then derive each
segment's length from its own clip (`ffprobe` duration plus a 0.3-0.45s gap) and pad the
audio to exactly that length. Picture and voice then cannot drift, and replacing the voice
re-times the whole film for free. A plain generated voice carries the argument better than
a silent cut with a separate script, and the user can swap in their own recording by
keeping the clip filenames and re-running the build. Keep the narration text next to each
segment inside the build script, not in a doc that drifts away from the cut.
State the production method in the delivery message and in the docs: which segments are
live capture and which are stills, and which layers the film cannot show at all (a
GPU-only render path, a feature that is still a toast). A user who works that out unaided
reads the whole entry as staged, and one line up front costs nothing.

### 3e. GPU-less WebGL app: one-shot CLI stills, not a CDP screencast

Software rendering runs at seconds per frame, and a page that plays a
`canvas.captureStream()` into a `<video>` can wedge the compositor so that every later
`Page.captureScreenshot` times out. Do not debug the page: kill the browser by bracket
pattern and capture with the browser's own `--screenshot`, which skips the compositor.

```bash
CHROME=$HOME/.hermes/tools/chromium-*/chrome-linux64/chrome
"$CHROME" --headless=new --no-sandbox --disable-dev-shm-usage --hide-scrollbars \
  --use-angle=swiftshader --enable-unsafe-swiftshader --window-size=1280,720 \
  --virtual-time-budget=25000 --screenshot=out.png "http://127.0.0.1:8901/?shot=audit"
```

Add `?shot=<preset>` deep links to the app so each still is reproducible from a URL: the
preset runs the real computation, renders once, and does **not** start the rAF loop (a
live loop stops `--virtual-time-budget` from ever expiring and the command hangs). Full
symptom table, preset design and frame checks: `references/headless-webgl-capture.md`.

5. **QA at scene boundaries, on pixels.** Extract a frame a few seconds into each
scene, downscale it to about 900 px wide as JPEG, and read that back with a vision
pass: a full-resolution 1600x900 PNG often times out the vision call, and the retry
costs more than the downscale. `ffprobe` reports duration and size and says
nothing about a header clipped to `TERANCE` or a prompt cut mid-sentence; that is the
failure this path produces most often, and it only shows up when you look.

### 5. Edit honestly

Cut dead time, never continuity: instruction to result stays whole, and any speed change is labelled on screen and spoken once.

```bash
ffmpeg -i take-a.mp4 -vf "trim=9:165.6,setpts=(PTS-STARTPTS)/18,scale=1280:800,fps=20,drawtext=..." ...
```

Full recipe set (segments, caption style, title cards, concat, frame sampling for QA) is in `references/ffmpeg-edit-recipes.md`.

### 6. Narrate to the cut, not over it

Generate one clip per window, fit its speaking rate to the available seconds, place it with `adelay`, mix, normalize. `scripts/voiceover.py` does all of it from a plan of start/end/text:

```bash
python3 voiceover.py   # edit SEGMENTS at the top, or pass a plan.json
```

Rules that make narration read as competent rather than generated:

- **Name the actual checks.** "off, n, mixed case, all false; truthy still true; docstring updated. Pass." Reading the verifier's cases aloud is what makes a walkthrough credible.
- **State the speed change once**, at the first sped stretch: "this stretch is sped up eighteen times". Captions already say it; the voice should not repeat it every segment.
- **Put depth on static stretches.** Architecture talk goes where the screen barely changes (model waiting, sped model work). Never talk over a diff, a scroll, or a click the viewer is following.
- **One claim per sentence.** "A parallel ignore-aware walker indexes without loading the repo. A dependency graph resolves imports. A selector maximises relevance under a hard byte ceiling." Concrete nouns beat adjectives; if it sounds like marketing, cut it.
- **Do not re-litigate the README.** Prior projects, provenance and licensing live in the repo. A walkthrough covers what is on screen, and the user may forbid name-drops. Honour that.
- **Leave the recording's captions visible.** Voiceover complements them, it does not replace them.

Delivery: attach with `MEDIA:/abs/path.mp4` and give chapter timings in the reply, not as a burned-in subtitle wall.

### 7. Package the upload

When the user will publish, hand over all four pieces at once, not just the file:

- **Title**: keep it under 100 characters, put the product first and the event last (`<Product> | <One-line Category Claim> | <Event Name>`). Offer two alternates.
- **Description**: one-line pitch, the public repo URL on its own line near the top, `0:00`-anchored chapters copied from the real segment boundaries, then the honesty lines (which stretches are sped up, how narration was produced).
- **Thumbnail**: 1280x720 PNG, generated from the repo's own banner palette and mark so the video matches the README. Reuse the project's accent colour for one word only, keep the wordmark huge, and add a small terminal card showing a real diff or verifier line; drop any metadata line under 26px, it turns to mush at 480px wide.
- **QA the small size**: downscale to 480x270 and inspect that before shipping. Overlap that looks fine at 1280 is obvious at 480.

Generating text with PIL beats hand-placing boxes: compute badge width with `draw.textlength` and size the pill from it, so longer event names cannot collide with neighbouring art.

### 8. Close the loop after publish

A published link is not evidence until the repo agrees with it. Verify the link opens without an account before writing it into a single file:

```bash
curl -sS "https://www.youtube.com/oembed?url=<link>&format=json" | head -c 200
```

A JSON body with `title` and `author_name` means the video is reachable; 401/404 means private. A watch-page 200 alone proves nothing, because the consent wall also returns 200. Once it resolves, update every document that claims evidence in one commit: the README badge and demo section, the scorecard's recorded-run line and evidence manifest, the submission checklist boxes, and the write-up timestamps. Keep duration and timestamps identical to the uploaded cut; if the file is replaced or re-encoded, retime the documents rather than leaving stale numbers.

### 9. Ship the written half in the same pass

The video is only half of a judged submission. Produce the write-up and the evidence ledger with the same numbers, in the same commit as the links:

- **Evidence scorecard**: one row per scored criterion, with the exact timestamp range in the published cut and a one-line description of what is on screen. Mark criteria the recording does not show as `not claimed` with the reason, and never total the points yourself.
- **One-page write-up PDF**: branded with the repo banner palette, carrying whatever headings the organiser demands in their exact order, member and team identifiers, the model and harness setup, and a limitations section that names the unshown anchors. Recipe and fit-to-page loop: load the `pdf` skill and read its branded-one-pager reference, or render HTML through the browser exactly as `hackathon-submission-scoring` describes. Commit a copy to `docs/submission/` with every team and member identifier removed and link it from the README nav; keep the identity-bearing copy outside the repository tree for the portal upload. A committed team ID cannot be unpublished, and `git log -S` still finds it after the line is deleted.
- **Timestamps come from the final cut**, never from the plan. If a section was sped up, the write-up says so once.

## Pitfalls

- **Disabled buttons swallow `.click()`.** Batch-accepting UI cards silently no-ops on already-accepted items, and the loop "succeeds" forever. Filter `[...buttons].filter(b => b.textContent.trim() === 'Accept' && !b.disabled)` and stop when none remain.
- **Card text lies about state.** A re-rendered review card can still read `pending` after acceptance while its buttons are disabled. Trust `disabled`, not the status string.
- **First-run modals block every keystroke.** Dismiss by exact text, not by role: `[...document.querySelectorAll('button')].find(b => b.textContent.trim() === 'Continue without Signing In').click()`, or disable onboarding and chat features in `User/settings.json` before launch. Reloading the window brings some back.
- **Electron windows are wrapper pages.** `/json/list` shows the app as `page` and each webview as `iframe` with `extensionId=` in the URL. Reach its content with `document.querySelector('iframe').contentDocument`.
- **`ETXTBSY` on rebuild.** Copying over a binary that the running editor spawned fails with "text file is busy". Kill the app, rebuild, relaunch.
- **Hard-coded turn timeouts kill real work.** Any fixed request timeout shorter than the slowest legitimate task turns a good run into a mid-task failure. Raise or expose the timeout before recording, and treat the first timeout as a product bug to fix, not a retry.
- **Salvaging a 15-minute take is slower than reshooting.** If a take has no clean timestamps, re-run with a tighter script. If you must salvage, derive split points from file mtimes (`accept time - (recording end - duration)`) instead of guessing frames.
- **A published link is not evidence until the repo agrees with it.** README, scorecard, checklist and write-up drift apart when only one carries the URL, and a duration that disagrees with the upload is the first thing a reviewer notices.
- **Never sleep inside a cell waiting for a render.** A poll loop such as `for i in range(12): time.sleep(28)` inside `execute_code` hits the 300s cell limit, kills the kernel and loses every variable you set up; the render itself survives, but your plan of it does not. Start the render with `terminal(background=True, notify=True)` and poll the log in short separate calls, or let the completion notification bring you back.
- **A restarted demo server that never restarted.** When the old process still holds
  the port, the replacement exits immediately and the browser keeps serving stale code,
  so every edit appears to do nothing and you debug the wrong file. Read the listening
  PID (`ss -ltnp | grep :8000`) and kill that. Never `pkill -f <path>` or
  `pgrep -f <name>`: the pattern also matches the shell running the command, and it takes
  your own session down with it (the tool call returns `SIGTERM`, exit -15). Use a
  bracket pattern (`pkill -f 'agent-browser-chrom[e]'`, `pgrep -f 'serve[r].py'`) so the
  regex cannot match its own command line.
- **Background watchers spam the chat.** Long recorders and servers started with watch patterns replay stale matches for hours. Start daemons silently; kill and restart without patterns if the noise starts.
- **`drawtext` chokes on ordinary punctuation.** An apostrophe, a comma or a percent sign
  in a caption fails the filter (`Stray % near ...`, or a quoting error at parse time) after
  the segment has already spent its encode. Write captions without punctuation; when you
  must keep it, escape `\'`, `\,` and `\%`. Budget one failed build for this.
- **Reserve a caption band instead of overlaying the UI.** A caption at `y=h-150` lands on
  the app's own controls and hides the numbers the film is trying to show. Scale app
  frames to 1440x810, pad back to 1600x900 on the background colour, and centre the
  caption at `y=h-58` with a soft box: a lower third that covers nothing, while card
  scenes stay full-bleed.
- Xvfb geometry must match the grab. `-video_size` larger than the display gives black bands; smaller crops the right-hand panel.
- libx264 rejects odd dimensions with `width/height not divisible by 2`. A 1440x900 window cropped 50 px from the top is 1440x850, and an off-by-one like 897 fails only at the encode step, after the whole run is already spent. Force `scale=1440:898` (or any even height) in the filter chain.
- **A demo GIF cut from terminal footage needs a title band.** Raw terminal frames in a README look like one more code block, and a reviewer reads them as documentation rather than as a banner. Overlay the product name and tagline with `drawtext` (or compose in PIL), keep it under ~600 KB and ~15 seconds, and re-check the rendered README rather than assuming the image is visible.
- **Do not film what the product cannot yet show.** A rail button that raises a "needs an
  AR-capable device" toast is not a feature to demonstrate, and a layer that only renders
  on a real GPU is not a shot you can fake with a still. Cut both, and say in the delivery
  which ones were cut and why; a judge who clicks that button on stage must not be able to
  contradict the film.
- **Media tooling lives outside the scratch directory.** Pillow, edge-tts and any render
  venv created under a temp or cache path are pruned, and the build then dies on its own
  interpreter (`No such file or directory`) after the narration has already been paid for.
  Keep one persistent venv (for example `~/.hermes/venv-media`), call it by absolute path
  from the build script, and do not assume the project venv or the system `python3` has
  Pillow, pytest or edge-tts: in one session all three were in different interpreters.
- **One scene per claim, one claim per sentence.** When the user says the last cut had "unexpected cuts and inconsistency", the cause is usually variable-duration frames, not the script: fix sampling and transitions first, then rewrite narration.

## Support files

- `scripts/cdp.mjs`: dependency-free CDP driver (targets, eval, key, type, typefile, click, scroll).
- `scripts/voiceover.py`: per-window TTS fitting, mixing, padding and muxing.
- `references/ffmpeg-edit-recipes.md`: segment trims, speed ramps, captions, title cards, concat, QA sampling.
- `references/terminal-demos.md`: PTY recorder, fixed-grid playback, soft-wrap, scene anchoring and banner GIF from CLI footage.
- `references/headless-webgl-capture.md`: capturing a 3D/WebGL app with no GPU: one-shot chromium screenshots, `?shot=` presets, wedged-compositor recovery, frame checks.
- `references/voiceover-direction.md`: script shapes per demo phase, edge-tts voices and rate fitting.
