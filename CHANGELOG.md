# Changelog

All notable changes to this repository are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-02

First public release. 22 skills across five categories, extracted from agent sessions and sanitized for public use.

### Added

#### dev

- `quality-pass` — pre-PR branch cleanup that preserves intended behaviour.
- `open-source-contributions-workflow` — issue triage, contention scanning, bounty market realities, superseded-PR hazard, CVE qualification. Ships `scripts/issue_contention_scan.py`.
- `open-source-launch` — ordered launch pass, 17-item checklist, README structure, repo hygiene, GitHub API automation. Ships `references/readme-polish.md`.
- `technical-project-brief` — grounded engineering brief written from code and docs. Ships `references/finding-the-repo.md`.
- `vps-service-deployment` — pre-deploy verification, env hygiene, migration protocol, tunnel architecture, headless Chromium.
- `trueforge-sdk-integration` — session, stream and approval integration. Ships `scripts/loopback-provider-shim.mjs`.
- `decentralized-intelligence-marketplaces-v2` — escrow rail, multi-miner combination, miner registration, eval-pool signing. Ships `scripts/escrow_ask.py`.
- `solana-ai-agents` — on-chain primitives, PDA delegation, treasury guardrails.
- `spatial-digital-twins` — dual-layer architecture, metric truth, reconstruction pipeline.
- `eventyay-contributions` — first-PR guide for a FOSSASIA Django project.

#### research

- `hackathon-submission-scoring` — benchmark headroom audit and scoring-aware submission design. Ships three references and a cover-sheet template.
- `gsoc-org-targeting` — slot data, scoring rules, org viability, pre-contribution.
- `industrial-workflow-opportunity-research` — industrial B2B wedge discovery from procedural forms.

#### productivity

- `executive-proposals` — narrative architecture plus print-exact PDF rendering.
- `tech-naming-and-domains` — naming archetypes and a two-stage domain verification pipeline.

#### creative

- `design-taste-frontend` — frontend design rules that resist template output.
- `papercut-video` — tactile stop-motion explainer pipeline.
- `x-social-copywriting` — threads, replies, launch posts, channel-specific formatting.

#### media

- `screen-demo-video` — headless CDP capture, honest edits, delivery packaging. Ships `scripts/cdp.mjs` and `scripts/voiceover.py`.
- `tech-motion-explainer` — motion-graphics explainer pipeline with UI snaps and procedural Foley.
- `dark-keynote-video` — dark keynote variant of the same production path.
- `video-fetch-and-audio-edit` — download, verify, inspect audio, edit or strip music.

### Infrastructure

- `install.sh` with `--list`, `--category`, `--skill`, `--dest`, `--hermes-home`, `--yes`. Detects `HERMES_HOME`, never overwrites without a prompt, prints required env vars.
- gitleaks configuration plus a CI workflow that also greps for key shapes, private key blocks and absolute home paths.
- MIT license, contributing contract for `SKILL.md` frontmatter, and this changelog.

### Security

- Every skill audited before publication: personal names, handles, project names, absolute home paths and operator-specific tooling references replaced with placeholders or environment variables.
- Credential-adjacent procedures rewritten to read `GITHUB_TOKEN` from the environment instead of scraping a helper script.
- `.env.example` files contain fake values only.
