---
name: tech-naming-and-domains
description: "Find tech product names and verify domain availability."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [naming, branding, domains, whois, dns, startup, product]
    category: productivity
---

# Tech Product Naming & Domain Availability Verification

Procedure for generating punchy, brandable, one-word or compounded tech product names and verifying live domain availability with zero hanging sockets or false positives.

## 1. Systematic Name Ideation Framework

When naming an infrastructure product, SaaS tool, or automation app, generate candidates across four proven archetypes:

### Archetype A: Action Stems (Velocity & Workflows)
- Core verbs: `ping`, `zap`, `sync`, `flow`, `relay`, `loop`, `spur`, `bolt`, `clik`
- Ideal for: Automation providers, event-driven backends, webhook routers, real-time sync engines.

### Archetype B: Channel & Platform Stems
- Core nouns: `wats` (WhatsApp), `chat`, `msg`, `text`, `bot`, `dial`, `hook`
- Ideal for: Platform-specific tech providers, conversational tools, bot builders.

### Archetype C: Tech Morpheme Mutations (One-Word Neologisms)
- Consonant replacements: substitute standard endings with `q`, `r`, `x`, `z` (e.g. `zapr`, `relayq`, `syncx`).
- Vowel & syllable suffixes: append modern tech endings:
  - `-io` (e.g. `watsio`, `msgio`) — developer & API credibility.
  - `-vo` (e.g. `watsvo`, `chatvo`, `pingvo`) — sleek, modern phonetic flow.
  - `-fy` (e.g. `watsfy`) — platform/enablement vibe ("Shopify for X").
  - `-iq` (e.g. `chatiq`, `botiq`) — intelligence, automation.
  - `-za` / `-zo` (e.g. `watza`, `watzo`) — casual, sticky consumer/SMB recognition.

### Archetype D: Channel + Action Compounds (.COM Sweet Spot)
- `<action> + wa` (e.g. `syncwa.com`, `loopwa.com`, `quikwa.com`, `clikwa.com`, `textwa.com`).
- `wats + <infrastructure>` (e.g. `watshook.com`, `watsloop.com`, `watsping.com`, `watsrelay.com`, `watsmesh.com`).

---

## 2. Domain Availability Verification Protocol

### Pitfall: Port 43 Socket WHOIS Hanging
Traditional port 43 socket connections (`socket.connect((server, 43))`) or bare CLI `whois` commands frequently hang, time out (180s+), or trigger connection refused on modern TLDs (`.io`, `.ai`, `.app`, `.chat`, `.co`, `.in`) because registries throttle automated port 43 queries or run web-only lookup services. Never iterate socket WHOIS blindly over arbitrary TLD lists.

### The Reliable 2-Stage Verification Pipeline

#### Stage 1: Fast DNS over HTTPS (DoH) SOA Filter
Query DNS over HTTPS (`dns.google` or `cloudflare-dns.com`) for the domain's `SOA` record. If the DNS response status is `3` (`NXDOMAIN`), the domain has no active DNS zone.

```python
import urllib.request, json

def is_nxdomain(domain: str) -> bool:
    try:
        url = f"https://dns.google/resolve?name={domain}&type=SOA"
        req = urllib.request.Request(url, headers={"User-Agent": "Hermes-Agent"})
        with urllib.request.urlopen(req, timeout=2.5) as resp:
            data = json.loads(resp.read().decode())
            return data.get("Status") == 3  # 3 = NXDOMAIN
    except Exception:
        return False
```

#### Stage 2: Authoritative Registry Confirmation
For candidate domains that pass the NXDOMAIN filter:
1. **For `.com` / `.net`:** Run a rapid socket check directly against `whois.verisign-grs.com:43` with a strict 2-second timeout, asserting the response contains `No match for "<DOMAIN>"`.
2. **For ccTLDs and gTLDs (`.io`, `.co`, `.ai`, `.app`):** Run an ICANN RDAP query (`https://rdap.org/domain/<domain>`). An HTTP `404` status code confirms the domain is unregistered.

```python
import socket, urllib.request

def confirm_com_available(domain: str) -> bool:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2.0)
        s.connect(("whois.verisign-grs.com", 43))
        s.send(f"{domain}\r\n".encode())
        res = b""
        while True:
            chunk = s.recv(4096)
            if not chunk: break
            res += chunk
        s.close()
        return 'No match for "' in res.decode("utf-8", errors="ignore")
    except Exception:
        return False

def confirm_rdap_available(domain: str) -> bool:
    try:
        url = f"https://rdap.org/domain/{domain}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=3.0) as resp:
            return False  # Record exists
    except urllib.error.HTTPError as e:
        return e.code == 404  # 404 = Not found / Available
    except Exception:
        return False
```

---

## 3. Brand Presentation Standard

When presenting name recommendations to users or founders:
1. **Group by Positioning/Persona:** Separate by "API & Developer Infrastructure", "Modern SaaS Brand", and ".COM Action Compounds".
2. **State Specific TLDs Checked:** List the exact available extensions (`.com`, `.io`, `.co`, `.in`, `.ai`, `.app`).
3. **Highlight the Value Proposition:** Explain *why* the name works for their specific target customers (e.g. why `watsio` works for developers vs. `watza` for local business owners).
4. **Write the shortlist in the user's register:** Paul Graham style plain declarative prose, em dashes as the default dash, no marketing adjectives. State what the name means and why it fits, not how exciting it is.

---

## 4. Name Selection Workflow (Collaborative, Not Autocratic)

The chosen name becomes the repo slug, the package name, the domain, and the product's voice, so it is the user's call — not a silent decision buried in a commit.

1. **Offer a short set, not a wall.** Four to six candidates, all from the same semantic field so the choice is a real decision. A long list is a decision the user has to delegate back to you.
2. **Default to one memorable word** when the user asks for something simple and good. A single concrete word (`Tina`, `Vigil`, `Kage`) beats a descriptive compound (`AutoVerifyDesk`) for a project that needs to read as a brand.
3. **Anchor each candidate in the product's function.** A due-diligence or verification agent wants surveillance, judgment, or watchfulness semantics; a messaging agent wants relay/port semantics. Avoid names whose meaning contradicts the product.
4. **Ask before creating anything.** Do not create the GitHub repo, register the domain, or write the package name until the user picks.
5. **Then verify availability end to end:** GitHub repo slug free at `GET /api.github.com/repos/<user>/<name>`, and the domain free via the two-stage DoH + RDAP pipeline above.
