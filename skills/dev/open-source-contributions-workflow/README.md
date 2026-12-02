# open-source-contributions-workflow

A field guide to landing real upstream pull requests instead of spraying low-value commits: pick repos and issues that are actually claimable, respect contribution-graph rules, and avoid the traps that make a merged PR count for nothing.

## When to use

- Choosing which external repository or issue to work on next.
- Triaging bounty listings on Algora or similar boards.
- Auditing whether a PR will actually be attributed to the contributor.

## What's inside

- `SKILL.md` — triage and issue selection, the contention gate, bounty market realities, the superseded-PR hazard, CVE qualification, and autonomous-runner namespace blacklists.
- `scripts/issue_contention_scan.py` — ranks open issues by who already has a PR or an assignee on them. The cross-reference detail matters: only a source issue that carries `pull_request` is work in flight.
- `references/fossasia-contribution-gates.md` — the extra gates a FOSSASIA-style org applies.
- `.env.example` — `GITHUB_TOKEN`.

## Usage

```bash
export GITHUB_TOKEN=...           # see .env.example
python3 scripts/issue_contention_scan.py owner/repo --label bug --limit 50
```

## Install

```bash
./install.sh --skill open-source-contributions-workflow
```

## Requirements

- `python3` (standard library only).
- A GitHub token for anything beyond a handful of unauthenticated calls.
