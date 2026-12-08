/* Fieldbook 조회수와 방문자수 (서버 functions/api/views.js, 저장소 D1 fieldbook-views).
 * - 글: byline에 미리 잡아 둔 자리(.fb-vc[data-fb-views="<글>"], tools/fix_byline.py가 넣음)에 "조회 N".
 * - 글 목록: 카드 메타 줄의 자리(.fb-vc[data-v="<글>"], tools/build_index.py가 그림)에 눈 모양과 숫자.
 *   목록은 검색할 때마다 카드를 다시 그리므로, 그린 뒤 window.fbCount()를 부르면 다시 채운다.
 * - 모든 페이지 맨 끝 왼쪽 구석: "방문자 오늘 N명 · 전체 N명".
 * - 숫자는 페이지가 뜬 뒤, 처음부터 너비를 잡아 둔 자리에만 채워서 레이아웃이 밀리지 않는다(site.css .fb-vc).
 *   요청이 실패하거나 6초 안에 오지 않으면, 또는 0이면 아무것도 보이지 않는다. 자기 API 말고 외부 요청은 없다.
 * - 쿠키를 쓰지 않는다. 같은 브라우저는 하루(한국 시간)에 글마다 한 번, 방문은 하루 한 번만 세 달라고 보낸다(localStorage).
 *   서버도 하루 단위 해시로 한 번 더 거른다. localStorage가 막혀 있어도 페이지는 그대로 돌고, 거르기는 서버가 맡는다.
 * - 주소에 ?nocount를 붙여 한 번 열면 이 브라우저는 앞으로 세지 않는다(바닥 줄에 "이 브라우저는 세지 않아요").
 *   ?count를 붙여 열면 다시 센다. 둘 다 주소에서는 바로 지운다.
 * - 글자는 언어별 사전(assets/i18n/<언어>.js)에서 읽는다. 번역 페이지(/en/site/ 등)도 같은 글이면 같은 숫자로 센다(글 이름이 같다).
 */
