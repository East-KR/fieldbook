/* Fieldbook 글 두 가지 보기.
 * 기본은 요약(.fb-summary). "전체 글"을 누르거나 주소에 #full 또는 본문 제목 앵커가 있으면 전체 글(.fb-detail)을 보여 준다.
 * 요약 속 사진 자리(figure[data-fb-shot="N"])에는 전체 글의 N번째 그림을 복제해 넣는다(이미지를 두 번 싣지 않으려고).
 * 목차는 지금 보는 쪽(요약 또는 전체 글)의 제목으로 다시 만들고, 그림은 누르면 크게 본다.
 * 화면 글자는 언어별 사전(assets/i18n/<언어>.js, 원본 i18n/ui/<언어>.json)에서 읽는다. 번역 페이지(/en/site/ 등)도 같은 파일을 쓴다.
 */
(() => {
  const I = window.FB_I18N || {};
  const T = (k, v) => String(I[k] ?? k).replace(/\{(\w+)\}/g, (m, n) => (v && n in v ? v[n] : m));
  // 이 스크립트가 있는 assets/ 폴더(번역 페이지에서도 /site/assets/를 가리킨다)
  const BASE = new URL(".", document.currentScript?.src || location.href).href;
  const root = document.documentElement;
  const art = document.querySelector("article");
  if (!art) return;
  const sum = art.querySelector(".fb-summary");
  const det = art.querySelector(".fb-detail");
  const toc = document.querySelector(".toc");

  // 질문 상자(assets/ask.js)를 불러온다
  if (!document.querySelector('script[data-fb-ask]')) {
    const s = document.createElement("script");
    s.src = BASE + "ask.js";
    s.defer = true;
    s.dataset.fbAsk = "1";
    document.head.appendChild(s);
  }

  // 글 찾기 버튼(assets/finder.js)을 불러온다
  if (!document.querySelector('script[data-fb-find]')) {
    const s = document.createElement("script");
    s.src = BASE + "finder.js";
    s.defer = true;
    s.dataset.fbFind = "1";
    document.head.appendChild(s);
  }

  // ── 그림 크게 보기 ──
  let box;
  function zoom(img) {
    if (!box) {
      box = document.createElement("dialog");
      box.className = "fb-zoom";
      box.innerHTML = '<button type="button">×</button><img alt=""><p></p>';
      box.querySelector("button").setAttribute("aria-label", T("ui.close"));
      document.body.appendChild(box);
      box.addEventListener("click", () => box.close());
    }
    const big = box.querySelector("img");
    big.src = img.currentSrc || img.src;
    big.alt = img.alt || "";
    box.querySelector("p").textContent = img.closest("figure")?.querySelector("figcaption")?.textContent || "";
    box.showModal();
  }
  art.addEventListener("click", (e) => {
    const img = e.target.closest("figure img");
    if (img) zoom(img);
  });

  if (!sum || !det) { root.classList.remove("fb-views", "fb-full"); root.classList.add("fb-ready"); return; }
  root.classList.add("fb-views");

  // 요약 사진 채우기
  const figs = [...det.querySelectorAll("figure")].filter((f) => f.querySelector("img"));
  // 그림은 site/img/의 파일이다. 첫 사진은 첫 화면 근처라 바로 받고, 나머지는 다가갈 때 받는다(width/height는 원본 그대로 복제).
  sum.querySelectorAll("figure[data-fb-shot]").forEach((f, i) => {
    const src = figs[Number(f.dataset.fbShot) - 1];
    if (!src) { f.remove(); return; }
    // cloneNode는 src가 loading보다 먼저 들어가 화면 밖 사진도 바로 받는다. 새 img에 loading을 먼저, src를 마지막에 넣는다.
    const orig = src.querySelector("img"), img = document.createElement("img");
    if (i > 0) img.loading = "lazy";
    for (const a of orig.attributes) if (a.name !== "src" && a.name !== "srcset" && a.name !== "loading") img.setAttribute(a.name, a.value);
    if (orig.srcset) img.srcset = orig.srcset;
    img.src = orig.getAttribute("src");
    f.insertBefore(img, f.firstChild);
    f.classList.add("ready");
  });
  sum.querySelectorAll(".fs-shots").forEach((s) => { if (!s.querySelector("figure")) s.remove(); });
  sum.querySelectorAll(".fs-h").forEach((h, i) => { if (!h.id) h.id = "sum-" + (i + 1); });

  // 읽는 시간
  const readRx = new RegExp(T("post.readMin").replace(/[.*+?^$()|[\]\\]/g, "\\$&").replace(/\\?\{n\\?\}/, "(\\d+)"));
  const fullMin = (art.querySelector(".byline")?.textContent.match(readRx) || [])[1];
  const sumChars = (sum.textContent || "").replace(/\s+/g, "").length;
  const sumMin = Math.max(1, Math.round(sumChars / 500));

  const bar = art.querySelector(".fb-viewbar") || (() => {
    const b = document.createElement("div");
    b.className = "fb-viewbar";
    sum.before(b);
    return b;
  })();
  bar.hidden = false;
  // 토글이 HTML에 이미 있으면 그대로 쓴다(늦게 그려져 화면이 밀리지 않게). 없으면 만든다.
  if (!bar.querySelector(".fb-seg")) bar.innerHTML =
    `<div class="fb-seg" role="group" aria-label="${T("view.aria")}">` +
    `<button type="button" data-v="summary">${T("view.summary")}<small>${T("view.min", { n: sumMin })}</small></button>` +
    `<button type="button" data-v="full">${T("view.full")}${fullMin ? `<small>${T("view.min", { n: fullMin })}</small>` : ""}</button>` +
    "</div>" +
    '<p class="fb-viewhint"></p>';
  const hint = bar.querySelector(".fb-viewhint");
  const btns = [...bar.querySelectorAll("button")];

  // ── 목차: 지금 보는 쪽의 제목으로 만든다 ──
  let heads = [], links = [], raf = 0;
  if (toc) {
    const fitToc = () => toc.classList.toggle("fb-toc-sticky", toc.offsetHeight + 28 <= innerHeight);
    new ResizeObserver(fitToc).observe(toc);
    addEventListener("resize", fitToc);
  }
  function buildToc() {
    if (!toc) return;
    const full = !sum || root.classList.contains("fb-full");
    const scope = full ? (det || art) : sum;
    heads = [...scope.querySelectorAll(full ? "h2,h3" : ".fs-h")].filter((h) => !h.closest("details,.tldr"));
    toc.textContent = "";
    if (!heads.length) return;
    const t = document.createElement("strong");
    t.textContent = full ? T("toc.title") : T("toc.summaryTitle");
    toc.appendChild(t);
    links = heads.map((h, i) => {
      if (!h.id) h.id = "sec-" + (i + 1);
      const a = document.createElement("a");
      a.href = "#" + h.id;
      const label = h.cloneNode(true);
      label.querySelectorAll(".fb-hask").forEach((n) => n.remove());
      a.textContent = label.textContent.trim();
      if (h.tagName === "H3") a.className = "lv3";
      toc.appendChild(a);
      return a;
    });
    const top = document.createElement("a");
    top.href = "#";
    top.textContent = T("toc.top");
    top.className = "top";
    toc.appendChild(top);
    spy();
  }
  function spy() {
    raf = 0;
    let cur = -1;
    heads.forEach((h, i) => { if (h.getBoundingClientRect().top < 160) cur = i; });
    // 끝까지 내렸으면 마지막 제목을 켠다(짧은 마지막 절은 위쪽 기준선에 닿지 못한다)
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) cur = heads.length - 1;
    links.forEach((a, i) => a.classList.toggle("on", i === cur));
  }
  addEventListener("scroll", () => { if (!raf) raf = requestAnimationFrame(spy); }, { passive: true });
  toc?.addEventListener("click", (e) => {
    const a = e.target.closest("a");
    if (a && a.getAttribute("href") === "#") { e.preventDefault(); scrollTo({ top: 0 }); }
  });

  function setView(v, opts = {}) {
    const full = v === "full";
    root.classList.toggle("fb-full", full);
    btns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === v)));
    hint.textContent = full ? T("view.hintFull") : T("view.hintSummary");
    buildToc();
    if (opts.push) history.replaceState(null, "", location.pathname + location.search + (full ? "#full" : ""));
    if (opts.scroll) bar.scrollIntoView({ block: "start" });
  }

  function viewForHash() {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!h || h === "summary") return "summary";
    if (h === "full") return "full";
    const t = document.getElementById(h);
    return t && det.contains(t) ? "full" : "summary";
  }
  function jump() {
    const id = decodeURIComponent(location.hash.slice(1));
    const t = id && id !== "full" && id !== "summary" && document.getElementById(id);
    if (t) t.scrollIntoView({ block: "start" });
  }

  btns.forEach((b) => b.addEventListener("click", () => setView(b.dataset.v, { push: true, scroll: true })));
  sum.querySelectorAll("[data-fb-full]").forEach((b) => b.addEventListener("click", () => setView("full", { push: true, scroll: true })));
  addEventListener("hashchange", () => { const v = viewForHash(); if ((v === "full") !== root.classList.contains("fb-full")) setView(v); jump(); });

  // 전체 글 제목에는 처음부터 id를 붙여 둔다(요약에서 #sec-N 링크로 들어올 수 있게)
  [...det.querySelectorAll("h2,h3")].filter((h) => !h.closest("details,.tldr")).forEach((h, i) => { if (!h.id) h.id = "sec-" + (i + 1); });
  setView(viewForHash());
  root.classList.add("fb-ready");
  requestAnimationFrame(jump);
})();
