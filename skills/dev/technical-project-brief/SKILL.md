---
name: technical-project-brief
description: "Use when asked to explain a repo or project in depth."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [technical-writing, repo-analysis, project-brief, deep-dive, interview-prep]
    category: software-development
    related_skills: [executive-proposals, codebase-inspection, github, grounded-citations]
---

# Technical Project Brief

Turn a repository or project into a grounded engineering breakdown the author can hand to a reviewer, an interviewer, a jury, or their own memory. Triggers: "check out <project> and tell me what it is", "write me a breakdown", "explain what I am doing there", "what is technically impressive about this", "production engineering breakdown", interview or pitch prep on one of the user's own repos.

This is explanation, not marketing. Every claim carries a number, a theorem name, a file path, or the repo's own caveat.

## When to Use

- The user names a project of theirs and asks what it is, how it works, or what is impressive about it.
- "Write me a breakdown", "detailed pointers", "production engineering breakdown", "explain X to me simply".
- Prep for an interview, a jury, a portfolio entry, or a README/report rewrite where the source of truth is the repo itself.

Not for: prospecting someone else's repo for contributions (use `open-source-contributions`), or the persuasion-first version of the same material (use `executive-proposals`).

## Step 1: Resolve the target before writing a word

A project token from chat is often approximate (voice input, autocorrect, a codename nobody uses). Resolving it is part of the task, not a question to bounce back.

1. `ls ~/repos`, then `find ~ -maxdepth 4 -iname "*<token>*"`.
2. `session_search(query="<token>")` for earlier mentions.
3. List the account's repos through the API, public and private (see `references/finding-the-repo.md` for the exact commands and the PAT pitfall).
4. If the token matches nothing, do **not** stop: match on the **distinctive technical signature** in descriptions. The user's own words are usually the signature. "proofs", "Lean", "roles", "SQL" narrows a 40-repo account to one repo that contains `spec/*.lean` and `inductive Role`.
5. Confirm by grepping the local clone for two or more of the words the user used. A symbol hit (`inductive Role`, `theorem no_skip`, `docs/PROOFS.md`) is confirmation; a description match alone is not.
6. When the mapping is near-certain, open with one line: "Read this as X". When two candidates tie, state the assumption in one line and offer to redo, at the end. Never block a long deliverable on a clarify when the content can be checked first.

Writing the whole brief about the wrong repo is the worst outcome; a one-line assumption is the cheapest hedge.

## Step 2: Mine the project's own artifacts, in this order

Do not write from the description or from memory. Read in this order and take notes with file references:

1. `README.md` (including the `<details>` drawers, where this user hides the real detail).
2. `docs/ARCHITECTURE.md`, `docs/PROOFS.md`, `docs/DESIGN.md`, or whatever the equivalent map is. This is where the mechanism lives: build lifecycle, request path, bounds, fallbacks.
3. `docs/REPORT.md` or a results doc for targets and outcomes.
4. `docs/BASELINE.md` or `bench/reports/**` for measured numbers, per-run evidence, and the failures.
5. `docs/PENDING.md` or the known-limitations section for what is blocked and what is unproven.
6. The code itself only for names the brief must quote: theorem names, schema columns, role codes, query text, test script names.

Rules that keep the brief honest:

- Distinguish **target** from **measured**. Quote the measured number and, when the repo reports a miss (a target not reached, a non-result, an open defect), keep it.
- Keep the repo's own epistemics: "proved about a model, not about the C", "assumed, not derived", "no difference shown". Deleting those turns the brief into a sales sheet and the author will spot it instantly.
- Pull 3 to 6 headline numbers, not twenty. What is measured, on what machine, with how many errors.

## Step 3: Answer the user's exact list, in their order

When the request names items ("what I am doing, what is impressive, the roles, the proofs, the SQL skipping"), each becomes its own heading, in that sequence, with nothing dropped. An item that looks like a typo usually is a real subsystem, so resolve it against the repo instead of silently skipping it: "SQL skipping" resolved to a native B-tree read path that bypasses the SQLite bytecode interpreter, which was the strongest section of the brief.

If one named item turns out not to exist, say so in one bullet and move on. Do not substitute a plausible-sounding section.

## Step 4: Output shape (this user's preference)

Bullets, numbered bold section headings, one idea per bullet, sub-detail after a colon. No emojis, no em dashes, no tables on Telegram (convert rows to `Label: value` bullets). "Detailed" means roughly 800 to 1200 words across 10 to 13 sections, not an essay.

Default section order, trimmed or extended to the ask:

1. What it is, plainly: one or two bullets a non-specialist follows.
2. What you are actually doing: the end-to-end flow, in user terms.
3. The domain model, roles, or spec layer.
4. What the proofs or formal layer actually buy.
5. The named technical flex (the read path, the scheduler, the compression, whatever the user flagged).
6. Engine, transport, storage, durability.
7. Numbers that make it credible: machine, load, errors, latency, binary size, LOC.
8. Production discipline a reviewer notices: generated-code drift checks, test gates, sanitizers, evidence archives, commit hygiene.
9. Why it mattered: the failure mode in the real world that each design choice answers.
10. Sharp edges, mandatory: unproven parts, single points of failure, unmet targets, missing reviews. This section is what makes the rest believable.
11. One-liners: three or four sentences usable verbatim in an interview or a pitch.

## Pitfalls

- **The stored-token grep.** A helper that stores `TOKEN = "ghp_..."` with spaces around the `=` will not match `grep 'TOKEN="'`, so the API call 401s and the token looks dead. Match the exact assignment and assert the extracted length is non-zero before use. Prefer exporting `GITHUB_TOKEN` over scraping a file at all.
- **Unauthenticated repo listing hides private repos.** `affiliation=owner` with the token is the list that matters when a project is not published yet.
- **`grep -r` inside a clone pulls in `node_modules`.** Exclude it or you will page through a vendored CSV that happens to contain the token.
- **Do not describe the architecture from the README diagram alone.** The README states the shape; `docs/ARCHITECTURE.md` states the bounds, fallbacks and known limitations, and those are the paragraphs that read as engineering.
- **Generated-code claims need the drift check.** If the repo says a spec generates the C or SQL, say how drift is prevented (rebuild and diff against the checked-in copy). That detail is what separates "we use codegen" from "we trust codegen".
- **Performance claims need the whole-server number too.** An in-process 50x on one query can coexist with a 9 percent whole-server win or no measurable difference at all. Report both, or the brief overstates.

## Related

- `references/finding-the-repo.md`: the resolution recipe, API commands, and signature-matching table.
- `executive-proposals` for the selling version of the same material; `grounded-citations` when the brief must cite external sources rather than the repo.
