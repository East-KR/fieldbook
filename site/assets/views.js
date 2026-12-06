/* Fieldbook 글 두 가지 보기.
 * 기본은 요약(.fb-summary). "전체 글"을 누르거나 주소에 #full 또는 본문 제목 앵커가 있으면 전체 글(.fb-detail)을 보여 준다.
 * 요약 속 사진 자리(figure[data-fb-shot="N"])에는 전체 글의 N번째 그림을 복제해 넣는다(이미지를 두 번 싣지 않으려고).
 * 목차는 지금 보는 쪽(요약 또는 전체 글)의 제목으로 다시 만들고, 그림은 누르면 크게 본다.
 */
(() => {
  const root = document.documentElement;
  const art = document.querySelector("article");
  if (!art) return;
  const sum = art.querySelector(".fb-summary");
  const det = art.querySelector(".fb-detail");
  const toc = document.querySelector(".toc");

  // 워드마크에 다가갈 때마다 다른 East 애니메이션을 고른다.
  const home = document.querySelector(".fb-home");
  if (home) {
    const motions = ["roll", "peek", "rain", "spring", "flip", "unfold", "focus", "drift"];
    function chooseEast() {
      const choices = motions.filter((motion) => motion !== home.dataset.east);
      home.dataset.east = choices[Math.floor(Math.random() * choices.length)];
    }
    home.addEventListener("pointerenter", (event) => {
      if (event.pointerType === "mouse" && !home.matches(":focus-visible")) chooseEast();
    });
    home.addEventListener("focus", () => {
      if (!home.matches(":hover")) chooseEast();
    });
  }

  // 질문 상자(assets/ask.js)를 불러온다
  if (!document.querySelector('script[data-fb-ask]')) {
    const s = document.createElement("script");
    s.src = "assets/ask.js";
    s.defer = true;
    s.dataset.fbAsk = "1";
    document.head.appendChild(s);
  }

  // 글 찾기 버튼(assets/finder.js)을 불러온다
  if (!document.querySelector('script[data-fb-find]')) {
    const s = document.createElement("script");
    s.src = "assets/finder.js";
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
      box.innerHTML = '<button type="button" aria-label="닫기">×</button><img alt=""><p></p>';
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
  sum.querySelectorAll("figure[data-fb-shot]").forEach((f) => {
    const src = figs[Number(f.dataset.fbShot) - 1];
    if (!src) { f.remove(); return; }
    const img = src.querySelector("img").cloneNode(true);
    img.loading = "lazy";
    f.insertBefore(img, f.firstChild);
    f.classList.add("ready");
  });
  sum.querySelectorAll(".fs-shots").forEach((s) => { if (!s.querySelector("figure")) s.remove(); });
  sum.querySelectorAll(".fs-h").forEach((h, i) => { if (!h.id) h.id = "sum-" + (i + 1); });

  // 읽는 시간
  const fullMin = (art.querySelector(".byline")?.textContent.match(/읽는 데 (\d+)분/) || [])[1];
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
    '<div class="fb-seg" role="group" aria-label="보기 방식">' +
    `<button type="button" data-v="summary">요약<small>${sumMin}분</small></button>` +
    `<button type="button" data-v="full">전체 글${fullMin ? `<small>${fullMin}분</small>` : ""}</button>` +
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
    t.textContent = full ? "목차" : "요약 목차";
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
    top.textContent = "↑ 맨 위로";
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
    hint.textContent = full ? "실행 과정, 명령, 출력, 근거까지 담은 전체 글이에요." : "그림과 핵심만 먼저 보여 드려요. 과정과 근거는 전체 글에 있어요.";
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
