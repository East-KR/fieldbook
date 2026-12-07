#!/usr/bin/env node
// 목록 페이지 채팅(scope "site")의 글 고르기 회귀 시험. 의존성 없음(node 22).
//
//   node tools/test_pick.mjs                 # functions/_lib/pick.js 시험
//   node tools/test_pick.mjs <모듈 경로>      # 같은 꼴(makePicker, buildArticles)의 다른 구현과 견줄 때
//   node tools/test_pick.mjs --verbose       # 통과한 것까지 고른 글을 모두 보여 준다
//
// ask.js와 똑같이 mcp/index.json과 site/assets/post-names.json으로 글 목록을 만들고, 질문마다 고른 글 4편을 본다.
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const verbose = args.includes("--verbose");
const modPath = args.find((a) => !a.startsWith("--")) || resolve(ROOT, "functions/_lib/pick.js");
const { makePicker, buildArticles } = await import(pathToFileURL(resolve(modPath)).href);

const index = JSON.parse(readFileSync(resolve(ROOT, "mcp/index.json"), "utf8"));
const names = JSON.parse(readFileSync(resolve(ROOT, "site/assets/post-names.json"), "utf8"));
const ARTICLES = buildArticles(index, names);
const pick = makePicker(ARTICLES);
const N = 4;
const dateOf = new Map((index.articles || []).map((a) => [a.slug, String(a.date || a.slug.slice(0, 10))]));
const short = (s) => s.slice(5);
const picks = (q, opt = {}) => pick(q, { n: N, ...opt }).picked.map((a) => a.slug);

// 받침이 있으면 "은", 없으면 "는"(영문 이름은 "는").
const topic = (name) => {
  const c = name.trim().slice(-1);
  return c >= "가" && c <= "힣" && (c.charCodeAt(0) - 0xac00) % 28 ? "은" : "는";
};
// 이름이 다른 글의 이름·제목 안에 통째로 들어 있으면 같은 이름을 나눠 쓰는 글로 따로 센다.
const flat = (s) => s.toLowerCase().replace(/[^0-9a-z가-힣]+/g, "");
const sharedWith = (p) => names.filter((o) => o.slug !== p.slug && (flat(o.name).includes(flat(p.name)) || flat(o.title).includes(flat(p.name)))).map((o) => o.slug);

const groups = [];
const group = (title) => { const g = { title, pass: 0, total: 0, fails: [], shared: { pass: 0, total: 0, fails: [] } }; groups.push(g); return g; };
const check = (g, q, ok, got, note = "", shared = false) => {
  const b = shared ? g.shared : g;
  b.total++;
  if (ok) b.pass++;
  else b.fails.push(`${q}${note ? `  (${note})` : ""}\n      → ${got.map(short).join(", ") || "(없음)"}`);
  if (verbose) console.log(`${ok ? "ok  " : "FAIL"} ${q} → ${got.map(short).join(", ")}`);
};

// 1) 글마다 찾기 버튼 이름으로 세 가지 질문
const g1 = group("글마다 이름 질문 3종 (113편 × 3)");
for (const p of names) {
  const shared = sharedWith(p);
  for (const q of [`${p.name}랑 비슷한 도구 있어?`, `${p.name} 자세히 알려줘`, `${p.name}${topic(p.name)} 어떻게 설치해?`]) {
    const got = picks(q);
    check(g1, q, got.includes(p.slug), got, shared.length ? `이름을 나눠 씀: ${shared.map(short).join(", ")}` : "", shared.length > 0);
  }
}

// 2) 둘 이상을 견주는 질문
const g2 = group("둘을 견주는 질문");
for (const [q, want] of [
  ["json-render랑 vercel ui 차이", ["2026-12-06-json-render", "2026-12-06-vercel-ui"]],
  ["pen.dev랑 Figma 차이가 뭐야?", ["2026-12-07-pen-dev"]],
  ["json-render랑 비슷한 도구 있어?", ["2026-12-06-json-render", "2026-12-01-a2ui"]], // 짚은 글 + 그 글이 견준 글
  ["harness2랑 agent-runtime-patterns 비교", ["2026-12-06-harness2", "2026-12-06-agent-runtime-patterns"]],
]) { const got = picks(q); check(g2, q, want.every((s) => got.includes(s)), got, `기대: ${want.map(short).join(", ")}`); }

