# open-source-launch

Turns a working repository into a public one a stranger can trust: a launch checklist, a README that survives a five-second scan, directory hygiene, and the API calls that set description, topics and release tags without hand-clicking GitHub.

## When to use

- Taking a personal project public.
- Auditing a repo before it is linked from a portfolio, a submission, or a job application.

## What's inside

- `SKILL.md` — the ordered launch pass, a 17-item checklist, README top structure, the deep-architecture standard, repo hygiene, and GitHub API automation commands.
- `references/readme-polish.md` — badges, footer, diagram and prose patterns that read as engineered rather than generated.
- `.env.example` — `GITHUB_TOKEN` (needs `repo` and `workflow` scope for release work).

## Install

```bash
./install.sh --skill open-source-launch
```

## Requirements

- `curl` and `python3` for the API automation.
- A GitHub token with the scopes your launch steps touch.
