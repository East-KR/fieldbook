// 글 조회수와 방문자수: /api/views (site/assets/counter.js가 부른다)
// - POST {slug, all?}: 이 브라우저의 방문(오늘 한 번)과 글 조회(오늘 글마다 한 번)를 세고, 그 글 조회수와 오늘·전체 방문자수를 돌려준다.
//   slug가 ""이면 방문만 센다(글 목록, MCP 연결 페이지). all이 true면 모든 글 조회수(posts)도 함께 준다(글 목록 첫 방문).
// - GET: 모든 글 조회수 + 오늘·전체 방문자수. 1분 동안 브라우저에만 캐시한다(private, 엣지에는 두지 않는다).
// - 저장소는 D1(바인딩 VIEWS, 데이터베이스 fieldbook-views, 표는 migrations/0001_views.sql). KV는 쓰기 한도가 작아
//   질문 채팅과 함께 쓰면 한도가 차므로 여기에는 쓰지 않는다.
// - 쿠키를 쓰지 않고 IP를 저장하지 않는다. 같은 브라우저인지는 sha256(오늘의 무작위 솔트 | IP | User-Agent)로만 본다.
//   솔트는 날마다 새로 만들고 지난 날짜의 솔트와 해시는 지운다. 브라우저 쪽(localStorage)에서 한 번, 여기서 한 번 더 거른다.
// - 실제 site/ 글(site/assets/post-names.json)만 받고, 흔한 봇·스크립트 User-Agent와 다른 사이트에서 온 요청은 세지 않는다.
import names from "../../site/assets/post-names.json";

const POSTS = new Set(names.map((n) => n.slug));
const MAX_BODY = 300;
// 검색엔진·링크 미리보기·모니터링·헤드리스 브라우저·스크립트. 사람이 쓰는 앱 안 브라우저(카카오톡, 인스타그램 등)는 세게 둔다.
const BOT =
  /bot\b|bot\/|crawl|spider|slurp|scrap|preview|monitor|uptime|lighthouse|pagespeed|headless|phantom|puppeteer|playwright|selenium|webdriver|curl\/|wget|httpie|python|aiohttp|go-http|java\/|okhttp|axios|node-fetch|undici|libwww|perl|ruby|php\/|facebookexternalhit|embedly|yeti|\bdaum\/|baidu|yandex|petal|semrush|ahrefs|bytespider|ccbot|gptbot|chatgpt|claude|anthropic|perplexity|\+https?:/i;

const json = (status, body, cache = "no-store") =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": cache, "x-robots-tag": "noindex" },
  });

// 한국 시간 기준 오늘(YYYY-MM-DD)
const today = () => new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10);

async function sha256(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 24);
}

// 오늘의 솔트. 이 isolate가 오늘 처음 쓸 때 한 번 읽고(없으면 만들고), 그때 지난 날짜의 솔트와 해시를 지운다.
let saltDay = "";
let saltVal = "";
async function daySalt(db, day) {
  if (saltDay === day) return saltVal;
  const fresh = crypto.randomUUID() + crypto.randomUUID();
  const res = await db.batch([
    db.prepare("DELETE FROM seen WHERE day < ?1").bind(day),
    db.prepare("DELETE FROM salt WHERE day < ?1").bind(day),
    db.prepare("INSERT OR IGNORE INTO salt (day, v) VALUES (?1, ?2)").bind(day, fresh),
    db.prepare("SELECT v FROM salt WHERE day = ?1").bind(day),
  ]);
  saltVal = res[3].results[0].v;
  saltDay = day;
  return saltVal;
}

// 같은 사이트에서 보낸 요청인지(다른 사이트가 숫자를 올리지 못하게)
function sameSite(request) {
  const site = request.headers.get("sec-fetch-site");
  if (site && site !== "same-origin") return false;
  const origin = request.headers.get("origin");
  if (!origin) return true;
  try {
    return new URL(origin).host === new URL(request.url).host;
  } catch {
    return false;
  }
}

const readTotals = (db, day) =>
  db
    .prepare(
      "SELECT COALESCE((SELECT n FROM visitors_daily WHERE day = ?1), 0) AS today, COALESCE((SELECT SUM(n) FROM visitors_daily), 0) AS total",
    )
    .bind(day);
const readAll = (db) => db.prepare("SELECT slug, n FROM post_views WHERE n > 0");
const toMap = (rows) => Object.fromEntries(rows.filter((r) => POSTS.has(r.slug)).map((r) => [r.slug, r.n]));

