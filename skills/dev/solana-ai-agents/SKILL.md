---
name: solana-ai-agents
description: "Use when building AI agents or on-chain systems on Solana."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [solana, ai-agents, anchor, token-2022, transfer-hook, defai, mcp, blinks]
    category: software-development
---

# Solana AI Agents

Architectural standards, runtime protocols, and security guardrails for developing autonomous AI agents operating on the Solana blockchain.

## 1. When to Use

- Building autonomous AI agents that hold wallets and execute transactions on Solana (trading, rebalancing, liquidations).
- Implementing machine-to-machine micropayments using HTTP 402, Solana Pay, or Model Context Protocol (MCP).
- Designing on-chain safety firewalls using Token Extensions (Token-2022 Transfer Hooks).
- Developing Solana Actions and Blinks for AI agent interactions.
- Inscribing verifiable AI reasoning or datasets using Solana State Compression (Concurrent Merkle Trees).

---

## 2. Core Solana Native Primitives

### Sub-Second Reactive Loops (~400ms)
Unlike 12-second EVM block times, Solana's 400ms slot time enables real-time transaction simulation and reactive agent execution. Always poll WebSocket Geyser feeds (or Helius RPC webhooks) rather than REST polling to achieve sub-slot agent response times.

### Token Extensions (Token-2022) Transfer Hooks
Never rely strictly on off-chain wallet alert popups for autonomous agent safety; prompt injection bypasses visual UI gates.
- Implement the SPL `TransferHook` interface (`spl-transfer-hook-interface`) on Token-2022 mints.
- In the on-chain Transfer Hook program, mandate a Cross-Program Invocation (CPI) that validates:
  1. Transfer velocity limits per slot/hour defined in a Program Derived Address (PDA).
  2. Fresh cryptographic safety permit signed by an AI transaction simulation sentinel.
  3. Recipient blacklist checks against known drainers and honeypots.

### HTTP 402 & Machine Micropayments
Revive the `402 Payment Required` standard for machine-to-machine API queries:
1. Wrap MCP tool endpoints in a reverse proxy. When an agent requests a capability, respond with HTTP status 402, headers containing recipient public key, price in micro-USDC, and a Solana Pay transaction link.
2. The calling agent wallet signs and broadcasts the micro-transaction.
3. The server confirms the signature via `getSignatureStatus` in 400ms and streams the inference response.

---

## 3. Autonomous Treasury & Invariant Safety Guardrails

### PDA Scoped Delegation
Never give an LLM direct custody of admin private keys. Place treasury funds in an Anchor PDA vault and issue an ephemeral session keypair to the agent with strict mathematical constraints:
- **Max Drawdown Velocity:** The smart contract validates pre-trade and post-trade portfolio value via Pyth or Switchboard oracle feeds. If a trade causes a drawdown exceeding 2% in a rolling 1-hour window, the transaction reverts.
- **DEX Whitelisting:** Restrict agent CPI swap instructions strictly to verified liquidity pool program IDs (e.g. Orca Whirlpools, Raydium CPMM).
- **Self-Healing Circuit Breaker:** If an agent records 3 consecutive failing trades or market volatility exceeds statistical bounds, the contract sets `is_frozen = true`, revoking the agent's session key and moving liquid capital into lending vaults (e.g. Kamino).

---

## 4. Verifiable AI & State Compression

### Proof of Thought (Concurrent Merkle Trees)
To prove algorithmic accountability without prohibitive storage costs:
- Canonicalize model inputs, weights checksum, chain-of-thought tokens, and the decision into a deterministic JSON object.
- Compute the SHA-256 leaf hash.
- Append the leaf to an on-chain Concurrent Merkle Tree via SPL Account Compression (`spl-account-compression` / Bubblegum). A depth-20 tree stores over 1,000,000 reasoning proofs on Solana for less than $1 total cost (~$0.000005 per reasoning step).

---

## 5. Pitfalls & Anti-Patterns

- **Rent-Exemption Minimum Failure:** On Solana, newly created token accounts or PDA state accounts must hold enough lamports to be rent-exempt (typically ~0.00089 SOL). Micro-transactions that fail to account for rent-exemption will fail with uninformative RPC errors.
- **Extra Account Resolution in Transfer Hooks:** When transferring tokens from a Token-2022 mint with a Transfer Hook, the client must resolve all additional accounts required by the hook program (via `getTransferCheckedWithTransferHookInstructionAsync` or `createTransferCheckedWithTransferHookInstruction`). Failing to pass extra accounts causes `Custom(0)` CPI execution failure.
- **Indirect Prompt Injection Wallet Drains:** Agents parsing user comments, tweets, or external metadata can be tricked into signing transactions that transfer ownership. Always bind spending limits to Anchor PDA invariant programs rather than relying on LLM system prompt compliance.
- **The "Web2 Wrapper Sin":** Hackathon judges reject projects where AI is just a chatbot calling `@solana/web3.js`. Ensure AI performs semantic evaluation or simulation, and Solana provides unbypassable on-chain settlement, ownership, or CPI enforcement.
