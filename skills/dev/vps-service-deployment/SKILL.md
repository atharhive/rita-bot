---
name: vps-service-deployment
description: "Deploy containerized services and tunnels on Linux VPS."
version: 1.1.0
author: Rita Bot contributors
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [docker, compose, cloudflare, tunnel, deployment, vps, systemd, drizzle, postgres]
    category: software-development
    related_skills: [open-source-contributions, open-source-launch]
---

# VPS Service Deployment & Production Operations

Procedures, security standards, and failure recovery patterns for deploying containerized backend applications, worker services, database migrations, and Cloudflare Tunnels on production Linux VPS hosts.

## 1. Pre-Deployment Verification

Before building or launching new services on a VPS:
1. **Resource Ceiling Checks:** Run `free -h` and `df -h /`. Verify at least 600 MB of available memory and 10 GB of available disk space before starting Docker builds.
2. **Port Conflict Audit:** Check if required ports are already bound on `0.0.0.0` or `127.0.0.1` (`sudo lsof -i :<port>` or `docker ps`).
3. **Existing Daemon Collision Check:** If installing or running services that may conflict with host daemons (e.g. host `cloudflared.service` vs. containerized Cloudflare Tunnel):
   - Never overwrite or run `cloudflared service install` on a host where systemd already runs a tunnel.
   - Run the new tunnel containerized inside Docker Compose via `image: cloudflare/cloudflared:latest` with `TUNNEL_TOKEN: ${TUNNEL_TOKEN}` over private Docker networks.
4. **Monorepo Build Timeout Pacing:** Monorepo Docker builds (such as multi-stage Turborepo + Bun) can exceed standard foreground CLI timeouts (180s) while downloading dependencies and bundling. If a build command times out during container recreation, inspect `docker ps` before re-running; image layers are often already compiled in Docker's cache, and a subsequent `docker compose up -d` will complete container creation in seconds without rebuilding from scratch.

---

## 2. Environment Configuration Hygiene

1. **File Permissions:** Always secure production environment files (`.env`, `.env.prod`) immediately upon creation with strict POSIX permissions:
   ```bash
   chmod 600 .env.prod
   ```
2. **Quote Stripping in Env Files:** Do not wrap values in unneeded outer single or double quotes (`FOO='bar'`) if ORM libraries, connection string parsers, or runtime CLI utilities read raw environment variables without a bash shell evaluator. Quoted connection URLs (`'postgresql://...'`) cause URL parsing errors like `TypeError: Invalid URL (code: ERR_INVALID_URL)`.

---

## 3. Database Migration Protocol

1. **Direct Connection vs. Connection Poolers:** When running Drizzle or Prisma schema migrations against serverless PostgreSQL engines (such as Neon or Supabase):
   - Always run migrations against the direct, unpooled connection string (`DATABASE_URL_DIRECT`), not the transaction-mode pooler port (`6543` / `-pooler`). PgBouncer transaction pooling blocks schema alterations and advisory locks.
2. **Containerized Monorepo Migrations:** In Bun or Turborepo monorepos without globally installed CLI tools:
   - Run migrations using an ephemeral Docker container mounting the project directory:
     ```bash
     docker run --rm --env-file .env.prod -v $(pwd):/app -w /app/packages/db oven/bun:latest bun src/migrate.ts
     ```
   - Avoid interactive commands like `turbo run db:push` in non-interactive CI/terminal sessions as Turborepo throws `Cannot run interactive task without Terminal UI`. Execute the underlying migration script directly (`bun src/migrate.ts` or `drizzle-kit migrate`).
   - When running ad-hoc SQL or migration checks via ephemeral `oven/bun` containers without full monorepo node_modules mounted, avoid importing node drivers like `pg` that are not installed in the container image. Use Bun's native driver (`new Bun.SQL(...)`) and strip enclosing single or double quotes from connection string environment variables (`url.replace(/^['\"]|['\"]$/g, '')`), as `Bun.SQL` interprets raw quote characters as part of the connection scheme and throws `Unsupported protocol`. Note that when connecting to SSL-enforced remote PostgreSQL databases (such as Render or AWS RDS), `new Bun.SQL(url)` requires explicit TLS options: pass `new Bun.SQL({ url, tls: { rejectUnauthorized: false } })` to satisfy `FATAL: SSL/TLS required (code: ERR_POSTGRES_SERVER_ERROR)`.

