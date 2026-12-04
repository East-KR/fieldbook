/* Fieldbook 주제 요청 팝업.
 * 페이지 어디서든 [data-fb-request] 요소를 누르면 열린다. 종류·링크·제목·궁금한 점을 받아
 * 같은 사이트의 /api/request(functions/api/request.js)로 보낸다. 봇은 Cloudflare Turnstile로 막고,
 * 요청은 Cloudflare KV에 비공개로 쌓인다. 계정이나 연락처는 받지 않는다.
 */
(() => {
  const ENDPOINT = "/api/request";
  // Turnstile 사이트 키는 공개 값이다(비밀 키는 서버 환경 변수에만 있다).
  const SITEKEY = window.FB_TURNSTILE_SITEKEY || "0x4AAAAAAGfWyksdM8qpbHki";
  const KINDS = ["오픈소스 레포", "MCP 서버", "에이전트 스킬", "개념·아키텍처", "기타"];

  const css = `
.fb-logo{vertical-align:-5px;margin-right:8px;border-radius:22%}
.fb-home{display:inline-flex;align-items:center;font-weight:700;color:#1d1d1f!important}
.fb-home .fb-logo{margin-right:7px;vertical-align:0}
.fb-nav{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.fb-navlinks{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.fb-navlinks a,.fb-navlinks button{font:inherit;font-size:14px;font-weight:600;color:#4a4a4f;text-decoration:none;background:none;border:1px solid transparent;border-radius:999px;padding:6px 12px;cursor:pointer;line-height:1.4}
.fb-navlinks a:hover{color:#1d1d1f;background:#f4f4f6}
.fb-navlinks a[aria-current=page]{color:#1d1d1f;background:#f4f4f6}
.fb-navlinks button{color:#d6002a;background:#fff3f5}
.fb-navlinks button:hover{background:#ffe1e7}
.fb-navlinks a:focus-visible,.fb-navlinks button:focus-visible{outline:2px solid #d6002a;outline-offset:2px}
.fb-dlg{box-sizing:border-box;width:min(560px,calc(100vw - 32px));max-height:calc(100dvh - 32px);overflow:auto;padding:0;border:0;border-radius:18px;background:#fff;color:#1d1d1f;box-shadow:0 24px 64px rgba(0,0,0,.18);font:16px/1.6 "Pretendard","Apple SD Gothic Neo",system-ui,sans-serif}
.fb-dlg::backdrop{background:rgba(20,20,24,.38)}
.fb-dlg *{box-sizing:border-box}
.fb-dlg form{padding:26px 26px 22px}
.fb-dlg h2{font-size:21px;line-height:1.35;font-weight:800;letter-spacing:-.01em;margin:0 0 6px}
.fb-dlg .fb-lead{margin:0 0 18px;color:#4a4a4f;font-size:14.5px}
.fb-dlg label,.fb-dlg legend{display:block;font-size:14px;font-weight:700;margin:0 0 6px}
.fb-dlg .fb-field{margin:0 0 16px;border:0;padding:0;min-width:0}
.fb-dlg .fb-hint{font-weight:400;color:#8a8a90;font-size:13px;margin-left:4px}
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
.fb-dlg .fb-note{margin:14px 0 0;font-size:13px;color:#8a8a90}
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
      widget = ts.render(box, { sitekey: SITEKEY, theme: "light", language: "ko",
        callback: (t) => { token = t; }, "expired-callback": () => { token = ""; }, "error-callback": () => { token = ""; } });
    }).catch(() => { box.textContent = "자동 입력 방지 도구를 불러오지 못했어요. 새로 고침 뒤 다시 시도해 주세요."; });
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
    <h2 id="fb-req-title">블로그 주제 요청</h2>
    <p class="fb-lead">써 보고 정리했으면 하는 오픈소스, MCP 서버, 에이전트 스킬, 개념을 알려 주세요. 계정은 필요 없고, 요청은 공개되지 않아요.</p>
    <fieldset class="fb-field">
      <legend>종류</legend>
      <div class="fb-kinds">${KINDS.map((k, i) => `<label><input type="radio" name="kind" value="${k}"${i === 0 ? " checked" : ""}><span>${k}</span></label>`).join("")}</div>
    </fieldset>
    <div class="fb-field">
      <label for="fb-req-link">링크<span class="fb-hint">GitHub 저장소나 공식 문서, 없으면 비워 두세요</span></label>
      <input id="fb-req-link" name="link" type="url" inputmode="url" autocomplete="off" placeholder="https://github.com/owner/repo">
    </div>
    <div class="fb-field">
      <label for="fb-req-title-in">제목</label>
      <input id="fb-req-title-in" name="title" type="text" autocomplete="off" maxlength="120" placeholder="예: Storybook MCP를 에이전트와 써 보기">
    </div>
    <div class="fb-field">
      <label for="fb-req-details">무엇이 궁금한가요?</label>
      <textarea id="fb-req-details" name="details" placeholder="어디에 쓰려는지, 특히 확인해 줬으면 하는 것(설치 위험, 토큰 비용, 다른 도구와 비교 등)"></textarea>
    </div>
    <div class="fb-captcha" aria-label="자동 입력 방지"></div>
    <p class="fb-err" role="alert" hidden></p>
    <div class="fb-actions">
      <button type="button" value="cancel" data-fb-close>닫기</button>
      <button type="submit" class="fb-primary">요청 보내기</button>
    </div>
    <p class="fb-note">이름·연락처는 받지 않아요. 보낸 내용(종류, 링크, 제목, 궁금한 점)만 저장돼요.</p>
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
      if (link && !/^https?:\/\/\S+\.\S+/.test(link)) return fail("링크는 https://로 시작하는 주소로 적어 주세요.", form.link);
      if (!link && !title) return fail("링크나 제목 중 하나는 적어 주세요.", form.link);
      if (!details) return fail("무엇이 궁금한지 한두 줄 적어 주세요.", form.details);
      if (!token) return fail("아래 자동 입력 방지 확인이 끝난 뒤 다시 눌러 주세요.");
      const sendBtn = form.querySelector(".fb-primary");
      sendBtn.disabled = true;
      try {
        const r = await fetch(ENDPOINT, { method: "POST", headers: { "content-type": "application/json" },
          body: JSON.stringify({ kind, link, title, details, token, page: location.pathname }) });
        const j = await r.json().catch(() => ({}));
        if (!r.ok || !j.ok) {
          const why = { "rate-limited": "짧은 시간에 너무 많이 보냈어요. 한 시간 뒤 다시 시도해 주세요.",
            captcha: "자동 입력 방지 확인이 실패했어요. 다시 확인해 주세요." }[j.error];
          resetCaptcha();
          return fail(why || "보내지 못했어요. 잠시 뒤 다시 시도해 주세요.");
        }
        form.reset();
        resetCaptcha();
        showDone("요청을 받았어요. 고마워요! 글로 정리하게 되면 목록에 올라와요.");
      } catch (x) {
        fail("보내지 못했어요. 네트워크를 확인하고 다시 시도해 주세요.");
      } finally {
        sendBtn.disabled = false;
      }
    });
    function showDone(msg) {
      form.hidden = true;
      const done = el(`<div class="fb-done"><h2 tabindex="-1">고마워요</h2><p></p><div class="fb-actions"><button type="button" class="fb-primary">닫기</button></div></div>`);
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
