# gsoc-org-targeting

Picks GSoC organisations by evidence instead of vibes: pull real slot data, score orgs on the signals that predict acceptance odds, verify the org will exist next cycle, and contribute before the proposal window opens.

## When to use

- Choosing which organisations to apply to.
- Deciding where to spend pre-application contribution time.

## What's inside

`SKILL.md` covers slot data sourcing, scoring rules, org-viability checks, the pre-contribution pattern, an automation sketch, and the pitfalls that waste a cycle.

## Install

```bash
./install.sh --skill gsoc-org-targeting
```

## Requirements

- Network access; `python3` for the automation sketch.
