---
name: open-source-launch
description: "Use when preparing an open-source repo for public launch."
version: 1.1.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [github, open-source, launch, readme, audit, marketing, checklist]
    category: software-development
    related_skills: [github, requesting-code-review]
---

# Open-Source Launch Audit & Readiness

Procedure for auditing, standardizing, and optimizing open-source GitHub repositories for maximum conversion, adoption, and discovery prior to public launch (e.g., Show HN, Twitter/X, Reddit). Based on the proven 16-item Settl.fyi open-source launch standard.

Copy-paste material for the visual layer (badge rows, GitHub alert blocks, Mermaid syntax check, drawer measurement, footer, verified-state table) is in `references/readme-polish.md`.

## 0. Launch pass, in order

1. Clone the repository and read before writing: the README, the existing docs, the package scripts, the frontend theme tokens (usually CSS custom properties), and the current workflow and release state. The banner palette comes from those tokens, not from taste.
2. Build `assets/images/banner.svg` and a 1280x640 social card, render both to PNG, and inspect them with a vision pass before committing. Fix collisions and let the badge row break deliberately.
3. Restructure the README around the one-liner, the install command and the hero, moving existing depth into drawers instead of deleting it. For a full rewrite of a file that was read through pagination, write `README.new.md` and `mv` it into place; the writer refuses the in-place overwrite.
4. Add or rewrite `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` and the issue and pull request templates. Keep the project's real test commands, not generic ones.
5. Add the CI workflow last, containing only gates already run locally. Push it, then watch the run to green before the badge is believed.
6. Set the repo description, homepage, topics and Discussions through the API.
7. Create the tagged release with the banner and social card attached.
8. Verify the rendered README in a browser: the hero image natural width, the badge rows, and the drawers. Write `LAUNCH.md` with done versus owner-only steps.

## 1. The 17-Item Launch Checklist

Audit every target repository against these 17 criteria:

| # | Item | Required Standard | Common Pitfall / Fix |
|---|---|---|---|
| 1 | **Hero Visual at Top** | Cool image banner instead of GIFs (crisp high-res modern visual banner) | Generate or add a really cool visual banner image. Stills look much better and avoid dithered GIF compression artifacts. |
| 2 | **One-Line Description** | "X for Y that does Z" in plain English (<120 chars) | Must be present BOTH at top of README and in GitHub repository About metadata field. |
| 3 | **One-Command Install** | Single copy-paste command right below one-liner | No multi-paragraph prerequisites before running. Combine with `&&`: e.g. `git clone <url> && cd <dir> && npm install && npm run dev` or `pip install <pkg>`. |
| 4 | **Live Demo Link** | Working URL to try without installing | Set in README badges and in GitHub Repo Settings `homepage` metadata. |
| 5 | **Permissive License** | `LICENSE` file in root (MIT or Apache-2.0) | Without this, default copyright applies and developers cannot legally use or fork. |
| 6 | **Repo About and Topics (Mandatory)** | 6 to 10 discovery tags and About description set on GitHub | Put keywords developers actually search (e.g. `threejs`, `webgl`, `3d`, `vite`). Description and homepage must be populated. |
| 7 | **Social Preview Card** | 1280x640 PNG/JPG uploaded in Repo Settings | Never leave default GitHub code preview. Upload high-contrast hero UI screenshot. |
| 8 | **Passing CI** | `.github/workflows/ci.yml` running tests/builds | Green checkmark badge in README. Note: Personal Access Tokens (PATs) require the `workflow` scope to push files in `.github/workflows/`. |
| 9 | **No Secrets in Git** | Commit history verified clean | Rotate leaked keys immediately; deleting a key in a later commit leaves it in history. Check with `git log -p`. |
| 10 | **Good First Issues** | 3 to 5 small, clearly scoped issues labeled `good first issue` | Empty issue trackers discourage contributors. Define starter issues (e.g. CLI flags, doc typos, simple UI toggles). |
| 11 | **Contributing Guide** | `CONTRIBUTING.md` in root | Must include: local dev setup, test commands, PR workflow, and maintainer SLA. |
| 12 | **Issue Templates** | `.github/ISSUE_TEMPLATE/bug_report.yml` & `feature_request.yml` | Structured YAML forms prevent incomplete bug reports. |
| 13 | **Discussions Enabled** | GitHub Discussions turned on | Keeps Q&A and support questions out of bug tracker. |
| 14 | **Tagged Release** | Release tag (e.g. `v1.0.0`) with changelog | Unversioned repos look abandoned. Tag release via GitHub API or `gh release create`. |
| 15 | **Show HN Draft** | Prepared post draft following Hacker News rules | Format: `Show HN: Project Name - Plain description of what it does`. Focus on architecture and performance. |
| 16 | **24h Issue Response SLA** | Explicit statement in README/CONTRIBUTING | Fast first replies turn casual visitors into active contributors. |
| 17 | **Zero Emojis and Zero Em Dashes** | Strict typography and tone | Never use emojis or em dashes in README, commits, PRs, or docs. Use clean hyphens or colons only. Sole exception: one signature emoji inside a requested `Built with ... by <name>` footer. |

