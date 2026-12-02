# Hackathon Apps: Evidence-First Delivery

Use this workflow for Telegraph Apps & Agents submissions and paid protocol integrations.

## 1. Establish the current rubric and target

1. Fetch the current official mission catalogue and rules; extract acceptance tests, deadline, network requirements, and prize/payment caveats.
2. Pick one mission and one user workflow with a measurable useful outcome. Avoid broad multi-intent demos until the first workflow is reproducible.
3. Inspect the mission issue and its full comments before claiming or posting progress. Check whether it is open, already claimed, and what evidence and reward terms are recorded. Never assume a closed legacy issue migrated a contribution to a new mission.

## 2. Verify the protocol path before implementing it

1. Fetch the live canonical Intent catalogue from the protocol node.
2. For the selected exact `intent_name`, inspect its schema, lifecycle state/reasons, evaluator/adapter availability, miner count, and relevant price/quote information.
3. Confirm the request shape against the schema, not examples or stale README commands. Registered Intent names and nonzero miner counts do not prove the Intent is currently callable or evaluable.
4. Check applicable wallet/network balance, payment rail, per-request maximum, and daily spend cap without printing secrets.
5. If the live path, quote, or secret safety cannot be established, keep paid execution disabled and deliver a dry-run or simulation clearly labeled as such.

## 3. Build the smallest judgeable application

1. Provide one realistic fresh input and a useful result.
2. Make uncertainty and missing/conflicting evidence visible; allow `UNKNOWN` instead of forcing binary certainty.
3. Include cost and network labeling based on observed data, plus explicit spending controls.
4. Add a benign case, ambiguous/unverifiable case, and failure case. Test that a failure never becomes a fabricated success or stale receipt.
5. Make setup deterministic, minimize prerequisites, document configuration, and ensure tests do not spend funds.

### Scoring rules that survive review

Keep the decision in pure functions with no I/O, so thresholds are unit-testable and the memo can quote them:

- Extract each answer field and record how many answering providers did **not** supply it. That count feeds risk; it never becomes a silent zero.
- Compute agreement from the values actually supplied, then add fixed penalties for missing fields and for a single-source run, so the score reflects the evidence and not only the market.
- Band the score (pass / review / reject) so the same arithmetic yields both a decision and a reason list, never a bare number.
- When the verdict is arithmetic (margin, deviation, ratio), print the inputs and the computation in the memo so a reviewer can redo it by hand.
- Write the memo with verdict, reasons, cost actually charged, per-ask receipts and signal hashes, the answers that were paid for but set aside, and a short limits paragraph. A memo without limits reads as a marketing claim.
- Ship a verifier script that re-resolves every stored `signal_hash` against the node and compares payer, miner and intent, and run it before publishing. It turns "trust our receipts" into "check them yourself", and it is the cheapest evidence check available.
- Keep the suite offline: give the payment path a fake transport so caps, refusals and receipt parsing are exercised without spending.

## 4. Execute paid requests only with a verified gate

Before a paid request, verify the exact schema, current quoted cost, selected provider availability, wallet/network, spending authorization, and configured hard limits. Send the minimum request count necessary. Capture raw response data securely, then independently verify the returned signal/receipt/accounting record using the current public API. A successful HTTP status alone is not proof of settlement. Do not retry a potentially non-idempotent paid request blindly; inspect its status first.

Do not accept a private key in chat. Never use secrets committed in source or exposed in earlier messages. Load secrets from protected local storage/environment and redact all diagnostics.

## 5. Report and submit accurately

Keep these states separate in reports:

- GitHub claim/review/closed state.
- Evaluation-row status and pool snapshot/submitter threshold.
- App testnet or production integration status.
- Paid request and accounting/receipt verification.
- Competition eligibility, prize decision, and actual payout.

Check the authoritative source for each statement immediately before publishing. A closed issue may retain history while work is redirected; verify the new mission mapping explicitly. Historical proof must not be called live when its current verification endpoint returns not found.

## 6. Write the submission pack before deadline week

Eligibility lives in the official form, not in the repository: a GitHub comment or a passing test is not an entry. Draft the paste-ready pack early, in the repo, so submitting is a copy job rather than a writing task under time pressure.

- Project details: track, project name, chosen missions or intents, reviewer-access link, and the account that starred the bounties repo (usually required for every track).
- A 2-5 minute demo script: problem, the priced request, the returned intelligence, cost, the completed result, how to try it, plus one failure case. Write it as a shot list with the exact commands so recording is mechanical.
- How to run it: prerequisites, configuration, sample request, expected result, the real network used, spending limits, and known limitations.
- Evidence links: committed runs with receipts, the verifier output, tests, and evaluation material.
- A public summary and, where the form asks, short commercial answers (who it is for, what it improves, what works today, why someone would adopt it, how to try it).
- Showcase permission choices.

When entering more than one track, assemble a separate entry per track: the form is per entry, and one app plus one pool contribution are two entries, not one.