// 3) 최근·날짜 질문. "최근"의 기준은 최신 글 4편째의 날짜(지금은 2026-12-06).
const byDate = [...dateOf.values()].sort().reverse();
const recentFrom = byDate[N - 1];
const g3 = group(`최근·날짜 질문 (최근 = ${recentFrom} 이후)`);
for (const q of ["최근에 올라온 글 뭐 있어?", "최신 글 요약해줘", "이번 주에 새로 올라온 글 알려줘", "요즘 새로 나온 글 있어?"]) {
  const got = picks(q);
  check(g3, q, got.length === N && got.every((s) => dateOf.get(s) >= recentFrom), got);
}
{
  const q = "12월 6일에 올라온 글";
  const got = picks(q);
  check(g3, q, got.length === N && got.every((s) => dateOf.get(s) === "2026-12-06"), got);
}
{
  const q = "최근 글 중에 디자인 관련 글 있어?";
  const got = picks(q);
  const design = (s) => ARTICLES.find((a) => a.slug === s).tags.some((t) => t.includes("디자인"));
  check(g3, q, got.length > 0 && got.every((s) => dateOf.get(s) >= recentFrom) && design(got[0]), got, "최근 글이면서 첫 글은 디자인 태그");
}
{
  const q = "최신 문서를 찾아 주는 도구 있어?"; // "최신"이 들어가도 글 목록 질문이 아니다
  const got = picks(q);
  check(g3, q, got.includes("2026-12-04-context7"), got, "기대: context7");
}

// 4) 전에 잘 되던 질문
const g4 = group("기존에 되던 질문");
for (const [q, want] of [
  ["pen.dev 어때?", ["2026-12-07-pen-dev"]],
  ["auto-ontology가 뭐야?", ["2026-12-06-auto-ontology"]],
  ["Generative UI 도구 비교해줘", ["2026-12-06-json-render", "2026-12-06-vercel-ui", "2026-12-01-a2ui"]],
  ["에이전트 런타임 패턴 정리해줘", ["2026-12-06-agent-runtime-patterns"]],
  ["SVG 편집 도구", ["2026-12-06-unlimited-svg"]],
  ["voxl이랑 비슷한 원격 데스크톱 있어?", ["2026-12-06-voxl"]],
]) { const got = picks(q); check(g4, q, want.every((s) => got.includes(s)), got, `기대: ${want.map(short).join(", ")}`); }

// 5) 이름 표기 흔들림과 이어지는 질문
const g5 = group("표기 흔들림·이어지는 질문");
for (const [q, want, history] of [
  ["pen dev 써 봤어?", ["2026-12-07-pen-dev"]],
  ["pendev 어때?", ["2026-12-07-pen-dev"]],
  ["펜닷데브는 무료야?", ["2026-12-07-pen-dev"]],
  ["json render랑 a2ui 중에 뭐가 나아?", ["2026-12-06-json-render", "2026-12-01-a2ui"]],
  ["rea는 어떻게 써?", ["2026-12-01-rea"]],
  ["그럼 pen.dev는?", ["2026-12-07-pen-dev"], "json-render 자세히 알려줘"],
]) {
  const got = picks(q, history ? { history } : {});
  check(g5, history ? `${q}  [앞 질문: ${history}]` : q, want.every((s) => got.includes(s)) && (!history || got[0] === want[0]), got, `기대: ${want.map(short).join(", ")}${history ? " (첫 글)" : ""}`);
}

let pass = 0, total = 0, fails = 0;
console.log(`글 ${ARTICLES.length}편, 모듈 ${modPath.replace(ROOT + "/", "")}\n`);
for (const g of groups) {
  pass += g.pass; total += g.total; fails += g.fails.length;
  console.log(`${g.title}: ${g.pass}/${g.total}${g.shared.total ? `  (+ 이름을 나눠 쓰는 글 ${g.shared.pass}/${g.shared.total}, 따로 셈)` : ""}`);
  for (const f of g.fails) console.log(`  ✗ ${f}`);
  for (const f of g.shared.fails) console.log(`  △ ${f}`);
}
console.log(`\n합계: ${pass}/${total} 통과${fails ? `, 실패 ${fails}` : ""}`);
process.exit(fails ? 1 : 0);