## 2. README Top Structure (<8 Lines)

Every open-source repository README must start with this strict format before deeper architecture or badges:

```markdown
# Project Name

> Plain-words one-line summary (what it does, for whom).

```bash
one-command-clone-and-run-or-install
```

![Hero Visual](docs/banner.png)
```

## 3. Deep Architectural Depth Standard (Vybe Blueprint)

Never truncate or replace existing documentation with a short boilerplate stub. Launch-ready repositories must follow the in-depth architectural manual standard demonstrated by `Vybe`:
- **Unique UI Theme Posters:** Every repository must have a custom visual poster (`assets/images/banner.svg` or high-res banner) designed specifically for its domain, UI identity, and aesthetic (e.g. biometric HUDs for vision, isometric wireframe building extrusions for geospatial/3D, payoff matrices for game theory, optical prisms for API tooling, Bloch spheres for quantum circuits).
- **Comprehensive Tech Stack Badges:** Display centered shields.io badges representing the full stack drops (languages, web frameworks, ML/CV libraries, database, cloud infra, CI status, license, 24h SLA) with accurate brand hex colors and logos.
- **Deep Technical Sections:** Maintain complete, exhaustive coverage of:
  - High-level overview and problem statement
  - Architecture breakdown with Mermaid flow diagrams or ASCII topology
  - Documentation hub with categorized `<details>` drawers for Developers, DevOps/SRE, and On-Call Engineers
  - System API endpoint tables with request/response semantics
  - Environment configuration variables table with example values and defaults
  - Edge deployment and cloud infrastructure provisioning steps
  - Core engineering patterns (graceful degradation, input hardening, collision resolution)
  - Incident response runbooks, failure mode scenarios, and troubleshooting guides
  - Architecture decision log table (component choices and trade-offs)
  - Capacity planning and RPS / concurrent connection benchmark limits
  - Explicit 24-hour maintainer response SLA statement and permissive license details
- **Visual Height Trimming via Details Drawers (Long Repos Only):** Cut rendered scroll length with interactive HTML `<details>` drawers. Follow the strict pattern:
  `Section Title > 1-2 sentence overview paragraph > <details><summary><b>Expand [Section] Details</b></summary>...</details>` containing all detailed bullet points, tables, schemas, and sub-steps. Target 20 to 30 percent of the words hidden for a human-facing README, up to 40 percent for a repo over 7,500 chars, and measure it with the word-share snippet in `references/readme-polish.md` rather than guessing; past half hidden, the page stops being skimmable. Do not apply collapsing to concise repos (<5,000 chars).
- **Strict Deduplication Audit:** When merging standardized headers into existing documentation, always audit heading frequencies across all `## ` headers. Strip out duplicate lower Quickstart blocks, duplicate lower License footers, or repeated badge rows so every heading is unique.

