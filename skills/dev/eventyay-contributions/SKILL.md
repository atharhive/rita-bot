---
name: eventyay-contributions
description: "Contribute to fossasia/eventyay: setup, tests, PR."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [fossasia, eventyay, django, gsoc, contributions, screencast]
    category: software-development
---

# Contributing to fossasia/eventyay

Django monorepo (Django 6, PostgreSQL, Redis, Celery, Channels, Vue). GSoC-relevant FOSSASIA project. This file covers the setup and review rules that are not obvious from CONTRIBUTING.md, plus the traps that waste hours.

## When to Use

- Picking up an issue or epic sub-issue in `fossasia/eventyay`.
- Running the eventyay test suite or dev server locally.
- Preparing an eventyay PR that needs a screencast to survive the 72-hour auto-close.

## Issue selection reality

The open-issue backlog is saturated by AI agents: assume a fresh issue is claimed within 20 minutes. Run all four checks before writing any code, because a missing one has already cost a wasted PR:

1. `assignees` on the issue object. Assignment often happens at creation and does not always appear as a timeline event, so never trust the timeline alone.
2. Cross-referenced PRs from the timeline.
3. In-repo branches: `GET /repos/fossasia/eventyay/branches?per_page=100`. Maintainers push feature branches under `feat/...` days before opening the PR, so a branch match means the issue is taken even when there is no PR.
4. Open PRs by the assignee and a keyword search of PR titles. GitHub's issue search lags by minutes, so `?q=repo:fossasia/eventyay+is:pr+is:open+<keyword>` can miss a PR that exists.

Maintainer-written epics are their own work, not a free surface: the anonymization epic `#7646` had all ten sub-issues assigned to its author, both implementation branches already pushed, and PR #7668 open before it looked unclaimed from the issue list. Skip claim comments entirely; maintainers do not assign issues and a duplicate PR costs more trust than it earns.

Test-suite repair is the genuinely uncontested surface. Large files rot silently after model renames (`test_cart.py` carried 156 failures from the `item` to `product` rename while the file still looked maintained), no one races you for them, and fixing them is what makes the rest of the suite useful.

If a duplicate is discovered after opening a PR, close it yourself with a comment naming the earlier PR, stating which approach is better, and offering the parts that are still unique. Leaving it for a maintainer to close reads as noise.

## Environment setup (Ubuntu, no Docker needed)

1. `sudo apt-get install -y --no-install-recommends postgresql redis-server gettext build-essential libpq-dev libjpeg-dev zlib1g-dev`. `msgfmt` (gettext) is required or `uv sync` fails while building translation tooling.
2. `sudo -u postgres createuser -s "$USER" && createdb -O "$USER" eventyay-db` (peer auth, no password config needed).
3. Test databases are cloned from `template1`, so install the extensions there once:
   `sudo -u postgres psql -d template1 -c "CREATE EXTENSION IF NOT EXISTS pg_trgm; CREATE EXTENSION IF NOT EXISTS unaccent; CREATE EXTENSION IF NOT EXISTS citext; CREATE EXTENSION IF NOT EXISTS hstore;"`
   Without `pg_trgm` every `pytest` run dies with `operator class "gin_trgm_ops" does not exist`.
4. `cd app && uv sync --all-groups` (skip `--all-extras`, the docs extras are not needed for tests and cost disk).
5. Tests: `python -m pytest tests/...` uses `tests.tickets.settings`. Local server: `EVY_RUNNING_ENVIRONMENT=development python manage.py migrate && python manage.py runserver` (development toml gives `debug = true`, `allowed_hosts = ['*']`, `site_url = http://localhost:8000`).
6. One pytest session at a time. Two runs against the same database collide (`database "test_eventyay-db" already exists`, then `being accessed by other users`) and the loser reports every test as an error within seconds. Kill the stray pytest by pid, then
   `sudo -u postgres psql -tAc "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname LIKE 'test_eventyay%'"` and `DROP DATABASE IF EXISTS "test_eventyay-db"` before the single real run.
7. A full local run of one large file can report a stable set of behaviour failures while CI's integration shards are green for the same commit. Compare against that file's own baseline (before-and-after FAILED lists), state the remaining set in the PR body with its causes, and do not treat "zero failures locally" as the bar for a fragile legacy suite.

## Order modification writes before it validates

`BaseQuestionsViewMixin.save()` persists attendee fields and question answers position by position. Three views called `not self.save() or not <other form>.is_valid()`, which evaluates `save()` first: a failing invoice or contact form therefore left attendee changes in the database with no audit entry and no notification. Fixed in `control/views/orders.py` and `presale/views/order.py` by validating every form first (`questions_are_valid()`), then writing inside `transaction.atomic()` and notifying after commit; `presale/checkoutflowstep/questions_step.py` still has the pattern.

## Test-writing traps

- `User.objects.create_user(email, password)` takes two positional args only, not `username, email, password`.
- pytest-django needs `pytestmark = pytest.mark.django_db` on the module; a bare fixture-only test errors at setup, not at assert.
- `OrganizerInfoMiddleware` redirects control/common requests whenever `DEBUG` is false and the host does not match `SITE_URL`. Page tests need `@override_settings(DEBUG=True)` or they assert 302 forever.
- Unrelated pre-existing failures live in `tests/tickets/api/test_teams.py` (django_scopes errors) and `tests/tickets/control/test_team_exhibition_permissions.py`. Prove a failure is not yours by stashing (`git stash push --include-untracked`) and re-running the same files, then diff the FAILED lists.
- `makemigrations` in a fresh checkout emits `AlterField` noise for `locale` on `Event`/`User`. Keep only your own operation and write `RunPython` data migrations by hand.
- Team-like booleans: `Team._permission_field_names()` hoovers up every `can_*`/`is_*` BooleanField, which then leaks into the sendmail permission filter, the API output and `permission_set()`. Exclude non-permission flags explicitly.
- `TeamMemberView` and `TeamListView` are redirected away by `UnifiedTeamManagementRedirectMixin`; the live teams surface is `eventyay_common/organizers/edit.html` (`team_panels`), so template changes belong there and testing the old templates is wasted work.