3. **tsdown Config Loaders in Slim Bundler Containers:**
   - In containerized multi-stage monorepo builds using `tsdown` inside lightweight environments (e.g., `oven/bun:slim`), never pass `--config-loader tsx` unless `tsx` is explicitly installed inside that stage's container node_modules. Passing `--config-loader tsx` when `tsx` is not resolved causes rolldown module resolution failures (`Cannot find package 'tsx:' imported from tsx/dist/register...`). Use default `tsdown` without `--config-loader tsx` so the bundler uses the runtime's native TS execution engine.

---

## 4. Zero-Port Cloudflare Tunnel Architecture

To safely expose internal microservices without opening public host ports on the VPS firewall:
1. Define a private Docker bridge network in `docker-compose.prod.yml`.
2. Expose the API server port only to the internal Docker network (`expose: ["3000"]`), omitting host port mappings (`ports: []`).
3. Attach `cloudflared` to the same Docker Compose network:
   ```yaml
   services:
     server:
       expose:
         - "3000"
     cloudflared:
       image: cloudflare/cloudflared:latest
       command: ["tunnel", "--no-autoupdate", "run"]
       environment:
         TUNNEL_TOKEN: ${TUNNEL_TOKEN}
   ```
4. In Cloudflare Zero Trust, configure the Public Hostname route pointing directly to the internal container service name:
   - **Service:** `HTTP`
   - **URL:** `server:3000`
5. **Tunnel Credential Reload:** When updating `.env.prod` with a newly generated or modified `TUNNEL_TOKEN`, standard `docker compose up -d` may leave `cloudflared` running without picking up the changed variable if its image and container definition did not alter. Always execute `docker compose restart cloudflared` or `up -d --force-recreate` to ensure the tunnel reconnects with the fresh edge token.
6. **Domain & Route Change Full Lifecycle Recycle:** When updating core domains (`BETTER_AUTH_URL`, `CORS_ORIGIN`, `PUBLIC_API_URL`) or tunnel tokens in `.env.prod`, execute a full stack restart (`docker compose down && docker compose up -d`) rather than rolling container recreation. Rebuilding the Docker network tears down stale DNS caches and severed Cloudflare tunnel Quic sessions that otherwise cause transient 502 Bad Gateway responses at the custom edge domain.

---

## 6. Headless Browser Rendering & Chromium Sandboxing

When running programmatic video renderers (such as Remotion or Puppeteer) on headless Linux hosts:
1. **Unprivileged Namespace & SUID Constraints:** Ubuntu 23.10+ disables unprivileged user namespaces via AppArmor. Puppeteer and Chrome launch calls fail with `FATAL:zygote_host_impl_linux.cc No usable sandbox` unless sandboxing flags are passed explicitly.
2. **Mandatory Launch Flags:** For all automated CLI or script browser launches, pass:
   ```bash
   --browser-executable=<path_to_chrome> \
   --chromium-options=--no-sandbox,--disable-setuid-sandbox,--disable-dev-shm-usage
   ```
3. **Low-Memory Host Pacing:** In environments with <= 2 GB physical RAM, concurrent headless browser instances can trigger OOM crashes or frame timeouts. Restrict concurrency to `--concurrency=1` and render scene clips separately before muxing final audio.

Verify every layer independently before declaring a deployment ready:
1. **Container Health:** Check all service states:
   ```bash
   docker compose --env-file .env.prod -f docker-compose.prod.yml ps
   ```
2. **Internal Health Probe:** Exec into the container or test localhost loopback inside the network:
   ```bash
   docker exec <server_container_name> bun -e "fetch('http://127.0.0.1:3000/healthz').then(r => r.text()).then(console.log)"
   ```
3. **Tunnel Connectivity:** Check cloudflared container logs for active edge connections:
   ```bash
   docker compose --env-file .env.prod -f docker-compose.prod.yml logs --tail 25 cloudflared
   ```
   Must display `Registered tunnel connection` across at least 2 edge data centers.
4. **Worker Queues:** Check worker container logs to verify active BullMQ/Redis subscription channels.