## 4. Repository Directory Hygiene & Standardization

Before launching, clean up root-level clutter and organize all assets into standard directories:

```text
repository-root/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.yml
│   │   └── feature_request.yml
│   └── workflows/
├── assets/
│   ├── images/       # All UI screenshots, diagrams, and banners
│   └── video/        # Walkthrough demo MP4s, clips
├── docs/             # Whitepapers, pitch PDFs, guides, Show HN drafts
├── src/              # Application source code
├── CONTRIBUTING.md   # Setup, guidelines, SLA
├── LICENSE           # Permissive open-source license
├── README.md         # Clean, structured documentation
└── .gitignore        # Node/Python artifacts, secrets, and temp dumps
```

### Scrap Cleanup Protocol:
- **Remove Temporary Renders & Dumps:** Delete intermediate frame folders (`frames/`), debug screenshots, and rasterization previews before committing.
- **Move Loose Media into `assets/`:** Never leave raw `.png`, `.svg`, or `.mp4` files scattered in root. Move them to `assets/images/` and `assets/video/` using `git mv` so history is preserved.
- **Move PDFs & Whitepapers to `docs/`:** Keep executive pitch decks and technical abstracts in `docs/` and update all markdown links in `README.md` to match.
- **Remove Ad-Hoc Scripts:** Delete scratch test scripts (e.g. test probe clients) that are not part of the production codebase.

## 5. GitHub API Automation Commands

When auditing and tweaking via script/API:

```python
# Update description and website
PATCH /repos/{owner}/{repo}
{"description": "...", "homepage": "https://..."}

# Update topics
PUT /repos/{owner}/{repo}/topics
{"names": ["topic1", "topic2"]}

# Tag release
POST /repos/{owner}/{repo}/releases
{"tag_name": "v1.0.0", "name": "v1.0.0: Initial Release", "body": "## Changelog..."}

# Create good first issue
POST /repos/{owner}/{repo}/issues
{"title": "feat: ...", "body": "...", "labels": ["enhancement", "good first issue"]}
```

## 6. Key Execution Pitfalls & Rules

