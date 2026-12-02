---
name: decentralized-intelligence-marketplaces-v2
description: "Build, evaluate, and query decentralized AI marketplaces."
version: 1.2.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [telegraph, anjoman, bittensor, x402, evm, sepolia, mcp, evaluation, decentralized-ai]
    category: software-development
---

# Decentralized Intelligence Marketplaces & Evaluation Protocols

Workflows, cryptographic signing patterns, and execution recipes for decentralized AI inference protocols (Telegraph, Anjoman, x402 micropayments).

## When to Use
Use when developing on decentralized AI protocols (Telegraph, Anjoman, x402, Bittensor), submitting evaluation datasets to benchmark miner models, configuring agent MCP connectors, or packaging autonomous due-diligence agents.

## 1. Contributor Roles & Architecture

Decentralized inference networks operate on three primary forces:
- **Miners/Providers:** Serve live inferences for standardized tasks called **Intents** (e.g. `CONTENT_MODERATION_GENERAL`, `CODE_REVIEW_GENERAL`).
- **Evaluators:** Submit benchmark evaluation datasets (preference pairs or truth sources) used by validator cohorts to grade and rank miners.
- **Agents/Consumers:** Query the network and pay micro-fees in USDC via HTTP, x402, or MCP stdio connections.

---

### Escrow rail: the only dependable paid path (devnode, Nov 2026)

