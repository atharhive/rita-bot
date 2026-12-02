# solana-ai-agents

Architecture notes for agents that live on Solana: what the chain gives you for free (sub-second slots, Token-2022 hooks, HTTP 402 micropayments) and the guardrails that stop an autonomous treasury from draining itself.

## When to use

- Designing an on-chain agent, a paid API, or a machine-to-machine payment loop on Solana.
- Reviewing a treasury or delegation design for failure modes.

## What's inside

`SKILL.md` covers reactive loops at slot speed, Token-2022 transfer hooks, HTTP 402 flows, PDA-scoped delegation, verifiable execution via concurrent Merkle trees, state compression, and the anti-patterns that look clever and lose funds.

## Install

```bash
./install.sh --skill solana-ai-agents
```

## Requirements

None to read. Building against it needs a Solana toolchain and an RPC endpoint.
