# Benchmark headroom audit — recipes

Use when a judged contest ships an automated scorer and the ask is to win the
automated criterion outright, or to decide whether that is even possible.

## 1. Pull the rules and the scorer

```bash
curl -sL -o ps.pdf "<problem statement pdf url>"
pdftotext -layout ps.pdf ps.txt
```

The PDF usually carries the points table, deliverable list, timeline and the
scoring formula that the web page omits. Read it before the page, and note the
declared evaluation set size and protocol.

## 2. Find the starter kit

The kit normally ships `evaluate.py` (or `harness.py`), the dataset and a
baseline agent. It is frequently committed verbatim by other entrants, so a repo
search finds it even when the link is behind a login:

```bash
curl -s "https://api.github.com/search/repositories?q=<problem+statement+slug>&sort=updated&per_page=50"
```

Search the problem statement's own vocabulary, not the competition name alone —
the slug in the entrants' repo descriptions is the reliable key.

## 3. Clone the field shallowly and score it with their script

```bash
for r in owner/repo1 owner/repo2; do
  n=$(echo "$r" | tr '/' '_')
  git clone -q --depth 1 "https://github.com/$r.git" "$n"
done

cd <repo> && python3 evaluate.py --agent <their_agent>.py --no-baseline
```

Record per entry: accuracy, wrong/penalised events, the reward metric, resource
usage, latency, and the final score. Re-run rather than quoting a README; a
claimed score and a reproduced score diverge often enough that the difference is
itself competitive intelligence.

## 4. Compute the ceiling

If each dataset row carries a best-possible field (earliest valid commit, max
attainable reward), the ceiling is one pass over the data:

```python
import json, statistics as s
rows = [json.loads(l) for l in open('dev.jsonl')]
print(100 * s.mean(0.4 + 0.6 * (len(r['words']) - r['earliest']) / len(r['words'])
                   for r in rows))
```

Substitute the real score function. Report `baseline : best public : ceiling` as
three numbers plus the gap. That gap, divided by the build hours available, is
the entire strategy.

**The published ceiling is usually a proxy, not the optimum.** The per-row
best-possible field is normally derived from the gold labels (earliest prefix at
which the gold filter set is complete), so an agent that reasons about the real
objective can legitimately act earlier than it. Build your own oracle from the
raw data — for a retrieval task, the first prefix whose consistent candidate set
is a singleton — and compare. If your measured reward exceeds the organisers'
ceiling, say so explicitly: it means their bound is loose and your policy is
tighter, and a reviewer who spots a "too high" number needs your explanation in
the docs rather than a silent fix.

## 5. Segment the score before designing anything

Group results by the corpus tags or dataset slices and rank segments by score.
The worst segment is the cheapest source of points and the most likely subject of
a live jury test, so it deserves its own design feature rather than a general
"be more accurate".

## 6. Test the naive decision rule against ground truth

Where the dataset exposes it, evaluate the simplest rule directly (for example
"commit at the first uniquely identifying prefix") and check its precision. If
the naive rule is already ~100% precise, the task is a parsing problem, not a
reasoning problem — say so, because it redirects the whole pitch away from
modelling and towards the criteria that are still contested.

## 7. Read the industry prior art before claiming novelty

Search the venue proceedings for the problem statement's own framing (industry
tracks of ACL/EMNLP, SIGIR, KDD, plus the sponsor's own publications). A
near-identical industrial paper from a large platform changes the innovation
story from "nobody has done this" to the sharper "they tolerate being wrong;
this domain cannot afford to", which is a stronger and more defensible claim.
Also check whether a big platform already patented the coarse version — a patent
on warehouse-level anticipation does not block utterance-level resolution, and
saying so pre-empts the obvious jury question.

## 8. No scorer: enumerate the field by phrase

Demo-judged contests publish no standings, so the field has to be reconstructed
from repos. The problem statement's own name is the reliable key — entrants paste
it into repo names and descriptions, not the competition's marketing title.

```bash
curl -s "https://api.github.com/search/repositories?q=%22<competition+phrase>%22&per_page=100"
```

A national contest typically returns 50–150 hits. Do not read them all. Rank by
threat and read the top two or three:

```bash
for r in owner/a owner/b owner/c; do
  curl -s "https://api.github.com/repos/$r" \
    | jq -r '[.full_name,.language,.size,.pushed_at,.stargazers_count]|@tsv'
  curl -s "https://api.github.com/repos/$r/contents" | jq -r '.[].name' | tr '\n' ' '
done
```

`pushed_at` first: a repo pushed today is an active rival, one pushed at the
deadline is a snapshot. `size` in KB says whether they shipped assets or only
source. The top-level tree reveals the architecture before the README does — a
`reconstruction/` or `models/` directory against a lone `index.html` is the whole
ranking.

Then run on them the test a judge runs on the user: open the code behind each
claim. The three tells of a demo dressed as a pipeline are hand-built geometry
standing in for a capture, particles synthesised from image luminance standing in
for depth, and a benchmark table with no run artefact beside it. Say which rivals
are real and which are theatre — a field of paper tigers moves the strategy from
"beat them" to "be the first honest one", which is a cheaper and stronger pitch.

Finish by running that same audit on the user's own repo, before naming anyone
else's weakness. The verdict lands better when the user has just watched you find
their own gap.
