/* 글 찾기: 왼쪽 아래 버튼을 누르면 글로 다룬 도구 이름이 A–Z, 가–하 순으로 나온다.
 * 이름을 누르면 그 글로 간다. 오픈소스가 아닌 글(개념 등)은 핵심 낱말로 적혀 있다.
 * 목록은 assets/post-names.json(tools/build_names.py가 만든다)에서 읽는다. 번역 페이지(/en/site/ 등)에서는
 * assets/i18n/post-names.<언어>.json(tools/i18n.py build가 만든다)을 읽고, 번역이 없는 글은 한국어 원문으로 잇는다.
 * 화면 글자는 언어별 사전(assets/i18n/<언어>.js)에서 읽는다.
 */
(() => {
  if (document.querySelector(".fb-find")) return;
  const I = window.FB_I18N || {};
  const T = (k, v) => String(I[k] ?? k).replace(/\{(\w+)\}/g, (m, n) => (v && n in v ? v[n] : m));
  const LANG = (document.documentElement.lang || "ko").slice(0, 2);
  const BASE = new URL(".", document.currentScript?.src || location.href).href;
  const here = (location.pathname.split("/").pop() || "").replace(/\.html$/, "");
  const css = `
.fb-findfab{position:fixed;left:24px;bottom:24px;z-index:60;display:flex;align-items:center;gap:8px;height:52px;padding:0 20px 0 16px;border:1px solid #e3e3e8;border-radius:999px;background:#fff;color:#1d1d1f;font:700 15px/1 var(--fb-font,"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif);cursor:pointer;box-shadow:0 8px 28px rgba(0,0,0,.14)}
.fb-findfab svg{width:20px;height:20px;flex:none}
.fb-findfab:hover{border-color:#1d1d1f}
.fb-findfab:focus-visible{outline:3px solid #d6002a;outline-offset:3px}
.fb-find{position:fixed;left:24px;bottom:88px;z-index:59;width:min(380px,calc(100vw - 32px));height:min(640px,calc(100dvh - 112px));display:flex;flex-direction:column;background:#fff;border:1px solid #e3e3e8;border-radius:20px;box-shadow:0 24px 64px rgba(0,0,0,.2);overflow:hidden;font:15.5px/1.5 var(--fb-font,"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif);color:#1d1d1f}
.fb-find[hidden]{display:none}
.fb-find *{box-sizing:border-box}
.fb-find-head{flex:none;padding:16px 16px 12px;border-bottom:1px solid #ebebef}
.fb-find-head strong{display:block;font-size:16px;font-weight:800;margin-bottom:10px}
.fb-find-head strong span{font-weight:600;color:#6b6b72;font-size:13px;margin-left:6px}
.fb-find-head input{width:100%;font:inherit;font-size:15px;color:#1d1d1f;background:#f5f6f8;border:1.5px solid transparent;border-radius:10px;padding:9px 12px}
.fb-find-head input:focus{outline:0;background:#fff;border-color:#d6002a}
.fb-find-body{flex:1 1 auto;display:flex;min-height:0}
.fb-find-list{flex:1 1 auto;overflow-y:auto;padding:4px 8px 14px;overscroll-behavior:contain;scroll-behavior:smooth}
.fb-find-list h3{position:sticky;top:0;margin:0;padding:10px 8px 4px;font-size:12.5px;font-weight:800;color:#d6002a;background:#fff;letter-spacing:.02em}
.fb-find-list a{display:block;padding:7px 8px;border-radius:10px;text-decoration:none;color:#1d1d1f}
.fb-find-list a:hover,.fb-find-list a:focus-visible{background:#f5f6f8;outline:0}
.fb-find-list a[aria-current=page]{background:#fff3f5}
.fb-find-list b{display:block;font-size:15px;font-weight:700}
.fb-find-list small{display:block;font-size:12.5px;color:#6b6b72;line-height:1.4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fb-find-empty{padding:24px 12px;color:#6b6b72;font-size:14px}
.fb-find-jump{flex:none;width:30px;overflow-y:auto;padding:8px 0;display:flex;flex-direction:column;align-items:center;gap:1px;border-left:1px solid #f0f0f3;scrollbar-width:none}
.fb-find-jump button{font:700 11px/1 var(--fb-font,"Pretendard",system-ui,sans-serif);color:#6b6b72;background:none;border:0;border-radius:6px;width:22px;height:17px;cursor:pointer;padding:0}
.fb-find-jump button:hover{color:#d6002a;background:#fff3f5}
@media(max-width:600px){.fb-findfab{left:16px;bottom:16px;width:52px;padding:0;justify-content:center}.fb-findfab span{display:none}.fb-find{left:0;right:0;bottom:0;width:100%;height:86dvh;border-radius:20px 20px 0 0}}
`;
  const style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };

  const fab = el("button", "fb-findfab");
  fab.type = "button";
  fab.setAttribute("aria-expanded", "false");
  fab.setAttribute("aria-controls", "fb-find");
  fab.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M8 6h12M8 12h12M8 18h12"/><circle cx="3.5" cy="6" r="1" fill="currentColor"/><circle cx="3.5" cy="12" r="1" fill="currentColor"/><circle cx="3.5" cy="18" r="1" fill="currentColor"/></svg><span></span>';
  fab.querySelector("span").textContent = T("finder.fab");
  fab.setAttribute("aria-label", T("finder.fab")); // 좁은 화면에서는 글자를 숨기므로 이름을 따로 단다(Lighthouse 에이전트용 접근성 트리, 2026-12-08)
  const panel = el("section", "fb-find");
  panel.id = "fb-find";
  panel.hidden = true;
  panel.setAttribute("aria-label", T("finder.title"));
  panel.innerHTML = '<div class="fb-find-head"><strong><b></b><span></span></strong><input type="search" autocomplete="off"></div><div class="fb-find-body"><div class="fb-find-list"></div><div class="fb-find-jump" aria-hidden="true"></div></div>';
  panel.querySelector(".fb-find-head b").textContent = T("finder.title");
  panel.querySelector(".fb-find-head b").style.fontWeight = "inherit";
  panel.querySelector("input").placeholder = T("finder.placeholder");
  panel.querySelector("input").setAttribute("aria-label", T("finder.inputAria"));
  document.body.append(panel, fab);
  const list = panel.querySelector(".fb-find-list");
  const jump = panel.querySelector(".fb-find-jump");
  const input = panel.querySelector("input");
  const count = panel.querySelector(".fb-find-head span");

  // 묶음 글자: 영문은 첫 글자(대문자), 숫자·기호는 #, 한글은 첫소리(ㄱ, ㄴ, …).
  const CHO = ["ㄱ", "ㄱ", "ㄴ", "ㄷ", "ㄷ", "ㄹ", "ㅁ", "ㅂ", "ㅂ", "ㅅ", "ㅅ", "ㅇ", "ㅈ", "ㅈ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"];
  function group(name) {
    const ch = name.trim().replace(/^['"‘“(]+/, "")[0] || "#";
    const code = ch.charCodeAt(0);
    if (/[a-z]/i.test(ch)) return ch.toUpperCase();
    if (code >= 0xac00 && code <= 0xd7a3) return CHO[Math.floor((code - 0xac00) / 588)];
    return "#";
  }
  const rank = (g) => (g === "#" ? 0 : /[A-Z]/.test(g) ? 1 : 2);
  const en = new Intl.Collator("en", { sensitivity: "base", numeric: true });
  const ko = new Intl.Collator(LANG === "ko" ? "ko" : LANG);
  let posts = null;

  function render() {
    const q = input.value.trim().toLowerCase();
    const shown = posts.filter((p) => !q || p.name.toLowerCase().includes(q) || p.title.toLowerCase().includes(q));
    list.textContent = "";
    jump.textContent = "";
    count.textContent = T("finder.count", { n: shown.length });
    if (!shown.length) { list.append(el("p", "fb-find-empty", T("finder.empty"))); return; }
    let cur = "";
    for (const p of shown) {
      if (p.g !== cur) {
        cur = p.g;
        const h = el("h3", "", cur);
        list.append(h);
        const b = el("button", "", cur);
        b.type = "button";
        b.tabIndex = -1;
        b.addEventListener("click", () => { list.scrollTop = h.offsetTop - list.offsetTop; });
        jump.append(b);
      }
      const a = el("a");
      a.href = p.href || p.slug + ".html";
      if (p.slug === here) a.setAttribute("aria-current", "page");
      a.append(el("b", "", p.name), el("small", "", p.title));
      list.append(a);
    }
  }
  async function load() {
    if (posts) return;
    try {
      const r = await fetch(BASE + (LANG === "ko" ? "post-names.json" : `i18n/post-names.${LANG}.json`));
      posts = (await r.json()).map((p) => ({ ...p, g: group(p.name) }));
    } catch { posts = []; }
    posts.sort((a, b) => rank(a.g) - rank(b.g) || (rank(a.g) === 2 ? ko.compare(a.name, b.name) : en.compare(a.name, b.name)));
    render();
    const cur = list.querySelector("[aria-current=page]");
    if (cur) list.scrollTop = cur.offsetTop - list.offsetTop - 80;
  }
  function open() {
    panel.hidden = false;
    fab.setAttribute("aria-expanded", "true");
    load();
    if (matchMedia("(hover:hover)").matches) input.focus({ preventScroll: true });
  }
  function close() { panel.hidden = true; fab.setAttribute("aria-expanded", "false"); }
  fab.addEventListener("click", () => (panel.hidden ? open() : close()));
  input.addEventListener("input", () => posts && render());
  input.addEventListener("keydown", (e) => { if (e.key === "Enter") { const first = list.querySelector("a"); if (first) location.href = first.href; } });
  addEventListener("keydown", (e) => { if (e.key === "Escape" && !panel.hidden) { close(); fab.focus(); } });
  document.addEventListener("pointerdown", (e) => { if (!panel.hidden && !e.target.closest(".fb-find,.fb-findfab")) close(); });
})();
