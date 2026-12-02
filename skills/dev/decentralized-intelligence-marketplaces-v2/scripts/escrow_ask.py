#!/usr/bin/env python3
"""Pay one Telegraph ask from escrow and print the evidence.

Run this before building anything: it proves the paid path, the account balance and the
receipt format for the node you intend to use.

    python3 escrow_ask.py CRYPTO_PRICE_USD '{"symbol":"ETH"}'
    python3 escrow_ask.py CRYPTO_PRICE_USD '{"symbol":"ETH"}' 32005   # pin a miner id

Environment:
    TELEGRAPH_NODE      default https://devnode.telegraphprotocol.com
    TINA_PRIVATE_KEY    else ~/.telegraph/wallet.json ("privateKey")
    TELEGRAPH_MAX_USD   per-ask cap, default 0.05

Exit codes: 0 answered, 2 payment refused (nothing charged), 3 network error.

Notes that cost time when rediscovered:
  - Always send a real User-Agent; Cloudflare 403s Python's default with error 1010.
  - The signing message uses the wallet address lowercased.
  - The receipt header is X-Payment-Response; match headers case-insensitively.
  - A failed ask is never billed, so a refusal is safe to retry.
"""

from __future__ import annotations

import base64
import json
import os
import secrets
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from eth_account import Account
from eth_account.messages import encode_defunct

NODE = os.environ.get("TELEGRAPH_NODE", "https://devnode.telegraphprotocol.com").rstrip("/")
UA = "telegraph-escrow-probe/1.0"


def wallet() -> Account:
    key = os.environ.get("TINA_PRIVATE_KEY") or os.environ.get("TELEGRAPH_PRIVATE_KEY")
    if not key:
        data = json.loads((Path.home() / ".telegraph" / "wallet.json").read_text())
        key = data.get("privateKey") or data.get("private_key")
    if not key:
        raise SystemExit("no key: set TINA_PRIVATE_KEY or create ~/.telegraph/wallet.json")
    return Account.from_key(key if key.startswith("0x") else "0x" + key)


def post(path: str, payload: dict, headers: dict | None = None):
    h = {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": UA}
    if headers:
        h.update(headers)
    req = urllib.request.Request(
        NODE + path, data=json.dumps(payload).encode(), headers=h, method="POST"
    )
    try:
        r = urllib.request.urlopen(req, timeout=120)
        return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def receipt(headers: dict) -> dict | None:
    for name, raw in headers.items():
        if name.lower() in ("x-payment-response", "payment-response") and raw:
            try:
                return json.loads(base64.b64decode(raw))
            except Exception:
                return {"raw": raw}
    return None


def usd(price) -> float:
    if isinstance(price, (int, float)):
        return float(price) / 1e6 if price > 100 else float(price)
    text = str(price or "").strip()
    micro = not text.startswith("$")
    text = text.lstrip("$")
    try:
        value = float(text)
    except ValueError:
        return 0.0
    return value / 1e6 if micro and value > 100 else value


def main() -> int:
    intent = sys.argv[1] if len(sys.argv) > 1 else "CRYPTO_PRICE_USD"
    params = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {"symbol": "ETH"}
    miner = sys.argv[3] if len(sys.argv) > 3 else None
    cap = float(os.environ.get("TELEGRAPH_MAX_USD", "0.05"))
    path = f"/engine/v1/ask/{miner}" if miner else "/engine/v1/ask"
    body = {"intent": intent, "params": params}
    acct = wallet()

    status, _, raw = post(path, body)
    if status != 402:
        print(f"HTTP {status} without a payment challenge:")
        print(raw.decode(errors="replace")[:800])
        return 3

    accept = next((a for a in json.loads(raw).get("accepts", []) if a.get("scheme") == "escrow"), None)
    if not accept:
        print("no escrow option offered; x402 exact needs the facilitator, which is often down")
        return 2

    price = usd(accept.get("price") or accept.get("amount"))
    if price > cap:
        print(f"refusing: ${price:.4f} is over the ${cap:.2f} cap")
        return 2

    now = int(time.time())
    auth = {
        "from": acct.address.lower(),
        "to": accept["payTo"],
        "value": str(int(round(price * 1_000_000))),
        "validAfter": str(now - 10),
        "validBefore": str(now + 55),
        "nonce": "0x" + secrets.token_hex(32),
    }
    message = (
        accept["extra"]["message"]
        .replace("{from}", auth["from"])
        .replace("{nonce}", auth["nonce"])
        .replace("{validAfter}", auth["validAfter"])
        .replace("{validBefore}", auth["validBefore"])
    )
    sig = acct.sign_message(encode_defunct(text=message)).signature
    sig_hex = sig.hex() if isinstance(sig, (bytes, bytearray)) else str(sig)
    if not sig_hex.startswith("0x"):
        sig_hex = "0x" + sig_hex
    envelope = {
        "x402Version": 2,
        "scheme": "escrow",
        "network": accept["network"],
        "payload": {"signature": sig_hex, "authorization": auth},
    }
    header = base64.b64encode(json.dumps(envelope).encode()).decode()

    status, headers, raw = post(path, body, {"X-PAYMENT": header})
    data = json.loads(raw)
    if status != 200:
        print(f"refused, nothing charged: HTTP {status}")
        print(str(data.get("reason") or data.get("error"))[:400])
        return 2

    print(json.dumps({
        "payer": acct.address,
        "intent": data.get("intent"),
        "miner": f"{data.get('miner_name')} (id {data.get('miner_id')})",
        "cost_usd": data.get("cost_usd"),
        "signal_hash": data.get("signal_hash"),
        "receipt": receipt(headers),
        "result": data.get("result"),
    }, indent=2))
    print(f"\nverify: curl -s {NODE}/engine/v1/signal/{data.get('signal_hash')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
