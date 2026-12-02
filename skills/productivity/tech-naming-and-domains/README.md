# tech-naming-and-domains

Names a product and proves the name is available: ideation by archetype, a two-stage domain check that does not hang on port 43, and a presentation standard so the shortlist reads like a brand rather than a word list.

## When to use

- Naming a new product, package or repo.
- Checking whether a shortlist of domains is actually free, quickly and without WHOIS timeouts.

## What's inside

`SKILL.md` covers the archetypes (action stems, channel stems, morpheme mutations, channel+action compounds), the RDAP-then-DNS verification pipeline, the WHOIS socket pitfall, brand presentation, and a collaborative selection workflow that leaves the final call to the user.

## Install

```bash
./install.sh --skill tech-naming-and-domains
```

## Requirements

- `curl` and `dig`/`python3` for the availability checks.
