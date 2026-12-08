/* Fieldbook 주제 요청 팝업.
 * 페이지 어디서든 [data-fb-request] 요소를 누르면 열린다. 종류·링크·제목·궁금한 점을 받아
 * 같은 사이트의 /api/request(functions/api/request.js)로 보낸다. 봇은 Cloudflare Turnstile로 막고,
 * 요청은 Cloudflare KV에 비공개로 쌓인다. 계정이나 연락처는 받지 않는다.
 * 화면 글자는 언어별 사전(assets/i18n/<언어>.js)에서 읽고, 보낼 때 페이지 언어(lang)도 함께 보낸다.
 */
(() => {
  const I = window.FB_I18N || {};
  const T = (k, v) => String(I[k] ?? k).replace(/\{(\w+)\}/g, (m, n) => (v && n in v ? v[n] : m));
  const LANG = (document.documentElement.lang || "ko").slice(0, 2);
  const TS_LANG = { ko: "ko", en: "en", ja: "ja", zh: "zh-cn" }[LANG] || "auto";
  const esc = (x) => String(x).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const ENDPOINT = "/api/request";
  // Turnstile 사이트 키는 공개 값이다(비밀 키는 서버 환경 변수에만 있다).
  const SITEKEY = window.FB_TURNSTILE_SITEKEY || "0x4AAAAAAGfWyksdM8qpbHki";
  // 값은 서버가 아는 한국어 이름 그대로 보내고(functions/api/request.js), 보이는 글자만 번역한다.
  const KINDS = [["오픈소스 레포", "req.kind.repo"], ["MCP 서버", "req.kind.mcp"], ["에이전트 스킬", "req.kind.skill"], ["개념·아키텍처", "req.kind.concept"], ["기타", "req.kind.other"]];

  const css = `
.fb-dlg{box-sizing:border-box;width:min(560px,calc(100vw - 32px));max-height:calc(100dvh - 32px);overflow:auto;padding:0;border:0;border-radius:18px;background:#fff;color:#1d1d1f;box-shadow:0 24px 64px rgba(0,0,0,.18);font:16px/1.6 var(--fb-font,"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif)}
.fb-dlg::backdrop{background:rgba(20,20,24,.38)}
.fb-dlg *{box-sizing:border-box}
.fb-dlg form{padding:26px 26px 22px}
.fb-dlg h2{font-size:21px;line-height:1.35;font-weight:800;letter-spacing:-.01em;margin:0 0 6px}
.fb-dlg .fb-lead{margin:0 0 18px;color:#4a4a4f;font-size:14.5px}
.fb-dlg label,.fb-dlg legend{display:block;font-size:14px;font-weight:700;margin:0 0 6px}
.fb-dlg .fb-field{margin:0 0 16px;border:0;padding:0;min-width:0}
.fb-dlg .fb-hint{font-weight:400;color:#6b6b72;font-size:13px;margin-left:4px}
.fb-dlg input[type=url],.fb-dlg input[type=text],.fb-dlg textarea{width:100%;font:inherit;font-size:15px;color:#1d1d1f;background:#f4f4f6;border:1px solid transparent;border-radius:10px;padding:10px 12px}
.fb-dlg textarea{min-height:110px;resize:vertical}
.fb-dlg input:focus,.fb-dlg textarea:focus{outline:0;background:#fff;border-color:#d6002a;box-shadow:0 0 0 3px rgba(214,0,42,.12)}
.fb-kinds{display:flex;flex-wrap:wrap;gap:6px}
.fb-kinds label{margin:0;font-weight:600;font-size:14px;color:#4a4a4f;border:1px solid #ebebef;border-radius:999px;padding:6px 12px;cursor:pointer}
.fb-kinds input{position:absolute;opacity:0;pointer-events:none}
.fb-kinds input:checked+span{color:#d6002a}
.fb-kinds label:has(input:checked){border-color:#d6002a;background:#fff3f5}
.fb-kinds label:has(input:focus-visible){outline:2px solid #d6002a;outline-offset:2px}
.fb-dlg .fb-captcha{margin:0 0 12px;min-height:65px}
.fb-dlg .fb-err{color:#b00020;font-size:13.5px;margin:-8px 0 12px;min-height:0}
.fb-dlg .fb-actions{display:flex;justify-content:flex-end;gap:8px;flex-wrap:wrap;margin-top:6px}
.fb-dlg .fb-actions button{font:inherit;font-size:15px;font-weight:700;border-radius:10px;padding:10px 16px;cursor:pointer;border:1px solid #ebebef;background:#fff;color:#1d1d1f}
.fb-dlg .fb-actions .fb-primary{background:#1d1d1f;border-color:#1d1d1f;color:#fff}
.fb-dlg .fb-actions button:focus-visible{outline:2px solid #d6002a;outline-offset:2px}
.fb-dlg .fb-note{margin:14px 0 0;font-size:13px;color:#6b6b72}
.fb-dlg .fb-done{padding:26px}
.fb-dlg .fb-done p{margin:0 0 14px;color:#4a4a4f}
@media(max-width:480px){.fb-dlg form,.fb-dlg .fb-done{padding:20px 18px 18px}.fb-dlg .fb-actions button{flex:1 1 auto}}
`;

  function el(html) {
    const t = document.createElement("template");
    t.innerHTML = html.trim();
    return t.content.firstElementChild;
  }

  let dlg, opener, token = "", widget = null, tsLoading = null;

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

  function renderCaptcha() {
    const box = dlg.querySelector(".fb-captcha");
    loadTurnstile().then((ts) => {
      if (widget !== null) return;
      widget = ts.render(box, { sitekey: SITEKEY, theme: "light", language: TS_LANG,
        callback: (t) => { token = t; }, "expired-callback": () => { token = ""; }, "error-callback": () => { token = ""; } });
    }).catch(() => { box.textContent = T("req.captchaLoad"); });
  }

  function resetCaptcha() {
    token = "";
    if (window.turnstile && widget !== null) window.turnstile.reset(widget);
  }

  const style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  function build() {
    if (dlg) return dlg;
    dlg = el(`
<dialog class="fb-dlg" aria-labelledby="fb-req-title">
  <form method="dialog" novalidate>
    <h2 id="fb-req-title">${esc(T("req.title"))}</h2>
    <p class="fb-lead">${esc(T("req.lead"))}</p>
    <fieldset class="fb-field">
      <legend>${esc(T("req.kindLegend"))}</legend>
      <div class="fb-kinds">${KINDS.map(([k, key], i) => `<label><input type="radio" name="kind" value="${k}"${i === 0 ? " checked" : ""}><span>${esc(T(key))}</span></label>`).join("")}</div>
    </fieldset>
    <div class="fb-field">
      <label for="fb-req-link">${esc(T("req.link"))}<span class="fb-hint">${esc(T("req.linkHint"))}</span></label>
      <input id="fb-req-link" name="link" type="url" inputmode="url" autocomplete="off" placeholder="https://github.com/owner/repo">
    </div>
    <div class="fb-field">
      <label for="fb-req-title-in">${esc(T("req.titleLabel"))}</label>
      <input id="fb-req-title-in" name="title" type="text" autocomplete="off" maxlength="120" placeholder="${esc(T("req.titlePh"))}">
    </div>
    <div class="fb-field">
      <label for="fb-req-details">${esc(T("req.details"))}</label>
      <textarea id="fb-req-details" name="details" placeholder="${esc(T("req.detailsPh"))}"></textarea>
    </div>
    <div class="fb-captcha" aria-label="${esc(T("req.captcha"))}"></div>
    <p class="fb-err" role="alert" hidden></p>
    <div class="fb-actions">
      <button type="button" value="cancel" data-fb-close>${esc(T("req.close"))}</button>
      <button type="submit" class="fb-primary">${esc(T("req.send"))}</button>
    </div>
    <p class="fb-note">${esc(T("req.note"))}</p>
  </form>
</dialog>`);
    document.body.appendChild(dlg);
    const form = dlg.querySelector("form");
    const err = dlg.querySelector(".fb-err");
    dlg.querySelector("[data-fb-close]").addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("close", () => {
      const done = dlg.querySelector(".fb-done");
      if (done) { done.remove(); form.hidden = false; }
      if (opener && document.contains(opener)) opener.focus();
    });
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const kind = form.kind.value;
      const link = form.link.value.trim();
      const title = form.title.value.trim();
      const details = form.details.value.trim();
      const fail = (m, f) => { err.textContent = m; err.hidden = false; f?.focus(); };
      err.hidden = true;
      if (link && !/^https?:\/\/\S+\.\S+/.test(link)) return fail(T("req.err.link"), form.link);
      if (!link && !title) return fail(T("req.err.need"), form.link);
      if (!details) return fail(T("req.err.details"), form.details);
      if (!token) return fail(T("req.err.wait"));
      const sendBtn = form.querySelector(".fb-primary");
      sendBtn.disabled = true;
      try {
        const r = await fetch(ENDPOINT, { method: "POST", headers: { "content-type": "application/json" },
          body: JSON.stringify({ kind, link, title, details, token, page: location.pathname, lang: LANG }) });
        const j = await r.json().catch(() => ({}));
        if (!r.ok || !j.ok) {
          const why = { "rate-limited": T("req.err.rate"), captcha: T("req.err.captcha") }[j.error];
          resetCaptcha();
          return fail(why || T("req.err.generic"));
        }
        form.reset();
        resetCaptcha();
        showDone(T("req.done"));
      } catch (x) {
        fail(T("req.err.network"));
      } finally {
        sendBtn.disabled = false;
      }
    });
    function showDone(msg) {
      form.hidden = true;
      const done = el(`<div class="fb-done"><h2 tabindex="-1">${esc(T("req.doneTitle"))}</h2><p></p><div class="fb-actions"><button type="button" class="fb-primary">${esc(T("req.close"))}</button></div></div>`);
      done.querySelector("p").textContent = msg;
      done.querySelector("button").addEventListener("click", () => { form.reset(); dlg.close(); });
      dlg.appendChild(done);
      done.querySelector("h2").focus();
    }
    return dlg;
  }

  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-fb-request]");
    if (!b) return;
    e.preventDefault();
    opener = b;
    const d = build();
    d.showModal();
    renderCaptcha();
    d.querySelector('input[name="kind"]:checked')?.focus();
  });
  if (location.hash === "#request") {
    addEventListener("DOMContentLoaded", () => { opener = null; build().showModal(); renderCaptcha(); });
  }
})();
