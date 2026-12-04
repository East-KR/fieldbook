/* 이 글에 질문하기.
 * 글 끝에 질문 상자를 두고 /api/ask(functions/api/ask.js)로 보낸다. 답은 이 글 전문을 근거로 Claude Haiku가 쓴다.
 * 처음 한 번 Cloudflare Turnstile을 확인하고, 그 뒤 1시간은 통행증으로 다시 묻지 않는다. 질문과 답은 저장하지 않는다.
 */
(() => {
  const art = document.querySelector("article");
  const slug = (location.pathname.split("/").pop() || "").replace(/\.html$/, "");
  if (!art || !/^\d{4}-\d{2}-\d{2}-/.test(slug) || art.querySelector(".fb-ask")) return;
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
.fb-ask{margin:72px 0 0;padding:26px 28px 24px;border:1.5px solid #ebebef;border-radius:18px;background:#fafafb}
.fb-ask h2{font-size:21px;line-height:1.4;font-weight:800;letter-spacing:-.01em;margin:0 0 6px}
.fb-ask .fb-ask-lead{margin:0 0 16px;font-size:15px;color:#4a4a4f}
.fb-ask form{display:flex;gap:10px;align-items:flex-end}
.fb-ask textarea{flex:1 1 auto;font:inherit;font-size:16px;line-height:1.6;color:#1d1d1f;background:#fff;border:1.5px solid #dcdce2;border-radius:12px;padding:11px 14px;min-height:50px;max-height:160px;resize:vertical}
.fb-ask textarea:focus{outline:0;border-color:#d6002a;box-shadow:0 0 0 3px rgba(214,0,42,.12)}
.fb-ask button{flex:none;font:inherit;font-size:15px;font-weight:700;color:#fff;background:#1d1d1f;border:0;border-radius:12px;padding:0 20px;height:50px;cursor:pointer}
.fb-ask button:disabled{opacity:.5;cursor:default}
.fb-ask button:focus-visible{outline:2px solid #d6002a;outline-offset:2px}
.fb-ask-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.fb-ask-chips button{height:auto;padding:7px 13px;font-size:14px;font-weight:600;color:#4a4a4f;background:#fff;border:1px solid #dcdce2;border-radius:999px}
.fb-ask-chips button:hover{color:#d6002a;border-color:#d6002a}
.fb-ask-captcha{margin:12px 0 0}
.fb-ask-captcha:empty{display:none}
.fb-ask-log{margin:18px 0 0;display:grid;gap:14px}
.fb-ask-log:empty{display:none}
.fb-ask-q{justify-self:end;max-width:85%;background:#1d1d1f;color:#fff;border-radius:16px 16px 4px 16px;padding:10px 16px;font-size:15.5px;line-height:1.6;white-space:pre-wrap}
.fb-ask-a{max-width:92%;background:#fff;border:1px solid #ebebef;border-radius:16px 16px 16px 4px;padding:14px 18px;font-size:16px;line-height:1.75;white-space:pre-wrap}
.fb-ask-a.err{color:#b00020;background:#fff3f5;border-color:#ffd9e0}
.fb-ask-a.wait{color:#8a8a90}
.fb-ask-note{margin:14px 0 0;font-size:13px;line-height:1.6;color:#8a8a90}
@media(max-width:700px){.fb-ask{padding:20px 18px}.fb-ask form{flex-direction:column;align-items:stretch}.fb-ask button{height:46px}}
`;
  const style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  const box = document.createElement("section");
  box.className = "fb-ask";
  box.id = "ask";
  box.innerHTML = `
<h2>이 글에 질문하기</h2>
<p class="fb-ask-lead">글을 다 읽지 않아도 돼요. 궁금한 걸 물으면 이 글 내용만 근거로 답해 드려요.</p>
<div class="fb-ask-chips"></div>
<form>
  <label class="fb-sr" for="fb-ask-q" style="position:absolute;left:-9999px">질문</label>
  <textarea id="fb-ask-q" maxlength="500" rows="1" placeholder="예: 설치할 때 조심할 점이 뭐예요?"></textarea>
  <button type="submit">물어보기</button>
</form>
<div class="fb-ask-captcha" aria-label="자동 입력 방지"></div>
<div class="fb-ask-log" aria-live="polite"></div>
<p class="fb-ask-note">답은 AI(Claude Haiku)가 이 글을 읽고 써요. 틀릴 수 있으니 중요한 내용은 전체 글에서 확인해 주세요. 질문은 답을 만들려고 Anthropic API로 보내고, 저장하지 않아요.</p>`;
  const end = art.querySelector(".end");
  if (end) end.before(box); else art.appendChild(box);

  const form = box.querySelector("form");
  const ta = box.querySelector("textarea");
  const btn = form.querySelector("button");
  const log = box.querySelector(".fb-ask-log");
  const cap = box.querySelector(".fb-ask-captcha");
  const chips = box.querySelector(".fb-ask-chips");
  ["한 줄로 요약하면요?", "설치 전에 조심할 점은요?", "누구에게 맞는 도구예요?", "직접 돌려 본 건 어디까지예요?"].forEach((q) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = q;
    b.addEventListener("click", () => { ta.value = q; form.requestSubmit(); });
    chips.appendChild(b);
  });

  let pass = "";
  try { pass = sessionStorage.getItem("fb-ask-pass") || ""; } catch {}
  let token = "", widget = null, tsLoading = null, pending = null;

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

  function bubble(cls, text) {
    const d = document.createElement("div");
    d.className = cls;
    d.textContent = text;
    log.appendChild(d);
    return d;
  }

  async function send(question, a) {
    const r = await fetch("/api/ask", { method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ slug, question, pass, token }) });
    const j = await r.json().catch(() => ({}));
    if (j.pass) { pass = j.pass; try { sessionStorage.setItem("fb-ask-pass", pass); } catch {} }
    if (j.error === "captcha" && !a.dataset.retried) {
      a.dataset.retried = "1";
      a.textContent = "사람인지 한 번만 확인할게요. 아래 확인이 끝나면 바로 답해 드려요.";
      token = await needCaptcha();
      return send(question, a);
    }
    token = "";
    if (!r.ok || !j.ok) { a.className = "fb-ask-a err"; a.textContent = ERR[j.error] || "답을 받지 못했어요. 잠시 뒤 다시 시도해 주세요."; return; }
    a.className = "fb-ask-a";
    a.textContent = j.answer;
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const question = ta.value.trim();
    if (question.length < 2 || btn.disabled) return;
    btn.disabled = true;
    ta.value = "";
    bubble("fb-ask-q", question);
    const a = bubble("fb-ask-a wait", "글을 읽고 있어요…");
    try {
      if (!pass && !token) {
        a.textContent = "사람인지 한 번만 확인할게요. 아래 확인이 끝나면 바로 답해 드려요.";
        token = await needCaptcha();
        a.textContent = "글을 읽고 있어요…";
      }
      await send(question, a);
    } catch {
      a.className = "fb-ask-a err";
      a.textContent = "답을 받지 못했어요. 네트워크를 확인하고 다시 시도해 주세요.";
    } finally {
      btn.disabled = false;
      a.scrollIntoView({ block: "nearest" });
    }
  });
  ta.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); form.requestSubmit(); } });
})();