- **Preserve Existing Documentation Context:** Never replace rich, in-depth documentation with a minimal generic stub. Audit the target repository's existing README first; extract all architectural diagrams, endpoint schemas, operational notes, and guides, then merge them under the standardized header and unique banner.
- **Meaningful Atomic Commits (No Monolithic Pushes):** Never bundle multiple distinct concerns (assets, UI components, documentation, issue templates, workflows) into a single monolithic commit. Separate work into logical, atomic semantic units (`feat(assets): ...`, `feat(hero): ...`, `feat(story): ...`, `feat(app): ...`), each individually tested, human-paced (1.5s to 3.5s delay), and signed with verified SSH signatures.
- **Hero Visual Selection (Cool Image Banner):** Use a cool, crisp, modern image banner instead of GIFs. Stills avoid 256-color banding, look high-end, and load immediately. Generate or design a high-contrast aesthetic banner for the top of the README. Vector SVG banners (1200x400, dark palette, subtle radial glow, monospace metadata tags) render cleanly across light/dark GitHub themes at zero resolution loss. Derive the palette and typography from the product itself (its theme tokens or CSS custom properties, not a generic dark theme) so the banner reads as the same artifact. Render the SVG to PNG with cairosvg and inspect both, then after pushing confirm the live README image reports a real natural width instead of trusting the markdown. `vsce package` rejects SVG images referenced from README.md; keep a PNG (or JPEG) hero for Marketplace packaging even when GitHub can render the SVG.
- **Licensed reuse with a new history:** A fresh Git history does not make reused code from-scratch. Record the upstream URL, exact commit SHA and original licence, and keep the inherited LICENSE files. Name the file by authorship: `PROVENANCE.md` when the reused engine is the author's own earlier project, `THIRD_PARTY_NOTICES.md` when it is someone else's. Declare the reuse point in the README. Never strip copyright notices during a rebrand.
- **Gitignore Asset Blocking:** Existing repositories often contain broad rules like `*.svg` or `*.png` in `.gitignore` (intended for intermediate test plots or scratch renders). Force-stage launch banners with `git add -f assets/images/` to prevent silent exclusion where git reports a clean working tree without tracking the banner.
- **Zero Emojis and Zero Em Dashes:** House style is no emojis and no em dashes anywhere in the repository (README, commits, issues, docs); use hyphens or colons. One exception is permitted: a single signature emoji in a `Built with ... by <name>` footer the user explicitly asked for.
- **Static shields beat fake CI.** A repo with no workflow must not carry a "build passing" badge; use honest static badges (test count from a run you just did, language floor, licence, the mission or the demo runtime). A grey or red CI badge on a repo that never ran CI costs more trust than having no badge. Refresh the test count in the same commit that changes it.
- **Test the test command on the floor runtime.** A suite that passes on the newest local Node can fail on the version CI pins: `node --test test/` treats a directory as a module on Node 22 and exits 1, while newer Node accepts it. Run the declared minimum yourself (`npx -y node@22 --test test/*.test.js` or the project container) and prefer explicit file globs over directory arguments. A "19 tests" badge is only true on the runtime contributors were told to install.
- **CI covers what CI can build, and says so.** When the full product needs a GPU, CUDA, or a toolchain the runner cannot provision, include only the gates that run there, name each job for the surface it covers ("viewer tests and build", "pipeline tests"), and state in `LAUNCH.md` which integration test is local-only. Never put a test that needs a built server binary into a job that never builds it; it fails for the wrong reason and reads as a product bug.
- **Read the runner summary, not the last log line.** Negative tests print failure text ("1 asset(s) failed verification", a caught exception) by design. Check the job conclusion and the suite totals first, then open the log only for the step that actually failed.
- **Redacted auth text is not a broken document.** Tool output prints `Authorization: Bearer ***` for token-like values, so a README example can look truncated while the file actually contains `<token>` or `$TOKEN`. Check raw bytes before "fixing" it:
  `python3 -c "print(repr(open('README.md').read().splitlines()[n]))"`.
- **Prove the install line before shipping it.** Add a `pyproject.toml` with the console script, then actually run `pip install -e .` and `<cmd> --version` before the README claims one-command install. Inside an existing venv, `./.venv/bin/pip` can be a stale symlink; use `./.venv/bin/python -m pip` instead of debugging the shim.
- **A demo GIF banner needs a title band and a size budget.** Terminal footage pasted at the top of a README reads as one more code block, so overlay the product name and tagline, keep it under about 600 KB and 15 seconds, and open the rendered README to confirm the image is actually visible rather than assuming the markdown works. Recording recipe: `screen-demo-video`.
- **Attach assets to the release.** A tag with a notes body is half a release: upload the demo video and the banner as release assets so a reviewer can download the evidence without cloning, and write the notes as an argument (what changed, the measured number, the known gap) rather than a changelog of commits.
- **The social preview is an owner step, not an API call.** GitHub exposes no endpoint for it. Put it in the handoff doc with the exact path (Settings, Social preview, upload), together with starring required upstream repos, pinning the repo, and any portal submission. The deployed app's share card is a separate job: add `og:type`, `og:title`, `og:description`, `og:url`, `og:image` (an absolute URL, often the raw GitHub asset) and `twitter:card`, and note that a legacy `gh-pages` deploy serves them only after the built site is republished. A `LAUNCH.md` split into "done" and "only the owner can do" is what makes the handoff copy-pasteable.
- **Skip issue creation when the user says so.** The good-first-issues item is a default for public repos seeking contributors, not a mandatory step; a judged submission or an explicit "do not open issues" instruction overrides it. Note the omission in `LAUNCH.md` so it reads as a decision rather than an oversight.
- **Mandatory Repo About and Topics:** Every repo must have its About metadata description, website link (if applicable), and 6 to 10 discovery topics set in GitHub repo settings.
- **Batch Processing with Human Delays:** When standardizing an entire organization (15+ repos), process in bounded batches of 5 repos. Enforce 1.5s to 3.5s pauses between Git operations and API calls to respect rate limits and keep execution within command timeouts.
- **Subprocess Shell Command Backtick Safety:** Never embed multi-line markdown blocks with backticks inside bash inline `python3 -c "..."` commands, as bash interprets backticks as command execution and can hang on commands like `uvicorn` or `npm run dev`. Always write scripts to temporary files and run `python3 /path/to/script.py`.
- **PAT `workflow` Scope Rejection:** If committing `.github/workflows/` with a Personal Access Token that lacks the `workflow` scope, Git push will be rejected with `refusing to allow a Personal Access Token to create or update workflow without workflow scope`. Always stage `.github/workflows/` conditionally, or advise the user to enable the `workflow` checkbox in GitHub Settings. Never let workflow file push errors block other launch files (`CONTRIBUTING.md`, issue templates, README).
- **Cryptographic SSH Commit Pacing:** When automating signed commits (`git commit -S`), configure `gpg.format=ssh`, point `user.signingkey` to the public key, maintain `allowed_signers`, and enforce human-paced delays (1.5s to 3.5s) between operations to avoid rate-limit flags.

