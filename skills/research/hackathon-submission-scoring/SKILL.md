---
name: hackathon-submission-scoring
description: "Win a judged contest: score or design the entry."
version: 1.1.0
author: Rita Bot contributors
license: MIT
metadata:
  hermes:
    tags: [hackathon, competition, judging, rubric, submission]
    category: research
    related_skills: [executive-proposals, github, x-social-copywriting]
---

# Hackathon and competition submission scoring

## When to Use

- The user asks where they rank, whether they are close to winning, or what is
  stopping an entry from winning.
- The user says "do whatever it takes to win" for a judged competition.
- A submission deadline is close and the entry, its evidence, or its promotion
  needs to be made judge-ready.
- The user asks for a winning idea before anything is built ("what do we make for
  this", "pitch me three"). Then the work starts with auditing the benchmark, not
  with brainstorming, and the deliverable is a ranked set of concepts, not a
  scorecard.
- A bounty or mission issue expects regular progress comments and the user wants
  them to count towards the score.

The job is not encouragement: it is a scorecard against the published rules, the
fewest moves that buy the most points, and the artefacts judges can actually open.

## Procedure

1. **Fetch the official rules yourself and pull the scoring table verbatim.**
   Points per criterion, per-criterion minimums, the total threshold, the prize
   split, and the timeline. Interactive self-score sliders on the page are
   illustrative only; the prose next to them is authoritative. Record the
   deadline as hours remaining, not as a date. When the page gives a date but no
   cutoff time, the third-party listing (Unstop, Devpost, Devfolio) usually
   carries the exact timestamp and zone; cross-check it, compute against the
   clock, and state the number together with where it came from.
2. **Look for a public leaderboard before you say anything about rank.** Most
   competitions publish nothing until judging closes. If the standings route
   404s, say plainly that no rank exists yet, then give the two things that are
   knowable: the bar (thresholds, minimums) and the field (who else entered and
   what they claim).
3. **Establish the field from the public surface.** Entrants are usually visible
   where submissions are announced; count distinct authors and read what each
   one claims, with cadence. That is what lets you say "two of six are posting
   harder external evidence than we are" instead of guessing.
4. **Score the entry, criterion by criterion, from artefacts.** For each row:
   the number, the artefact that supports it, and the gap. Label the total an
   estimate in the same sentence that gives it, and never dress it as a rank.
5. **Order the fixes by points per hour**, and put the one that voids the entry
   first: an unsubmitted entry scores zero no matter how good it is.
6. **Ship artefacts that map 1:1 to criterion wording.** If the rubric rewards
   "a useful technical tutorial", that is a walkthrough document with
   prerequisites, an example, failure modes, costs and next steps, not a tweet.
   If it rewards "evidence an independent developer acted", that is the other
   person's repo, its file list and its commit dates, cited inside the entry.
7. **Re-read the entry for stale numbers before submitting.** Test counts,
   commit counts and dates drift; a reviewer opening the repo catches them.
   Recompute each from the artefact (test run, `git rev-list --count`).

## Before you pick what to build: audit the benchmark

"Make it 100x better than second place" is a claim about headroom, so measure the
headroom before you promise it. Judged contests with an automated scorer usually
ship the scorer, which means the winner is decided in the open.

1. **Get the scorer's source, not its description.** Download the problem
   statement PDF and convert it (`pdftotext -layout`); the points table, the
   deliverable list and the formula are usually there but not on the web page.
   Then find the starter kit — the official `evaluate.py` / `harness.py` is the
   ground truth for how points are actually earned.
2. **Write the score out as arithmetic and find the marginal costs.** Convert
   every penalty into units of the reward (a penalty of 1.0 against a reward
   worth 0.045 per unit is 22 units of work thrown away). That ratio tells you
   which failure mode the whole design must avoid and which "improvements" are
   noise.
3. **Compute the ceiling from the oracle fields.** If the dataset carries a
   per-row best-possible field, the maximum attainable score is arithmetic, not
   opinion. Report `baseline : best public : ceiling` as three numbers.
4. **Mine the field with the organiser's own scorer.** Search GitHub for the
   problem statement's own vocabulary, shallow-clone the hits, and re-run the
   official scorer on each — README claims are marketing, your own run is
   evidence. This is the hard version of "establish the field" below. With no
   scorer, the same phrase search still enumerates the field; see
   `references/benchmark-headroom-audit.md` §8 for the metadata pass that finds
   the two real rivals inside a seventy-repo entry list.
5. **Then decide where the win is.** If the top entries sit within a few points
   of the ceiling, the automated criterion is a tie and the remaining criteria
   decide the contest. Say that out loud before pitching, then design for the
   tie-breakers: depth, robustness, innovation, cost/scale, and the demo.

Recipes, commands and the ceiling computation: see
`references/benchmark-headroom-audit.md`.

## Shipping it once the pick is made

The audit decides what to build; the last hours decide whether it lands. Order the
work engine-first, because everything else is decoration until the official scorer
moves:

1. **Engine and score, then the demo, then the film, then the documents, then the
   form.** Re-run the official scorer after every engine change and quote the last
   three numbers in the reply, so the user sees direction rather than effort.
2. **The demo must run the same engine the scorer runs.** No mock-up path and no
   second implementation for the stage; a jury that suspects two codebases stops
   trusting both. Expose a route that runs the organisers' scorer in-process and
   prints its summary in the header, so the number on screen is never a claim the
   audience has to take on faith.
3. **When the automated criterion is saturated, publish the frontier instead of
   hiding the trade-off.** Sweep the one or two knobs that trade the reward metric
   against the penalty metric, tabulate accuracy / penalty events / reward / score
   across settings, and ship the table with the reason the default was chosen. It
   is the cheapest evidence for depth and robustness, and it turns a middling score
   into a stated position rather than a miss.
4. **Write the limitations before the jury finds them.** A README section that names
   the dominant failure mode, counts it on the public set, and points at the setting
   that trades it away survives cross-examination; a perfect-sounding entry does not.

Build order with hour blocks, the zero-build demo architecture, commit cadence, and
the tooling traps that eat the final hour: `references/deadline-sprint-build.md`.

## Rules that decide points

- **A saturated benchmark is a tie, not a target.** When the field sits within a
  few points of the computed ceiling, do not promise a dominant margin on the
  automated criterion — make it a floor and win the other criteria. Anyone
  selling "10x on the score" has not read the scorer.
- **A mandatory third-party capability is action zero.** If the rules require
  a sponsor's API, register and redeem the credit before any design work. An
  invite-gated key with no account behind it is a hard loss on the technical
  criterion, and code does not satisfy it. But when the gate itself is broken and
  only the organisers can fix it, do not stop there: raise it through the mandated
  channel (the portal's own query form, never email, and the coordinator phone
  number when the deadline is hours away), and ship the integration as one adapter
  with two backends — remote when the key exists, a real local implementation
  behind the same signature when it does not — with every call recording which
  backend served it and a live self-check route that prints the labels. That keeps
  the capability demonstrable and honest instead of absent and unexplained, which
  is the difference between losing points and losing credibility. Recover the contract
  from the gate itself rather than from memory: an unauthenticated call to a documented
  route usually names the required auth header and key prefix in its error body, which is
  enough to ship a correct client without ever holding a key. Treat a 401 as proof of the
  gate and not of the route, because middleware that validates keys before routing answers
  401 for paths that do not exist, so probe paths only once a key exists.
- **Participant identity never enters the repo.** Team names, team IDs, registration
  numbers, emails and phone numbers belong in the portal form and on the submission cover,
  nowhere else. The cover is a file you hand over, so keep it outside the repository tree
  (a sibling `~/submission/`, never `docs/`) — a later `git add -A` cannot capture what is
  not under the repo. Keep them
  out of the README, the docs, commit messages, demo overlays, captions and the video.
  When the user has shared one, prove the repo is clean before the final push with
  `git grep -n -i -E "<name>|TM-[0-9A-F]{10}"` and `git log --all -S"<name>"`, because a
  value deleted from the working tree survives in history, and the history is public.
- **An original-work clause forbids forking the field.** Competitor repos are a
  measuring stick and a source of known failure modes, never a base to build on.
  Write the implementation yourself and keep their numbers as the bar.
- **The platform form is the entry.** A README, a PR, or a daily progress
  comment on the bounty issue is not a submission. Verify the form state with
  the user; it needs their login and cannot be done for them.
- **Adoption beats promotion.** Stars, reposts and followers are usually
  explicitly unscored; independent code reuse is not. Check it with the API (the
  repo exists, `fork: false` is fine, the reused paths are present, commits
  continue after creation) and cite the link inside the entry.
- **Claim only what a stranger can check.** Every number should come from a
  committed artefact with the verification command printed next to it. If a
  check contradicts a claim, fix the claim, not the check. Run that test on the
  user's own repo before a judge runs it: open the implementation behind each
  headline number and confirm the code produces it. A benchmark table, or a
  "65,000 splats" style figure, whose source synthesises its data from canvas
  luminance or a random walk reads as fabrication the moment a reviewer opens
  the file, and it poisons every honest claim beside it. Delete the unverifiable
  numbers in the same edit that adds the real ones, and say plainly in the reply
  that they were removed.
- **A version badge is a claim, so test the oldest interpreter you advertise.** A README
  that says 3.9 while the code calls `int.bit_count()` (3.10+) is a crash on the judges'
  interpreter, and the CI badge next to it is a lie they can check in one click. Add the
  compatibility shim, put the floor version in the matrix, and when the default runner
  image no longer ships that interpreter, move the legacy job to an older runner image
  rather than deleting the version from the badge.
- **Minimums are separate from totals.** A high estimated total with a low score
  on the track's technical minimum loses. Quote both.
- **When the organisers publish extra opportunities near the deadline, map, do not
  pivot.** New use-case lists invite a rewrite; with hours left that is how a finished
  entry becomes an unfinished one. First ask the user for the actual list, then write the
  mapping of what already exists onto the categories it genuinely serves, and spend the
  remaining time only on a capability that can be built, tested and demoed before the
  cutoff. A half-registered miner or an untested chain integration scores nothing and
  makes the honest work beside it look padded.
- **Answer "how many have we completed" with the ledger, not optimism.** Name the row
  that is finished and checkable, the row that is submitted-and-pending with its exact
  blocker, and the row that is empty. Reviewers ask that question too, and the entry is
  stronger when the assistant said it first.
- **Public promotion needs a channel and a go-ahead.** Posting requires
  credentials the box may not have; never fabricate a post or claim one went
  out. Prepare the copy, count characters programmatically against the platform
  limit, include any participation/prize disclosure the rules demand, and say
  which step needs the user.

## Pitfalls

- Designing features against the average instead of the bleeding segment. Score
  by tag or dataset slice first; the corpus is usually tagged, and the worst
  segment is simultaneously the cheapest points and the most likely subject of a
  live jury test.
- Assuming an LLM in the loop is the impressive choice. In a scored,
  deterministic task the field is usually already stdlib-only and sub-millisecond;
  a per-token model call reads as slower, costlier and less robust, and it loses
  the cost/scale criterion on the numbers.
- Pitching the technically hardest idea instead of one whose demo and whose
  benchmark share an engine. Unscored points live in the demo, and an idea that
  needs a slide to land loses to one a judge understands in five seconds.
- Answering "what is our rank" with a number. If no standings exist, the honest
  answer plus the bar and the field is more useful than a guess.
- Counting only your own cadence. Rival progress comments in the same thread are
  the cheapest competitive intelligence available.
- **Deadline arithmetic drifts across a long session.** Recompute the remaining
  hours with a clock command every single time you state one, and name the zone
  and the source with the number. A figure quoted an hour ago, or a UTC-to-local
  conversion done in your head, is how a user gets told they have eighty minutes
  when they have four hours and reorganises their evening around it.
- **The deliverable is the pushed state, not the local tree.** A judge opens the
  URL, not your working copy, and `git push` can fail quietly when the remote was
  never added. After the final push, assert remote HEAD equals local HEAD, then run
  the tests and the official scorer from a fresh clone of the remote — that clone is
  the only artefact that proves the entry opens for a stranger.
- **Treating an existing docs page as evidence in the entry.** Judges read the entry;
  a fact buried three links deep is not cited.
- Leaving stale counts where a reviewer looks first: README status line, evidence
  index, test totals.
- Burning an approval or review cycle on a push that also carries formatting or
  lint fixes the gates would have caught. Run the repo's full gate set locally
  first (see the `github` skill's CI reference).

## Deliverable shape

A short verdict (no rank exists / here is the bar / here is the field), the
scorecard as labelled lines or bullets, then the ordered action list split into
"I can do this now" and "this needs your hands". After shipping, report the
commit or artefact links plus what changed in the estimate.

### When the ask is the upload bundle

Ship **one** polished artefact, not a stack of them. Asked for the four documents, the
natural move is four PDFs; the correction that comes back is "why so many, one good looking
is fine". The default bundle is:

- one A4 cover sheet: identity block, repo URL, the four numbers a judge should remember,
  and a contents list with the size of each item (video length, word count, page count,
  output line count);
- the video, the per-request outputs and the scorer summary;
- a plain text file holding the repo URL, because a Drive preview will not open markdown.

Depth documents stay in the repo and the cover points at them. Produce separate files only
when the form has a field per document. Every number on the cover must be one the
organiser's own scorer produced, and say so on the cover.

Compose the cover as HTML and print it from the browser rather than fighting a PDF library,
and check the result twice: `pdfinfo` for page count and trim size, then downscaled pixels
for layout. Recipe, commands and the overlap check:
`references/submission-bundle.md`; the designed cover to copy: `templates/cover-sheet.html`.

### When the ask is a pitch, not a score

**Locate the gap before writing the concepts.** Search the problem statement's own
phrasing in quotes, plus the domain's vendor vocabulary, and collect everything that
already claims to solve it: shipped products, open-source projects, and the papers that
define the state of the art. Map them on two axes that genuinely separate them — for a
detection problem, "works against a non-cooperating actor" against "emits evidence a
reviewer can audit" — and put your concept in the empty quadrant. Every incumbent gets a
citation and a date, because the judge may know the space better than the brief. Read the
strongest papers for their *stated* failure mode (cross-domain transfer collapsing, cost
of verification, what they admit they cannot do) rather than their headline accuracy: that
limitation is the thing layer 3 attacks, and quoting it is what makes the pitch read as
informed instead of inventive.

Give at least three concepts and give each the same three layers, in this order
and with these labels:

- **Layer 1 — what the rules ask.** The criterion satisfied literally, with
  numbers from your own run of the official scorer.
- **Layer 2 — the machine.** Stack and algorithm, naming the specific mechanism
  that makes layer 1 cheap — the technique, not the vibe.
- **Layer 3 — the thing a judge repeats to someone else.** One demo beat legible
  in five seconds with no explanation, plus the cost/scale number that makes it a
  business. Strongest when the judge can falsify it with their own hands on the
  spot — a physical measurement they repeat with a tape, a count they perform
  themselves, an audit whose numbers they can check against a standard — because
  "I verified it" survives the deliberation room in a way that a prettier render
  does not.

For each concept state in one line each: *rules ask → we ship* (the over-delivery
that is still on-pitch) and which scorecard rows it wins. Close with one
recommended pick, why the others lose, and an hour-by-hour plan sized to the real
deadline — an unbuildable pitch is not a pitch. Never open with the ideas: open
with the measured headroom, because it decides whether the benchmark or the
demo is the battleground.
