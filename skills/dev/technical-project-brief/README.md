# technical-project-brief

Produces a grounded engineering brief for a repository: what it does, how it is built, what is genuinely hard about it, and which parts are unproven. Written from the code and its own docs, not from the README's marketing paragraph.

## When to use

- Interview or pitch prep on one of your own projects.
- Handing a reviewer, jury or new collaborator a technically honest summary.
- When someone says "explain what this repo actually does".

## What's inside

- `SKILL.md` — resolve the target before writing, mine artifacts in a fixed order, answer the requested points in order, output shape, and the pitfalls that make briefs read as generated.
- `references/finding-the-repo.md` — resolving a fuzzy project name to a real repo, including private-repo listing with a token.
- `.env.example` — `GITHUB_TOKEN`.

## Install

```bash
./install.sh --skill technical-project-brief
```

## Requirements

- A local clone or a GitHub token, plus `ripgrep` or `grep` for signature matching.
