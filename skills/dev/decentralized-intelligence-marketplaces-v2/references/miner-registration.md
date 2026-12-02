# Serving an intent as a miner (Telegraph)

The third track is not a demo app: it is a registered provider that the network routes
real paid asks to. This is the end-to-end recipe, including the parts that cost money or
take the miner offline if you get them wrong.

## 1. Read the intent contract before writing code

The node publishes the full contract for one intent:

```bash
curl -s https://devnode.telegraphprotocol.com/engine/v1/intents/REGULATORY_FILING_MONITOR_GENERAL \
  | jq '{request, response, onchain, miner_count}'
```

It returns the request params (names, types, required), the response fields with which
one is `scored`, the on-chain slot layout, and the current `miner_count`. Note the shape:

- `request.params[]` — what the node will send you.
- `response.fields[]` — what you must return; `off_chain: true` fields are free-form,
  `scored: true` is the number the evaluators grade.
- `onchain.response[]` — the same fields with `slot`, `index`, `decimals`, `range`.
  A value outside `range`, or a float where `decimals: 0`, is rejected at settlement.

Intent names are exact. `REGULATORY_FILING_MONITOR` is the family;
`REGULATORY_FILING_MONITOR_GENERAL` is the callable intent. Registering the family name
produces a miner that never receives traffic.

## 2. The YAML is the registration document

Shape that validates (`version: "1"`, exact keys):

```yaml
version: "1"
kind: miner
id: 20261124              # any unique integer
slug: colony-filings
protocol: generic
name: Colony Filings Desk
description: >-
  What it answers, and what it refuses. One paragraph; this is what a buyer reads.
base_url: https://<live-endpoint>     # must already be serving before you register
rate_limit_per_sec: 2
cache_ttl_sec: 3600
circuit_threshold: 5
circuit_cooldown_seconds: 60
docs:
  repository: https://github.com/<user>/<repo>
limitations:
  - code: MAX_PARAM_LENGTH
    message: entity and period must be at most 256 characters
    param: entity
    property: length
    value_num: 256
    operator: lte
errors:
  message_path: error
endpoints:
  - path: /filings
    external_path: /filings
    method: POST
    description: What the endpoint does, in the buyer's terms.
    intents: [REGULATORY_FILING_MONITOR_GENERAL]
    params:
      body:
        required:
          - name: entity
            type: string
            intents: ["*"]
            description: The company or issuer.
intent_mapping:
  REGULATORY_FILING_MONITOR_GENERAL:
    endpoint: /filings
    input:
      entity: { from: entity }
      period: { from: period }
    output:
      entity: { path: entity }
      filing_count: { path: filing_count }
      filings: { path: filings }
      urls: { path: urls }
semantics:
  supported_intents:
    - REGULATORY_FILING_MONITOR_GENERAL
```

`input` maps intent params to your JSON body fields; `output` maps each declared response
field to a JSON path in your reply. Any declared field missing from `output` is a
malformed answer even if your body contains it under another name.

## 3. Pin the YAML to a commit, then register

- Commit the YAML to the repo and register the URL of the **commit-pinned** raw file, not
  `main`. The on-chain record stores a hash of those bytes; editing the live file later
  silently invalidates the registration.
- Registration is a one-shot on-chain call with a bond paid in **test USDC**, not in the
  protocol token: 1.00 USDC for the first intent, 0.10 for each extra one, taken by
  `transferFrom` at registration and refunded on deregistration. Approve the Diamond first,
  or the registration reverts with `ERC20: insufficient allowance` even though the wallet
  balance is fine.
- **Budget gas from measurement, not from an ERC-20 default.** On the Sepolia test USDC,
  `approve` needs about 128k (a 120k limit reverts); `registerMiner` consumed more than
  1.16M and succeeded at 3M. A gas-starved registration returns status `0x0` with no logs,
  which looks exactly like malformed calldata: before touching the arguments, replay the
  same call with `eth_call` at the failing block — if it returns the id there, the calldata
  was right and only the gas limit was wrong. Simulating first also shows the registration
  id you are about to receive.
- A registration that lands during a node rebuild may never index (`/api/miners/<id>`
  stays "not found" while the transaction is on chain). The recovery is `updateMiner`
  against the same registration, not a second registration. Check both surfaces before
  believing it is live: `/api/miners/<id>` **and** the intent's `miners[]` containing your
  slug — a successful transaction is not indexed, and an unindexed miner earns nothing.

## 4. Validation is graded, and your own access log shows the questions

Registration does not put you in the pool; it queues a graded validation. The verdict
arrives at `GET /api/miners/<id>` and reads like:

```
activation_status: rejected
rejection_reason: failed validation for <INTENT>: answered 5 of 5;
  1 of 4 graded answers scored at least halfway from the known-bad to the
  known-good answer; needs 3. This will NOT be retried: fix the miner and
  re-submit the registration with updateMiner().
```