export async function onRequestPost({ request, env }) {
  const db = env.VIEWS;
  if (!db) return json(503, { ok: false, error: "storage-not-configured" });
  if (!(request.headers.get("content-type") || "").includes("application/json")) return json(415, { ok: false, error: "json-only" });
  if (Number(request.headers.get("content-length") || 0) > MAX_BODY) return json(413, { ok: false, error: "too-large" });
  const raw = await request.text();
  if (raw.length > MAX_BODY) return json(413, { ok: false, error: "too-large" });
  let body;
  try {
    body = JSON.parse(raw);
  } catch {
    return json(400, { ok: false, error: "bad-json" });
  }
  if (!body || typeof body !== "object" || Array.isArray(body)) return json(400, { ok: false, error: "bad-body" });
  const slug = body.slug ?? "";
  if (typeof slug !== "string" || (slug && !POSTS.has(slug))) return json(404, { ok: false, error: "no-such-post" });
  if (!sameSite(request)) return json(403, { ok: false, error: "cross-site" });

  const day = today();
  const ua = request.headers.get("user-agent") || "";
  const human = ua.length > 0 && ua.length < 600 && !BOT.test(ua);
  const stmts = [];
  if (human) {
    const salt = await daySalt(db, day);
    const h = await sha256(`${salt}|${request.headers.get("cf-connecting-ip") || ""}|${ua}`);
    // 오늘 처음 보는 해시일 때만 더한다. 더하기와 '봤음' 기록은 한 트랜잭션(batch) 안에서 이 순서로 한다.
    stmts.push(
      db
        .prepare(
          "INSERT INTO visitors_daily (day, n) SELECT ?1, 1 WHERE NOT EXISTS (SELECT 1 FROM seen WHERE day = ?1 AND h = ?2 AND slug = '') ON CONFLICT (day) DO UPDATE SET n = n + 1",
        )
        .bind(day, h),
      db.prepare("INSERT OR IGNORE INTO seen (day, h, slug) VALUES (?1, ?2, '')").bind(day, h),
    );
    if (slug) {
      const fresh = "WHERE NOT EXISTS (SELECT 1 FROM seen WHERE day = ?1 AND h = ?2 AND slug = ?3)";
      stmts.push(
        db.prepare(`INSERT INTO post_views (slug, n) SELECT ?3, 1 ${fresh} ON CONFLICT (slug) DO UPDATE SET n = n + 1`).bind(day, h, slug),
        db.prepare(`INSERT INTO post_views_daily (day, slug, n) SELECT ?1, ?3, 1 ${fresh} ON CONFLICT (day, slug) DO UPDATE SET n = n + 1`).bind(day, h, slug),
        db.prepare("INSERT OR IGNORE INTO seen (day, h, slug) VALUES (?1, ?2, ?3)").bind(day, h, slug),
      );
    }
  }
  const at = stmts.length;
  stmts.push(readTotals(db, day));
  if (slug) stmts.push(db.prepare("SELECT n FROM post_views WHERE slug = ?1").bind(slug));
  if (body.all === true) stmts.push(readAll(db));

  let res;
  try {
    res = await db.batch(stmts);
  } catch {
    return json(503, { ok: false, error: "storage-error" });
  }
  const totals = res[at].results[0] || { today: 0, total: 0 };
  const out = {
    ok: true,
    counted: { visitor: human && res[0].meta.changes > 0, view: human && !!slug && res[2].meta.changes > 0 },
    today: totals.today,
    total: totals.total,
  };
  let i = at + 1;
  if (slug) out.views = res[i++].results[0]?.n || 0;
  if (body.all === true) out.posts = toMap(res[i].results);
  return json(200, out);
}

export async function onRequestGet({ env }) {
  const db = env.VIEWS;
  if (!db) return json(503, { ok: false, error: "storage-not-configured" });
  const day = today();
  let res;
  try {
    res = await db.batch([readTotals(db, day), readAll(db)]);
  } catch {
    return json(503, { ok: false, error: "storage-error" });
  }
  const totals = res[0].results[0] || { today: 0, total: 0 };
  return json(200, { ok: true, today: totals.today, total: totals.total, posts: toMap(res[1].results) }, "private, max-age=60");
}

export const onRequest = () => json(405, { ok: false, error: "get-or-post" });
