/* Fieldbook 질문 채팅 (떠 있는 채팅창).
 * 글 페이지에서는 그 글 하나에, 목록 페이지에서는 전체 글에 질문한다(scope: "site").
 * 오른쪽 아래 버튼을 누르면 채팅창이 열리고, 다시 누르거나 창 머리를 아래로 끌면 숨는다.
 * 질문은 /api/ask(functions/api/ask.js)로 보내고, 답은 Claude Haiku가 쓴다. 답은 흘러온다:
 * 먼저 A2UI v1.0 메시지(createSurface, updateComponents)로 그림 조각이 하나씩, 그다음 마무리 설명,
 * 끝으로 본문 링크와 이어서 물을 질문. 조각은 Fieldbook 카탈로그(assets/fieldbook-a2ui-catalog.json)의
 * 컴포넌트로 그리고, 값은 모두 textContent로 넣는다(HTML로 해석하지 않음).
 * 대화는 탭을 닫기 전까지 sessionStorage에 남는다. 서버에는 질문과 답을 저장하지 않는다.
 */
(() => {
  const art = document.querySelector("article");
  const file = (location.pathname.split("/").pop() || "").replace(/\.html$/, "");
  const SITE = file === "" || file === "index";
  const slug = SITE ? "site" : file;
  if ((!SITE && (!art || !/^\d{4}-\d{2}-\d{2}-/.test(slug))) || document.querySelector(".fb-chat")) return;
  const SITEKEY = window.FB_TURNSTILE_SITEKEY || "0x4AAAAAAGfWyksdM8qpbHki";
  // 화면 글자는 언어별 사전(assets/i18n/<언어>.js)에서. 답도 페이지 언어로 받는다(lang을 /api/ask로 보낸다).
  const I = window.FB_I18N || {};
  const L = (k, v) => String(I[k] ?? k).replace(/\{(\w+)\}/g, (m, n) => (v && n in v ? v[n] : m));
  const LANG = (document.documentElement.lang || "ko").slice(0, 2);
  const TS_LANG = { ko: "ko", en: "en", ja: "ja", zh: "zh-cn" }[LANG] || "auto";
  const BASE = new URL(".", document.currentScript?.src || location.href).href;
  // 번역 페이지에서 글 링크: 이 언어로 번역된 글이면 같은 언어 글로, 아니면 한국어 원문(/site/)으로.
  const PAGES = new Set(window.FB_I18N_PAGES || []);
  const postHref = (s) => (LANG === "ko" || PAGES.has(s) ? s + ".html" : "/site/" + s + ".html");
  const STORE = "fb-ask:" + (LANG === "ko" ? "" : LANG + ":") + slug;
  const T = SITE
    ? { title: L("ask.siteTitle"), fab: L("ask.fab"), hello: L("ask.siteHello"),
        chips: [L("ask.siteChip1"), L("ask.siteChip2"), L("ask.siteChip3"), L("ask.siteChip4")] }
    : { title: L("ask.postTitle"), fab: L("ask.fab"), hello: L("ask.postHello"),
        chips: [L("ask.postChip1"), L("ask.postChip2"), L("ask.postChip3"), L("ask.postChip4")] };
  const ERR = {
    "rate-limited": L("ask.err.rate"),
    "daily-cap": L("ask.err.daily"),
    captcha: L("ask.err.captcha"),
    "not-configured": L("ask.err.notReady"),
    "captcha-not-configured": L("ask.err.notReady"),
    busy: L("ask.err.busy"),
  };

  const css = `
.fb-fab{position:fixed;right:24px;bottom:24px;z-index:60;display:flex;align-items:center;gap:8px;height:52px;padding:0 20px 0 16px;border:0;border-radius:999px;background:#1d1d1f;color:#fff;font:700 15px/1 var(--fb-font,"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif);cursor:pointer;box-shadow:0 8px 28px rgba(0,0,0,.22)}
.fb-fab svg{width:22px;height:22px;flex:none}
.fb-fab:hover{background:#000}
.fb-fab:focus-visible{outline:3px solid #d6002a;outline-offset:3px}
.fb-fab[aria-expanded=true] .fb-fab-open,.fb-fab[aria-expanded=false] .fb-fab-close{display:none}
.fb-chat{position:fixed;right:24px;bottom:88px;z-index:59;width:min(760px,calc(100vw - 48px));height:min(920px,calc(100dvh - 112px));display:flex;flex-direction:column;background:#fff;border:1px solid #e3e3e8;border-radius:20px;box-shadow:0 24px 64px rgba(0,0,0,.2);overflow:hidden;font:16.5px/1.7 var(--fb-font,"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif);color:#1d1d1f;transform-origin:bottom right;transition:transform .2s ease,opacity .2s ease}
.fb-chat[hidden]{display:none}
.fb-chat.closing{opacity:0;transform:translateY(24px) scale(.98)}
.fb-chat *{box-sizing:border-box}
.fb-chat-head{flex:none;padding:8px 18px 12px;border-bottom:1px solid #ebebef;cursor:grab;touch-action:none;user-select:none}
.fb-chat-head:active{cursor:grabbing}
.fb-chat-grip{display:block;width:40px;height:4px;border-radius:2px;background:#d5d5db;margin:0 auto 10px}
.fb-chat-head strong{display:block;font-size:16px;font-weight:800}
.fb-chat-log{flex:1 1 auto;overflow-y:auto;padding:16px 16px 8px;display:flex;flex-direction:column;gap:12px;overscroll-behavior:contain}
.fb-q{align-self:flex-end;max-width:85%;background:#1d1d1f;color:#fff;border-radius:16px 16px 4px 16px;padding:9px 14px;white-space:pre-wrap}
.fb-a{align-self:flex-start;max-width:100%;background:#f5f6f8;border-radius:16px 16px 16px 4px;padding:12px 14px;white-space:pre-wrap}
.fb-a.err{color:#b00020;background:#fff3f5}
.fb-a.wait{color:#8a8a90}
.fb-ui{align-self:stretch;display:grid;gap:10px}
.fb-chips{display:flex;flex-wrap:wrap;gap:6px}
.fb-chips button,.u-sug{font:inherit;font-size:13.5px;font-weight:600;color:#4a4a4f;background:#fff;border:1px solid #dcdce2;border-radius:999px;padding:6px 12px;cursor:pointer;text-align:left}
.fb-chips button:hover,.u-sug:hover{color:#d6002a;border-color:#d6002a}
.fb-chat-cap{flex:none;padding:0 16px;overflow:hidden}
.fb-chat-cap:empty{display:none}
.fb-chat form{flex:none;display:flex;gap:8px;align-items:flex-end;padding:10px 12px max(10px,env(safe-area-inset-bottom));border-top:1px solid #ebebef}
.fb-chat textarea{flex:1 1 auto;font:inherit;font-size:16px;line-height:1.5;color:#1d1d1f;background:#f5f6f8;border:1.5px solid transparent;border-radius:12px;padding:10px 12px;min-width:0;min-height:46px;max-height:max(46px,35dvh);field-sizing:content;width:0;resize:none;scrollbar-width:none}
.fb-chat textarea:focus{outline:0;background:#fff;border-color:#d6002a}
.fb-chat form button{flex:none;width:44px;height:44px;border:0;border-radius:12px;background:#d6002a;color:#fff;cursor:pointer;display:grid;place-items:center}
.fb-chat form button:disabled{opacity:.45;cursor:default}
.fb-chat form button svg{width:20px;height:20px}
.fb-typing{display:inline-flex;gap:5px;align-items:center;padding:14px 16px}
.fb-typing i{width:7px;height:7px;border-radius:50%;background:#9a9aa0;animation:fb-dot 1.2s infinite ease-in-out}
.fb-typing i:nth-child(2){animation-delay:.15s}.fb-typing i:nth-child(3){animation-delay:.3s}
@keyframes fb-dot{0%,80%,100%{opacity:.3;transform:translateY(0)}40%{opacity:1;transform:translateY(-4px)}}
.fb-skel{align-self:stretch;display:grid;gap:8px}
.fb-skel i{display:block;height:44px;border-radius:12px;background:linear-gradient(90deg,#f0f0f3 25%,#e4e4ea 37%,#f0f0f3 63%);background-size:400% 100%;animation:fb-shimmer 1.4s infinite linear}
.fb-skel i:nth-child(2){width:82%}.fb-skel i:nth-child(3){width:58%;height:18px}
@keyframes fb-shimmer{0%{background-position:100% 0}100%{background-position:0 0}}
.fb-src{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.fb-src a{display:inline-flex;align-items:center;gap:5px;font-size:13.5px;font-weight:600;color:#d6002a;background:#fff3f5;border-radius:999px;padding:6px 12px;text-decoration:none}
.fb-src a::after{content:"→";font-weight:700}
.fb-src a:hover{background:#ffe1e7}
.fb-next{align-items:center;margin-top:2px}
.fb-next-label{font-size:12.5px;font-weight:700;color:#8a8a90;margin-right:2px}
@media(prefers-reduced-motion:reduce){.fb-typing i,.fb-skel i{animation:none}}
/* A2UI 컴포넌트 (Fieldbook 카탈로그) */
.u-col{display:grid;gap:10px}
.u-row{display:flex;flex-wrap:wrap;gap:8px}
.u-row>*{flex:1 1 120px}
.u-card{border:1px solid #e3e3e8;border-radius:14px;padding:12px 14px;background:#fff;display:grid;gap:8px}
.u-text{margin:0;white-space:pre-wrap}
.u-text.heading{font-weight:800;font-size:15.5px}
.u-text.caption{font-size:13px;color:#8a8a90}
.u-steps{list-style:none;margin:0;padding:0;display:grid;gap:8px;counter-reset:u}
.u-steps li{counter-increment:u;position:relative;padding:10px 12px 10px 44px;border:1px solid #e3e3e8;border-radius:12px;background:#fff}
.u-steps li::before{content:counter(u);position:absolute;left:12px;top:11px;width:22px;height:22px;border-radius:50%;background:#1d1d1f;color:#fff;font-size:12px;font-weight:800;display:grid;place-items:center}
.u-steps b{display:block;font-size:14.5px}
.u-steps span{display:block;font-size:13.5px;color:#4a4a4f;line-height:1.55}
.u-stat{border:1px solid #e3e3e8;border-radius:12px;padding:10px 12px;background:#fff}
.u-stat strong{display:block;font-size:22px;line-height:1.2;font-weight:800;color:#d6002a;font-variant-numeric:tabular-nums}
.u-stat em{font-style:normal;font-size:12.5px;font-weight:700;color:#1d1d1f;margin-left:3px}
.u-stat span{display:block;font-size:12.5px;color:#4a4a4f;line-height:1.45;margin-top:4px}
.u-cmp{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.u-cmp>div{border-radius:12px;padding:10px 12px;background:#fff;border:1px solid #e3e3e8}
.u-cmp>div:first-child{background:#fff7f8;border-color:#ffd9e0}
.u-cmp b{display:block;font-size:14px;margin-bottom:4px}
.u-cmp ul{margin:0;padding-left:1.1em;font-size:13.5px;line-height:1.55}
.u-table{overflow-x:auto;border:1px solid #e3e3e8;border-radius:12px;background:#fff}
.u-table table{border-collapse:collapse;width:100%;font-size:13.5px;line-height:1.5}
.u-table th,.u-table td{text-align:left;padding:7px 10px;border-bottom:1px solid #ebebef;vertical-align:top}
.u-table tr:last-child td{border-bottom:0}
.u-table th{font-weight:700;color:#4a4a4f;background:#fafafb}
.u-call{display:flex;gap:8px;align-items:baseline;border-radius:12px;padding:9px 12px;background:#fff;border:1px solid #e3e3e8;border-left:4px solid #8a8a90;font-size:14px;line-height:1.55}
.u-call.high{border-left-color:#b00020}.u-call.mid{border-left-color:#b35c00}
.u-call b{flex:none;font-size:12px}
.u-code{margin:0;background:#1d1d1f;color:#f5f6f8;border-radius:12px;padding:10px 12px;overflow-x:auto;font:12.5px/1.6 "SF Mono",Menlo,Consolas,monospace;white-space:pre}
.u-fig{margin:0}
.u-fig img{display:block;width:100%;height:auto;border-radius:10px;border:1px solid #e3e3e8;cursor:zoom-in}
.u-fig figcaption{font-size:12.5px;color:#8a8a90;margin-top:4px;text-align:left}
@media(max-width:600px){.fb-fab{right:16px;bottom:16px}.fb-fab span{display:none}.fb-fab{padding:0;width:52px;justify-content:center}.fb-chat{right:0;left:0;bottom:0;width:100%;height:92dvh;border-radius:20px 20px 0 0}.fb-chat:not([hidden])~.fb-fab{bottom:auto;top:calc(8dvh + 10px);right:12px;width:40px;height:40px;box-shadow:none}}
.fb-resize{position:absolute;left:0;top:0;width:26px;height:26px;z-index:2;cursor:nwse-resize;touch-action:none}
.fb-resize::before{content:"";position:absolute;left:7px;top:7px;width:10px;height:10px;border-left:2.5px solid #c4c4cc;border-top:2.5px solid #c4c4cc;border-radius:3px 0 0 0}
.fb-resize:hover::before{border-color:#d6002a}
@media(max-width:600px){.fb-resize{display:none}}
.fb-acts{display:flex;gap:4px;align-items:center;margin-top:-4px}
.fb-acts button{font:inherit;font-size:12.5px;font-weight:600;color:#8a8a90;background:none;border:0;border-radius:8px;padding:4px 8px;cursor:pointer}
.fb-acts button:hover{color:#1d1d1f;background:#f0f0f3}
.fb-acts button[aria-pressed=true]{color:#d6002a;background:#fff3f5}
.fb-retry{font:inherit;font-size:13px;font-weight:700;color:#b00020;background:#fff;border:1px solid #ffc2cd;border-radius:999px;padding:5px 12px;cursor:pointer;margin-top:8px;display:inline-block}
.fb-chat form button.stop{background:#1d1d1f}
.fb-chat-head .fb-clear{position:absolute;right:16px;top:22px;font:inherit;font-size:12.5px;font-weight:600;color:#8a8a90;background:none;border:0;cursor:pointer;padding:4px 6px;border-radius:8px}
.fb-chat-head .fb-clear:hover{color:#1d1d1f;background:#f0f0f3}
.fb-chat-head{position:relative}
.fb-sel{position:absolute;z-index:58;display:flex;align-items:center;gap:6px;height:36px;padding:0 14px;border:0;border-radius:999px;background:#1d1d1f;color:#fff;font:700 13.5px/1 var(--fb-font,"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif);cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.22)}
.fb-sel[hidden]{display:none}
.fb-hask{margin-left:10px;vertical-align:middle;font:600 12.5px/1 var(--fb-font,"Pretendard",system-ui,sans-serif);color:#8a8a90;background:#f5f6f8;border:0;border-radius:999px;padding:6px 10px;cursor:pointer;opacity:0;transition:opacity .15s}
h2:hover .fb-hask,h3:hover .fb-hask,.fb-hask:focus-visible{opacity:1}
.fb-hask:hover{color:#d6002a;background:#fff3f5}
@media(hover:none){.fb-hask{opacity:.9}}
.u-verdict{--vc:#b35c00;border:1px solid #e3e3e8;border-left:4px solid var(--vc);border-radius:12px;padding:10px 14px;background:#fff}
.u-verdict.try{--vc:#0a7d32}.u-verdict.watch{--vc:#3b5bdb}.u-verdict.skip{--vc:#6b6b72}
.u-verdict b{display:flex;align-items:center;gap:7px;font-size:13.5px;color:var(--vc);margin-bottom:3px}
.u-verdict b::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--vc)}
.u-posts{display:grid;gap:8px}
.u-posts a{display:block;border:1px solid #e3e3e8;border-radius:12px;padding:10px 14px;background:#fff;text-decoration:none;color:#1d1d1f}
.u-posts a:hover{border-color:#d6002a}
.u-posts b{display:block;font-size:14.5px}
.u-posts span{display:block;font-size:13px;color:#4a4a4f;line-height:1.5;margin-top:2px}
`;
  const style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  const ICON_CHAT = '<svg class="fb-fab-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>';
  const ICON_X = '<svg class="fb-fab-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  const ICON_SEND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  const ICON_STOP = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="7" y="7" width="10" height="10" rx="2"/></svg>';

  const panel = el("section", "fb-chat");
  panel.hidden = true;
  panel.id = "fb-chat";
  panel.setAttribute("aria-label", T.title);
  panel.innerHTML = `
<i class="fb-resize" title="${L("ask.resize")}" aria-hidden="true"></i>
<div class="fb-chat-head" title="${L("ask.dragClose")}"><i class="fb-chat-grip"></i><strong></strong><button type="button" class="fb-clear">${L("ask.new")}</button></div>
<div class="fb-chat-log" aria-live="polite"></div>
<div class="fb-chat-cap" aria-label="${L("ask.captcha")}"></div>
<form><textarea maxlength="500" rows="1" aria-label="${L("ask.input")}" placeholder="${L("ask.placeholder")}"></textarea><button type="submit" aria-label="${L("ask.send")}">${ICON_SEND}</button></form>`;
  panel.querySelector(".fb-chat-head strong").textContent = T.title;
  const fab = el("button", "fb-fab");
  fab.type = "button";
  fab.setAttribute("aria-controls", "fb-chat");
  fab.setAttribute("aria-expanded", "false");
  fab.innerHTML = ICON_CHAT + ICON_X + "<span></span>";
  fab.setAttribute("aria-label", fab.querySelector("span").textContent = T.fab); // 좁은 화면은 글자를 숨기므로 이름도 같이(2026-12-08)
  document.body.append(panel, fab);

  const head = panel.querySelector(".fb-chat-head");
  const log = panel.querySelector(".fb-chat-log");
  const cap = panel.querySelector(".fb-chat-cap");
  const form = panel.querySelector("form");
  const ta = form.querySelector("textarea");
  const btn = form.querySelector("button");

  // ── 열고 닫기: 버튼, Esc, 머리를 아래로 끌기 ──
  function open() {
    panel.hidden = false;
    panel.classList.remove("closing");
    panel.style.transform = "";
    fab.setAttribute("aria-expanded", "true");
    fab.setAttribute("aria-label", fab.querySelector("span").textContent = L("ask.close")); // 좁은 화면은 글자를 숨기므로 이름도 같이(2026-12-08)
    if (!log.childElementCount) restore();
    ta.focus({ preventScroll: true });
  }
  function close() {
    fab.setAttribute("aria-expanded", "false");
    fab.setAttribute("aria-label", fab.querySelector("span").textContent = T.fab); // 좁은 화면은 글자를 숨기므로 이름도 같이(2026-12-08)
    panel.classList.add("closing");
    setTimeout(() => { panel.hidden = true; panel.classList.remove("closing"); panel.style.transform = ""; }, 180);
  }
  fab.addEventListener("click", () => (panel.hidden ? open() : close()));
  addEventListener("keydown", (e) => { if (e.key === "Escape" && !panel.hidden) { close(); fab.focus(); } });
  let dragY = null;
  head.addEventListener("pointerdown", (e) => { if (e.target.closest("button")) return; dragY = e.clientY; head.setPointerCapture(e.pointerId); panel.style.transition = "none"; });
  head.addEventListener("pointermove", (e) => { if (dragY == null) return; const d = Math.max(0, e.clientY - dragY); panel.style.transform = `translateY(${d}px)`; panel.style.opacity = String(Math.max(0.4, 1 - d / 400)); });
  const drop = (e) => {
    if (dragY == null) return;
    const d = e.clientY - dragY;
    dragY = null;
    panel.style.transition = "";
    panel.style.opacity = "";
    if (d > 90) close(); else panel.style.transform = "";
  };
  head.addEventListener("pointerup", drop);
  head.addEventListener("pointercancel", drop);

  // 창 밖을 누르면 닫는다(질문 버튼, 그림 크게 보기, 글에서 바로 묻는 버튼은 빼고).
  document.addEventListener("pointerdown", (e) => {
    if (panel.hidden || resizing) return;
    if (e.target.closest(".fb-chat,.fb-fab,.fb-sel,.fb-hask,dialog.fb-zoom")) return;
    close();
  });

  // 크기 조절: 왼쪽 위 모서리를 끈다(창이 오른쪽 아래에 붙어 있어서). 크기는 이 브라우저에 기억한다.
  const grip = panel.querySelector(".fb-resize");
  let resizing = null;
  const clampSize = (w, h) => [Math.max(340, Math.min(w, innerWidth - 32)), Math.max(380, Math.min(h, innerHeight - 110))];
  const applySize = (w, h) => { [w, h] = clampSize(w, h); panel.style.width = w + "px"; panel.style.height = h + "px"; return [w, h]; };
  const wide = () => matchMedia("(min-width:601px)").matches;
  try { const s = JSON.parse(localStorage.getItem("fb-ask-size") || "null"); if (s && wide()) applySize(s[0], s[1]); } catch {}
  grip.addEventListener("pointerdown", (e) => {
    if (!wide()) return;
    e.preventDefault();
    const r = panel.getBoundingClientRect();
    resizing = { x: e.clientX, y: e.clientY, w: r.width, h: r.height, size: null };
    grip.setPointerCapture(e.pointerId);
    panel.style.transition = "none";
  });
  grip.addEventListener("pointermove", (e) => { if (resizing) resizing.size = applySize(resizing.w + (resizing.x - e.clientX), resizing.h + (resizing.y - e.clientY)); });
  const endResize = () => {
    if (!resizing) return;
    if (resizing.size) { try { localStorage.setItem("fb-ask-size", JSON.stringify(resizing.size)); } catch {} }
    panel.style.transition = "";
    setTimeout(() => { resizing = null; }, 0);
  };
  grip.addEventListener("pointerup", endResize);
  grip.addEventListener("pointercancel", endResize);
  grip.addEventListener("dblclick", () => { panel.style.width = ""; panel.style.height = ""; try { localStorage.removeItem("fb-ask-size"); } catch {} });
  addEventListener("resize", () => { if (panel.style.width && wide()) applySize(parseFloat(panel.style.width), parseFloat(panel.style.height)); else if (!wide()) { panel.style.width = ""; panel.style.height = ""; } });

  // ── A2UI 그리기 (Fieldbook 카탈로그) ──
  const figs = () => (art ? [...(art.querySelector(".fb-detail") || art).querySelectorAll("figure")].filter((f) => f.querySelector("img")) : []);
  const VERDICT = { try: L("ask.verdict.try"), cond: L("ask.verdict.cond"), watch: L("ask.verdict.watch"), skip: L("ask.verdict.skip") };
  const R = {
    Column: (c, kid) => { const n = el("div", "u-col"); (c.children || []).forEach((id) => kid(id, n)); return n; },
    Row: (c, kid) => { const n = el("div", "u-row"); (c.children || []).forEach((id) => kid(id, n)); return n; },
    Card: (c, kid) => { const n = el("div", "u-card"); (c.children || (c.child ? [c.child] : [])).forEach((id) => kid(id, n)); return n; },
    Text: (c) => el("p", "u-text " + (["heading", "caption"].includes(c.variant) ? c.variant : ""), String(c.text ?? "")),
    Steps: (c) => { const n = el("ol", "u-steps"); (c.items || []).slice(0, 8).forEach((it) => { const li = el("li"); li.append(el("b", "", String(it.title ?? ""))); if (it.detail) li.append(el("span", "", String(it.detail))); n.append(li); }); return n; },
    Stat: (c) => { const n = el("div", "u-stat"); const s = el("strong", "", String(c.value ?? "")); if (c.unit) s.append(el("em", "", String(c.unit))); n.append(s); if (c.label) n.append(el("span", "", String(c.label))); return n; },
    Compare: (c) => { const n = el("div", "u-cmp"); [[c.leftName, c.left], [c.rightName, c.right]].forEach(([name, items]) => { const d = el("div"); d.append(el("b", "", String(name ?? ""))); const ul = el("ul"); (items || []).slice(0, 8).forEach((t) => ul.append(el("li", "", String(t)))); d.append(ul); n.append(d); }); return n; },
    Table: (c) => { const w = el("div", "u-table"), t = el("table"); if ((c.headers || []).length) { const tr = el("tr"); c.headers.slice(0, 6).forEach((h) => tr.append(el("th", "", String(h)))); t.append(tr); } (c.rows || []).slice(0, 12).forEach((r) => { const tr = el("tr"); (r || []).slice(0, 6).forEach((v) => tr.append(el("td", "", String(v)))); t.append(tr); }); w.append(t); return w; },
    Callout: (c) => { const lv = ["high", "mid", "low"].includes(c.level) ? c.level : "low"; const n = el("div", "u-call " + lv); n.append(el("b", "", { high: L("ask.call.high"), mid: L("ask.call.mid"), low: L("ask.call.low") }[lv]), el("span", "", String(c.text ?? ""))); return n; },
    Code: (c) => el("pre", "u-code", String(c.text ?? "")),
    Figure: (c) => { const src = figs()[Number(c.figure) - 1]; if (!src) return null; const n = el("figure", "u-fig"); const img = src.querySelector("img").cloneNode(true); img.loading = "lazy"; n.append(img, el("figcaption", "", String(c.text || src.querySelector("figcaption")?.textContent || ""))); return n; },
    Verdict: (c) => { const k = VERDICT[c.kind] ? c.kind : "cond"; const n = el("div", "u-verdict " + k); n.append(el("b", "", VERDICT[k]), el("span", "", String(c.text ?? ""))); return n; },
    Posts: (c) => { const n = el("div", "u-posts"); (c.items || []).slice(0, 4).forEach((p) => { if (!p || !/^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$/.test(p.slug || "")) return; const a = el("a"); a.href = postHref(p.slug); a.append(el("b", "", String(p.title || p.slug)), el("span", "", String(p.note || ""))); n.append(a); }); return n.childElementCount ? n : null; },
  };
  // 지금까지 받은 컴포넌트로 surface를 다시 그린다(아직 안 온 자식은 건너뛰고, 오면 채워진다).
  function paint(comps, wrap) {
    wrap.textContent = "";
    if (!comps.has("root")) return;
    const seen = new Set();
    const kid = (id, parent, depth = 0) => {
      const c = comps.get(id);
      if (!c || seen.has(id) || depth > 6 || !R[c.component]) return;
      seen.add(id);
      const node = R[c.component](c, (cid, p) => kid(cid, p, depth + 1));
      if (node) parent.append(node);
    };
    kid("root", wrap);
  }
  log.addEventListener("click", (e) => { const img = e.target.closest(".u-fig img"); if (img) zoom(img.currentSrc || img.src); });
  function zoom(src) {
    let d = document.querySelector("dialog.fb-zoom");
    if (!d) { d = document.createElement("dialog"); d.className = "fb-zoom"; d.innerHTML = '<button type="button" aria-label="' + L("ui.close") + '">×</button><img alt=""><p></p>'; document.body.appendChild(d); d.addEventListener("click", () => d.close()); }
    d.querySelector("img").src = src;
    d.querySelector("p").textContent = "";
    d.showModal();
  }

  // ── 대화 상태 ──
  let pass = "";
  try { pass = sessionStorage.getItem("fb-ask-pass") || ""; } catch {}
  let token = "", widget = null, tsLoading = null, pending = null, busy = false, ctrl = null;
  let turns = [];
  try { turns = JSON.parse(sessionStorage.getItem(STORE) || "[]"); if (!Array.isArray(turns)) turns = []; } catch { turns = []; }
  const save = () => { try { sessionStorage.setItem(STORE, JSON.stringify(turns.slice(-12))); } catch {} };
  const historyFor = () => turns.filter((t) => t.answer || (t.comps || []).length).slice(-3).map((t) => ({ q: t.q, a: t.answer || L("ask.figOnly") }));

  function loadTurnstile() {
    if (window.turnstile) return Promise.resolve(window.turnstile);
    if (tsLoading) return tsLoading;
    tsLoading = new Promise((res, rej) => {
      const sc = document.createElement("script");
      sc.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
      sc.async = true;
      sc.onload = () => res(window.turnstile);
      sc.onerror = rej;
      document.head.appendChild(sc);
    });
    return tsLoading;
  }
  // 사람 확인 상자는 확인하는 동안과 다시 확인이 필요할 때(오류, 시간 초과, 직접 눌러야 하는 도전)만 보인다.
  // 통과하면 "성공!"을 잠깐 보여 준 뒤 높이를 줄이며 접는다. 위젯은 지우지 않고 숨기기만 하므로
  // 토큰 발급과 자동 갱신은 그대로 돌아간다. 1시간 통행증이 끝나면 needCaptcha가 다시 펼친다.
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  let capAnim = null;
  function showCap() {
    if (capAnim) { capAnim.cancel(); capAnim = null; }
    if (!cap.hidden) return;
    cap.hidden = false;
    const h = cap.offsetHeight;
    if (h && !still.matches) capAnim = cap.animate([{ height: "0px", opacity: 0 }, { height: h + "px", opacity: 1 }], { duration: 200, easing: "ease-out" });
  }
  function hideCap() {
    if (cap.hidden || capAnim?.closing) return;
    if (capAnim) { capAnim.cancel(); capAnim = null; }
    if (still.matches) { cap.hidden = true; return; }
    const h = cap.offsetHeight;
    const a = cap.animate([{ height: h + "px", opacity: 1 }, { height: "0px", opacity: 0 }], { duration: 220, delay: 600, easing: "ease-in", fill: "forwards" });
    a.closing = true;
    capAnim = a;
    a.onfinish = () => { if (capAnim !== a) return; capAnim = null; cap.hidden = true; a.cancel(); };
  }
  function needCaptcha() {
    return loadTurnstile().then((ts) => new Promise((res) => {
      pending = res;
      showCap();
      if (widget !== null) { ts.reset(widget); return; }
      widget = ts.render(cap, { sitekey: SITEKEY, theme: "light", language: TS_LANG,
        callback: (t) => { token = t; hideCap(); if (pending) { const p = pending; pending = null; p(t); } },
        "expired-callback": () => { token = ""; }, "error-callback": () => { token = ""; showCap(); },
        "before-interactive-callback": showCap, "timeout-callback": showCap, "unsupported-callback": showCap });
    }));
  }
  const add = (node) => { log.append(node); log.scrollTop = log.scrollHeight; return node; };
  const typing = (n) => { n.className = "fb-a wait fb-typing"; n.innerHTML = "<i></i><i></i><i></i>"; n.setAttribute("aria-label", L("ask.typing")); return n; };
  // 처음 보여 줄 질문: 글마다 준비한 질문(assets/ask-questions.json)이 있으면 그걸, 없으면 공통 질문을 쓴다.
  let starters = null;
  function greet() {
    const chips = el("div", "fb-chips");
    const fill = (list) => { chips.textContent = ""; list.forEach((q) => { const b = el("button", "", q); b.type = "button"; b.addEventListener("click", () => ask(q)); chips.append(b); }); };
    fill(starters || T.chips);
    log.prepend(chips);
    if (!SITE && !starters) {
      fetch(BASE + (LANG === "ko" ? "ask-questions.json" : `i18n/ask-questions.${LANG}.json`)).then((r) => (r.ok ? r.json() : {})).then((all) => {
        const mine = (all && all[slug]) || [];
        if (Array.isArray(mine) && mine.length) { starters = mine.slice(0, 4).map(String); if (chips.isConnected) fill(starters); }
      }).catch(() => {});
    }
  }

  // 답의 근거로 가는 링크. 글 페이지에서는 절 제목으로 전체 글의 h2·h3를 찾고, 목록 페이지에서는 글 주소를 건다.
  const norm = (s) => String(s || "").replace(/\s+/g, " ").trim().toLowerCase();
  // 소제목 글자(옆에 붙인 "물어보기" 버튼은 뺀다).
  const headText = (h) => { const c = h.cloneNode(true); c.querySelectorAll(".fb-hask").forEach((n) => n.remove()); return c.textContent.trim(); };
  // 서버는 한국어 원문 절 제목으로 근거를 준다. 번역 페이지의 제목에는 원문이 data-ko로 붙어 있다.
  const headKey = (h) => h.dataset.ko || headText(h);
  function sourceLinks(list) {
    const wrap = el("div", "fb-src");
    wrap.append(el("span", "fb-next-label", SITE ? L("ask.srcSite") : L("ask.srcPost")));
    let n = 0;
    if (SITE) {
      for (const s of Array.isArray(list) ? list : []) {
        const m = String(s?.url || "").match(/\/site\/(\d{4}-\d{2}-\d{2}-[a-z0-9-]+)$/);
        if (!m) continue;
        const link = el("a", "", String((LANG !== "ko" && s.titleT) || s.title || m[1]));
        link.href = postHref(m[1]);
        wrap.append(link); n++;
      }
      return n ? wrap : null;
    }
    const scope = art.querySelector(".fb-detail") || art;
    const heads = [...scope.querySelectorAll("h2,h3")].filter((h) => !h.closest("details,.tldr"));
    const used = new Set();
    for (const title of Array.isArray(list) ? list : []) {
      const want = norm(title);
      if (!want) continue;
      const h = heads.find((x) => norm(headKey(x)) === want || norm(headText(x)) === want) || heads.find((x) => norm(headKey(x)).includes(want) || want.includes(norm(headKey(x))));
      if (!h || used.has(h)) continue;
      used.add(h);
      if (!h.id) h.id = "sec-" + (heads.indexOf(h) + 1);
      const link = el("a", "", headText(h));
      link.href = "#" + h.id;
      // 좁은 화면에서는 채팅창이 글을 가리니 닫고 간다.
      link.addEventListener("click", () => { if (matchMedia("(max-width:900px)").matches) close(); });
      wrap.append(link);
    }
    return used.size ? wrap : null;
  }
  function tail(turn, last) {
    const links = sourceLinks(turn.sources);
    if (links) add(links);
    if (last && (turn.suggestions || []).length) {
      const chips = el("div", "fb-chips fb-next");
      chips.append(el("span", "fb-next-label", L("ask.next")));
      turn.suggestions.forEach((q) => { const b = el("button", "", q); b.type = "button"; b.addEventListener("click", () => ask(q)); chips.append(b); });
      add(chips);
    }
  }
  function restore() {
    greet();
    turns.forEach((t, i) => {
      add(el("div", "fb-q", t.q));
      if ((t.comps || []).length) { const ui = el("div", "fb-ui"); paint(new Map(t.comps.map((c) => [c.id, c])), ui); add(ui); }
      if (t.answer) add(el("div", "fb-a", t.answer));
      if (t.stopped) add(el("div", "u-text caption", L("ask.stopped")));
      tail(t, i === turns.length - 1);
    });
  }
  panel.querySelector(".fb-clear").addEventListener("click", () => {
    if (busy) return;
    turns = []; save();
    log.textContent = "";
    greet();
  });

  // 흘러오는 JSON에서 마무리 설명("answer") 값만 미리 꺼내 보여 준다.
  function partialAnswer(raw) {
    const m = raw.match(/"answer"\s*:\s*"((?:[^"\\]|\\.)*)/);
    if (!m) return "";
    const body = m[1].replace(/\\u[0-9a-fA-F]{0,3}$/, "").replace(/\\$/, "");
    try { return JSON.parse('"' + body + '"'); } catch { return ""; }
  }
  function skeleton() {
    const s = el("div", "fb-skel");
    s.setAttribute("aria-hidden", "true");
    s.innerHTML = "<i></i><i></i><i></i>";
    return s;
  }
  function errorBox(a, question, code, detail) {
    log.querySelectorAll(".fb-skel").forEach((n) => n.remove());
    const box = a.isConnected ? a : add(el("div"));
    box.className = "fb-a err";
    box.removeAttribute("aria-label");
    box.textContent = (ERR[code] || L("ask.err.generic")) + (detail ? "\n(" + detail + ")" : "");
    if (!["rate-limited", "daily-cap", "not-configured", "captcha-not-configured"].includes(code)) {
      const again = el("button", "fb-retry", L("ask.retry"));
      again.type = "button";
      again.addEventListener("click", () => { const q = box.previousElementSibling; if (q?.classList.contains("fb-q")) q.remove(); box.remove(); ask(question); });
      box.append(document.createElement("br"), again);
    }
  }
  async function send(question, a, turn) {
    const r = await fetch("/api/ask", { method: "POST", headers: { "content-type": "application/json" }, signal: ctrl.signal,
      body: JSON.stringify(SITE ? { scope: "site", question, pass, token, lang: LANG, history: historyFor() } : { slug, question, pass, token, lang: LANG, history: historyFor() }) });
    const savePass = (p) => { if (p) { pass = p; try { sessionStorage.setItem("fb-ask-pass", pass); } catch {} } };
    if (!(r.headers.get("content-type") || "").includes("text/event-stream")) {
      const j = await r.json().catch(() => ({}));
      savePass(j.pass);
      if (j.error === "captcha" && !a.dataset.retried) {
        a.dataset.retried = "1";
        a.className = "fb-a wait";
        a.textContent = L("ask.human");
        token = await needCaptcha();
        typing(a);
        return send(question, a, turn);
      }
      token = "";
      return errorBox(a, question, j.error, j.detail);
    }
    token = "";
    const reader = r.body.getReader(), dec = new TextDecoder();
    const comps = new Map();
    let buf = "", raw = "", mode = "json", finished = false, note = "", skel = null, textEl = null, surfaceEl = null;
    const text = (s) => {
      if (!textEl) {
        skel?.remove();
        textEl = el("div", "fb-a");
        if (a.isConnected) a.replaceWith(textEl); else add(textEl);
      }
      textEl.textContent = s;
      turn.answer = s;
      log.scrollTop = log.scrollHeight;
    };
    try {
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        buf += dec.decode(value, { stream: true });
        let i;
        while ((i = buf.indexOf("\n\n")) >= 0) {
          const line = buf.slice(0, i).trim();
          buf = buf.slice(i + 2);
          if (!line.startsWith("data:")) continue;
          let ev;
          try { ev = JSON.parse(line.slice(5)); } catch { continue; }
          if (ev.start) { savePass(ev.pass); mode = ev.mode; if (ev.note) { console.warn("ask:", ev.note); note = ev.note; } }
          else if (ev.a2ui?.createSurface) {
            // 그림이 오기 시작하면 점 세 개를 그림 자리와 뼈대로 바꾼다.
            surfaceEl = el("div", "fb-ui");
            a.replaceWith(surfaceEl);
            skel = skeleton();
            surfaceEl.after(skel);
          } else if (ev.a2ui?.updateComponents && surfaceEl) {
            (ev.a2ui.updateComponents.components || []).forEach((c) => c && c.id && comps.set(c.id, c));
            turn.comps = [...comps.values()];
            paint(comps, surfaceEl);
            log.scrollTop = log.scrollHeight;
          } else if (ev.d != null) {
            raw += ev.d;
            const shown = mode === "plain" ? raw : partialAnswer(raw);
            if (shown) text(shown);
          } else if (ev.done) {
            finished = true;
            skel?.remove();
            const ans = ev.answer || (ev.refusal ? L("ask.refusal") : "");
            if (ans) text(ans); else if (a.isConnected) a.remove();
            turn.sources = ev.sources || [];
            turn.suggestions = ev.suggestions || [];
            if (note) add(el("div", "u-text caption", L("ask.noFig", { note })));
            tail(turn, true);
          } else if (ev.error) { finished = true; turn.failed = true; errorBox(a, question, ev.error, ev.detail); }
        }
      }
    } catch (e) {
      if (e?.name !== "AbortError") throw e;
      // 멈춤: 지금까지 온 것만 남긴다.
      finished = true;
      skel?.remove();
      if (a.isConnected) a.remove();
      if (turn.answer || (turn.comps || []).length) { turn.stopped = true; add(el("div", "u-text caption", L("ask.stopped"))); tail(turn, true); } else turn.failed = true;
    }
    if (!finished) { turn.failed = true; errorBox(a, question, "upstream", "stream ended early"); }
  }
  async function ask(question) {
    question = String(question || "").trim();
    if (question.length < 2 || busy) return;
    if (panel.hidden) open();
    busy = true;
    ctrl = new AbortController();
    btn.classList.add("stop");
    btn.innerHTML = ICON_STOP;
    btn.setAttribute("aria-label", L("ask.stop"));
    log.querySelectorAll(".fb-next").forEach((n) => n.remove());
    add(el("div", "fb-q", question));
    const a = typing(add(el("div")));
    const turn = { q: question, comps: [], answer: "", sources: [], suggestions: [] };
    try {
      if (!pass && !token) {
        a.className = "fb-a wait";
        a.textContent = L("ask.human");
        token = await needCaptcha();
        typing(a);
      }
      await send(question, a, turn);
    } catch (e) {
      turn.failed = true;
      if (e?.name === "AbortError") { if (a.isConnected) a.remove(); }
      else errorBox(a, question, "network", "");
    } finally {
      if (!turn.failed) { turns.push(turn); save(); }
      busy = false;
      ctrl = null;
      btn.classList.remove("stop");
      btn.innerHTML = ICON_SEND;
      btn.setAttribute("aria-label", L("ask.send"));
      log.scrollTop = log.scrollHeight;
    }
  }
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    if (busy) { ctrl?.abort(); return; }
    const q = ta.value;
    ta.value = "";
    ask(q);
  });
  ta.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); if (!busy) form.requestSubmit(); } });

  // ── 글에서 바로 묻기: 드래그한 문장, 소제목 옆 버튼 ──
  // 글 페이지에서만 붙인다. 목록 페이지의 article은 글 카드라서(querySelector가 첫 카드를 잡는다) 붙이지 않는다.
  if (art && !SITE) {
    const selBtn = el("button", "fb-sel", L("ask.selBtn"));
    selBtn.type = "button";
    selBtn.hidden = true;
    document.body.append(selBtn);
    let picked = "";
    const hide = () => { selBtn.hidden = true; };
    document.addEventListener("selectionchange", () => { if (String(getSelection()).trim().length < 4) hide(); });
    art.addEventListener("pointerup", () => setTimeout(() => {
      const sel = getSelection();
      const s = String(sel).replace(/\s+/g, " ").trim();
      if (!sel.rangeCount || s.length < 4 || s.length > 300 || !art.contains(sel.anchorNode) || sel.anchorNode.parentElement?.closest(".fb-chat,pre")) return hide();
      const r = sel.getRangeAt(0).getBoundingClientRect();
      if (!r.width && !r.height) return hide();
      picked = s;
      selBtn.hidden = false;
      selBtn.style.top = scrollY + r.bottom + 8 + "px";
      selBtn.style.left = Math.max(12, Math.min(scrollX + r.left, scrollX + innerWidth - 170)) + "px";
    }, 10));
    selBtn.addEventListener("pointerdown", (e) => e.preventDefault());
    selBtn.addEventListener("click", () => { hide(); getSelection().removeAllRanges(); ask(L("ask.selQ", { text: picked })); });

    const scope = art.querySelector(".fb-detail") || art;
    [...scope.querySelectorAll("h2,h3")].filter((h) => !h.closest("details,.tldr")).forEach((h) => {
      const title = h.textContent.trim();
      const b = el("button", "fb-hask", L("ask.hask"));
      b.type = "button";
      b.setAttribute("aria-label", L("ask.haskAria", { title }));
      b.addEventListener("click", (e) => { e.stopPropagation(); ask(L("ask.haskQ", { title })); });
      h.append(b);
    });
  }
  if (location.hash === "#ask") open();
})();
