---
name: trueforge-sdk-integration
description: Use when integrating TrueForge sessions, streams and tools.
version: 1.0.0
author: Rita Bot contributors
license: MIT
---

# TrueForge integration

Inspect installed SDK declarations and generated clients before selecting APIs. In 0.185.0 the class is `TrueForge` and API types are `TrueForgeApi`, not `TrueForge.AgentSpec`.

Use inline session agent specs for instance-owned configuration. Named sessions resolve registry agents live and reject inline spec updates. Register unique remote editor connectors with header auth, verify by reading back, and verify deletion on disposal so short-lived editor tokens do not persist in shared settings.

Keep source modifications behind reviewed in-memory proposals. Enforce explicit command approval in the editor tool handler, not just instructions. Deny unexpected upstream approvals rather than auto-approving.

`propose_edit` must send the complete new file, never a snippet or a single function. Models will otherwise overwrite a large source file with one extracted body. Reject replacements that drop most of an existing file (for example under half the original bytes on files of 200+ bytes) with an error that says to send the complete file. A later proposal for the same path must supersede pending proposals on that path; accepting two overlapping proposals in order hits a stale-content failure after the first write.

Disable SDK implicit retries on turn creation. Retry explicit HTTP 429 rejection or an explicit terminal failed SSE turn only before any tool-call delta, call, response or approval. Never replay transport uncertainty, 5xx, truncated streams, or attempts that invoked tools. Bound retries per model, announce backoff, switch once to explicit fallback, and verify the inline session model update. Provider failures often arrive inside accepted `turn.done` SSE events, not HTTP errors.

Require terminal success with no pending required actions. Surface real text, tool, compaction and error events without exposing reasoning or duplicating completed messages after text deltas.

Streamed tool calls name themselves only on `toolCalls[].toolInfo.name`, falling back to `function.name`; `tool.response` carries only `toolCallId`. Keep an id-to-name map for the turn and emit `Tool call: <name>` and `Tool result: <name>`. Reading `call.name` finds nothing on SDK events, which leaves the editor timeline showing unlabelled tool rows.

Cancel the local stream and remote session. Poll the exact remote session for an inactive state with an independent bounded deadline. Coordinate workspace subprocess/proposal cancellation separately.

On disposal remove only the bearer-bearing connector registration and keep the TrueForge session. Deleting the session silences the reconnect noise but destroys the session id and persisted inline spec, which are the exportable evidence of what the agent actually ran; a local sqlite-backed harness keeps them across restarts.

After disposal TrueForge logs `Error on remote MCP transport ... ECONNREFUSED` for the closed editor port. The remote transport retries twice and stops, and it fires after the turn finished: teardown noise, not a failed turn. Do not chase it with session deletion.

Keep network policy enabled. Same-host editor MCP needs the narrow server environment `OUTBOUND_URL_ALLOWED_HOSTS='["127.0.0.1","localhost"]'`; stock 0.185.0 otherwise rejects loopback connector registration. The runtime defaults to port 8790; probe readiness with `GET /api/v1/models`, because `/api/health` is not a routed path and 404s on a perfectly healthy server.

Use native compaction as a default harness context feature. Native skills need registered names and a configured sandbox. Preload actual SKILL.md resources; never simulate a skill tool or mount the editor workspace into the sandbox.

Write HTTP/SSE contract tests first using the real SDK against a test-only server. Separately check the real harness. An empty catalog or honest unknown-model error verifies missing setup, not successful inference. Do not treat mock runtimes, synthetic progress, or passing unit doubles as a live coding-agent demo.

SDK event fixtures are parsed strictly. A ParseError that lists every event variant usually means one required field is missing, for example `index` on an entry in `model.message.delta.tool_calls`; fix the fixture before suspecting the client.

Default the turn timeout to at least five minutes for multi-file agent work; a 60-second client timeout aborts a still-healthy TrueForge tool loop. Pin live inference tests behind env flags and a configured model reference.

VS Code packaging must discover the same engine path the packager writes (for this stack, `dist/bin/<binary>`). Searching only `bin/` or `target/` after a local cargo build does not prove a VSIX works on an unrelated workspace.

Abort of one assemble/turn must cancel that request only. Do not dispose the shared Rust MCP client or TrueForge session owner on per-request abort; the next prompt has to reuse them.

Use one denied-name and hardlink check (`nlink > 1`) for context inventory, editor MCP read/search/propose, and inline selection. Symlink-only guards miss an ordinary filename hardlinked to a credential file, and split deny lists let MCP read secrets that inventory excluded.

Rehearse a scripted demo headlessly before recording it: drive the same production agent and workspace modules against the prepared fixture, accept only the intended hunks, run the project's verifier, then reset the fixture to pristine so the recorded run starts from the declared baseline. A rehearsal that leaves edits behind invalidates the snapshot the verifier compares against.

Ad-hoc probes that import the project's TypeScript must run through its own test runner, for example a temporary file inside the `tests` include glob that is deleted afterwards. A standalone `node probe.mjs` fails twice: module resolution follows the script's directory, so `node_modules` and the emitted sources are not found, and the runner is what transpiles the TS imports.

For a local OpenAI-compatible custom provider (including Hermes subscription proxy on loopback), follow `references/local-model-provider.md`. When the upstream needs headers TrueForge cannot send, run `scripts/loopback-provider-shim.mjs` and register the relay instead.
