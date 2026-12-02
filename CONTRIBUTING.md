# Contributing

## Adding a skill

1. Pick a category directory under `skills/` (`dev`, `research`, `productivity`, `creative`, `media`) or propose a new one in an issue first.
2. Create `skills/<category>/<skill-name>/` using lowercase kebab-case for both. The directory name must equal the frontmatter `name`.
3. Write `SKILL.md`, a `README.md`, and only the `scripts/` and `references/` the skill actually needs.
4. Run `./install.sh --list` to confirm the skill is discovered, then `./install.sh --skill <name> --dest /tmp/skill-check` to confirm it installs cleanly.
5. Open a pull request. CI runs gitleaks and a privacy grep; both must pass.

## SKILL.md format

YAML frontmatter, then the procedure in markdown.

```markdown
---
name: skill-name
description: Use when <trigger>. <one line on what it does>.
version: 1.0.0
author: Rita Bot contributors
license: MIT
---

# Skill name

## When to Use
...

## Procedure
...

## Pitfalls
...
```

Rules for the frontmatter:

- `name` — lowercase kebab-case, identical to the directory name. Required.
- `description` — starts with `Use when ...` so an agent can decide whether to load the skill from the description alone. No newlines, under 300 characters. Required.
- `version` — semantic version. Bump it when behaviour changes. Required.
- `author` — `Rita Bot contributors` unless you are contributing your own and want credit.
- `license` — `MIT` to match the repository.

Write the body as instructions to an agent, not documentation for a human: imperative, specific, and ordered. The README is where a human finds out what the skill is for.

## Honest content only

A skill earns its place by encoding something that cost time to learn: a failure mode, an ordering constraint, an API quirk, a threshold with a source. Do not submit restatements of public documentation. If a claim has a number, name the standard or the measurement behind it.

## Privacy rules (non-negotiable)

Never commit:

- API keys, tokens, passwords, private keys, webhook URLs, even fake-looking ones in prose.
- Real names, emails, phone numbers, postal addresses, account IDs or handles, other than the repository owner in the clone URL.
- Absolute paths containing a username. Use `~`, `$HOME` or `$HERMES_HOME`.
- Private hostnames, non-loopback IPs, internal URLs, chat or channel IDs.
- Anything about a specific person's life, employer, clients or ongoing projects.

Use placeholders (`YOUR_API_KEY`, `<your-username>`) and read real values from environment variables. A skill that needs credentials ships a `.env.example` with fake values only.

If you are unsure whether something is sensitive, leave it out and ask in the pull request.

## Scripts

- Standard library first. Declare anything else in the skill README.
- No credential defaults, no reading a token out of another tool's config file.
- Fail loudly when an env var is missing instead of falling back to an unauthenticated call.
- `python3 -m py_compile` or `node --check` before you push.

## Commits

Conventional Commits, imperative mood, 72 characters max:

```
feat(<category>): add <skill-name> skill
fix(<skill>): correct <what>
docs: <what changed>
```

One skill per `feat` commit. No emoji, no em dashes in commit subjects.

## Review bar

A pull request is merged when the skill installs cleanly, the scan is green, the description triggers correctly, and the body says something a competent agent would not already do by default.
