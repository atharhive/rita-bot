# Local OpenAI-compatible models in TrueForge

TrueForge never receives a model-provider key from the editor client. Configure the provider in TrueForge Settings, then pass only the catalog model reference (for example `provider-name/model-name`) into the extension.

## Loopback allowlist first

Keep `NETWORK_POLICY_ENABLED=true`. Stock TrueForge rejects loopback `base_url` and remote MCP URLs with `Outbound URL blocked for host "127.0.0.1"`. Start the server with a narrow exception:

```bash
HOST=127.0.0.1 STANDALONE=true NETWORK_POLICY_ENABLED=true \
  OUTBOUND_URL_ALLOWED_HOSTS='["127.0.0.1","localhost"]' \
  npx @truefoundry/trueforge@0.185.0 --port 8790
```

Do not disable the outbound guard. Default listen port is 8790, not 3000.

## Custom provider payload

`POST /api/v1/settings/model-providers` with a `custom` manifest:

- `name`: unique resource name
- `base_url`: OpenAI-compatible root including `/v1`; for a relay that forwards the full request path, stop before `/v1`
- `auth.api_key`: required even when the upstream ignores it (use a non-secret placeholder for a local credential-attaching proxy)
- `models[]`: `name`, `model_id` (upstream id), optional `properties.context_length` and `max_output_tokens`

Read back `GET /api/v1/models`. The editor setting is the combined reference `name/model-name`.

`auth` accepts only `api_key`; there is no custom-header field. A provider that needs a routing header (for example a vendor session id) cannot be configured directly, so front it with a loopback relay that injects the header and register the relay as the provider. `scripts/loopback-provider-shim.mjs` does this for any upstream, path prefix and header set. Build the relay base so the incoming `/v1/...` path is not doubled: a 404 from every route is the usual symptom of `base_url` ending in `/v1` while the relay appends the full request path.

SDK surface: `settings.modelProviders` exposes `create`, `createOrUpdate`, `list` and `delete`, but no `get`. Read a provider back by listing and matching `manifest.name`; calling `get` throws `is not a function`.

A working local path is a loopback OpenAI-compatible proxy that already holds OAuth (Hermes `hermes proxy start --provider xai --host 127.0.0.1 --port 8645`), then a TrueForge custom provider pointing at `http://127.0.0.1:8645/v1`. Probe the proxy with a tiny chat completion before registering it; a models list is not proof the route serves. The same applies to any custom provider: one real non-streaming completion, then one streamed turn with tools, before wiring the harness.

TrueForge state, including sessions and registered providers, lives in `~/.local/share/trueforge/db/db.sqlite`. A restart keeps it, so a provider still pointing at a stopped relay surfaces as a model error inside an accepted turn rather than as a configuration error.

## Failure-path fixtures

An unreachable custom `base_url` on an allowlisted loopback address (for example `http://127.0.0.1:9/v1`) is valid Task-C evidence: session may still be created, the turn must error, proposals stay empty, and git status stays clean. An unknown catalog name only proves missing setup.
