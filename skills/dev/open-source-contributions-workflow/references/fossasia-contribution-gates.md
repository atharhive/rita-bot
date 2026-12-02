# FOSSASIA / eventyay contribution gates

Distilled from `CONTRIBUTING.md`, `agents.md` and maintainer replies in `fossasia/eventyay`. Eventyay is a Django (Python 3.12) monorepo on PostgreSQL, Redis, Celery, Channels and Vue 3: product code in `app/eventyay/`, tests in `app/tests/`, docs in `doc/`.

## Gates that close PRs
- New contributors (fewer than 3 merged PRs anywhere in FOSSASIA) get `new-contributor` plus an automatic screencast request as soon as a draft is marked ready. No video within 72 hours and the PR is closed automatically (reminder at 48h).
- A screencast means video: attach an mp4 in the description or a comment, or link YouTube/Loom/Vimeo. Screenshots do not satisfy it.
- At most 3 open PRs across the whole FOSSASIA org until 3 are merged; extra PRs are closed.
- Apache 2.0 CLA; contributing implies acceptance.

Treat the screencast as part of the deliverable and plan the live demo before promising the PR: it requires a running instance (PostgreSQL, Redis, dev server, headless browser). On a small VPS check RAM and swap first, record, then tear the stack down.

## PR shape
- Branch from `dev` on your fork, named `feat/`, `fix/`, `chore/`, `docs/`, `refactor/`, `test/`, `ci/`, `perf/`, `style/`. The branch prefix drives the auto intent label, so a `fix` branch titled `chore:` gets the wrong label.
- Conventional Commits subject; body explains why.
- `Fixes #N` belongs in the PR description only, never the title.
- Keep it reviewable in under a day and split unrelated changes; open a draft early so others do not duplicate the work.
- `agents.md` requires one AI attribution line at the end of the author-written description, above any bot summary: `Created with <Model> in <Harness>, run from <Environment>.` This repo-level rule overrides the usual no-attribution house style here.
- Feature work arrives as maintainer-authored epics split into numbered sub-issues tagged `feature`/`verified`; the body of each sub-issue carries the acceptance criteria and dependency order, so implement to those bullets exactly.

## Claiming
Maintainers state plainly that they do not assign issues and that opening a PR is the claim. Do not post "may I be assigned" comments; they add nothing and hand the target to someone faster.

## Local verification
- Tests: `pytest tests/` from `app/` after the `README.rst` setup, with migrations applied.
- Needs PostgreSQL and Redis even for parts of the suite; substituting sqlite fails on scope and JSON behaviour.
- Reviewers enforce: event-owned queries wrapped in `django_scopes.scope(event=event)`, imports at file top, no jQuery and no inline scripts, `eventyay.*` import namespace only, `select_related`/`prefetch_related` to avoid N+1.
