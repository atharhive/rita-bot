---
name: x-social-copywriting
description: "Author and format high-impact X/Twitter posts and threads."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [twitter, x, social-media, copywriting, threads]
    category: social-media
author: Rita Bot contributors
license: MIT
---

# X/Twitter Copywriting & Formatting

Standards and workflows for drafting high-signal X/Twitter posts, curated directories, and threads.

## Replying into a technical thread

After a launch post, the useful replies come from people who understand the domain and are
looking for the hole in it. The user will forward them and ask for answers.

- **One reply per question, in the order asked**, each in its own code block, with a short
  label above it (`1 — on independence`). The user pastes them one at a time; a single
  block containing five answers cannot be lifted into five reply boxes.
- **Concede the strongest point in the first line.** "You're right that resampling one
  source is theatre." A defensible-sounding dodge reads as marketing and invites a second,
  harder comment.
- **State the mechanism, then its limit.** Name what the system does (per-claim
  predicates, failover, escalation cap) and where that stops short. A reply that only
  defends is worth less than one that names the gap the critic just found.
- **Never claim a capability the code does not have.** If provenance collapse is not
  implemented, say it is a known gap and what the fix is; a future reviewer will read the
  code after reading the reply.
- **Offer a one-line punchier variant** underneath the full reply when the thread is
  fast-moving, and let the user pick the register.
- **Reply text for X still obeys the em-dash and 280-character rules** unless the account
  has long-post access; the same length caveat applies to replies.

### A peer who built on your work is not a critic

The structured shape above is for hostile or technical criticism. When someone forks the
project, quotes it, or ships something on top of it, the same structure reads as a review
written by a machine, and the user will say so: "the tweet looks very AI, I want story,
casual, appreciation." Write it as one person talking to another.

- **Open with a reaction, not an assessment.** "honestly this made my morning" beats
  "genuinely good, and the right two pieces". A reaction is a fact about you; an
  assessment is a grade.
- **Name one detail only someone who read the thing would know**, then say why it matters
  ("you kept the verifier outside the mutation set, which is the tell that you actually
  read it"). That is the whole compliment; do not stack a second one.
- **One worry, phrased as a question they can answer.** Not "two pushes". Pick the
  strongest objection and ask it in the second person ("do you hold any seeds back for
  accept time?").
- **A friendly jab is worth more than balance.** "you tested the thing that can't change"
  lands as warmth between builders; the same sentence in a bulleted list reads as an audit
  finding.
- **Break the symmetry.** Contractions, one short line, an aside in parentheses, a closing
  line that ends on them rather than on the product. The AI tell is evenly sized
  paragraphs and framed enumerations, not word choice.
- **Same content, two registers.** Deliver the casual version as primary and, only if the
  substance is long, a longer variant underneath. Never deliver the audit-shaped version
  first and the human one as an afterthought.

## Progress updates to an organizer or admin

A judge-facing DM is not a launch post. They read dozens, and they are checking one thing:
does the claim survive a click.

- **Lead with the delta, not the history.** One line on what is new since their last note,
  especially if they gave critical feedback and the change answers it.
- **One project, one entry.** When the rules say the app is a single submission, say so
  explicitly and name the missions it covers; separate pitches for the same product read
  as gaming the form.
- **Account per track, including the empty one.** A short block per track with the number
  that proves it (rows eligible, paid asks, receipts) and, for the track with nothing, the
  plain sentence that it is not done plus the one thing you need to start. Padding a
  missing track with intentions is the fastest way to lose the reader.
- **Put the checkable artifact inside the message**: repo name and owner, the evidence
  path, the demo length, and what a reviewer should open first. If links are blocked, see
  the link-free rules above and attach the file instead.
- **Close with at most two questions**, both answerable in one line. "Is the entry per
  project or per mission" is a real question; "any feedback?" is not.
- **No emoji, no cheerleading, no thanks-for-everything opener.** The register that works
  with organizers is the same one that works in a technical reply: plain, specific,
  unafraid of the gap.

## Launch posts that carry a video

- **Short and long are different artefacts, not a trim.** Give a tight post (under 280)
  and, separately, a long-form version whose paragraphs each carry one argument; do not
  produce a medium draft and cut it twice.
- **The long one opens with the claim, not the backstory.** "Launching X" then the problem
  in the second line; a paragraph of motivation before the claim loses the scroll.
- **Name the cost objection before a critic does.** One line with the measured number
  ("verification costs 3x; here it costs 1.1x because depth is capped") does more than any
  adjective.
- **Attach the demo, keep the link for the self-reply.** If the video is attached, the repo
  belongs in the first reply so the post is not competing with a link card.

## Channels that reject links

Sometimes the destination refuses URLs outright (a Discord or DM policy, a moderation
filter, a form field that strips them). Do not shrink-wrap the same draft around a
bracketed URL.

- **Produce a link-free rewrite**: no `http`, no bare domains, no `github.com/...`. Refer
  to the repository by name and owner ("the repository is `<user>` slash `<repo>` on
  GitHub") plus a path for artifacts ("committed under `evidence/`, dated 21 November").
- **Attach the file instead of linking it.** "The demo is attached here, three and a half
  minutes" beats a raw URL that the filter will eat.
- **Give the fallback in one line**: send the file first and the text second, or ask the
  recipient to open it from a thread where links are permitted.

## Core Rules & Formatting

1. **No Em Dashes (`—`):**
   - Never use em dashes or double hyphens as em dashes unless explicitly commanded. Use clean colons (`:`), bullets (`•`), or clean line-breaks instead.

2. **Strict Character Budgeting & Threading:**
   - Standard post limit is 280 characters.
   - **Count before delivering.** Run `len(text)` on every draft in the shell or a scratch script and quote the number in the reply. Hand-written estimates run 10 to 20 characters over, and the user finds out on the paste, not in review. Trim by cutting a sentence, not by abbreviating words the reader has to decode.
   - For lists, curated roundups, or directory breakdowns exceeding 280 characters:
     - Provide a complete single long-form version (for X Premium / subscribed accounts).
     - Simultaneously provide a split, copyable multi-tweet thread format (numbered `Part 1`, `Part 2` / `🧵`) for standard accounts.
     - Say which one requires long-post access; a long draft presented without that caveat gets pasted into a standard account and silently truncated.

3. **High-Signal Categorization:**
   - Group entities (startups, tools, repositories) by technical vector/archetype (e.g. *AI Infra & Orchestration*, *DevTools & Systems*, *Physical Tech & Robotics*, *Fintech & Commerce Rails*) rather than purely sorted by raw metrics or headcounts.
   - Always retain `@handles` accurately where known to maximize platform discovery and network engagement.

4. **Copyable Delivery:**
   - Always wrap post text in raw code blocks (` ```text `) so users on mobile or desktop Telegram/chat platforms can copy the entire text with a single tap without selecting unwanted markdown headers or prompt commentary.

5. **Hooks for an attached video or image:**
   - When media rides along, the hook promises something visible in it ("watch the sanctions check fail, and the verdict change") instead of describing the repository. The media is the argument; the first line tells the viewer where to look.
   - Keep the link out of tweet one when media is attached. Attach the demo and put the repo in a self-reply, so the post itself is not competing with a link preview.
   - Offer two or three hook variants and name the one you would pick, with the reason, rather than asking the user to choose blind.
