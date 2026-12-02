# Submission bundle — the folder you actually upload

Use when the deliverable is a Drive/Dropbox folder rather than a branch: a judged
submission, a grant pack, a listing.

## Shape

One cover sheet plus machine artefacts. Not one file per document.

```
00-<product>-<team>.pdf      one A4 cover: identity, repo, headline numbers, contents
<product>-demo.mp4           the film
outputs-<set>.jsonl          per-request outputs from the organiser's scorer
score-<set>.txt              the scorer's own summary text
repo.txt                     the repository URL on its own line
```

`repo.txt` exists because Drive previews render markdown as plain text and sometimes
refuse it outright; a link inside a `.txt` always opens.

The depth documents (abstract, architecture note, capability list) belong in the repo,
where the Technical Depth row points. Add them to the folder as extra PDFs only when the
form has a field per document — outside a form, they are the stack the user asks you to
collapse.

## The cover, in order

1. Wordmark and a right-aligned context line (round, track). Keep both inside one flex row;
   see the overlap pitfall below.
2. Headline in plain language, then one sentence of what it is.
3. Two-column block: `TEAM` (name, ID) and `REPOSITORY` (URL plus the three facts a reviewer
   checks: language floor, dependency count, test count).
4. Four numbers with units, in a ruled strip: the scorer's headline, accuracy, latency, and
   the one quantity that makes the mechanism legible.
5. Contents list, right-aligned specs, one row per file in the folder.
6. A closing line stating that the numbers come from the organiser's own scorer, run in
   process from the repository named above.

One accent colour, no images, no icons. The type does the work.

## Build it: markdown to HTML to Chromium PDF

No pandoc or weasyprint needed. `python-markdown` and the browser's own print path are
enough, and the browser is already in the toolset.

```python
import base64, markdown
body = markdown.markdown(src_text, extensions=["tables", "fenced_code", "sane_lists"])
# wrap in the print stylesheet from templates/cover-sheet.html, then:
cdp("Emulation.setDeviceMetricsOverride", width=794, height=1123, deviceScaleFactor=2, mobile=False)
goto_url("file:///tmp/cover.html"); wait_for_load()
res = cdp("Page.printToPDF", printBackground=True, preferCSSPageSize=True,
          marginTop=0, marginBottom=0, marginLeft=0, marginRight=0)
open(out, "wb").write(base64.b64decode(res["data"] if isinstance(res, dict) else res))
```

A4 at 96 dpi is 794x1123 px; `@page { size: A4; margin: 0 }` plus your own padding gives
full control. With margins in the handler instead, set them and drop `preferCSSPageSize`.
For multi-page documents, `displayHeaderFooter=True` with a footer template of
`<span class="pageNumber"></span> / <span class="totalPages"></span>` gives page numbers.

Combine when a form takes one upload: `pdfunite a.pdf b.pdf out.pdf`.

## Verify before sending

```bash
pdfinfo out.pdf | grep -E "^Pages|^Page size"     # page count, A4 595x842 pts
pdftotext -layout out.pdf - | head -20            # text is selectable, order is sane
pdftoppm -r 96 -png -singlefile out.pdf /tmp/p    # render, downscale, then vision-check
ffmpeg -y -i /tmp/p.png -vf scale=900:-1 /tmp/p.jpg
```

Full-resolution 1600x900 PNGs time out the vision call; the 900 px JPEG does not.

## Pitfalls

- **An absolutely positioned badge collides with a header row.** A pill at `top:20mm`
  landed on top of the right-aligned context line, and the rendered page looked fine at
  thumbnail size. `pdftotext -layout` exposed it immediately: the two strings interleaved
  character by character (`R O U N D S1U B·M ICSHSAILOLNE N C`). Treat interleaved text
  output as proof of overlap, and fold the badge into the header flex row instead of
  floating it.
- **A single green period after a headline reads as a double stop.** Accent punctuation
  next to real punctuation looks like an artefact, not a design.
- **Equal-width metric cells are not equal when one value is a glyph pair.** `1074→1` needs
  `white-space: nowrap` and a slightly smaller size, or the strip loses its rhythm.
- **Repeating the repo URL in the footer** spends hierarchy on information the page already
  carries; put a different, checkable fact there instead.
- **Whitespace at the bottom is a design decision, not leftover.** If the contents list ends
  well above the footer, either tighten row padding so the list fills the page or add the
  closing verification line. A cover with a hole in it reads as unfinished.
