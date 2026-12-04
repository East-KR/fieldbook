/* 이 글에 질문하기 (떠 있는 채팅창).
 * 오른쪽 아래 버튼을 누르면 채팅창이 열리고, 다시 누르거나 창 머리를 아래로 끌면 숨는다.
 * 질문은 /api/ask(functions/api/ask.js)로 보내고, 답은 이 글 전문을 근거로 Claude Haiku가 쓴다.
 * 답과 함께 오는 A2UI v1.0 메시지(createSurface, updateComponents)를 Fieldbook 카탈로그
 * (assets/fieldbook-a2ui-catalog.json)의 컴포넌트로 그린다. 값은 모두 textContent로 넣는다(HTML로 해석하지 않음).
 * 처음 한 번 Cloudflare Turnstile을 확인하고, 그 뒤 1시간은 통행증으로 다시 묻지 않는다. 질문과 답은 저장하지 않는다.
 */
(() => {
  const art = document.querySelector("article");
  const slug = (location.pathname.split("/").pop() || "").replace(/\.html$/, "");
  if (!art || !/^\d{4}-\d{2}-\d{2}-/.test(slug) || document.querySelector(".fb-chat")) return;
  const SITEKEY = window.FB_TURNSTILE_SITEKEY || "0x4AAAAAAGfWyksdM8qpbHki";
  const ERR = {
    "rate-limited": "한 시간에 물을 수 있는 횟수를 다 썼어요. 조금 뒤에 다시 물어봐 주세요.",
    "daily-cap": "오늘 받을 수 있는 질문이 모두 찼어요. 내일 다시 물어봐 주세요.",
    captcha: "자동 입력 방지 확인이 실패했어요. 다시 확인해 주세요.",
    "not-configured": "질문 기능을 준비하고 있어요.",
    "captcha-not-configured": "질문 기능을 준비하고 있어요.",
    busy: "지금은 답하는 쪽이 바빠요. 잠시 뒤 다시 시도해 주세요.",
  };

  const css = `
.fb-fab{position:fixed;right:24px;bottom:24px;z-index:60;display:flex;align-items:center;gap:8px;height:52px;padding:0 20px 0 16px;border:0;border-radius:999px;background:#1d1d1f;color:#fff;font:700 15px/1 "Pretendard","Apple SD Gothic Neo",system-ui,sans-serif;cursor:pointer;box-shadow:0 8px 28px rgba(0,0,0,.22)}
.fb-fab svg{width:22px;height:22px;flex:none}
.fb-fab:hover{background:#000}
.fb-fab:focus-visible{outline:3px solid #d6002a;outline-offset:3px}
.fb-fab[aria-expanded=true] .fb-fab-open,.fb-fab[aria-expanded=false] .fb-fab-close{display:none}
.fb-chat{position:fixed;right:24px;bottom:88px;z-index:59;width:min(760px,calc(100vw - 48px));height:min(920px,calc(100dvh - 112px));display:flex;flex-direction:column;background:#fff;border:1px solid #e3e3e8;border-radius:20px;box-shadow:0 24px 64px rgba(0,0,0,.2);overflow:hidden;font:16.5px/1.7 "Pretendard","Apple SD Gothic Neo",system-ui,sans-serif;color:#1d1d1f;transform-origin:bottom right;transition:transform .2s ease,opacity .2s ease}
.fb-chat[hidden]{display:none}
.fb-chat.closing{opacity:0;transform:translateY(24px) scale(.98)}
.fb-chat *{box-sizing:border-box}
.fb-chat-head{flex:none;padding:8px 18px 12px;border-bottom:1px solid #ebebef;cursor:grab;touch-action:none;user-select:none}
.fb-chat-head:active{cursor:grabbing}
.fb-chat-grip{display:block;width:40px;height:4px;border-radius:2px;background:#d5d5db;margin:0 auto 10px}
.fb-chat-head strong{display:block;font-size:16px;font-weight:800}
.fb-chat-head span{display:block;font-size:13px;color:#8a8a90;line-height:1.4}
.fb-chat-log{flex:1 1 auto;overflow-y:auto;padding:16px 16px 8px;display:flex;flex-direction:column;gap:12px;overscroll-behavior:contain}
.fb-q{align-self:flex-end;max-width:85%;background:#1d1d1f;color:#fff;border-radius:16px 16px 4px 16px;padding:9px 14px;white-space:pre-wrap}
.fb-a{align-self:flex-start;max-width:100%;background:#f5f6f8;border-radius:16px 16px 16px 4px;padding:12px 14px;white-space:pre-wrap}
.fb-a.err{color:#b00020;background:#fff3f5}
.fb-a.wait{color:#8a8a90}
.fb-ui{align-self:stretch;display:grid;gap:10px}
.fb-chips{display:flex;flex-wrap:wrap;gap:6px}
.fb-chips button,.u-sug{font:inherit;font-size:13.5px;font-weight:600;color:#4a4a4f;background:#fff;border:1px solid #dcdce2;border-radius:999px;padding:6px 12px;cursor:pointer;text-align:left}
.fb-chips button:hover,.u-sug:hover{color:#d6002a;border-color:#d6002a}
.fb-chat-cap{flex:none;padding:0 16px}
.fb-chat-cap:empty{display:none}
.fb-chat form{flex:none;display:flex;gap:8px;align-items:flex-end;padding:10px 12px 8px;border-top:1px solid #ebebef}
.fb-chat textarea{flex:1 1 auto;font:inherit;font-size:16px;line-height:1.5;color:#1d1d1f;background:#f5f6f8;border:1.5px solid transparent;border-radius:12px;padding:10px 12px;height:44px;max-height:120px;resize:none}
.fb-chat textarea:focus{outline:0;background:#fff;border-color:#d6002a}
.fb-chat form button{flex:none;width:44px;height:44px;border:0;border-radius:12px;background:#d6002a;color:#fff;cursor:pointer;display:grid;place-items:center}
.fb-chat form button:disabled{opacity:.45;cursor:default}
.fb-chat form button svg{width:20px;height:20px}
.fb-chat-note{flex:none;margin:0;padding:0 16px 10px;font-size:11.5px;line-height:1.5;color:#9a9aa0}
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
`;
  const style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  const ICON_CHAT = '<svg class="fb-fab-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>';
  const ICON_X = '<svg class="fb-fab-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';

  const panel = el("section", "fb-chat");
  panel.hidden = true;
  panel.id = "fb-chat";
  panel.setAttribute("aria-label", "이 글에 질문하기");
  panel.innerHTML = `
<div class="fb-chat-head" title="아래로 끌면 닫혀요"><i class="fb-chat-grip"></i><strong>이 글에 질문하기</strong><span>이 글 내용만 근거로 답해요</span></div>
<div class="fb-chat-log" aria-live="polite"></div>
<div class="fb-chat-cap" aria-label="자동 입력 방지"></div>
<form><textarea maxlength="500" rows="1" aria-label="질문" placeholder="궁금한 걸 물어보세요"></textarea><button type="submit" aria-label="보내기"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></form>
<p class="fb-chat-note">AI(Claude Haiku)가 이 글을 읽고 답해요. 틀릴 수 있어요. 질문은 Anthropic API로 보내고 저장하지 않아요.</p>`;
  const fab = el("button", "fb-fab");
  fab.type = "button";
  fab.setAttribute("aria-controls", "fb-chat");
  fab.setAttribute("aria-expanded", "false");
  fab.innerHTML = ICON_CHAT + ICON_X + "<span>질문하기</span>";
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
    fab.querySelector("span").textContent = "닫기";
    if (!log.childElementCount) greet();
    ta.focus({ preventScroll: true });
  }
  function close() {
    fab.setAttribute("aria-expanded", "false");
    fab.querySelector("span").textContent = "질문하기";
    panel.classList.add("closing");
    setTimeout(() => { panel.hidden = true; panel.classList.remove("closing"); panel.style.transform = ""; }, 180);
  }
  fab.addEventListener("click", () => (panel.hidden ? open() : close()));
  addEventListener("keydown", (e) => { if (e.key === "Escape" && !panel.hidden) { close(); fab.focus(); } });
  let dragY = null;
  head.addEventListener("pointerdown", (e) => { dragY = e.clientY; head.setPointerCapture(e.pointerId); panel.style.transition = "none"; });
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

  // ── A2UI 그리기 (Fieldbook 카탈로그) ──
  const figs = () => [...(art.querySelector(".fb-detail") || art).querySelectorAll("figure")].filter((f) => f.querySelector("img"));
  const R = {
    Column: (c, kid) => { const n = el("div", "u-col"); (c.children || []).forEach((id) => kid(id, n)); return n; },
    Row: (c, kid) => { const n = el("div", "u-row"); (c.children || []).forEach((id) => kid(id, n)); return n; },
    Card: (c, kid) => { const n = el("div", "u-card"); (c.children || (c.child ? [c.child] : [])).forEach((id) => kid(id, n)); return n; },
    Text: (c) => el("p", "u-text " + (["heading", "caption"].includes(c.variant) ? c.variant : ""), String(c.text ?? "")),
    Steps: (c) => { const n = el("ol", "u-steps"); (c.items || []).slice(0, 8).forEach((it) => { const li = el("li"); li.append(el("b", "", String(it.title ?? ""))); if (it.detail) li.append(el("span", "", String(it.detail))); n.append(li); }); return n; },
    Stat: (c) => { const n = el("div", "u-stat"); const s = el("strong", "", String(c.value ?? "")); if (c.unit) s.append(el("em", "", String(c.unit))); n.append(s); if (c.label) n.append(el("span", "", String(c.label))); return n; },
    Compare: (c) => { const n = el("div", "u-cmp"); [[c.leftName, c.left], [c.rightName, c.right]].forEach(([name, items]) => { const d = el("div"); d.append(el("b", "", String(name ?? ""))); const ul = el("ul"); (items || []).slice(0, 8).forEach((t) => ul.append(el("li", "", String(t)))); d.append(ul); n.append(d); }); return n; },
    Table: (c) => { const w = el("div", "u-table"), t = el("table"); if ((c.headers || []).length) { const tr = el("tr"); c.headers.slice(0, 6).forEach((h) => tr.append(el("th", "", String(h)))); t.append(tr); } (c.rows || []).slice(0, 12).forEach((r) => { const tr = el("tr"); (r || []).slice(0, 6).forEach((v) => tr.append(el("td", "", String(v)))); t.append(tr); }); w.append(t); return w; },
    Callout: (c) => { const lv = ["high", "mid", "low"].includes(c.level) ? c.level : "low"; const n = el("div", "u-call " + lv); n.append(el("b", "", { high: "주의", mid: "참고", low: "알아 두기" }[lv]), el("span", "", String(c.text ?? ""))); return n; },
    Code: (c) => el("pre", "u-code", String(c.text ?? "")),
    Figure: (c) => { const src = figs()[Number(c.figure) - 1]; if (!src) return null; const n = el("figure", "u-fig"); const img = src.querySelector("img").cloneNode(true); img.loading = "lazy"; n.append(img, el("figcaption", "", String(c.text || src.querySelector("figcaption")?.textContent || ""))); return n; },
    Suggestion: (c) => { const q = c.action?.event?.context?.question || c.label; if (!q) return null; const b = el("button", "u-sug", String(c.label || q)); b.type = "button"; b.addEventListener("click", () => ask(String(q))); return b; },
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
  log.addEventListener("click", (e) => { const img = e.target.closest(".u-fig img"); if (img) open_(img.currentSrc || img.src); });
  function open_(src) {
    let d = document.querySelector("dialog.fb-zoom");
    if (!d) { d = document.createElement("dialog"); d.className = "fb-zoom"; d.innerHTML = '<button type="button" aria-label="닫기">×</button><img alt=""><p></p>'; document.body.appendChild(d); d.addEventListener("click", () => d.close()); }
    d.querySelector("img").src = src;
    d.querySelector("p").textContent = "";
    d.showModal();
    return d;
  }

  // ── 묻고 답하기 ──
  let pass = "";
  try { pass = sessionStorage.getItem("fb-ask-pass") || ""; } catch {}
  let token = "", widget = null, tsLoading = null, pending = null, busy = false;
  const history = [];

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
  function needCaptcha() {
    return loadTurnstile().then((ts) => new Promise((res) => {
      pending = res;
      if (widget !== null) { ts.reset(widget); return; }
      widget = ts.render(cap, { sitekey: SITEKEY, theme: "light", language: "ko",
        callback: (t) => { token = t; if (pending) { const p = pending; pending = null; p(t); } },
        "expired-callback": () => { token = ""; }, "error-callback": () => { token = ""; } });
    }));
  }
  const add = (node) => { log.append(node); log.scrollTop = log.scrollHeight; return node; };
  function greet() {
    add(el("div", "fb-a", "안녕하세요. 이 글에서 궁금한 걸 물어보세요. 그림으로 먼저 보여 드리고 마지막에 정리해 드려요."));
    const chips = el("div", "fb-chips");
    ["한눈에 정리해 줘요", "어떻게 동작해요?", "설치 전에 조심할 점은요?", "숫자로 보면 어때요?"].forEach((q) => { const b = el("button", "", q); b.type = "button"; b.addEventListener("click", () => ask(q)); chips.append(b); });
    add(chips);
  }
  // 흘러오는 JSON에서 마무리 설명("answer") 값만 미리 꺼내 보여 준다.
  function partialAnswer(raw) {
    const m = raw.match(/"answer"\s*:\s*"((?:[^"\\]|\\.)*)/);
    if (!m) return "";
    const body = m[1].replace(/\\u[0-9a-fA-F]{0,3}$/, "").replace(/\\$/, "");
    try { return JSON.parse('"' + body + '"'); } catch { return ""; }
  }
  // 답의 근거가 된 본문 절로 가는 링크. 제목 글자로 전체 글의 h2·h3를 찾는다(못 찾으면 그 항목은 뺀다).
  const norm = (s) => String(s || "").replace(/\s+/g, " ").trim().toLowerCase();
  function sourceLinks(titles) {
    const scope = art.querySelector(".fb-detail") || art;
    const heads = [...scope.querySelectorAll("h2,h3")].filter((h) => !h.closest("details,.tldr"));
    const wrap = el("div", "fb-src");
    wrap.append(el("span", "fb-next-label", "본문에서 보기"));
    const used = new Set();
    for (const title of Array.isArray(titles) ? titles : []) {
      const want = norm(title);
      if (!want) continue;
      const h = heads.find((x) => norm(x.textContent) === want) || heads.find((x) => norm(x.textContent).includes(want) || want.includes(norm(x.textContent)));
      if (!h || used.has(h)) continue;
      used.add(h);
      if (!h.id) h.id = "sec-" + (heads.indexOf(h) + 1);
      const link = el("a", "", h.textContent.trim());
      link.href = "#" + h.id;
      // 좁은 화면에서는 채팅창이 글을 가리니 닫고 간다.
      link.addEventListener("click", () => { if (matchMedia("(max-width:900px)").matches) close(); });
      wrap.append(link);
    }
    return used.size ? wrap : null;
  }
  function skeleton() {
    const s = el("div", "fb-skel");
    s.setAttribute("aria-hidden", "true");
    s.innerHTML = "<i></i><i></i><i></i>";
    return s;
  }
  async function send(question, a) {
    const r = await fetch("/api/ask", { method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ slug, question, pass, token, history: history.slice(-3) }) });
    const savePass = (p) => { if (p) { pass = p; try { sessionStorage.setItem("fb-ask-pass", pass); } catch {} } };
    let skel = null, textEl = null, surfaceEl = null;
    const showErr = (code, detail) => {
      skel?.remove();
      const box = a.isConnected ? a : add(el("div"));
      box.className = "fb-a err";
      box.textContent = (ERR[code] || "답을 받지 못했어요. 잠시 뒤 다시 시도해 주세요.") + (detail ? "\n(" + detail + ")" : "");
    };
    if (!(r.headers.get("content-type") || "").includes("text/event-stream")) {
      const j = await r.json().catch(() => ({}));
      savePass(j.pass);
      if (j.error === "captcha" && !a.dataset.retried) {
        a.dataset.retried = "1";
        a.className = "fb-a wait";
        a.textContent = "사람인지 한 번만 확인할게요. 아래 확인이 끝나면 바로 답해 드려요.";
        token = await needCaptcha();
        a.className = "fb-a wait fb-typing";
        a.innerHTML = "<i></i><i></i><i></i>";
        return send(question, a);
      }
      token = "";
      return showErr(j.error, j.detail);
    }
    token = "";
    const reader = r.body.getReader(), dec = new TextDecoder();
    const comps = new Map();
    let buf = "", raw = "", mode = "json", finished = false, note = "";
    const text = (s) => {
      if (!textEl) {
        skel?.remove();
        textEl = el("div", "fb-a");
        if (a.isConnected) a.replaceWith(textEl); else add(textEl);
      }
      textEl.textContent = s;
      log.scrollTop = log.scrollHeight;
    };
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
          paint(comps, surfaceEl);
          log.scrollTop = log.scrollHeight;
        } else if (ev.d != null) {
          raw += ev.d;
          const shown = mode === "plain" ? raw : partialAnswer(raw);
          if (shown) text(shown);
        } else if (ev.done) {
          finished = true;
          skel?.remove();
          if (ev.answer) text(ev.answer); else if (a.isConnected) a.remove();
          history.push({ q: question, a: ev.answer || "(그림으로 답했어요)" });
          if (note) add(el("div", "u-text caption", "그림 없이 답했어요: " + note));
          const links = sourceLinks(ev.sources);
          if (links) add(links);
          if ((ev.suggestions || []).length) {
            const chips = el("div", "fb-chips fb-next");
            chips.append(el("span", "fb-next-label", "이어서 물어보기"));
            ev.suggestions.forEach((q) => { const b = el("button", "", q); b.type = "button"; b.addEventListener("click", () => ask(q)); chips.append(b); });
            add(chips);
          }
        } else if (ev.error) { finished = true; showErr(ev.error, ev.detail); }
      }
    }
    if (!finished) showErr("upstream", "stream ended early");
  }
  async function ask(question) {
    question = question.trim();
    if (question.length < 2 || busy) return;
    busy = true;
    btn.disabled = true;
    add(el("div", "fb-q", question));
    log.querySelectorAll(".fb-next").forEach((n) => n.remove());
    const a = add(el("div", "fb-a wait fb-typing"));
    a.innerHTML = "<i></i><i></i><i></i>";
    a.setAttribute("aria-label", "답을 쓰고 있어요");
    try {
      if (!pass && !token) {
        a.className = "fb-a wait";
        a.textContent = "사람인지 한 번만 확인할게요. 아래 확인이 끝나면 바로 답해 드려요.";
        token = await needCaptcha();
        a.className = "fb-a wait fb-typing";
        a.innerHTML = "<i></i><i></i><i></i>";
      }
      await send(question, a);
    } catch {
      log.querySelectorAll(".fb-skel").forEach((n) => n.remove());
      const box = a.isConnected ? a : add(el("div"));
      box.className = "fb-a err";
      box.textContent = "답을 받지 못했어요. 네트워크를 확인하고 다시 시도해 주세요.";
    } finally {
      busy = false;
      btn.disabled = false;
      log.scrollTop = log.scrollHeight;
    }
  }
  form.addEventListener("submit", (e) => { e.preventDefault(); const q = ta.value; ta.value = ""; ask(q); });
  ta.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); form.requestSubmit(); } });
  if (location.hash === "#ask") open();
})();
