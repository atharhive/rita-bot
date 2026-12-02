# executive-proposals

Writes founder-level proposals and pitch decks with a narrative spine, then renders them to print-perfect PDF through Chromium so the margins, page breaks and type actually hold up when a reviewer opens the file.

## When to use

- A proposal, one-pager or pitch deck has to be read by someone who decides quickly.
- A document will be printed, signed or attached to an application.

## What's inside

`SKILL.md` covers the narrative architecture (problem, wedge, evidence, ask), page-level structure, and the Chromium CDP print settings that make output reproducible.

## Install

```bash
./install.sh --skill executive-proposals
```

## Requirements

- A headless Chromium and `pdf` tooling for the print step.