## Pull request rules that block merges

- **Base branch is `dev`, not `main`.** Branch from `dev`, open against `dev`, and sync with
  `git fetch upstream dev` before asking for review; a PR against `main` is misdirected.
- **Three approvals are required to merge.** The bot-maintained `approvals: N/3` label lags and
  can also count a bot approval, so read the verdict from GraphQL instead
  (`mergeStateStatus`, `reviewDecision`): `CLEAN`/`APPROVED` means ready even when the label still
  reads one short. Tag the people who actually merge (`merged_by` on recently merged PRs) and name
  the verdict, the check count, the approvers and the scope in the ping.
- **Sourcery and CodeRabbit findings are treated as blocking by human reviewers.** A reviewer
  replying "address the sourcery comment, it is correct" means change the code, reply with the
  evidence, and resolve the thread via `resolveReviewThread`; a comment-only answer does not clear it.
- Link the issue with `Fixes #N` in the PR body only.
- New contributors (fewer than 3 merged FOSSASIA PRs) get `new-contributor` plus an automatic screencast request, and the PR is closed after 72h without video. At most 3 open FOSSASIA PRs at a time. Put the recording in the description or a comment, never only a screenshot.
- `agents.md` requires one attribution line in the description: `Created with <Model> in <Harness>, run from <Environment>.`
- Branch prefix drives the intent label, and area labels come from changed paths.

## Screencast recipe that produced an acceptable clip

Full window capture is not usable: the Chrome for Testing build draws a permanent top infobar and the password manager bubble covers the page. What worked:

1. Serve the branch locally with `EVY_RUNNING_ENVIRONMENT=development`.
2. Run Chromium in app mode on Xvfb: `DISPLAY=:99 chrome --app=<url> --window-size=1440,900 --window-position=0,0 --user-data-dir=<profile> --remote-debugging-port=9222 --no-sandbox --test-type`. App mode removes tabs and the address bar.
3. Set `credentials_enable_service = false` and `profile.password_manager_enabled = false` in `<profile>/Default/Preferences` before launch, otherwise the save-password bubble sits on the page.
4. The remaining infobar occupies the top ~50 px: record with `ffmpeg -f x11grab -video_size 1440x844 -i :99+0,50` and the frame contains only product UI.
5. Drive and record from one Node script so the timing is deterministic: spawn ffmpeg, navigate over CDP, wait, then perform the interaction. The interaction must be real input: move the X11 pointer with `xdotool mousemove` in eased steps, `xdotool click 1` on the element's screen coordinates, `xdotool type --delay 60-90` into fields (after `ctrl+a` and `BackSpace` when replacing), and `xdotool click 5` for scroll. Scripted value injection and `element.click()` produce footage where fields fill themselves and the cursor never moves, and reviewers reject it. Keep the clip 20-45 s.
6. `Page.startScreencast` looks tempting but only emits frames on compositor updates, so pauses become one-frame gaps and the result stutters. Use x11grab with `-draw_mouse 1` so the real pointer is in the frames, and never mix CDP mouse events with XTEST: that is how two cursors end up in one frame.
7. Check three stills before uploading: one cursor, plausible pointer path, and real content in the fields. A take where the form filled itself is a re-take, not an upload.

The Django debug toolbar ruins a capture: `debug_toolbar` is vendored in the uv sync and `pip uninstall` lies about it, so `rm -rf .venv/lib/python3.12/site-packages/debug_toolbar*` and restart the server.

## Hosting the screencast

catbox.moe returns `Invalid uploader` from datacenter IPs and 0x0.st has uploads disabled. The reliable route is a prerelease asset in the contributor's fork:

1. `POST /repos/<user>/eventyay/releases` with `tag_name`, `target_commitish`, `prerelease: true`.
2. `POST https://uploads.github.com/repos/<user>/eventyay/releases/<id>/assets?name=<file>.mp4` with `Content-Type: video/mp4` and the binary body.
3. Link `https://github.com/<user>/eventyay/releases/download/<tag>/<file>.mp4` in the PR body and verify with `curl -sIL` (expect 302 then 200 with a matching `content-length`).

## Tooling notes

- `gh` may not be installed on a fresh host; export `GITHUB_TOKEN` and call `api.github.com` with `curl -H "Authorization: Bearer $GITHUB_TOKEN"` instead.
- SSH to `git@github.com` is refused, so push over HTTPS with the token in the URL (`git push https://<user>:<token>@github.com/<user>/eventyay.git <branch>:<branch>`) and keep the stored remote clean.
- Commits must be SSH signed: `git config --local user.signingkey ~/.ssh/github_signing.pub`, `gpg.format ssh`, `commit.gpgsign true`.
- Flip a draft PR ready with the GraphQL mutation `markPullRequestReadyForReview`; `PATCH /pulls/N {draft:false}` silently does nothing.
