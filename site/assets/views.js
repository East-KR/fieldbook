/* Fieldbook 글 두 가지 보기.
 * 기본은 요약(.fb-summary). "전체 글"을 누르거나 주소에 #full 또는 본문 제목 앵커가 있으면 전체 글(.fb-detail)을 보여 준다.
 * 요약 속 사진 자리(figure[data-fb-shot="N"])에는 전체 글의 N번째 그림을 복제해 넣는다(이미지를 두 번 싣지 않으려고).
 */
(() => {
  const root = document.documentElement;
  const art = document.querySelector("article");
  const sum = art && art.querySelector(".fb-summary");
  const det = art && art.querySelector(".fb-detail");
  if (!sum || !det) { root.classList.remove("fb-views", "fb-full"); return; }
  root.classList.add("fb-views");

  // 요약 사진 채우기
  const figs = [...det.querySelectorAll("figure")].filter((f) => f.querySelector("img"));
  sum.querySelectorAll("figure[data-fb-shot]").forEach((f) => {
    const src = figs[Number(f.dataset.fbShot) - 1];
    if (!src) { f.remove(); return; }
    const img = src.querySelector("img").cloneNode(true);
    img.loading = "lazy";
    f.insertBefore(img, f.firstChild);
  });
  const shots = sum.querySelector(".fs-shots");
  if (shots && !shots.querySelector("figure")) {
    const head = shots.previousElementSibling;
    if (head && head.classList.contains("fs-h")) head.remove();
    shots.remove();
  }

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
  bar.innerHTML =
    '<div class="fb-seg" role="group" aria-label="보기 방식">' +
    `<button type="button" data-v="summary">요약<small>${sumMin}분</small></button>` +
    `<button type="button" data-v="full">전체 글${fullMin ? `<small>${fullMin}분</small>` : ""}</button>` +
    "</div>" +
    '<p class="fb-viewhint"></p>';
  const hint = bar.querySelector(".fb-viewhint");
  const btns = [...bar.querySelectorAll("button")];

  function setView(v, opts = {}) {
    const full = v === "full";
    root.classList.toggle("fb-full", full);
    btns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === v)));
    hint.textContent = full ? "실행 과정, 명령, 출력, 근거까지 담은 전체 글이에요." : "그림과 핵심만 먼저 보여 드려요. 과정과 근거는 전체 글에 있어요.";
    const tocHead = document.querySelector(".toc strong");
    if (tocHead) tocHead.textContent = full ? "목차" : "전체 글 목차";
    if (opts.push) {
      const url = location.pathname + location.search + (full ? "#full" : "");
      history.replaceState(null, "", url);
    }
    if (opts.scroll) bar.scrollIntoView({ block: "start" });
  }

  function viewForHash() {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!h || h === "summary") return "summary";
    if (h === "full") return "full";
    const t = document.getElementById(h);
    return t && det.contains(t) ? "full" : "summary";
  }

  btns.forEach((b) => b.addEventListener("click", () => setView(b.dataset.v, { push: true, scroll: true })));
  sum.querySelectorAll("[data-fb-full]").forEach((b) => b.addEventListener("click", () => setView("full", { push: true, scroll: true })));

  // 목차는 전체 글 기준이다. 요약에서 목차를 누르면 전체 글로 바꾸고 그 자리로 간다.
  document.querySelector(".toc")?.addEventListener("click", (e) => {
    const a = e.target.closest("a[href^='#']");
    if (!a) return;
    const id = decodeURIComponent(a.getAttribute("href").slice(1));
    if (!id) { e.preventDefault(); scrollTo({ top: 0 }); return; }
    const t = document.getElementById(id);
    if (t && det.contains(t) && !root.classList.contains("fb-full")) {
      e.preventDefault();
      setView("full");
      history.replaceState(null, "", "#" + id);
      t.scrollIntoView({ block: "start" });
    }
  });

  addEventListener("hashchange", () => {
    const v = viewForHash();
    setView(v);
    const id = decodeURIComponent(location.hash.slice(1));
    const t = id && id !== "full" && document.getElementById(id);
    if (t) t.scrollIntoView({ block: "start" });
  });

  setView(viewForHash());
  const id = decodeURIComponent(location.hash.slice(1));
  const t = id && id !== "full" && id !== "summary" && document.getElementById(id);
  if (t) requestAnimationFrame(() => t.scrollIntoView({ block: "start" }));
})();
