// 답이 도움이 됐는지: POST /api/ask-feedback {slug | "site", v: "up" | "down", pass}
// 개수만 센다(askfb:<날짜>에 글별 up/down). 질문·답 내용과 IP는 받지도 저장하지도 않는다.
// /api/ask가 준 통행증(pass)이 있어야 받는다(아무나 숫자를 부풀리지 못하게).
const json = (status, body) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

export async function onRequestPost({ request, env }) {
  if (!env.REQUESTS) return json(503, { ok: false });
  let body;
  try { body = JSON.parse((await request.text()).slice(0, 600)); } catch { return json(400, { ok: false }); }
  const slug = String(body.slug || "");
  const v = body.v === "up" ? "up" : body.v === "down" ? "down" : "";
  const pass = String(body.pass || "").slice(0, 64);
  if (!v || !(slug === "site" || /^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$/.test(slug)) || !/^[0-9a-f]{32}$/.test(pass)) return json(400, { ok: false });
  if (!(await env.REQUESTS.get(`askpass:${pass}`))) return json(403, { ok: false });
  const seen = `askfbseen:${pass}`;
  const n = Number((await env.REQUESTS.get(seen)) || 0);
  if (n >= 20) return json(429, { ok: false });
  await env.REQUESTS.put(seen, String(n + 1), { expirationTtl: 3600 });
  const key = `askfb:${new Date().toISOString().slice(0, 10)}`;
  const cur = JSON.parse((await env.REQUESTS.get(key)) || "{}");
  cur[slug] = cur[slug] || { up: 0, down: 0 };
  cur[slug][v]++;
  await env.REQUESTS.put(key, JSON.stringify(cur), { expirationTtl: 60 * 86400 });
  return json(200, { ok: true });
}

export const onRequest = () => json(405, { ok: false });
