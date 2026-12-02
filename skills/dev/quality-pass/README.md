# quality-pass

A pre-PR pass that makes a branch as small and clean as it can be without changing intended behaviour. It reviews the diff, folds duplicated logic, deletes dead scaffolding, and reports what changed and what it deliberately left alone.

## When to use

- Before opening a pull request on a branch you have been iterating on.
- When a diff has grown noisy across several sessions.

## How it works

1. Scope the branch against its merge target.
2. Read every changed file before editing anything.
3. Collapse duplication, drop unreachable code, tighten names, keep the user's design decisions.
4. Re-run the project's tests and report the result, plus anything intentionally preserved.

## Install

```bash
./install.sh --skill quality-pass
```

## Requirements

None. The skill drives the tools the target repository already uses.
