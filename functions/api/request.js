// 주제 요청 받기: POST /api/request (site/assets/request.js 팝업이 보냄)
// - Cloudflare Turnstile 토큰을 서버에서 확인한다(비밀값 env.TURNSTILE_SECRET, 대시보드에 둠).
// - 요청은 KV(env.REQUESTS)에 req:<시각>:<무작위> 키로 쌓는다. IP는 저장하지 않고, 속도 제한에만
//   하루 단위 소금을 넣은 해시로 쓴다(키는 1시간 뒤 사라짐).
// 종류 값은 화면 언어와 관계없이 이 한국어 이름으로 온다(site/assets/request.js가 보이는 글자만 번역한다).
const KINDS = ["오픈소스 레포", "MCP 서버", "에이전트 스킬", "개념·아키텍처", "기타"];
const LANGS = ["ko", "en", "ja", "zh"];
const LIMIT_PER_HOUR = 5;

const json = (status, body) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

const clean = (v, max) => String(v ?? "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, "").trim().slice(0, max);

async function sha256(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 24);
}

export async function onRequestPost({ request, env }) {
  if (!env.REQUESTS) return json(503, { ok: false, error: "storage-not-configured" });
  const type = request.headers.get("content-type") || "";
  if (!type.includes("application/json")) return json(415, { ok: false, error: "json-only" });
  const raw = await request.text();
  if (raw.length > 8000) return json(413, { ok: false, error: "too-large" });
  let body;
  try { body = JSON.parse(raw); } catch { return json(400, { ok: false, error: "bad-json" }); }

  const kind = KINDS.includes(body.kind) ? body.kind : "기타";
  const link = clean(body.link, 500);
  const title = clean(body.title, 160);
  const details = clean(body.details, 3000);
  if (link && !/^https?:\/\/[^\s]+\.[^\s]+$/.test(link)) return json(400, { ok: false, error: "bad-link" });
  if (!link && !title) return json(400, { ok: false, error: "need-link-or-title" });
  if (!details) return json(400, { ok: false, error: "need-details" });

  const ip = request.headers.get("cf-connecting-ip") || "";
  if (env.TURNSTILE_SECRET) {
    const form = new FormData();
    form.append("secret", env.TURNSTILE_SECRET);
    form.append("response", clean(body.token, 2048));
    if (ip) form.append("remoteip", ip);
    const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: form });
    const v = await r.json().catch(() => ({}));
    if (!v.success) return json(403, { ok: false, error: "captcha" });
  } else if (!env.ALLOW_NO_CAPTCHA) {
    return json(503, { ok: false, error: "captcha-not-configured" });
  }

  const day = new Date().toISOString().slice(0, 10);
  const who = await sha256(`${day}|${ip}|${request.headers.get("user-agent") || ""}`);
  const hour = new Date().toISOString().slice(0, 13);
  const rlKey = `rl:${hour}:${who}`;
  const count = Number((await env.REQUESTS.get(rlKey)) || 0);
  if (count >= LIMIT_PER_HOUR) return json(429, { ok: false, error: "rate-limited" });
  await env.REQUESTS.put(rlKey, String(count + 1), { expirationTtl: 3600 });

  const at = new Date().toISOString();
  const id = `req:${at}:${crypto.randomUUID().slice(0, 8)}`;
  // 언어: 요청을 쓴 화면 언어(어느 언어 독자가 원하는지 보려고). 이름·연락처·IP는 여전히 저장하지 않는다.
  const lang = LANGS.includes(body.lang) ? body.lang : "ko";
  const record = { kind, link, title, details, at, lang, page: clean(body.page, 200), country: request.cf?.country || "" };
  await env.REQUESTS.put(id, JSON.stringify(record), { metadata: { kind, lang, title: title || link } });
  return json(200, { ok: true, id });
}

export const onRequest = () => json(405, { ok: false, error: "post-only" });