## 7. Rebrand provenance, CI state and operator handoff

**Provenance when the repo reuses the author's own earlier code.** Name the file `PROVENANCE.md`, not `THIRD_PARTY_NOTICES.md`, when the author wrote the reused engine. Tell it as a build story in first person: what the old project was, what it won, the lesson that forced the rewrite, a keep-versus-replace table, then the licence facts last. Licence details belong at the end of the file and in one collapsed drawer in the README, not as a front-page disclaimer.

**Never strip attribution when asked to hide provenance.** Removing a copyright notice from MIT code invalidates the licence, and most competition checklists require declaring every reused repository and commit; a judge diffing the engine finds the gap. Use the compliant alternative instead: keep the notice and the exact commit SHA, move the paragraph into a collapsed drawer at the bottom and shorten it to two sentences. If the author wants it less visible still, fold the text into `LICENSE` rather than delete it.

**A CI run that never starts is an account problem, not a workflow bug.** When every run fails with zero steps and no runner, read the check-run annotations before editing YAML:

```python
GET /repos/{owner}/{repo}/check-runs/{check_run_id}/annotations
```

An annotation such as "job was not started because your account is locked due to a billing issue" means the account, not the repo, is blocked; free public-repo minutes do not bypass it. Do not attempt to fix YAML. If the author will not pay, switch the trigger to `workflow_dispatch` so future commits stay clean, state that gates run locally, and never present CI as passing. Say plainly which runs are stale red.

**Re-run every gate before publishing numbers.** A results table is a claim about the exact revision being pushed. Run typecheck, tests, native tests, lint and audit in one pass, then paste literal output counts; a number remembered from an earlier revision is a lie with a decorative table around it.

**Operator handoff must be click-by-click.** When the remaining work is human (recording a demo, configuring a provider, uploading a video), write numbered steps naming the exact folder to open, the exact panel or command, the exact setting keys and values, and what to show on screen. Shorthand such as "run the demo and verify it" gets bounced back as "I do not understand what you are asking"; the fix is literal steps and a single explicit deliverable per step. If the demo video is the blocker and the environment allows it, record it yourself with `screen-demo-video` rather than handing the whole task back.

**Outbound update messages ship as one paste-ready block.** Status updates to a reviewer, admin or community go in a fenced block the user can copy in one click, not prose they must re-type. Two constraints that come up every time: many DM channels silently block links, so attach the file and refer to the repo by owner/name rather than pasting a URL; and the update must cover every track or workstream as a record of what was done, including the one that is not done, said plainly instead of padded. When the message accompanies a video, the opening line should promise something visible in it ("watch the sanctions check fail, and the verdict change") rather than describing the repository.