x402 `exact` fails network-wide with `settlement failed: settle request failed: ... context deadline exceeded` (bounties#214/#215). The `escrow` scheme works and costs nothing per request. Recipe from Python:

1. `POST /engine/v1/ask` (or `/engine/v1/ask/{minerId}`) with `{"intent", "params"}`; **always send a real User-Agent** — Cloudflare 403s `Python-urllib/3.x` with error 1010, which reads like a ban.
2. Pick the `accepts[]` entry with `scheme == "escrow"`. Sign `extra.message` with EIP-191 after substituting `{from}` (lowercase wallet), `{nonce}` (fresh 0x hex), `{validAfter}` (now-10), `{validBefore}` (now+55, node caps at 2 min).
3. Resend the same body with `X-PAYMENT` = base64 of `{x402Version:2, scheme:"escrow", network, payload:{signature, authorization}}` where `authorization` = `{from, to: payTo, value: <micro-USDC string>, validAfter, validBefore, nonce}`. Echo `network` and `payTo` from the chosen `accepts[]` entry verbatim; a hardcoded chain or escrow address breaks silently the moment the node offers another rail.
4. Read the receipt from `X-Payment-Response` **case-insensitively** (the node sends `X-Payment-Response`); the body also carries `cost_usd`, `signal_hash`, `miner_id`, `result`, `field_status`.
5. A failed ask is never billed; only a delivered answer is charged.

Pitfalls:
- Ready-made probe: `scripts/escrow_ask.py` pays one ask from escrow and prints cost, receipt, signal hash and the verify URL; run it before writing client code.
- `/engine/v1/ask` settles to the Diamond at `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`; deposits made to the older `0x3624EB...b99b` do **not** carry over.
- The Sepolia test USDC (`0xcc194e...Ae17`) has an open `mint(address,uint256)`, and minting it is the documented funding path for a devnet wallet rather than a shortcut; then approve + `depositUSDC` on the Diamond the ask path uses. Give `approve` a gas limit well above the ERC-20 default, since the test token can consume more than 80k.
- A fresh deposit appears in `GET /v1/ledger/account/{address}` immediately but stayed invisible to `/engine/v1/ask` for ~30-45 min (`insufficient escrow for delivery: ... balance=0`). Do not deposit twice; retry later.
- Verifiable evidence per answer: `GET /engine/v1/signal/{signal_hash}` resolves payer, miner slug, intent and timestamp.

### Combining several miners' answers

Buying the same question from several providers only helps if you check *what* each answer is about before combining them.

- **Anchor on the answer's own labels.** Responses carry self-describing fields (`market`, `node_or_zone`, `venue`, `pair`, `intent`). Match those labels against the request and set aside answers that priced a different product. A zone query can be routed to a provider serving another continent's market; the median of the two is a plausible number that is wrong.
- **Averaging is valid only inside one comparable group.** Report the group used, list every answer that was paid for and set aside, and say why. Hiding a paid-but-unused answer is indistinguishable from not buying it.
- **Agreement tolerates float noise.** Compare numbers within ~1% of the median rather than by string equality: two providers returning `24873363.78` and `24873355` for the same pool agree.
- **Missing is not good news.** A provider that returns no value for the field asked for must raise risk; never let it contribute a zero or be silently dropped from the count.
- **One source is an opinion.** With a single answering provider the verdict cannot be a pass: cap it at review and state that no corroboration was available.
- **A 200 is not an answer.** Providers return HTTP 200 with a refusal body ("Insufficient information to answer...") or with a payload for a different intent. Treat a result that lacks the requested field as no data and never let it count as corroboration.

### Buying discipline: coverage first, depth only where it changes the answer

Buying the same question from three miners by default is a 3x tax on a network whose ranking layer already exists. The defensible shape is one ask per sub-question, with depth as an exception that has a trigger and a cap.

- **One ask per claim, cheapest adequate miner.** Split the decision into the small claims it actually needs (for a credit decision: sanctions, registry, filings, identity, news, macro, FX), and buy one answer each before buying any second opinion.
- **Escalate only two cases:** two sources already disagree on the same claim, or a claim the verdict hinges on came back dead. Cap escalation in code (two claims, two extra scouts) and print the cap in the artifact so the claim "near 1x cost" is checkable.
- **A single source on a secondary claim is normal, not a defect.** It lowers confidence; it does not justify a second purchase. Reserve extra spend for the claim that can flip the decision.
- **`false` and `0` are answers, not blanks.** Blank is `None`, `""`, `[]`, `{}` only. Treating a clean screen (`matched: false`, `filing_count: 0`) as missing data turns a real finding into a fabricated gap and forces a hold; this is the worst bug class in a verification product.
- **Fail over on a hard error, stop on a payment refusal.** A failed ask is not billed, so trying the next ranked miner costs nothing and is the difference between a blind claim and an answered one. `insufficient escrow` will not improve at another miner, so stop the claim instead of burning retries.
- **Report asks made and purchases billed as separate numbers.** A failed ask logged as a purchase makes the ledger lie about spend by the exact number of failures.
- **Verify the artifact, not the memo.** A bundle carrying every fact, receipt and price plus one sha256 over the canonical payload, checked by a verifier that never imports the app, is what lets a customer audit the decision. Ship the tamper case: change one fact, the checker must print a mismatch.

### Serving an intent as a miner (Track 2b)

The miner track is a registered provider, not a demo endpoint. Full recipe — YAML shape,
intent contract discovery, bond, deployment, answer-design rules and upstream quirks — is
in `references/miner-registration.md`. The rules that bite most often:

- **Register the exact intent id, never the family.** `X_GENERAL` is callable; `X` is the
  family and receives no traffic. Confirm with
  `curl .../engine/v1/intents/<INTENT_ID> | jq '{request, response, onchain, miner_count}'`
  before writing any code: it gives the required params, the declared response fields, and
  which one is `scored`.
- **The scored field must be the true number.** Count the whole query window and cap only
  the returned lists. A count capped at the list limit reports a wrong number in the one
  field that gets graded.
- **Zero and unresolved are different answers.** `0` means "searched, found nothing";
  unresolved means "could not search". Return HTTP 200 with an honest status marker
  rather than a 5xx, and never let the two collapse.
- **Never special-case your own miner from your own app.** If the app you ship buys the
  intent you serve, no slug check and no preference table: it must win on price and
  accuracy, and you should publish a run where a competitor wins.
- **Registration queues a graded validation, not a switch.** `GET /api/miners/<id>` returns
  `answered N of M` (liveness) and `passed K of G` (accuracy), needs about 3 of 4, and says
  plainly that the fix is another `updateMiner`. The validator's questions are visible in
  your own endpoint's access log, which is the fastest way to learn which request shapes
  you refuse. See `references/miner-registration.md`.
- **Match the pool's counting convention before trusting yours.** Buy the intent from
  three or four ranked miners first: if peers cluster and you are an order of magnitude
  off, the reference is theirs, not yours.
- **Deploy, then pin, then register.** `base_url` must already serve before the
  registration lands, and the YAML URL must be pinned to a commit so the on-chain hash
  stays true.

### Truth sources are the lever for deterministic intents

A deterministic intent needs a truth source to be scoreable, and **one source is enough** (unlike preference pairs, which need 3-5 submitters). Upload a single signed row `{"label_kind":"truth_source","source":"<miner YAML text>"}` to the same evalpool endpoint; it is validated with the miner YAML schema. Use keyless public APIs (`auth.type: none`), map params with `param_map`, and pin answer fields with `intent_mapping.<INTENT>.output.<field>.path`. Rows land `admitted` and become `eligible` at the next epoch freeze.

### Track 2: Evaluation Material Dataset Generation & Upload

Evaluation pools judge miner accuracy and determine epoch ranking. Judgment intents require preference pairs (`chosen` vs `rejected`), while deterministic intents require ground-truth sources.

### Data Format Rules (evalpool-quality-v1)
Submissions must be valid JSON Lines (`.jsonl`) files where each line has:
```json
{
  "prompt": "Specific scenario prompt between 16 and 16,000 characters...",
  "chosen": "Structured, professional verdict with severity, rationale, and exact action (8 to 32,000 characters)...",
  "rejected": "Flawed verdict demonstrating common LLM failure modes: missing subtle policy breaches or false negatives...",
  "label_kind": "preference_pair",
  "provenance": {
    "source_kind": "human",
    "source_url": "https://github.com/telegraphprotocol/bounties/issues/<id>"
  }
}
```

- **Validation Gates:** Normalize all text with Unicode NFC (`unicodedata.normalize('NFC', text)`). Ensure `chosen != rejected`. Convert dictionary/list model outputs to structured text blocks before saving to avoid `.strip()` errors.
- **Model Selection & Latency:** For generating high-density preference pairs via LLM gateways, use faster instruction-tuned reasoning models (e.g. `cx/gpt-5.6-terra`) with concise prompt templates and token caps (`max_tokens: 450-700`) to prevent foreground gateway timeouts.
- **Pool Minimums:** Never hardcode a contributor threshold; query the live status endpoint and read `min_submitters`, current eligible submitters, snapshot state, and row counts from its response. Pool eligibility or snapshot activation is not equivalent to bounty acceptance or a cash reward.

### Cryptographic Signing & Upload Protocol
Uploading evaluation datasets requires zero gas. It uses an off-chain EIP-191 signature over the exact payload SHA-256 hash, so the body must be sent byte-for-byte: use a bytes payload (or `curl --data-binary`), never anything that reformats newlines, or the node hashes different bytes than you signed.

```python
import hashlib, secrets, urllib.request
from eth_account import Account
from eth_account.messages import encode_defunct

# 1. Read binary body and compute exact SHA-256
with open("dataset.jsonl", "rb") as f:
    body = f.read()
body_sha = hashlib.sha256(body).hexdigest()
nonce = secrets.token_hex(16)
chain_id = "11155111"  # Sepolia

# 2. Build canonical 5-line challenge (no trailing newline)
msg = (
    f"Telegraph eval-pool submission v1\n"
    f"intent_id: {intent_id}\n"
    f"body_sha256: {body_sha}\n"
    f"nonce: {nonce}\n"
    f"chain_id: {chain_id}"
)

# 3. Sign with EIP-191 personal_sign
signable = encode_defunct(text=msg)
signed = Account.sign_message(signable, private_key=private_key)
sig_hex = signed.signature.hex()
if not sig_hex.startswith("0x"):
    sig_hex = "0x" + sig_hex

# 4. Dispatch via POST with binary payload
url = f"https://devnode.telegraphprotocol.com/api/evalpool/submissions?intent_id={intent_id}&submitter={address}"
headers = {
    "Content-Type": "application/x-ndjson",
    "X-Evalpool-Signature": sig_hex,
    "X-Evalpool-Nonce": nonce,
    "User-Agent": "Telegraph-Contributor-Agent"
}
req = urllib.request.Request(url, data=body, headers=headers, method="POST")
resp = urllib.request.urlopen(req)
```

After upload, check accepted rows with:
```bash
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=<ADDRESS>&intent_id=<INTENT>"
```

### GitHub Bounty Workflow
To register and lock in evaluations under GitHub bounties:
1. Comment `/claim` on the bounty issue — **the command must be the entire comment body**. A claim followed by explanatory text is not parsed and registers nothing, silently; post the bare command, confirm the bot replied, then post the explanation as its own comment.
2. After uploading to devnet, comment `/progress <description with address and accepted row count>` — this one does accept a body after the command. **Order matters:** progress posted before the claim receipt exists is rejected with `Only a current claimant can post a bounty progress command. Comment /claim first.` Post the bare `/claim`, wait for the `telegraph-claim` reply, then post progress. A bare `/claim` can take a minute or two to be answered, so poll the issue rather than assuming the claim failed.
3. Submit official completion: `/submit Evaluation material. Contributor address: <0xAddress>. Intent: <INTENT_NAME>.`
4. The protocol bot will automatically transition the issue to `status:review`.

Confirm every command landed by re-reading the issue comments for a bot reply carrying `<!-- telegraph-claim user="<you>" -->` or `<!-- telegraph-progress user="<you>" -->`. An issue already in `status:review` still accepts claims because claims are non-exclusive, so a missing bot reply means the parse failed, not that the issue was closed to you.

### Claim portfolio hygiene

Claims are cheap to hold and expensive to look like you are farming, so treat the set as a portfolio with one surviving headline claim.

- **Consolidate after a pivot.** When a rewrite makes several mission claims obsolete, do not keep refreshing them to stay inside the 72-hour window. Post one plain note on each dead claim: the work consolidated into the surviving mission and its issue number, the claim can lapse, and the old runs remain committed under `evidence/`. Then automate progress only for the survivor.
- **Quote numbers you read in the same run.** A `/progress` body is a public claim: commit count, test tail and verifier output come from commands executed moments earlier in that job, never from memory or from a previous message.
- **Keep posting automation out of temp directories.** A scheduled job that shells out to a helper stored under a scratch or cache path breaks silently when that directory is pruned, and the run reports a failed precondition instead of posting. Put the helper in a persistent scripts directory and reference it by absolute path.
- **Re-grep automation after a rename.** When the project directory or repo is renamed, every job prompt that hardcodes the old path or name must be updated in the same pass, and the assistant should surface which jobs it touched. A job pointing at a dead path fails closed, which reads in chat exactly like a lapsed claim.

---

## 3. Web3 Embedded Wallets (Privy) & Faucet Constraints

When users authenticate on modern dApps (like Anjoman) via social logins (Google, Discord, X), the platform provisions an **embedded wallet** (typically via Privy).

### Pitfalls & Procedures
1. **Embedded Wallets Cannot Export Keys Directly:** In standard embedded configurations, Privy does not expose a raw private key export link in the UI to prevent user phishing. Never ask users to search for an "Export Private Key" link when Privy embedded wallets are active.
2. **Wallet and faucet safety:** Never ask the user to paste, export, import, or disclose a private key in chat, and never reuse a key found in source, logs, backups, or history. Treat any previously disclosed key as compromised; do not sign or spend with it. Explain that social-login embedded wallets and connected external wallets may have different addresses; verify the actively connected public address before a faucet action. Prefer a fresh wallet created and controlled in a secure local wallet flow, and keep its secret only in a protected local secret store.
3. **Escrow Deposit Gas Requirement & Epoch Accounting:**
   - Depositing test USDC into the Port Contract escrow (`npx @telegraphprotocol/telegraph-protocol-mcp fund <amount> --yes`) requires a small amount of **Sepolia ETH** (<0.001 ETH) to pay gas for ERC-20 approval and `depositUSDC`.
   - On-chain deposits reflect on the Diamond contract immediately (`status: 0x1`), but off-chain node routers index and release spendable escrow balances at epoch boundaries (hourly). If an ask returns `insufficient escrow for delivery`, wait for the next epoch turnover or verify indexer sync.

---

## 4. Native MCP Client Integration

Telegraph provides an official Model Context Protocol server (`@telegraphprotocol/telegraph-protocol-mcp`) that exposes 8 core tools (`telegraph_ask`, `telegraph_find_intents`, `telegraph_account`, `telegraph_ranking`, etc.).

### Adding to Hermes Agent
Configure the server with stdio transport and a dedicated fresh test wallet. Source the secret through a protected local secret-management flow supported by the runtime; do not place a raw private key in shell arguments, chat, source, logs, or versioned config. Confirm secret-file/config permissions and verify the configured public address before enabling any paid request. If the available setup flow would expose the secret in process arguments or history, stop and choose a safer secret-injection method rather than pasting it into a command.

### Wallet File Schema
The `@telegraphprotocol/telegraph-protocol-mcp` package expects `~/.telegraph/wallet.json` to have a camelCase `privateKey` property (`"0x..."`):
```json
{
  "address": "0x...",
  "privateKey": "0x..."
}
```
If `privateKey` is missing or named `private_key`, the CLI reports `~/.telegraph/wallet.json cannot be read`.

### Tool Invocation Syntax
When invoking `telegraph_ask`, the tool accepts parameter `question` (string, plain text) or `intent` (string) with `params` (object). Passing `query` directly causes `Give a question, or an intent with params`.

---

## 5. Track 3: Apps & Agents Packaging & Presentation Standards

For this user, ask before major or irreversible choices and present a small set of explicit options. Routine implementation and verification inside the approved scope can proceed without interrupting; spending funds, signing or moving assets, public claims/submissions, choosing a mission that affects team commitments, or destructive repository/history changes require a clear approval gate.

When building or presenting an autonomous agent for a Telegraph hackathon:
1. **Make reproducibility the product:** Implement one narrow realistic workflow first; let a reviewer run a fresh input, inspect the result, exercise a failure case, and reproduce it from clear setup steps.
2. **Verify before selecting an Intent:** Query the live canonical Intent catalogue, inspect exact names and schemas, lifecycle/evaluation status, available miners, and current prices. A nonzero miner count or registered lifecycle alone does not mean there is an active evaluator or callable paid path.
3. **Bound spending before execution:** Read prices and payment terms from live responses; set explicit per-request and daily limits; show the quoted/actual cost and require explicit authorization before irreversible or paid requests. Never assume a fixed price or fabricate successful settlement evidence.
4. **Separate claim, implementation, and proof:** Distinguish GitHub issue state, evalpool row eligibility/snapshot status, testnet integration, actual paid request/accounting, prize eligibility, and received payout. Verify each from its authoritative endpoint; do not describe old hashes as live-verifiable after a fresh lookup returns not found.
5. **Secure wallet handling:** Never place a private key in source, command-line arguments, README, logs, or chat. Read it only from a protected secret store at execution time, use a fresh wallet for demonstrations, and treat historically exposed keys as compromised.
6. **Keep documentation factual:** State current capabilities and limitations plainly; list a signal or receipt only after independently rechecking it against the current public endpoint. Do not claim multiple independent miners or cryptographic validator corroboration without evidence.
7. **Presentation conventions:** Use a concise, problem-first thesis and a clean one-word project name where naming is requested. Include `.env.example`, license, `.gitignore`, and deterministic run/test instructions without embedding credentials.

See `references/hackathon-apps.md` for the evidence-first product workflow, safe paid-query gate, and current-status verification checklist.
