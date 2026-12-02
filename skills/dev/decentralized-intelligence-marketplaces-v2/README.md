# decentralized-intelligence-marketplaces-v2

Working notes for buying and selling inference on a decentralized marketplace: the escrow rail that actually settles, how to combine several miners' answers, how to serve an intent as a miner, and how to sign and upload evaluation data so it survives verification.

## When to use

- Paying for an answer and needing the receipt to be verifiable.
- Registering as a miner, or uploading an evaluation dataset.
- Deciding how much coverage to buy before the answer stops changing.

## What's inside

- `SKILL.md` — contributor roles, escrow flow, multi-miner combination, buying discipline, miner registration, eval-pool data format rules, and the signing and upload protocol.
- `scripts/escrow_ask.py` — pays one ask from escrow and prints the evidence; run it before building anything, because it proves the paid path and receipt format on the node you intend to use.
- `references/miner-registration.md`, `references/hackathon-apps.md`.
- `.env.example` — node URL, throwaway wallet key, per-ask cap.

## Usage

```bash
pip install eth-account
python3 scripts/escrow_ask.py CRYPTO_PRICE_USD '{"symbol":"ETH"}'
```

Exit codes: `0` answered, `2` payment refused (nothing charged), `3` network error.

## Install

```bash
./install.sh --skill decentralized-intelligence-marketplaces-v2
```

## Requirements

- `python3` and `eth-account`.
- A throwaway wallet with a small testnet balance. Never a funded mainnet key.
