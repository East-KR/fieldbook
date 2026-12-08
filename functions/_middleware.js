// 첫 방문 언어 고르기: 접두어 없는 입구 주소(/, /site/, 한국어 글, /site/connect)에서만 일한다.
// - 브라우저 언어(Accept-Language)에서 지원 언어(ko, en, ja, zh)를 우선순위대로 찾는다. 처음 만나는 게 ko면 그대로,
//   ja·zh(zh-TW·zh-HK 포함, 간체로)·en이면 그 언어 페이지로 302. 지원 언어가 하나도 없으면(fr, de …) en.
// - 그 언어로 번역된 페이지가 있을 때만 옮긴다(site/assets/i18n/manifest.json, tools/i18n.py build가 만든다).
// - 옮기지 않는 것: 검색엔진·AI 크롤러·미리보기(BOT), Accept-Language가 없는 요청, GET·HEAD가 아닌 요청,
//   사이트 안에서 누른 링크(Sec-Fetch-Site: same-origin 또는 같은 사이트 Referer). 그래서 한국어를 고른 사람이
//   사이트 안에서 한국어 글을 열면 그대로 있고, 되돌아오는 이동이 고리를 만들지 않는다.
// - /en/, /ja/, /zh/ 주소는 여기 오지 않는다(_routes.json). 공유된 번역 링크는 언제나 그대로 열린다.
// - 방문자가 메뉴에서 고른 언어(localStorage fb-lang)는 서버가 모른다. 페이지 머리의 작은 스크립트가 처리한다
//   (옮겨 온 페이지에는 ?fb-auto=1이 붙고, 고른 언어가 다르면 그 스크립트가 고른 언어로 바로 바꾼다). 쿠키는 쓰지 않는다.
// - Pages Functions 무료 한도(하루 10만 번, Workers와 나눠 씀)를 아끼려고 _routes.json이 이 입구 주소와 /api/*, /mcp만 함수로 보낸다.
import manifest from "../site/assets/i18n/manifest.json";
import { BOT } from "./_lib/bots.js";

const LANGS = new Set(["ko", "en", "ja", "zh"]);
const PAGES = Object.fromEntries(Object.entries(manifest.pages || {}).map(([l, keys]) => [l, new Set(keys)]));

// 입구 주소 → 페이지 이름("index", "connect", 글 slug). 입구가 아니면 null.
export function entryKey(path) {
  if (path === "/" || path === "/index.html") return "index";
  const m = path.match(/^\/site(?:\/(?:([a-z0-9-]+?)(?:\.html)?)?)?$/);
  if (!m) return null;
  const k = m[1] || "index";
  return k === "index" || k === "connect" || /^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$/.test(k) ? k : null;
}

// Accept-Language에서 지원 언어 하나. 없으면 null(헤더 없음), 지원 언어가 없으면 "en".
export function pickLang(header) {
  if (!header) return null;
  const tags = header.split(",").map((part, i) => {
    const [tag, ...params] = part.trim().split(";");
    const q = params.map((p) => p.trim()).find((p) => p.startsWith("q="));
    return { tag: tag.trim().toLowerCase(), q: q ? Number(q.slice(2)) || 0 : 1, i };
  }).filter((t) => t.tag && t.tag !== "*" && t.q > 0).sort((a, b) => b.q - a.q || a.i - b.i);
  if (!tags.length) return null;
  for (const t of tags) {
    const base = t.tag.split("-")[0];
    if (LANGS.has(base)) return base;
  }
  return "en";
}

// 옮길 곳. 옮기지 않으면 null.
export function target(request) {
  if (request.method !== "GET" && request.method !== "HEAD") return null;
  const url = new URL(request.url);
  const key = entryKey(url.pathname);
  if (!key) return null;
  const h = request.headers;
  const ua = h.get("user-agent") || "";
  if (!ua || BOT.test(ua)) return null;
  const site = h.get("sec-fetch-site");
  if (site === "same-origin") return null;
  const ref = h.get("referer");
  if (ref) { try { if (new URL(ref).origin === url.origin) return null; } catch {} }
  const mode = h.get("sec-fetch-mode");
  if (mode && mode !== "navigate") return null;
  const lang = pickLang(h.get("accept-language"));
  if (!lang || lang === "ko" || !PAGES[lang]?.has(key)) return null;
  const q = new URLSearchParams(url.search);
  q.delete("fb-auto");
  q.append("fb-auto", "1");
  return `/${lang}/site/${key === "index" ? "" : key}?${q}`;
}

// Cloudflare Pages는 *.html 요청을 확장자 없는 주소로 308 이동시키므로,
// Google Search Console 소유권 확인 파일은 200 그대로 돌려준다.
const VERIFY_HTML = "/google249be9370e9f0598.html";

export async function onRequest({ request, next, env }) {
  if ((request.method === "GET" || request.method === "HEAD") && new URL(request.url).pathname === VERIFY_HTML) {
    return env.ASSETS.fetch(new Request(new URL(VERIFY_HTML.slice(0, -5), request.url), request));
  }
  const to = target(request);
  if (!to) return next();
  return new Response(null, {
    status: 302,
    headers: { location: to, "cache-control": "private, no-store", vary: "Accept-Language, Sec-Fetch-Site" },
  });
}
