#!/usr/bin/env node
// Local HTTP adapter for trying the server without Cloudflare or Vercel:
//   node serve.js [port]   -> http://127.0.0.1:5271/mcp (stateless Streamable HTTP)
// Binds to 127.0.0.1 only. FIELDBOOK_ROOT=<checkout> reads md for show(section) from disk.
import { createServer } from "node:http";
import { readFileSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { Fieldbook, handleHttp, localFetchText } from "./core.js";

const port = Number(process.argv[2] || process.env.PORT || 5271);
let fb = null;
const get = () => (fb ??= new Fieldbook(readFileSync(new URL("./index.json", import.meta.url), "utf8"),
  process.env.FIELDBOOK_ROOT ? { fetchText: localFetchText(process.env.FIELDBOOK_ROOT, (p) => readFile(p, "utf8")) } : {}));

createServer(async (req, res) => {
  try {
    const chunks = [];
    for await (const c of req) chunks.push(c);
    const body = chunks.length ? Buffer.concat(chunks) : undefined;
    const request = new Request(`http://${req.headers.host || `127.0.0.1:${port}`}${req.url}`, {
      method: req.method, headers: req.headers, body: ["GET", "HEAD"].includes(req.method) ? undefined : body,
    });
    const response = await handleHttp(request, get);
    res.writeHead(response.status, Object.fromEntries(response.headers));
    res.end(Buffer.from(await response.arrayBuffer()));
  } catch (e) {
    res.writeHead(500, { "content-type": "text/plain" });
    res.end(String(e?.message || e));
  }
}).listen(port, "127.0.0.1", () => process.stderr.write(`[fieldbook-mcp] http://127.0.0.1:${port}/mcp\n`));
