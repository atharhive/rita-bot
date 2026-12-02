# trueforge-sdk-integration

Integration notes for driving TrueForge sessions, streams and tools from an editor extension: inline agent specs, connector lifecycle, approval enforcement in the tool handler, timeouts that survive a real tool loop, and how to point a custom provider at a local relay.

## When to use

- Building or debugging a TrueForge-backed coding agent.
- A custom provider cannot send a header TrueForge will not forward.
- Sessions, streams or approvals behave differently from the docs.

## What's inside

- `SKILL.md` — API shapes per version, session and connector rules, approval model, error-noise triage.
- `references/local-model-provider.md` — using a loopback OpenAI-compatible model behind TrueForge's network policy.
- `scripts/loopback-provider-shim.mjs` — a dependency-free relay that injects headers and keeps the upstream key in one process.
- `.env.example` — upstream base, key variable name, extra headers, port.

## Usage

```bash
UPSTREAM_BASE=https://gateway.example.com API_KEY_ENV=OPENAI_API_KEY \
  node scripts/loopback-provider-shim.mjs
```

## Install

```bash
./install.sh --skill trueforge-sdk-integration
```

## Requirements

- Node 18+ for the relay.
- A TrueForge install and a model provider you are allowed to call.
