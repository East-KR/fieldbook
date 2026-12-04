import test from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { handleHttp } from "../core.js";
import { loadFieldbook, call, MCP_DIR } from "./helpers.js";

const fb = loadFieldbook();
const get = () => fb;
const post = (body, path = "/mcp", headers = {}) => new Request("http://localhost" + path, {
  method: "POST", headers: { "content-type": "application/json", accept: "application/json, text/event-stream", ...headers },
  body: typeof body === "string" ? body : JSON.stringify(body),
});

test("stateless Streamable HTTP", async () => {
  let r = await handleHttp(post(call("initialize", { protocolVersion: "2025-11-25" })), get);
  assert.equal(r.status, 200);
  assert.match(r.headers.get("content-type"), /application\/json/);
  assert.equal(r.headers.get("access-control-allow-origin"), "*");
  assert.equal(r.headers.get("mcp-session-id"), null, "no sessions");
  assert.equal((await r.json()).result.protocolVersion, "2025-11-25");
  r = await handleHttp(post({ jsonrpc: "2.0", method: "notifications/initialized" }), get);
  assert.equal(r.status, 202);
  r = await handleHttp(post([call("ping", undefined, 1), call("tools/list", undefined, 2)]), get);
  assert.deepEqual((await r.json()).map((x) => x.id), [1, 2]);
  r = await handleHttp(post("{oops"), get);
  assert.equal(r.status, 400);
  assert.equal((await r.json()).error.code, -32700);
  r = await handleHttp(new Request("http://localhost/mcp"), get);
  assert.equal(r.status, 405);
  r = await handleHttp(new Request("http://localhost/mcp", { method: "OPTIONS", headers: { origin: "https://example.com", "access-control-request-method": "POST" } }), get);
  assert.equal(r.status, 204);
  assert.match(r.headers.get("access-control-allow-headers"), /mcp-protocol-version/);
  r = await handleHttp(new Request("http://localhost/"), get);
  assert.equal((await r.json()).endpoint, "http://localhost/mcp");
  r = await handleHttp(new Request("http://localhost/nope"), get);
  assert.equal(r.status, 404);
  r = await handleHttp(post(call("tools/call", { name: "search", arguments: { query: "shadcn", limit: 2 } }), "/"), get);
  assert.match((await r.json()).result.content[0].text, /shadcn-skills/);
});

test("Vercel adapter answers through its web handlers", async () => {
  const vercel = await import("../api/mcp.js");
  const r = await vercel.POST(post(call("tools/call", { name: "cautions", arguments: { slug_or_topic: "gstack", min_severity: "high" } }), "/api/mcp"));
  assert.equal(r.status, 200);
  assert.match((await r.json()).result.content[0].text, /high/);
  assert.equal((await vercel.OPTIONS(new Request("http://localhost/api/mcp", { method: "OPTIONS" }))).status, 204);
  assert.equal((await vercel.GET(new Request("http://localhost/api/mcp"))).status, 405);
});

function runStdio(lines, env = {}) {
  return new Promise((resolve, reject) => {
    const p = spawn(process.execPath, [MCP_DIR + "stdio.js"], { env: { ...process.env, FIELDBOOK_OFFLINE: "1", ...env } });
    let out = "", err = "";
    p.stdout.on("data", (d) => (out += d));
    p.stderr.on("data", (d) => (err += d));
    p.on("error", reject);
    p.on("close", (code) => resolve({ code, out: out.trim().split("\n").filter(Boolean).map((l) => JSON.parse(l)), err }));
    p.stdin.end(lines.map((l) => JSON.stringify(l)).join("\n") + "\n");
  });
}

test("stdio adapter: handshake and a tool call", async () => {
  const { code, out, err } = await runStdio([
    call("initialize", { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "t", version: "0" } }, 1),
    { jsonrpc: "2.0", method: "notifications/initialized" },
    call("tools/list", undefined, 2),
    call("tools/call", { name: "show", arguments: { slug: "shadcn-skills" } }, 3),
  ]);
  assert.equal(code, 0);
  assert.match(err, /bundled index\.json/);
  assert.deepEqual(out.map((m) => m.id), [1, 2, 3]);
  assert.equal(out[1].result.tools.length, 5);
  assert.match(out[2].result.content[0].text, /# shadcn-skills/);
});
