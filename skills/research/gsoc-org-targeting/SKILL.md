---
name: gsoc-org-targeting
description: Use when picking which GSoC orgs to target.
version: 1.0.0
author: Rita Bot contributors
license: MIT
metadata:
  hermes:
    tags:
      - gsoc
      - open-source
      - research
    related_skills:
      - open-source-contributions
      - github
---

# GSoC organisation targeting

## When to Use

Use when someone asks which GSoC organisations to target, how to judge their odds, or how to
structure pre-application contribution to one. Also use when a programme cycle opens and the
organisation list needs ranking against a candidate's stack.

Ranking orgs by fame produces the worst choices. Rank by measured slots per year, growth trend,
and domain fit, then verify the org has appeared in the last four cycles.

## 1. Pull real slot data (no scraping, no guessing)

The public archive exposes JSON directly. Each accepted project equals one filled slot.

```bash
for y in 2023 2024 2025 2026; do
  curl -s "https://summerofcode.withgoogle.com/api/archive/programs/$y/projects/" -o proj_$y.json
done
```

Aggregate with `collections.Counter(p["organization_name"] for p in projects)`. The org endpoint
`/api/archive/programs/$y/organizations/` gives `tech_tags`, `topic_tags`, `categories` and
`ideas_list_url` for fit checks.

Key records: `organization_name`, `title`, `tech_tags`, `organization_slug`.

## 2. Scoring rules that actually predict odds

- **Stability beats size.** An org holding 10 to 11 slots for four straight years is a safer bet
  than one that spiked once, because it can be cut from the programme without warning.
- **Slots per applicant, not slots.** Apache, ML4SCI, NumFOCUS and CERN-HSF have the most slots
  and the deepest applicant pools. Niche-domain orgs with 10 to 15 slots have far better ratios.
- **Growth is a signal.** A jump from 12 to 26 slots means new sub-projects with no entrenched
  contributors, which is where a newcomer lands work.
- **Umbrella orgs** (Python Software Foundation, NumFOCUS, Linux Foundation) let you pick an
  uncontested sub-project even though the parent is famous.
- **Niche domain plus your stack** beats a famous org plus a language you have never shipped in.

Also pull Google's program stats for the denominator: total applicants, proposals, contributors.
In 2026 that was 15,245 applicants to 1,141 contributors, roughly 7.5 percent.

## 3. Verify the org will exist next cycle

Treat the next org list as unpublished until February. Prefer orgs present in all of the last
four cycles, and keep one fallback from a different technology domain.

## 4. Pre-contribution beats the proposal

Selection correlates with visible, reviewed contribution before applications open. Realistic
target: 20 to 40 merged PRs in the target org over the three months before the window, plus
issue triage, reproductions and reviews. One to two PRs a day maximum; stop entirely rather
than ship noise.

## Automation pattern that works

- Radar script (no LLM, cron 2x daily): list open issues per target repo via
  `/repos/{owner}/{repo}/issues?state=open&sort=created`, filter to beginner or unassigned bug
  labels, dedupe against a state file, stay silent when nothing is new.
- Journal script (cron nightly): collect opened, merged, closed and reviewed items for the day,
  write a draft with prompts, and warn when open PRs pile up without merges.
- Never auto-generate pull requests. Maintainers detect it and it costs the slot.

## Pitfalls

- Default branches vary (`dev`, `develop`, `master`). Check before branching or the PR is wasted.
- Archive project counts can differ slightly from Google's published contributor totals; treat
  them as slots, not people.
- Repository scale varies by three orders of magnitude (a 1 GB monorepo versus a 2 MB library).
  Clone strategy must match.
- The archive API endpoints can take 5+ seconds. Fetch with curl in the terminal, not through a
  browser evaluate call that times out.