- **Read the rejection as two numbers.** `answered N of M` is liveness; `passed K of G` is
  accuracy. A miner can be perfectly live and score 1 of 4, which means the answers are
  the wrong quantity — not that the endpoint is broken.
- **The questions are in your server log.** The validator calls your real endpoint with
  real params, so the access log (or the per-request lines your handler prints) shows the
  exact `(entity, period)` pairs it asked and which ones you refused. That is faster than
  any docs: the log revealed `November 2026`, `Q3 2023` and a bare `2026-10-21` were being
  rejected by a parser that only knew "last N months".
- **Support the period shapes a validator uses, not just the shapes you would type:**
  `last 12 months` / `past 90 days`, `November 2026`, `Q3 2023`, `2025`, `FY2025`,
  `since 2024-01-01`, `2024-01-01 to 2024-12-31`, and a single ISO date. Strip a trailing
  ticker in brackets (`Apple (AAPL)` -> `Apple`) before searching.
- **Re-submission is free and repeatable.** `updateMiner` costs no extra bond when the
  intent set is unchanged, and it mints a **new** registration id while marking the old
  one `deregistered` — poll every id you have created, not the first one.

## 5. Match the pool's counting convention before you trust your own definition

Two implementations can both be "correct" and score differently, because the graded
answer is whatever the evaluator's reference says. Buy the intent as a consumer first:

```bash
# ask 3-4 ranked miners the same question and compare their counts
GET /engine/v1/intents/<INTENT>          # pick miners[]
POST /engine/v1/ask/<minerId>  {"intent":..., "params":{"entity":"Apple Inc.","period":"last 12 months"}}
```

If every peer returns a number in one band and you return an order of magnitude more,
your definition is the outlier. In this case peers answered Federal Register publication
counts (~41 for Apple) while an SEC issuer-filings count was ~95, and a phrase-quoted
search ("Apple Inc.") reproduced the peer number exactly where an unquoted AND search
gave 130. Align to the convention; keep the extra detail in off-chain fields.

## 6. Answer design rules that decide whether the miner scores

- **Never fail the whole answer on one upstream.** Each upstream gets its own timeout and
  its own error path; a 5xx to the node counts as a zero.
- **Return an honest `unresolved`, not an error.** HTTP 200 with the declared fields and a
  status marker beats a 500. Put the status where the schema allows: a dedicated body
  field if one exists, otherwise a response header such as `X-Miner-Status`.
- **Zero and unresolved are different answers.** `0` means "searched the window, found
  nothing"; unresolved means "could not search". Collapsing them is the failure the whole
  miner exists to avoid, and it is invisible to the caller.
- **The scored field must be the true number.** Count the whole window and cap only the
  *lists* you return. Capping the count at the listing limit reports a wrong number in the
  one field that is graded — Apple had 95 filings and was reported as 50.
- **Do not count adjacent evidence as the answer.** Full-text mentions of a company inside
  other companies' filings are not that company's filings. Report them, do not count them.
- **Pick intents answerable from a feed, not from prose.** Structured public APIs (SEC
  EDGAR, ECB, exchange rates) can be graded; opinion-shaped intents need an evaluator
  adapter you do not have.

## 7. Deploy before you register

`base_url` must serve `/health` and the mapped endpoint before the registration
lands. Minimum viable shape: one stdlib HTTP server, a small TTL cache keyed on the
request params, a `200` on the mapped path, and a 4 KB body cap. Bind to localhost and put
a tunnel in front if the box has no public address; record which tunnel URL the YAML pins.

## 8. Do not special-case your own miner in your own app

When the app you ship also buys the intent you serve, the miner must win on price and
accuracy like anyone else. No slug check, no preference table, no fallback to it. The memo
should already name the miner that answered, so publish a run where a competitor wins —
that is what makes the track credible rather than self-dealing.

## 9. Upstream sources that punish careless clients

- **SEC EDGAR blocks generic `urllib`/`python-requests` User-Agents with HTTP 403.** Send a
  UA with a name and a contact: `"Colony Filings Miner contact@example.com"`. The same rule
  applies to `data.sec.gov/submissions/CIK##########.json` and
  `efts.sec.gov/LATEST/search-index`.
- Cache the daily indexes (`company_tickers.json`) on disk for 24h; they are large and
  change once a day.
- Parse the caller's free-text window explicitly and refuse anything unrecognised before
  any upstream call. A defaulted window returns a confident count for the wrong dates.
- **A zero-result payload may omit the results array entirely.** The Federal Register API
  returns `{"description": ..., "count": 0}` with no `results` key when nothing matches.
  Treating a missing array as a malformed response turns a real zero into `unresolved` and
  costs a graded answer: require `count`, default the list (`payload.get("results") or []`).
