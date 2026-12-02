// Loopback OpenAI-compatible relay for providers that are not plain OpenAI.
// Use when a TrueForge custom provider cannot send a required routing header:
// register this relay as the provider, keep the real key in this process only.
//
// Env:
//   UPSTREAM_BASE  origin plus optional path prefix, no trailing /v1
//                  e.g. https://gateway.example.com/zen/go
//   API_KEY_ENV    name of the env var holding the upstream key (OPENAI_API_KEY)
//   EXTRA_HEADERS  JSON object of headers to inject, e.g. {"x-vendor-session":"probe"}
//   PORT           listen port (8650)
//   HOST           listen host (127.0.0.1)
//
// Verify with a real chat completion before registering it. A /v1/models list
// proves nothing about streaming or tool calls.
import { createServer } from "node:http";

const upstream = (process.env.UPSTREAM_BASE ?? "").replace(/\/$/, "");
if (!upstream) throw new Error("UPSTREAM_BASE is required");
const keyEnv = process.env.API_KEY_ENV ?? "OPENAI_API_KEY";
const apiKey = process.env[keyEnv];
if (!apiKey) throw new Error(`${keyEnv} is required`);
const extra = JSON.parse(process.env.EXTRA_HEADERS ?? "{}");
const port = Number(process.env.PORT ?? 8650);
const host = process.env.HOST ?? "127.0.0.1";
const sessionTag = `relay-${process.pid}`;

const server = createServer(async (req, res) => {
  if (!req.url) return res.writeHead(400).end();
  if (req.method === "OPTIONS") {
    res.writeHead(204, {
      "access-control-allow-origin": "*",
      "access-control-allow-headers": "*",
    });
    return res.end();
  }
  const chunks = [];
  for await (const chunk of req) chunks.push(chunk);
  const body = Buffer.concat(chunks);
  const headers = {
    "content-type": req.headers["content-type"] ?? "application/json",
    accept: req.headers.accept ?? "*/*",
    authorization: `Bearer ${apiKey}`,
  };
  for (const [name, value] of Object.entries(extra)) {
    headers[name.toLowerCase()] = String(value).replace("%s", sessionTag);
  }
  try {
    const response = await fetch(`${upstream}${req.url}`, {
      method: req.method,
      headers,
      body: req.method === "GET" || req.method === "HEAD" ? undefined : body,
    });
    res.writeHead(response.status, {
      "content-type": response.headers.get("content-type") ?? "application/json",
      "cache-control": "no-cache",
    });
    if (!response.body) return res.end();
    for await (const chunk of response.body) res.write(chunk);
    res.end();
  } catch (error) {
    res.writeHead(502, { "content-type": "application/json" });
    res.end(JSON.stringify({ error: { message: String(error) } }));
  }
});

server.listen(port, host, () => {
  console.log(`Listening on http://${host}:${port}/v1`);
});
