# vps-service-deployment

A deployment checklist for containerised services on a Linux VPS: verify before you ship, keep secrets out of the image and the shell history, run migrations without a half-applied schema, and expose nothing but a Cloudflare tunnel.

## When to use

- First deploy of a service to a fresh VPS.
- Any change that touches env vars, migrations, tunnels, or headless Chromium.

## What's inside

`SKILL.md` covers pre-deployment verification, env hygiene, the migration protocol, the zero-open-port tunnel architecture, and Chromium sandbox flags for headless rendering on a small box. `.env.example` holds the tunnel token placeholder.

## Install

```bash
./install.sh --skill vps-service-deployment
```

## Requirements

- Docker (or the runtime your service uses), `cloudflared`, and SSH access to the host.
