#!/usr/bin/env node
// CPU per request, as a stand-in for the Workers free-plan limit (10 ms CPU per request).
// Cold = a fresh process: JSON.parse of index.json + building the search text + one tool call
// (what the first request of a new isolate pays). Warm = the same call again in a live isolate.
//   node test/bench.js            -> table on stdout
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

const CASES = [
  ["tools/list", null],
  ["search", { query: "FE 화면 검증" }],
  ["search", { query: "토큰 비용 줄이기" }],
  ["search", { query: "Kubernetes 오퍼레이터" }],
  ["show", { slug: "gstack" }],
  ["list", {}],
  ["cautions", { slug_or_topic: "gstack" }],
  ["cautions", { slug_or_topic: "텔레메트리" }],
  ["recommend", { goal: "FE 화면 검증" }],
];

const here = fileURLToPath(import.meta.url);

if (process.argv[2] === "--one") {
  const [name, args] = JSON.parse(process.argv[3]);
  const { Fieldbook, handleMessage } = await import("../core.js");
  const text = readFileSync(new URL("../index.json", import.meta.url), "utf8");
  const msg = name === "tools/list"
    ? { jsonrpc: "2.0", id: 1, method: "tools/list" }
    : { jsonrpc: "2.0", id: 1, method: "tools/call", params: { name, arguments: args } };
  const offline = { fetchText: async () => { throw new Error("offline"); } };
  const cpu = () => { const u = process.cpuUsage(); return (u.user + u.system) / 1000; };
  const c0 = cpu();
  const fb = new Fieldbook(text, offline);
  const c1 = cpu();
  await handleMessage(fb, msg);
  const c2 = cpu();
  const warm = [];
  for (let i = 0; i < 30; i++) {
    const a = cpu();
    await handleMessage(fb, msg);
    warm.push(cpu() - a);
  }
  warm.sort((a, b) => a - b);
  process.stdout.write(JSON.stringify({ parse: c1 - c0, first: c2 - c1, warmMedian: warm[15], warmP90: warm[27], bytes: Buffer.byteLength(text) }));
} else {
  const rows = [];
  for (const c of CASES) {
    const runs = [];
    for (let i = 0; i < 5; i++) {
      const r = spawnSync(process.execPath, [here, "--one", JSON.stringify(c)], { encoding: "utf8" });
      if (r.status !== 0) throw new Error(r.stderr);
      runs.push(JSON.parse(r.stdout));
    }
    const med = (k) => runs.map((r) => r[k]).sort((a, b) => a - b)[2];
    rows.push({ call: c[0] + (c[1] ? " " + JSON.stringify(Object.values(c[1])[0]) : ""), parse: med("parse"), first: med("first"), cold: med("parse") + med("first"), warm: med("warmMedian"), warmP90: med("warmP90") });
  }
  const kb = (JSON.parse(spawnSync(process.execPath, [here, "--one", JSON.stringify(CASES[0])], { encoding: "utf8" }).stdout).bytes / 1024).toFixed(0);
  console.log(`index.json ${kb} KB, Node ${process.version}, median of 5 fresh processes, CPU ms (user+system)\n`);
  console.log("| call | parse | first call | cold total | warm median | warm p90 |\n|---|---:|---:|---:|---:|---:|");
  for (const r of rows) console.log(`| ${r.call} | ${r.parse.toFixed(1)} | ${r.first.toFixed(1)} | ${r.cold.toFixed(1)} | ${r.warm.toFixed(2)} | ${r.warmP90.toFixed(2)} |`);
}
