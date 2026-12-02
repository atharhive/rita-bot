# README polish: badges, diagrams, alerts, drawers

Snippets and checks for the visual layer of a launch README. Use with the SKILL.md
rules; this file is the copy-paste half.

## Badge rows

Two rows with the same alignment, centered or left, placed between the one-liner and
the hero image. First row is identity and status, second row is the stack. Static
shields are fine when the number is real; never ship a red CI badge.

```html
<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-0ea5a4?style=flat-square" />
  <img alt="Tests: 89 passing" src="https://img.shields.io/badge/tests-89%20passing-2ea043?style=flat-square" />
  <img alt="Node 22.14+" src="https://img.shields.io/badge/node-%E2%89%A522.14-339933?style=flat-square&logo=nodedotjs&logoColor=white" />
</p>

<p align="center">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-strict-3178c6?style=flat-square&logo=typescript&logoColor=white" />
  <img alt="Rust" src="https://img.shields.io/badge/Rust-stable-000000?style=flat-square&logo=rust&logoColor=white" />
</p>
```

Rules: one fact per badge, brand hex color with `logo=` when the brand exists, and
a count only if you just ran the command that produces it.

A left-aligned row wraps unpredictably at GitHub's roughly 880px content width.
Break it deliberately by ending a badge line with `<br>` inside the same paragraph,
then reload the page and confirm the split: 5+2 looks like a rendering bug, 3+4 looks
designed.

## Social card

Build the 1280x640 card on its own canvas and reuse the banner's art group; do not
upscale the 1200x400 PNG, which softens every label.

- draw the background and grid at 1280x640;
- translate the banner art group to `(40, 100)` so it keeps its native 1200x400
  proportions, leaving about 40px side margins;
- add a 13px footer naming the event, licence or live URL;
- render at exactly 1280x640 with no output width override;
- inspect the smallest text at 1x, because anything under 12px disappears in a feed.

Rendering the same art group twice is fine; a separately hand-made card drifts from
the product's identity within a release or two.

## Alert blocks

GitHub renders five blockquote alert types. Use two or three per README for real
constraints, never for marketing copy.

```markdown
> [!IMPORTANT]
> This client holds no provider key; the harness owns inference.

> [!WARNING]
> Approved shell commands run as your local user and are not sandboxed.

> [!TIP]
> Restart connections after changing the model reference.
```

Types: `NOTE`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION`. Alerts do not nest inside
other elements, so keep them at section level.

## Mermaid safety check

A broken diagram renders as a red error box on the front page. Validate before
pushing by asking a renderer to draw it:

```python
import re, base64, json, urllib.request
code = re.search(r"```mermaid\n(.*?)```", open("README.md").read(), re.S).group(1)
enc = base64.urlsafe_b64encode(json.dumps({"code": code, "theme": "dark"}).encode()).decode()
req = urllib.request.Request("https://mermaid.ink/img/" + enc, headers={"User-Agent": "hermes"})
with urllib.request.urlopen(req, timeout=45) as r:
    print(r.status, r.headers.get("content-type"))
```

A 200 with an image content type means it parses and lays out. Keep node ids
lowercase and alphanumeric, quote any label containing `<br/>`, punctuation or
spaces, and put `classDef` lines at the end of the block.

## Drawer budget

Collapse the depth, keep the skim. Measure the hidden share in words, not lines,
because markdown table rows inflate line counts:

```python
import re
md = open("README.md").read()
blocks = re.findall(r"<details>\s*<summary>(.*?)</summary>(.*?)</details>", md, re.S)
hidden = sum(len(re.sub(r"<[^>]+>", "", b).split()) for _, b in blocks)
print(round(100 * hidden / len(md.split())), "percent hidden")
```

Target 20 to 30 percent hidden for a README a human reads. Above 40 percent the
page stops being skimmable and the drawers hide the pitch instead of the detail.
Good candidates: request path and invariants, editor setup, provenance. Bad
candidates: the one-liner, the install command, the verified-state table.

## Demo and evidence navigation

When the proof of the repo is a video, a judge or visitor must reach it without
scrolling. One nav row under the pitch, a `## Demo` section immediately after the
alerts, and a demo badge inside the existing status row rather than a row of its own.

```html
<p align="center">
  <a href="#demo">Demo</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="docs/scorecard.md">Evidence scorecard</a> ·
  <a href="docs/submission/writeup.pdf">Write-up PDF</a> ·
  <a href="docs/demo.md">Runbook</a> ·
  <a href="#security">Security</a>
</p>
```

Rules: the Demo section opens with the video link and one sentence, then the
scorecard link with what it proves. Reference the evidence ledger three or four
times across the page (nav row, badge, Demo section, verification section) and the
video at least twice. Commit any write-up PDF under `docs/submission/` so the nav
link survives a clone, and check every anchor after pushing rather than trusting
the local render; an anchor that 404s is the first thing a reviewer clicks.

## Footer

```html
---

<p align="center">
  Built with <span title="and a lot of review diffs">\u2764\ufe0f</span> by <a href="https://github.com/&lt;your-username&gt;"><strong>&lt;Your Name&gt;</strong></a><br/>
  <sub>Event or context line</sub>
</p>
```

A single requested signature emoji is allowed even under a zero-emoji house style;
the rule is about decorative emoji scattered through technical prose.

## Verified-state table

```markdown
| Gate | Command | Result |
| --- | --- | --- |
| TypeScript, strict | `npm run typecheck` | clean |
| Unit and security specs | `npx vitest run` | 89 passed, 7 skipped |
| Rust workspace | `npm run test:rust` | passed |
```

Re-run every row on the revision being published, in one pass, and paste the real
output. A gate that only works with a display, a license or a paid runner belongs
in a note below the table, not in a green cell.
