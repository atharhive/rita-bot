# Rita Bot

A collection of agent skills written for [Hermes Agent](https://github.com/NousResearch/hermes-agent): the procedures, pitfalls and small scripts that came out of real work rather than a template. Every skill follows the [agentskills.io](https://agentskills.io) `SKILL.md` convention, so it loads as procedural memory for an agent that supports that format.

Nothing here contains credentials, memory files, chat history or personal paths. Values that used to be personal are placeholders you fill from your own environment. See [SECURITY.md](SECURITY.md) if you find something that slipped through.

## Catalog

### dev

| Skill | What it does |
| --- | --- |
| [quality-pass](skills/dev/quality-pass) | Shrinks and cleans a branch before a pull request without changing behaviour |
| [open-source-contributions-workflow](skills/dev/open-source-contributions-workflow) | Picks claimable upstream issues, avoids superseded-PR traps, ships PRs |
| [open-source-launch](skills/dev/open-source-launch) | 17-item audit that turns a working repo into a public one |
| [technical-project-brief](skills/dev/technical-project-brief) | Grounded engineering brief for a repo, written from code and docs |
| [vps-service-deployment](skills/dev/vps-service-deployment) | Container deploys on a Linux VPS with tunnels and no open ports |
| [trueforge-sdk-integration](skills/dev/trueforge-sdk-integration) | Sessions, streams, approvals and local providers for TrueForge |
| [decentralized-intelligence-marketplaces-v2](skills/dev/decentralized-intelligence-marketplaces-v2) | Buying and selling inference on an escrowed marketplace |
| [solana-ai-agents](skills/dev/solana-ai-agents) | On-chain agent primitives and treasury guardrails on Solana |
| [spatial-digital-twins](skills/dev/spatial-digital-twins) | Honest metric geometry, splats and navmesh in WebGL |
| [eventyay-contributions](skills/dev/eventyay-contributions) | First PR in fossasia/eventyay, including the traps |

### research

| Skill | What it does |
| --- | --- |
| [hackathon-submission-scoring](skills/research/hackathon-submission-scoring) | Audits a judged benchmark, then designs the entry that scores |
| [gsoc-org-targeting](skills/research/gsoc-org-targeting) | Picks GSoC orgs from slot data instead of enthusiasm |
| [industrial-workflow-opportunity-research](skills/research/industrial-workflow-opportunity-research) | Finds industrial B2B wedges where paperwork diverges from reality |

### productivity

| Skill | What it does |
| --- | --- |
| [executive-proposals](skills/productivity/executive-proposals) | Founder-level proposals, printed through Chromium to exact PDF |
| [tech-naming-and-domains](skills/productivity/tech-naming-and-domains) | Names a product and verifies domains without WHOIS hangs |

### creative

| Skill | What it does |
| --- | --- |
| [design-taste-frontend](skills/creative/design-taste-frontend) | Frontend design rules that keep output from reading as generated |
| [papercut-video](skills/creative/papercut-video) | Tactile stop-motion explainer pipeline |
| [x-social-copywriting](skills/creative/x-social-copywriting) | Threads, replies and launch posts that survive X |

### media

| Skill | What it does |
| --- | --- |
| [screen-demo-video](skills/media/screen-demo-video) | Headless CDP capture of a real app, narrated and honestly edited |
| [tech-motion-explainer](skills/media/tech-motion-explainer) | Tech motion-graphics reels: UI snaps, Foley, no music |
| [dark-keynote-video](skills/media/dark-keynote-video) | Dark keynote reels in an Apple/Vercel visual language |
| [video-fetch-and-audio-edit](skills/media/video-fetch-and-audio-edit) | Downloads video, inspects audio, edits or strips the music |

22 skills across five categories.

## Install

One line, all skills:

```bash
git clone https://github.com/atharhive/rita-bot.git ~/rita-bot && ~/rita-bot/install.sh
```

Install one category, or one skill:

```bash
~/rita-bot/install.sh --category dev
~/rita-bot/install.sh --skill quality-pass
~/rita-bot/install.sh --list
```

The installer writes to `${HERMES_HOME:-$HOME/.hermes}/skills/rita-bot/<category>/<skill>`. It detects `HERMES_HOME`, prints the env vars each installed skill reads, and refuses to replace an existing skill without a prompt (`--yes` to overwrite, `--dest PATH` to install elsewhere).

## Install by asking an agent

Any Hermes agent can do this without you typing shell:

> Clone https://github.com/atharhive/rita-bot into ~/rita-bot, run ./install.sh --list, then install the dev category and tell me which environment variables it needs.

Or install a single skill by hand: copy `skills/<category>/<skill>/` into `$HERMES_HOME/skills/` anywhere you like. Nested directories are discovered, so no config edit or restart is required.

## Environment variables

Skills that need credentials read them from the environment and ship a `.env.example` with fake values:

- `dev/open-source-contributions-workflow`, `dev/open-source-launch`, `dev/technical-project-brief` — `GITHUB_TOKEN`
- `dev/decentralized-intelligence-marketplaces-v2` — `TELEGRAPH_NODE`, `TELEGRAPH_PRIVATE_KEY`, `TELEGRAPH_MAX_USD`
- `dev/trueforge-sdk-integration` — `UPSTREAM_BASE`, `API_KEY_ENV`, `OPENAI_API_KEY`, `EXTRA_HEADERS`, `PORT`, `HOST`
- `dev/vps-service-deployment` — `TUNNEL_TOKEN`
- `media/screen-demo-video` — optional `ELEVENLABS_API_KEY`

Copy the example, fill real values, and keep the result out of git. `.gitignore` and the CI scan both block `.env`.

## Format

Each skill is a directory with a `SKILL.md` (YAML frontmatter plus the procedure), a `README.md` for humans, and optional `scripts/` and `references/`. See [CONTRIBUTING.md](CONTRIBUTING.md) for the frontmatter contract.

## Security

Do not open an issue with a secret in it. The process is in [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
