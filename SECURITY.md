# Security Policy

## Reporting a leaked secret or personal data

This repository should contain no credentials and no personal data. If you find something that looks like either, report it privately rather than in a public issue:

1. Open a private report through GitHub Security Advisories: **Security** tab, then **Report a vulnerability**. If that is unavailable, contact the repository owner directly through their GitHub profile.
2. Include the file path, the line, and what the value appears to be. Do **not** paste the value itself, do not screenshot it, and do not open a pull request that quotes it.
3. Expect an acknowledgement within 24 hours and a fix or removal as the first action.

## What counts

- API keys, tokens, passwords, private keys, webhook URLs (including expired or revoked ones, and including values that look fake but follow a real pattern).
- Personal names, emails, phone numbers, addresses, account or chat IDs.
- Absolute paths with a username, private hostnames, non-loopback IPs, internal URLs.
- Anything describing a specific person's employer, clients, or ongoing work.

## Response

1. The value is revoked or rotated at the source first, then removed from the working tree.
2. History is rewritten only if the value was ever pushed, because removing it from `HEAD` alone leaves it reachable. Rotation is the actual fix; history rewriting is cosmetic.
3. A note is added to `CHANGELOG.md` under a `Security` heading, without restating the value.

## Automated checks

- `gitleaks` runs on every push and pull request (`.github/workflows/secret-scan.yml`) with the rules in `.gitleaks.toml`.
- A second job greps for common key shapes, private key blocks and absolute home paths, so a pattern gitleaks does not ship still fails the build.
- Maintainers run the same scan locally before every commit.

## Supported versions

Only the latest tagged release receives fixes. This is a collection of prose and small scripts; there is no long-term support branch.
