# Filming a WebGL app with no GPU

For 3D viewers (splat scenes, digital twins, map canvases) on a box without a usable
GPU. Software rendering costs seconds per frame, so real-time screen capture is not
available and the film has to be built from deterministic stills.

## Symptom map

| What you see | Cause | Move |
|---|---|---|
| `Page.captureScreenshot` times out at 60s, including on a blank page | compositor wedged, usually after a page played a `canvas.captureStream()` into a `<video>` | kill the browser by bracket pattern and start a fresh session |
| `--screenshot` with `--virtual-time-budget` hangs until the outer `timeout` | page runs a live `requestAnimationFrame` loop, so virtual time never expires | stop the loop in capture mode (see presets) |
| screenshot arrives but is the boot splash | the flag fires at load, not when async boot finishes | make the preset render synchronously during boot, or raise the budget |
| frame is pure black with a dark design | splat colour decode or lighting, not exposure | measure pixel means before editing art |

Kill safely: `pkill -f 'agent-browser-chrom[e]'`. A plain `pkill -f agent-browser-chrome`
matches the shell that is running the command and returns `SIGTERM` / exit -15 to your own
call.

## One-shot capture command

```bash
CHROME=$HOME/.hermes/tools/chromium-*/chrome-linux64/chrome
"$CHROME" --headless=new --no-sandbox --disable-dev-shm-usage --hide-scrollbars \
  --use-angle=swiftshader --enable-unsafe-swiftshader \
  --window-size=1280,720 --virtual-time-budget=25000 \
  --screenshot=frames/app_audit.png "http://127.0.0.1:8901/?nosplat=1&shot=audit"
```

`--enable-unsafe-swiftshader` is required on current Chromium builds; without it WebGL2
contexts fail and the app renders its error splash. `--virtual-time-budget` is what waits
for async package loads (PLY, GLB, navmesh WASM) to settle before the shutter.

Run one URL per process. Cold starts occasionally overrun the budget, so retry the same
URL once before suspecting the preset. A loop over twelve URLs at 120s each will blow a
single foreground timeout; run it in the background with a notify, or in batches of four.

## Design the app for capture: `?shot=<preset>`

Add named view presets read from the query string. Each one runs the app's real code
paths and then renders exactly one frame:

```js
const SHOT = new URLSearchParams(location.search).get("shot");

async function boot() {
  // ... load package, build navmesh, wire UI ...
  if (!SHOT) viewer.start();     // no animation loop in capture mode
  if (SHOT) applyShot(SHOT);     // sets camera/tool, renders once
}
```

`applyShot` switches tool and layer, teleports the camera, computes the route or audit,
synthesises clicks by projecting world points into viewport coordinates, hides the boot
overlay, and finishes with a single `renderer.render(scene, camera)`.

Why this beats driving the UI: every frame is reproducible from a URL, the interaction
cannot drift between takes, and the presets exercise the same code the user does, so the
film cannot contradict the app.

Notes:

- **Turn the loop off, not the work off.** Diagnostics that freeze in a still (an FPS
  counter reading 0) should be hidden in capture mode. Never write a plausible number
  into them: hiding is honest, doctoring is not.
- **Top-level `await` needs `build.target: "esnext"`.** Blocking boot inside a module so
  the load event waits is tempting, but esbuild's default target rejects TLA and the
  build fails with `Top-level await is not available`. Cheaper path: leave `boot()` as a
  promise and let the virtual-time budget do the waiting.
- **Point `window.__luna`-style state handles at the live objects.** A capture harness
  needs `scene`, `state`, `computeRoute`, `applyShot`; expose them once at module scope
  instead of reaching into closures over CDP.

## Verify a still before it enters the cut

```python
from PIL import Image, ImageStat
im = Image.open("frames/app_audit.png").convert("RGB")
print([round(v, 1) for v in ImageStat.Stat(im.crop((90, 90, 930, 660))).mean])
```

A mean under about 12 on a dark UI means nothing rendered. Then crop a region at full
resolution (a caption strip, a panel header) and read that back with a vision pass; a
full 1280x720 frame read often loses the small text that matters.

## What the film can honestly say

A GPU-only layer that cannot be rendered here is not a missing shot to fake. Cut it from
the cut, and name it in the delivery: "the splat layer is off in every frame because this
box has no GPU; record it on a phone before the live round." Reviewers compare the film
to what they can click, so the gap has to be stated before they find it.
