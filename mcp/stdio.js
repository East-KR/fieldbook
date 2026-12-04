#!/usr/bin/env node
// Node stdio adapter: newline-delimited JSON-RPC on stdin/stdout, logs on stderr.
// On start it fetches the latest index from GitHub Pages and falls back to the bundled index.json.
//   FIELDBOOK_INDEX=<path>       use this index file (no network)
//   FIELDBOOK_INDEX_URL=<url>    where to fetch the latest index (default: Pages)
//   FIELDBOOK_OFFLINE=1          skip the fetch, use the bundled index
//   FIELDBOOK_ROOT=<checkout>    read wiki md files for show(section) from a local Fieldbook checkout
import { readFileSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { createInterface } from "node:readline";
import { Fieldbook, INDEX_URL, INDEX_VERSION, handleMessage, localFetchText } from "./core.js";

const log = (...a) => process.stderr.write(`[fieldbook-mcp] ${a.join(" ")}\n`);

async function loadIndex() {
  const env = process.env;
  if (env.FIELDBOOK_INDEX) return { text: readFileSync(env.FIELDBOOK_INDEX, "utf8"), from: env.FIELDBOOK_INDEX };
  const url = env.FIELDBOOK_INDEX_URL ?? INDEX_URL;
  if (env.FIELDBOOK_OFFLINE !== "1" && url) {
    try {
      const r = await fetch(url, { signal: AbortSignal.timeout(4000) });
      if (r.ok) {
        const text = await r.text();
        if (JSON.parse(text).v === INDEX_VERSION) return { text, from: url };
        log("remote index has another version; using the bundled one");
      } else log(`remote index HTTP ${r.status}; using the bundled one`);
    } catch (e) {
      log(`remote index unavailable (${e.name}); using the bundled one`);
    }
  }
  return { text: readFileSync(new URL("./index.json", import.meta.url), "utf8"), from: "bundled index.json" };
}

const ready = loadIndex().then(({ text, from }) => {
  const opts = process.env.FIELDBOOK_ROOT ? { fetchText: localFetchText(process.env.FIELDBOOK_ROOT, (p) => readFile(p, "utf8")) } : {};
  const fb = new Fieldbook(text, opts);
  log(`ready: ${fb.ix.nodes.length} nodes, ${fb.ix.articles.length} articles, wiki as of ${fb.ix.wiki_as_of} (${from})`);
  return fb;
});

const write = (obj) => process.stdout.write(JSON.stringify(obj) + "\n");
let chain = Promise.resolve();

createInterface({ input: process.stdin, crlfDelay: Infinity }).on("line", (line) => {
  if (!line.trim()) return;
  chain = chain.then(async () => {
    let msg;
    try {
      msg = JSON.parse(line);
    } catch {
      return write({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } });
    }
    const fb = await ready;
    const batch = Array.isArray(msg) ? msg : [msg];
    const res = (await Promise.all(batch.map((m) => handleMessage(fb, m)))).filter(Boolean);
    if (res.length) write(Array.isArray(msg) ? res : res[0]);
  }).catch((e) => log("error:", e?.stack || e));
}).on("close", () => {
  chain.finally(() => process.exit(0));
});