(() => {
  if (window.fbCount) return;
  const I = window.FB_I18N || {};
  const T = (k, v) => String(I[k] ?? k).replace(/\{(\w+)\}/g, (m, n) => (v && n in v ? v[n] : m));
  const LANG = (document.documentElement.lang || "ko").slice(0, 2);
  const API = "/api/views";
  const KEY = "fb-count";
  const OFF = "fb-nocount";
  const ls = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} },
    del(k) { try { localStorage.removeItem(k); } catch {} },
  };
  const day = new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10);

  // ?nocount / ?count
  let off = ls.get(OFF) === "1";
  try {
    const u = new URL(location.href);
    if (u.searchParams.has("nocount")) { ls.set(OFF, "1"); off = true; u.searchParams.delete("nocount"); }
    if (u.searchParams.has("count")) { ls.del(OFF); off = false; u.searchParams.delete("count"); }
    if (u.href !== location.href) history.replaceState(history.state, "", u.pathname + u.search + u.hash);
  } catch {}

  // 오늘 이 브라우저에서 이미 센 것: {d: 날짜, v: 방문 셌음, p: [센 글], t: 마지막으로 센 때(목록 캐시를 새로 받는 표시)}
  let st = null;
  try { st = JSON.parse(ls.get(KEY) || "null"); } catch {}
  if (!st || typeof st !== "object") st = {};
  if (st.d !== day || !Array.isArray(st.p)) st = { d: day, v: 0, p: [], t: typeof st.t === "string" ? st.t : "" };

  const slot = document.querySelector(".fb-vc[data-fb-views]");
  const slug = slot && /^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$/.test(slot.dataset.fbViews) ? slot.dataset.fbViews : "";
  const list = !!document.querySelector(".fb-vc[data-v]") || !!document.getElementById("grid");

  const short = (x) => String(x).replace(/\.0$/, "");
  // 한국어는 천·만·억(내림), 다른 언어는 그 언어의 짧은 표기(1.2K, 1.2万 등, 내림)
  let compact = null;
  try { compact = new Intl.NumberFormat(LANG, { notation: "compact", maximumFractionDigits: 1, roundingMode: "trunc" }); } catch {}
  const nf = (n) =>
    LANG !== "ko" ? (n < 1000 || !compact ? String(n) : compact.format(n))
      : n < 1000 ? String(n)
      : n < 10000 ? short(Math.floor(n / 100) / 10) + "천"
      : n < 1e8 ? short(Math.floor(n / 1000) / 10) + "만"
      : short(Math.floor(n / 1e7) / 10) + "억";
  const full = (n) => n.toLocaleString(LANG === "ko" ? "ko-KR" : LANG === "zh" ? "zh-CN" : LANG);
  const EYE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="2.8"/></svg>';

  let data = null;
  let first = true;
  function fill() {
    if (!data) return;
    const fade = first;
    first = false;
    document.querySelectorAll(".fb-vc[data-v]").forEach((el) => {
      const n = Number(data.posts[el.dataset.v]) || 0;
      if (el.dataset.n === String(n)) return;
      el.dataset.n = String(n);
      if (n > 0) {
        el.innerHTML = EYE + '<span class="fb-sr"></span>' + nf(n);
        el.querySelector(".fb-sr").textContent = T("count.viewsSr");
        el.title = T("count.views", { n: full(n) });
        el.classList.toggle("fade", fade);
      } else {
        el.textContent = "";
        el.removeAttribute("title");
      }
    });
    if (slot && fade) {
      const n = Number(data.views) || 0;
      if (n > 0) {
        slot.textContent = T("count.views", { n: nf(n) });
        slot.title = T("count.viewsTitle", { n: full(n) });
        slot.classList.add("fade");
      }
    }
  }
  window.fbCount = fill;

  function foot() {
    const parts = [];
    if (data && data.today > 0) parts.push(T("count.today", { n: full(data.today) }));
    if (data && data.total > 0) parts.push(T("count.total", { n: full(data.total) }));
    let text = parts.length ? T("count.visitors", { parts: parts.join(" · ") }) : "";
    if (off) text += (text ? " · " : "") + T("count.off");
    if (!text) return;
    let el = document.querySelector(".fb-visits");
    if (!el) {
      el = document.createElement("div");
      el.className = "fb-visits";
      document.body.appendChild(el);
    }
    el.textContent = text;
  }

  const ctl = typeof AbortController === "function" ? new AbortController() : null;
  const timer = setTimeout(() => ctl && ctl.abort(), 6000);
  const body = (r) => (r.ok ? r.json() : Promise.reject(r.status));
  const needVisit = !off && !st.v;
  const needView = !off && !!slug && !st.p.includes(slug);
  let req;
  if (needVisit || needView) {
    req = fetch(API, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ slug, all: list }),
      credentials: "omit",
      signal: ctl ? ctl.signal : undefined,
    })
      .then(body)
      .then((d) => {
        if (d && d.ok) {
          st.v = 1;
          if (slug && !st.p.includes(slug)) st.p.push(slug);
          st.t = Date.now().toString(36);
          ls.set(KEY, JSON.stringify(st));
        }
        return d;
      });
  } else {
    // 이 브라우저가 마지막으로 센 뒤에는 브라우저 캐시(1분)를 건너뛰고 새로 받는다.
    req = fetch(API + (st.t ? "?r=" + encodeURIComponent(st.t) : ""), { credentials: "omit", signal: ctl ? ctl.signal : undefined }).then(body);
  }
  req
    .then((d) => {
      clearTimeout(timer);
      if (!d || !d.ok) throw new Error("views");
      const posts = d.posts && typeof d.posts === "object" ? d.posts : {};
      data = { today: Number(d.today) || 0, total: Number(d.total) || 0, posts, views: d.views != null ? d.views : posts[slug] };
      fill();
      foot();
    })
    .catch(() => {
      clearTimeout(timer);
      foot();
    });
})();
