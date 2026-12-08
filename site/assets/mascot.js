/* 글 목록 검색줄 오른쪽의 작은 탐험가. 그림은 pixelcore 스킬로 만든 스프라이트(assets/mascot.png: 40×60 칸이 12×5,
 * 1 CSS px에 1 px). 머리가 몸의 절반인 꼬마가 너무 큰 모자를 쓰고 몸만 한 책을 안고 뒤뚱뒤뚱 걷는다. 가끔 발이 걸려
 * 휘청하고, 오래 걸으면 땀을 닦는다. 넓은 PC 화면에서는 마우스가 머문 카드까지 사다리를 놓으며 찾아간다(아래 roam).
 * 걷다가 멈춰 필드북을 펼쳐 읽고, 검색어를 넣으면 돋보기를 들고, 결과가 0건이면 머리에 손을 얹고
 * "?", 누르면 고개를 들고 "?" 말풍선을 띄운다. 마우스가 있는 넓은 화면에서는 마우스의 가로 위치 쪽으로 걸어가고
 * (띠 끝을 넘으면 끝에서 그쪽을 바라본다), 도착해 마우스가 3.5초 멈춰 있으면 다시 책을 읽는다. 검색·필터 동작은 건드리지 않고
 * #q와 #empty를 읽기만 한다. 움직임 줄이기면 책 읽는 한 장, 탭이 안 보이면 멈춘다. 좁은 화면에서는 CSS가 숨긴다.
 * 이름은 부기(Boogi). 짧은 시간에 여러 번 찌르면 "간지러워!" 하다가 "그만 찔러!" 하고 삐져서 검색창 옆으로 돌아가 숨거나 담요를 뒤집어쓰거나
 * 등을 돌리고 쪼그려 앉는다(아래 기분). 부기 위에서 마우스나 손가락으로 왔다 갔다 쓰다듬으면 풀려서 다시 따라다닌다.
 */
(() => {
  // 번역 목록(/en/site/ 등)에서도 그림은 /site/assets/에서 읽는다. 말풍선 글자는 언어별 사전에서.
  const BASE = new URL(".", document.currentScript?.src || location.href).href;
  const TL = (k) => String((window.FB_I18N || {})[k] ?? k);
  const el = document.getElementById("mascot"), stage = el && el.parentElement;
  const q = document.getElementById("q"), empty = document.getElementById("empty");
  if (!el || !stage || !q) return;
  const COLS = 12, CW = 40, CH = 60, TICK = 1000 / 12;
  const R = (a, n) => Array.from({ length: n }, (_, i) => a + i);
  const F = { walkR: R(0, 8), tripR: R(8, 4), walkL: R(12, 8), tripL: R(20, 4), phew: [48, 49], stand: 24, turnR: 25, turnL: 26, read: R(27, 6), search: R(33, 4),
    puzzled: R(37, 3), ask: [40, 41], lookR: 42, lookL: 43, blink: 44, breath: 45, wave: [46, 47],
    runR: R(50, 6), ham: [56, 57], climb: [58, 59],    // 모험(아래 roam): 달리기·망치질·사다리 오르기, 오른쪽만 그리고 왼쪽은 뒤집는다
    // 기분(60–79): 흥, 째려보기, 검색창 뒤에 숨기·빼꼼, 담요, 등 돌려 쪼그려 앉기·낙서·힐끗, 풀림(하트), 나오기
    huff: [60, 61], grr: 62, hide: 63, peek: 64, peekBlink: 65, peekSoft: 66, blanket: 67, blanketHeave: 68, blanketPeek: 69,
    blanketDust: 70, backStand: 71, crouch: 72, doodle: [73, 74], glance: 75, happy: [76, 77, 78], comeOut: 79 };
  const SHEET = `${COLS * CW}px ${7 * CH}px`;                                   // 시트 12×7칸
  // [칸, 몇 틱 머무나]: 12틱 = 1초. 읽기: 눈 내림, 줄 따라 보기, 책장 넘김(들어 올림 → 접힌 선 위), 숨
  const READ = [[0, 3], [1, 12], [2, 3], [1, 9], [3, 3], [4, 3], [1, 12], [5, 3], [1, 6]].map(([i, n]) => [F.read[i], n]);
  const SEARCH = [[0, 4], [1, 4], [0, 4], [1, 4], [2, 4], [3, 4], [2, 4], [3, 4]].map(([i, n]) => [F.search[i], n]);
  const PUZZLED_IN = [[F.puzzled[0], 3], [F.puzzled[1], 2]], PUZZLED = [[F.puzzled[2], 6], [F.puzzled[1], 6]];
  const ASK = [[F.ask[0], 2], [F.ask[1], 16]];                                       // 누르면: "?"가 솟았다가 머문다
  const WAVE = [[F.wave[0], 4], [F.wave[1], 4]];
  const PAUSE = [[F.stand, 5], [F.blink, 1], [F.breath, 4], [F.stand, 2]];        // 책을 덮고 잠깐 섰다가 걷는다
  const STAND = [[F.stand, 30], [F.blink, 1], [F.stand, 18], [F.breath, 4]];       // 마우스 아래에 와서 기다린다
  const LOOK = (c) => [[c, 40], [c, 40]];                                          // 띠 끝에서 마우스 쪽을 바라본다
  const TRIP = [[0, 2], [1, 3], [2, 5], [3, 6]], TRIP_GO = [2, 1, 0, 0];             // 발이 걸려 휘청: 칸마다 앞으로 밀리는 px
  const PHEW = [[F.phew[0], 6], [F.phew[1], 8], [F.phew[0], 4]];                  // 오래 걸은 뒤 땀을 닦는다
  const NUDGE = { 8: 3, 9: 3, 20: -3, 21: -3 };                                    // 휘청 칸 0·1은 그림이 3 px 뒤로 그려져 있다
  const FOLLOW_MS = 3500, HOLD = 2000, NEAR = 6, FAR = 48;                         // 3.5초 멈추면 읽기(도착해 2초는 바라본다), 6 px 안쪽이면 도착
  // 기분: 2초 안에 찌른 횟수로 말이 올라간다. 1번 "?", 2번 "간지러워!"(몸을 꼰다), 3번 "간지럽다니까!"(꼬다가 째려본다),
  // 4번 "그만 찔러!" 하고 삐진다. 같은 단계의 말은 둘을 번갈아 쓴다. 삐진 자리에서 1.8초 안에 8 px 넘게 오간 방향 바꾸기가 3번이면 풀린다.
  // 3분 동안 아무도 건드리지 않으면 스스로 슬쩍 풀린다. 삐짐은 이 탭의 세션 동안 다른 페이지에서도 이어진다.
  const POKES = 4, POKE_MS = 2000, PET_TURNS = 3, PET_MS = 1800, PET_MIN = 8, SULK_SELF = 180000, EDGE = 26, SPOT = 4;
  const HUFF = [[F.huff[0], 4], [F.huff[1], 4], [F.huff[0], 4], [F.huff[1], 6]];
  const SQUIRM = [[F.turnL, 2], [F.turnR, 2], [F.turnL, 2], [F.turnR, 2]];                // 간지러워 몸을 좌우로 꼰다
  const TICKLE = [...SQUIRM, [F.blink, 2], [F.stand, 3]], TICKLE3 = [...SQUIRM, [F.grr, 10], [F.stand, 2]];
  const LINES = { tickle: ["mascot.tickle", "mascot.tickle2"], tickle3: ["mascot.tickle3"], stop: ["mascot.stop", "mascot.stop2"],
    sulk: ["mascot.sulk1", "mascot.sulk2"] };
  const HAPPY = [[F.happy[0], 6], [F.happy[1], 4], [F.happy[0], 4], [F.happy[1], 4], [F.happy[2], 8], [F.happy[0], 6]];
  const DOODLE = [0, 1, 0, 1, 0, 1].map((i) => [F.doodle[i], 5]);
  const REST = { hide: [[F.hide, 54]], blanket: [[F.blanket, 30], [F.blanketHeave, 4], [F.blanket, 14], [F.blanketHeave, 4]],
    back: [...DOODLE, [F.crouch, 18]] };
  const PEEK = { hide: [[F.peek, 16], [F.peekBlink, 2], [F.peek, 12]], blanket: [[F.blanketPeek, 14], [F.blanket, 3], [F.blanketPeek, 10]],
    back: [[F.glance, 20]] };
  const SOFT = { hide: F.peekSoft, blanket: F.blanketPeek, back: F.glance };            // 반쯤 쓰다듬었을 때(흔들리며)
  const POKED = { hide: [[F.hide, 10]], blanket: [[F.blanketHeave, 2], [F.blanket, 2], [F.blanketHeave, 2], [F.blanket, 4]], back: [[F.crouch, 10]] };

  // 자리·목표·이동은 띠 왼쪽 끝을 0으로 하는 그림 px(1 CSS px)로 다룬다. 나중에 띠 밖(페이지 전체)까지 걷게 하려면
  // world의 span(걸을 수 있는 범위)과 fromClient(마우스 → 그 좌표)만 넓히면 된다. 걷기·도착·바라보기는 그대로 쓴다.
  const world = {
    span: () => [0, Math.max(0, stage.clientWidth - CW)],
    fromClient: (cx) => 2 * Math.round((cx - stage.getBoundingClientRect().left - CW / 2) / 2),   // 짝수: 한 걸음 2 px
    visible: () => { const r = stage.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; },
  };
  const me = { x: 0, dir: 1, goal: 0, chase: false, facedAt: 0 };               // goal: 걸어가는 곳(x), chase: 마우스를 쫓는 중
  const ptr = { x: 0, t: -1e9 };                                                 // 마우스의 마지막 가로 위치와 그 시각

  let mode = "", seq = [], si = 0, left = 0, loop = true, then = null, mood = "", step = 0;
  let shown = -1, raf = 0, last = 0, acc = 0, wide = true, ready = false, nudge = 0, walked = 0, calm = 0, out = false;   // out: 모험 중(집 그림은 숨고 쉰다)
  let sulk = null, pokes = [], jig = 0, duck = 0, exWhere = null, exAsk = null;   // sulk: { kind, since, last, soft }; exWhere·exAsk: 모험 중 그림(roam이 채운다)
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const fine = matchMedia("(hover: hover) and (pointer: fine)");                 // 마우스가 있는 화면만 따라 걷는다

  const draw = (cell) => {
    if (cell === shown) return;
    shown = cell;
    el.style.backgroundPosition = `${-(cell % COLS) * CW}px ${-Math.floor(cell / COLS) * CH}px`;
    const n = NUDGE[cell] || 0;
    if (n !== nudge) { nudge = n; place(); }
  };
  const place = () => { el.style.transform = `translateX(${me.x + nudge + jig + duck}px)`; };
  const play = (s, o = {}) => { seq = s; si = 0; left = s[0][1]; loop = o.loop !== false; then = o.then || null; draw(s[0][0]); };
  const turnTo = (d) => (d > 0 ? F.turnR : F.turnL);
  const facing = () => (mode === "walk" ? me.dir : mode === "lookR" ? 1 : mode === "lookL" ? -1 : 0);   // 0 = 정면
  // 정면 동작: 걷던 중이면 3/4 칸을 먼저 거친다
  const front = (s, o) => { const w = mode === "walk"; mode = o.mode; play(w ? [[turnTo(me.dir), 2], ...s] : s, o); };
  const want = () => {                                       // 검색창과 결과에서 지금 어떤 모습이어야 하나
    const v = q.value.trim().toLowerCase();
    if (v === "east") return "wave";
    if (empty && !empty.hidden) return "puzzled";
    return v ? "search" : "idle";
  };
  const FACING = { stand: 1, lookR: 1, lookL: 1 };
  const moved = () => performance.now() - ptr.t < FOLLOW_MS;                     // 마우스가 요즘 움직였다
  const canFollow = () => fine.matches && !still.matches && wide && mood === "idle" && mode !== "ask" && !sulk && world.visible();

  const rest = () => { mode = "rest"; play(PAUSE, { loop: false, then: wander }); };
  const read = () => front(READ, { mode: "read", loop: false, then: () => (Math.random() < 0.5 ? play(READ, { loop: false, then: rest }) : rest()) });
  function wander() {                                        // 혼자 있을 때: 다른 곳으로 걸어가 다시 읽는다
    const [a, b] = world.span();
    let t = a + 2 * Math.floor(Math.random() * ((b - a) / 2 + 1));
    if (Math.abs(t - me.x) < 32) t = me.x + 32 <= b ? me.x + 32 + 2 * Math.floor(Math.random() * 12) : me.x - 32 - 2 * Math.floor(Math.random() * 12);
    me.goal = Math.min(b, Math.max(a, t));
    if (Math.abs(me.goal - me.x) < 2) return read();
    walked = 0; startWalk();
  }
  function startWalk() {                                     // 정면 → 3/4 → 옆. 뒤돌 때는 정면을 거친다
    const d = me.goal > me.x ? 1 : -1, f = facing();
    const lead = f === 0 ? [[turnTo(d), 2]] : f !== d ? [[F.stand, 1], [turnTo(d), 1]] : [];
    me.dir = d;
    if (!lead.length) { mode = "walk"; return; }
    mode = "lead"; play(lead, { loop: false, then: () => { mode = "walk"; step = 0; } });
  }
  function walkTick() {                                      // 한 틱에 2 px(마우스를 쫓아 멀면 4 px: 48 px/초가 최고), 발은 바닥에 붙어 있다
    const d = me.goal - me.x;
    if (!d) return arrive();
    if (Math.sign(d) !== me.dir) return startWalk();
    // 가끔(걷는 7초에 한 번꼴, 직전 휘청에서 6초 뒤부터) 남은 길이 넉넉하면 발이 걸린다
    if (Math.abs(d) > 24 && performance.now() > calm && Math.random() < 0.012) return trip();
    const n = Math.min(Math.abs(d), Math.abs(d) > FAR && me.chase ? 4 : 2);
    me.x += me.dir * n; walked += n; place();
    step += n / 2; draw((me.dir > 0 ? F.walkR : F.walkL)[Math.floor(step) % 8]);
  }
  function trip() {
    const t = me.dir > 0 ? F.tripR : F.tripL;
    mode = "trip"; calm = performance.now() + 6000;
    play(TRIP.map(([i, n]) => [t[i], n]), { loop: false, then: () => { mode = "walk"; step = 0; } });
  }
  function tripTick() {                                      // 휘청하며 앞으로 조금 밀렸다가 다시 걷는다
    const [a, b] = world.span();
    me.x = Math.min(b, Math.max(a, me.x + me.dir * TRIP_GO[si] * (left === seq[si][1] ? 1 : 0))); place();
    advance();
  }
  function arrive() {
    if (me.chase) { me.chase = false; return face(); }
    if (walked >= 96) { walked = 0; return front(PHEW, { mode: "phew", loop: false, then: read }); }
    read();
  }
  function face() {                                          // 마우스 아래면 정면으로 서고, 띠 밖이면 끝에서 그쪽을 본다
    const [a, b] = world.span(), raw = world.fromClient(ptr.x);
    const w = raw > b ? "lookR" : raw < a ? "lookL" : "stand";
    if (mode === w) return advance();
    me.facedAt = performance.now();
    const from = facing(), to = w === "lookR" ? 1 : w === "lookL" ? -1 : 0;
    const lead = from && to && from !== to ? [[F.stand, 1]] : from && !to ? [[turnTo(from), 2]] : [];
    mode = w; play([...lead, ...(w === "stand" ? STAND : LOOK(F[w]))]);
  }
  function follow() {
    const [a, b] = world.span(), x = Math.min(b, Math.max(a, world.fromClient(ptr.x)));
    if (mode === "lead") return advance();
    if (mode === "trip") { if (moved()) me.goal = x; return tripTick(); }
    if (mode === "walk") { if (moved()) me.goal = x; return walkTick(); }    // 마우스가 멈췄어도 마지막 목표까지는 간다
    if (moved() && Math.abs(x - me.x) >= NEAR) { me.goal = x; me.chase = true; walked = 0; return startWalk(); }
    if (FACING[mode] && !moved()) return performance.now() - me.facedAt < HOLD ? advance() : read();
    face();
  }
  function settle(m) {                                       // 바뀐 기분으로 넘어간다
    mood = m;
    if (m === "search") front(SEARCH, { mode: "search" });
    else if (m === "puzzled") front(PUZZLED_IN, { mode: "puzzled", loop: false, then: () => play(PUZZLED) });
    else if (m === "wave") front(WAVE, { mode: "wave" });
    else read();
  }
  function advance() {                                       // 지금 재생 중인 칸 묶음을 한 틱 진행
    if (--left > 0) return;
    si++;
    if (si >= seq.length) {
      if (!loop) { const t = then; then = null; return t ? t() : settle(want()); }
      si = 0;
    }
    left = seq[si][1]; draw(seq[si][0]);
  }
  function tick() {
    if (sulk || MOODY[mode]) return moodTick();
    const m = want();
    if (mode !== "ask" && m !== mood) { me.chase = false; return settle(m); }
    const [, b] = world.span();
    if (me.x > b) { me.x = b; me.goal = Math.min(me.goal, b); place(); }
    const ok = canFollow();
    if (!ok) me.chase = false;
    if (ok && (moved() || me.chase)) return follow();
    if (FACING[mode]) return performance.now() - me.facedAt < HOLD ? advance() : read();   // 마우스가 멈췄다: 다시 읽는다
    if (mode === "trip") return tripTick();
    if (mode === "walk") return walkTick();
    advance();
  }
  function frame(now) {
    acc += Math.min(500, now - (last || now)); last = now;
    while (acc >= TICK) { acc -= TICK; tick(); }
    raf = requestAnimationFrame(frame);
  }
  const run = () => {
    if (!ready) return;
    cancelAnimationFrame(raf); raf = 0; last = 0; acc = 0;
    if (still.matches) { stillPose(); return; }            // 움직임 줄이기: 책 읽는 한 장(삐졌으면 삐진 한 장)
    if (!document.hidden && wide && !out) raf = requestAnimationFrame(frame);   // 탭이 안 보이거나 숨겨질 만큼 좁으면 쉰다
  };
  const fits = () => stage.clientWidth > 110;                // CSS의 @container (max-width:110px)와 같은 선
  if (window.ResizeObserver) new ResizeObserver(() => {
    if (fits() !== wide) { wide = !wide; run(); }
    if (sulk && sulk.kind === "hide" && mode === "sin") { me.x = hideX(); place(); }   // 검색창 끝이 옮겨 가면 따라 숨는다
  }).observe(stage);
  addEventListener("pointermove", (e) => { if (e.pointerType === "mouse") { ptr.x = e.clientX; ptr.t = performance.now(); } }, { passive: true });
  el.addEventListener("mousedown", (e) => e.preventDefault());   // 눌러도 검색창 포커스를 가져가지 않는다
  el.addEventListener("click", () => poke(false));
  document.addEventListener("visibilitychange", run);
  still.addEventListener("change", run);

  const img = new Image();
  img.src = BASE + "mascot.png";
  (img.decode ? img.decode() : Promise.resolve()).catch(() => {}).then(() => {
    const [, b] = world.span();
    el.style.backgroundSize = SHEET;                       // 페이지 CSS가 옛 크기(5줄)여도 맞게
    me.x = me.goal = 2 * Math.round((b * 0.3) / 2); place();
    mood = want();
    const kept = load();
    if (kept) { sulk = kept; stage.classList.add("fb-sulk"); me.x = spotX(); place(); sulkIdle(); }
    else if (mood === "idle") { mode = "read"; play(READ, { loop: false, then: rest }); } else settle(mood);
    wide = fits(); ready = true;
    tipNow();
    el.classList.add("on");
    run();
    roam();
  });

  /* 기분: 괴롭히면 삐지고(흥 → 집으로 → 숨기·담요·등 돌리기), 쓰다듬으면 풀린다 */
  const MOODY = { huff: 1, sgo: 1, sin: 1, hout: 1, happy: 1 };
  const SK = "fb-boogi", KK = "fb-boogi-k";
  try { localStorage.removeItem("fb-roam"); } catch (e) { }     // 예전 "두 번 눌러 따라다니기 끄기" 값은 지운다
  const css = document.createElement("style");
  css.textContent = `.row>.search{z-index:1}.fb-mascot i{touch-action:pan-y}.fb-mascot.fb-sulk{pointer-events:auto;touch-action:pan-y}
.fb-say{position:absolute;left:0;top:0;z-index:6;width:max-content;max-width:180px;padding:3px 7px;font:700 12px/1.3 system-ui,-apple-system,sans-serif;color:#462d1c;background:#fff;border:2px solid #462d1c;border-radius:7px;box-shadow:2px 2px 0 rgba(70,45,28,.18);pointer-events:none;opacity:0;transition:opacity .15s}
.fb-say.on{opacity:1}@media (prefers-reduced-motion:reduce){.fb-say{transition:none}}`;
  document.head.append(css);
  const bub = document.createElement("b");
  bub.className = "fb-say"; bub.setAttribute("aria-hidden", "true");
  let bubT = 0, stillT = 0;
  const now = () => performance.now();
  function tipNow() {                                        // 이름표: 평소 "탐험가 부기", 삐졌으면 쓰다듬어 달라는 말
    const t = TL(sulk ? "mascot.sulkTip" : "mascot.tip");
    for (const e of [el, document.querySelector(".fb-rme")]) if (e) { e.title = t; e.setAttribute("role", "img"); e.setAttribute("aria-label", TL("mascot.name")); }
  }
  function talk(key, ms) {                                   // 머리 옆 말풍선(사전 글자). 화면 밖으로 나가지 않게 자리를 맞춘다
    const w = (out && exWhere && exWhere()) || { p: stage, x: me.x + duck, y: stage.clientHeight - 56, lim: stage.clientWidth };
    bub.textContent = TL(key);
    if (bub.parentNode !== w.p) w.p.append(bub);
    const bw = bub.offsetWidth, lim = w.lim || document.documentElement.clientWidth - 4;
    let x = w.x + (!out && sulk && sulk.kind === "hide" ? 40 : 33);
    if (x + bw > lim) x = Math.max(w.p === stage ? 0 : 4, Math.min(lim - bw, w.x + 6 - bw));
    bub.style.transform = `translate(${Math.round(x)}px,${w.y + 6}px)`;
    bub.classList.add("on"); clearTimeout(bubT); bubT = setTimeout(() => bub.classList.remove("on"), ms);
  }
  function save() {
    try { if (sulk) sessionStorage.setItem(SK, JSON.stringify({ kind: sulk.kind, since: sulk.since, last: sulk.last })); else sessionStorage.removeItem(SK); } catch (e) { }
  }
  function load() {
    try {
      const v = JSON.parse(sessionStorage.getItem(SK) || "null");
      if (v && REST[v.kind] && Date.now() - v.last < SULK_SELF) return { kind: v.kind, since: v.since, last: v.last, soft: 0 };
      sessionStorage.removeItem(SK);
    } catch (e) { }
    return null;
  }
  function nextKind() {                                      // 셋을 돌아가며(처음은 무작위). 이 세션 동안 이어서 돈다
    const K = ["hide", "blanket", "back"];
    let i = Math.floor(Math.random() * 3);
    try { const v = sessionStorage.getItem(KK); if (v !== null) i = (+v + 1) % 3; sessionStorage.setItem(KK, i); } catch (e) { }
    return K[i];
  }
  const hideX = () => { const s = q.closest(".search") || q; return Math.round(s.getBoundingClientRect().right - stage.getBoundingClientRect().left) - EDGE; };
  const spotX = () => (sulk && sulk.kind === "hide" ? hideX() : SPOT);
  const said = {};
  const line = (k) => { const a = LINES[k], i = said[k] = ((said[k] ?? -1) + 1) % a.length; return a[i]; };   // 같은 단계 말을 돌려 쓴다
  function poke(fromEx) {                                    // 찌를 때마다: "?", 간지러워, 간지럽다니까, 그만 찔러(삐짐)
    const t = now();
    pokes = pokes.filter((v) => t - v < POKE_MS); pokes.push(t);
    if (sulk) return sulkPoke();
    if (pokes.length >= POKES) { pokes = []; return startSulk(); }
    const n = pokes.length, what = n === 1 ? "" : n === POKES - 1 ? "tickle3" : "tickle";
    if (what) talk(line(what), 1100);
    if (fromEx) return exAsk && exAsk(what);
    if (still.matches) return stillShow(what === "tickle3" ? F.grr : what ? F.turnR : F.ask[1], 1500, stillPose);
    if (mode === "ask" && !what) return;
    const back = () => { mode = ""; settle(want()); };
    front(what === "tickle3" ? TICKLE3 : what ? TICKLE : ASK, { mode: "ask", loop: false, then: back });
  }
  function startSulk() {
    sulk = { kind: nextKind(), since: Date.now(), last: Date.now(), soft: 0 };
    pet.turns = []; save(); tipNow(); stage.classList.add("fb-sulk");
    me.chase = false;
    talk(line("stop"), 1300);
    if (out) return exAsk && exAsk("huff");                 // 모험 중이면 그 자리에서 "그만 찔러!" 하고 걸어서 집으로(roam), 집에 오면 goSpot
    if (still.matches) return stillShow(F.huff[0], 1300, stillPose);
    front(HUFF, { mode: "huff", loop: false, then: goSpot });
  }
  function goSpot() {                                        // 집(검색창 옆)으로 씩씩대며 걸어간다. 숨을 때는 검색창 뒤까지
    if (!sulk) return;
    if (still.matches) return stillPose();
    me.goal = sulk.kind === "hide" ? hideX() - 8 : SPOT;
    if (Math.abs(me.goal - me.x) < 2) return settleIn();
    mode = "sgo"; step = 0;
  }
  function settleIn() {
    const k = sulk.kind;
    mode = "sin"; me.x = spotX(); place();
    if (k === "blanket") play([[F.stand, 2], [F.blanketDust, 5]], { loop: false, then: sulkIdle });
    else if (k === "back") play([[F.stand, 2], [F.backStand, 5], [F.crouch, 6]], { loop: false, then: sulkIdle });
    else sulkIdle();
  }
  function sulkIdle() {                                      // 삐진 채로 쉰다. 가끔(오래 삐질수록 자주) 슬쩍 내다본다
    if (!sulk) return;
    mode = "sin";
    if (Date.now() - sulk.last > SULK_SELF) return heal(false);
    const long = Date.now() - sulk.since > 45000, k = sulk.kind;
    play(Math.random() < (long ? 0.5 : 0.25) ? PEEK[k] : REST[k], { loop: false, then: sulkIdle });
  }
  function sulkPoke() {                                      // 삐진 채 또 찌르면: "안 놀아…"나 "…" 하고 움츠린다. 쓰다듬던 것도 처음부터
    sulk.last = Date.now(); sulk.soft = 0; pet.turns = []; save();
    talk(line("sulk"), 1100);
    if (still.matches || mode !== "sin") return;
    if (sulk.kind === "hide") duck = -8;
    play(POKED[sulk.kind], { loop: false, then: () => { duck = 0; place(); sulkIdle(); } });
  }
  function heal(petted) {                                    // 풀림: 나와서(숨었으면 걸어 나와서) 하트, 그다음 평소대로 따라다닌다
    const k = sulk.kind;
    sulk = null; pokes = []; pet.turns = []; jig = duck = 0; save(); tipNow(); stage.classList.remove("fb-sulk");
    const done = () => { mode = ""; settle(want()); };
    const happy = () => { if (petted) talk("mascot.happy", 2400); front(petted ? HAPPY : [[F.breath, 8], [F.stand, 6]], { mode: "happy", loop: false, then: done }); };
    if (still.matches) { if (k === "hide") me.x = SPOT; place(); return stillShow(F.happy[0], petted ? 2000 : 1, stillPose); }
    if (k === "hide") { me.x = hideX() - 4; me.goal = SPOT + 4; me.dir = 1; mode = "hout"; step = 0; then = happy; place(); return; }
    mode = "happy";
    play(k === "blanket" ? [[F.comeOut, 5]] : [[F.backStand, 3], [F.stand, 2]], { loop: false, then: happy });
  }
  function moodTick() {                                      // 기분 중인 한 틱
    if (mode === "sgo" || mode === "hout") {                 // 걷기(멀면 4 px, 가까우면 2 px)
      const d = me.goal - me.x;
      if (d) {
        const n = Math.min(Math.abs(d), Math.abs(d) > FAR ? 4 : 2);
        me.dir = Math.sign(d); me.x += me.dir * n; place(); step += n / 2;
        return draw((me.dir > 0 ? F.walkR : F.walkL)[Math.floor(step) % 8]);
      }
      if (mode === "sgo") return settleIn();
      const t = then; then = null; return t && t();
    }
    if (mode === "sin" && sulk && now() < sulk.soft) {        // 반쯤 쓰다듬는 중: 풀린 얼굴로 살짝 흔들린다(진행은 멈춘다)
      jig = jig > 0 ? -1 : 1; draw(SOFT[sulk.kind]); place();
      return;
    }
    if (jig) { jig = 0; draw(seq[si][0]); place(); }
    advance();
  }
  function stillPose() {                                     // 움직임 줄이기: 한 장씩만(삐졌으면 그 자리의 삐진 한 장)
    clearTimeout(stillT);
    if (!sulk) { mode = ""; me.x = Math.max(0, me.x); place(); return draw(F.read[1]); }
    mode = "sin"; me.x = spotX(); place();
    draw(sulk.kind === "hide" ? F.hide : sulk.kind === "blanket" ? F.blanket : F.crouch);
  }
  const stillShow = (cell, ms, after) => { clearTimeout(stillT); draw(cell); stillT = setTimeout(after, ms); };

  /* 쓰다듬기: 삐진 부기 근처(그림 가운데 ±30 px)에서 마우스나 손가락이 8 px 넘게 간 뒤 방향을 바꾸면 한 번.
     1.8초 안에 세 번이면 풀린다. 한 방향으로 지나가는 마우스는 방향을 바꾸지 않아 세지 않는다. */
  const pet = { x: 0, dir: 0, run: 0, turns: [], touch: null, in: false };
  function zone() {
    const r = stage.getBoundingClientRect(), c = r.left + me.x + (sulk.kind === "hide" ? 32 : 20);
    return { l: c - 30, r: c + 30, t: r.bottom - 52, b: r.bottom + 10 };
  }
  function petMove(cx, cy) {
    if (!sulk || mode !== "sin") return;
    const z = zone();
    if (cx < z.l || cx > z.r || cy < z.t || cy > z.b) { pet.in = false; return; }
    if (!pet.in) { pet.in = true; pet.dir = 0; pet.run = 0; pet.x = cx; return; }   // 들어온 순간부터 잰다
    const dx = cx - pet.x; pet.x = cx;
    if (!dx) return;
    const d = Math.sign(dx);
    if (d === pet.dir) { pet.run += Math.abs(dx); return; }
    if (pet.dir && pet.run >= PET_MIN) {
      const t = now();
      pet.turns = pet.turns.filter((v) => t - v < PET_MS); pet.turns.push(t);
      if (pet.turns.length >= PET_TURNS) return heal(true);
      sulk.soft = t + 900;
      if (still.matches) { clearTimeout(stillT); draw(SOFT[sulk.kind]); stillT = setTimeout(stillPose, 900); }
    }
    pet.dir = d; pet.run = Math.abs(dx);
  }
  addEventListener("pointermove", (e) => { if (e.pointerType === "mouse" || e.pointerId === pet.touch) petMove(e.clientX, e.clientY); }, { passive: true });
  stage.addEventListener("pointerdown", (e) => { if (e.pointerType !== "mouse") { pet.touch = e.pointerId; pet.in = false; petMove(e.clientX, e.clientY); } });
  const lift = (e) => { if (e.pointerId === pet.touch) pet.touch = null; };
  addEventListener("pointerup", lift); addEventListener("pointercancel", lift);

  /* 모험(roam): 넓은 PC 화면에서 마우스가 카드에 0.5초 머물면 널빤지·사다리를 놓으며 그 카드까지 간다(A*). */
  function roam() {
    const bar = document.querySelector(".bar"), grid = document.getElementById("grid"), chips = document.getElementById("chips");
    const hdr = bar && bar.previousElementSibling;
    if (!hdr || !grid || !chips) return;
    const SINK = 2, BODY = 46, WALK = 98, UP = 77, DOWN = 160, T_PLANK = 0.6, T_LAD = 0.8;
    const DWELL = 500, CALM = 1400, IDLE = 9000, OUTT = 1200, TTL = 3500, SAME = 140, DEAD = 24;
    const now = () => performance.now(), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
    const O = "#3a2416", W1 = "#ac8458", W2 = "#86603a";
    const css = document.createElement("style");
    css.textContent = `.fb-rl{position:absolute;left:0;top:0;pointer-events:none;z-index:4}.bar>.fb-rl{z-index:3}
.fb-rme{position:absolute;left:0;top:0;z-index:1;width:40px;height:60px;background:url(${BASE}mascot.png) 0 0/${SHEET} no-repeat;image-rendering:pixelated}
.fb-rme::after{content:"";position:absolute;left:10px;top:8px;width:20px;height:46px;pointer-events:auto;cursor:pointer}
.fb-lad,.fb-plk{position:absolute;left:0;top:0;transition:transform .35s steps(7),opacity .45s}
.fb-lad{width:14px;background:linear-gradient(90deg,${O} 1px,${W1} 1px 2px,${W2} 2px 3px,${O} 3px 4px,#0000 4px 10px,${O} 10px 11px,${W1} 11px 12px,${W2} 12px 13px,${O} 13px),repeating-linear-gradient(#0000 0 7px,${O} 7px 8px,${W1} 8px 9px,${W2} 9px 10px,${O} 10px 11px)}
.fb-plk{height:6px;background:linear-gradient(${O} 1px,${W1} 1px 2px,${W2} 2px 4px,#5e3e22 4px 5px,${O} 5px);box-shadow:inset 1px 0 ${O},inset -1px 0 ${O}}
.fb-plk::before,.fb-plk::after{content:"";position:absolute;top:2px;width:2px;height:2px;background:${O}}.fb-plk::before{left:3px}.fb-plk::after{right:3px}
.fb-gone{opacity:0}`;
    document.head.append(css);
    const mk = (t, c, p) => { const e = document.createElement(t); e.className = c; p.append(e); return e; };
    const docL = mk("div", "fb-rl", document.body), barL = mk("div", "fb-rl", bar), ex = mk("i", "fb-rme", barL);
    docL.ariaHidden = barL.ariaHidden = "true"; ex.hidden = true; ex.dataset.n = ex.dataset.f = 0;
    tipNow();

    /* 발판: 시작과 배치가 바뀔 때만 잰다 */
    let G = null, dirty = true;
    function measure() {
      dirty = false;
      const sy = scrollY, br = bar.getBoundingClientRect(), sr = stage.getBoundingClientRect(), cr = chips.getBoundingClientRect();
      const rows = [], bands = [], gaps = [];
      for (const c of grid.children) {
        if (!c.classList.contains("card")) continue;
        const r = c.getBoundingClientRect(), top = Math.round(r.top + sy);
        let w = rows.at(-1);
        if (!w || Math.abs(w.top - top) > 4) rows.push(w = { top, cs: [] });
        w.cs.push([Math.round(r.left), Math.round(r.right), c]);
      }
      rows.forEach((w) => { w.L = w.cs[0][0]; w.R = w.cs.at(-1)[1]; w.y = w.top + SINK; });
      const full = rows.reduce((a, w) => (!a || w.cs.length > a.cs.length ? w : a), null), vw = document.documentElement.clientWidth;
      if (full) {
        if (full.L - 20 >= 16) bands.push({ x: full.L - 20, e: [full.L - 30, full.L + 8] });
        for (let i = 0; i + 1 < full.cs.length; i++) {
          const a = full.cs[i][1], b = full.cs[i + 1][0];
          if (b - a >= 20) bands.push({ x: Math.round((a + b) / 2), e: [a - 8, b + 8] });
        }
        if (full.R + 20 <= vw - 16) bands.push({ x: full.R + 20, e: [full.R - 8, full.R + 30], shaft: 1 });
      }
      rows.forEach((w) => { w.J = bands.map((b) => b.x >= w.L - 24 && b.x <= w.R + 24); });
      const tabs = [...chips.querySelectorAll(".tab")].map((t) => t.getBoundingClientRect());
      for (let i = 0; i < tabs.length; i++) {
        const a = tabs[i].right, b = i + 1 < tabs.length ? tabs[i + 1].left : cr.right;
        if (b - a >= 22 && a >= cr.left && b <= cr.right + 1) gaps.push(Math.round((a + b) / 2));
      }
      const sx0 = Math.round(sr.left) + 20, sx1 = Math.round(sr.right) - 20, shaft = bands.findIndex((b) => b.shaft);
      G = { rows, bands, shaft, sx0, sx1, hx1: shaft >= 0 ? bands[shaft].x : sx1, gaps: gaps.filter((g) => g >= sx0 && g <= sx1),
        Hy: Math.round(sr.bottom - br.top) - 2, barH: Math.round(br.height), natTop: Math.round(hdr.getBoundingClientRect().bottom + sy) };
      return G;
    }
    const geo = () => (dirty || !G ? measure() : G), barTop = () => Math.max(G.natTop, scrollY), natural = () => scrollY <= G.natTop + 1;

    /* 놓은 것: 널빤지 p, 사다리 l, 집 사다리 c */
    const E = new Map(), has = (k) => E.has(k);
    function piece(c, L, t, o, grow, s) {
      const e = mk("i", c, L);
      e.style.transformOrigin = o; e.dataset.t = t; e.style.transform = t + (grow ? s : "");
      return e;
    }
    function ladderEl(L, x, y0, y1, grow, off) {
      const e = piece("fb-lad", L, `translate(${x - 7}px,${y0}px)`, grow > 0 ? "top" : "bottom", grow, " scaleY(0)");
      e.style.height = `${y1 - y0}px`; e.style.backgroundPosition = `0 0,0 ${-(((y0 + off) % 11) + 11) % 11}px`;
      return e;
    }
    function make(k, s, grow) {
      const it = { k, ...s, used: now(), els: [] };
      if (s.kind === "p") {
        const b = G.bands[s.b], top = G.rows[s.r].top;
        it.els.push(piece("fb-plk", docL, `translate(${b.e[0]}px,${top - 2}px)`, grow < 0 ? "right" : "left", grow, " scaleX(0)"));
        it.els[0].style.width = `${b.e[1] - b.e[0]}px`; it.box = [b.e[0], top - 50, b.e[1], top + 6];
      } else if (s.kind === "l") {
        const x = G.bands[s.b].x, y0 = G.rows[s.r].top - 12, y1 = G.rows[s.r + 1].top + 3;
        it.els.push(ladderEl(docL, x, y0, y1, grow, 0)); it.box = [x - 20, y0 - 40, x + 20, y1];
      } else {
        it.els.push(ladderEl(barL, s.x, G.Hy - 12, G.barH + 1, grow, s.bt), ladderEl(docL, s.x, s.bt + 4, s.y + 1, grow, 0));
        it.box = [s.x - 20, s.bt + G.Hy - 60, s.x + 20, s.y + 1];
      }
      E.set(k, it);
      if (grow) requestAnimationFrame(() => requestAnimationFrame(() => it.els.forEach((e) => { e.style.transform = e.dataset.t; })));
      return it;
    }
    function drop(k, fast) {
      const it = E.get(k);
      if (it) { E.delete(k); it.els.forEach((e) => { e.classList.add("fb-gone"); setTimeout(() => e.remove(), fast ? 0 : 500); }); }
    }
    const dropAll = (fast) => [...E.keys()].forEach((k) => drop(k, fast));
    let sweepT = 0;
    function sweep(t, p) {
      for (const it of [...E.values()]) {
        const b = it.box;
        if (p && p.x > b[0] && p.x < b[2] && p.y > b[1] && p.y < b[3] + 4) it.used = t; else if (t - it.used > TTL) drop(it.k);
      }
      clearTimeout(sweepT);
      if (E.size) sweepT = setTimeout(() => { if (!rafE) sweep(now(), null); }, TTL + 200);
    }

    /* 길 찾기. at: H 집, row 카드 줄, lad 사다리, con 집 사다리 */
    const needP = (n) => n.t === "J" && !has(`p${n.r}_${n.b}`), plank = (n, grow) => ({ k: `p${n.r}_${n.b}`, kind: "p", r: n.r, b: n.b, grow });
    const walkTo = (r, x) => (r == null ? { t: "walk", f: "bar", y: G.Hy, x, on: { on: "H" } } : { t: "walk", f: "doc", y: G.rows[r].y, x, on: { on: "row", r } });
    function route(S, T) {
      const w = geo(), bt = barTop(), bb = bt + w.barH, rows = w.rows, N = [], Hs = [], R = rows.map(() => []), J = rows.map(() => []);
      const node = (o) => (o.i = N.length, o.e = [], N.push(o), o);
      const link = (a, b, k, ab, ba) => { a.e.push({ to: b, k, c: ab }); b.e.push({ to: a, k, c: ba }); };
      const hN = (x) => { const n = node({ t: "H", x, y: w.Hy + bt }); Hs.push(n); return n; };
      const pN = (r, x) => { const n = node({ t: "P", r, x, y: rows[r].y }); R[r].push(n); return n; };
      rows.forEach((row, r) => w.bands.forEach((b, i) => { if (row.J[i]) R[r].push(J[r][i] = node({ t: "J", r, b: i, x: b.x, y: row.y })); }));
      const cons = [];
      if (w.shaft >= 0) {
        const r = rows.findIndex((row) => row.J[w.shaft] && row.y - BODY >= bb - 1);
        if (r >= 0) cons.push({ x: w.bands[w.shaft].x, r, j: J[r][w.shaft] });
      }
      if (natural() && rows[0]) for (const g of w.gaps) if (rows[0].cs.some((c) => g >= c[0] + 16 && g <= c[1] - 16)) cons.push({ x: g, r: 0, j: pN(0, g) });
      for (const c of cons) {
        const k = `c${c.x}`, it = E.get(k), ok = it && Math.abs(it.bt - bt) < 1 && it.r === c.r, dy = rows[c.r].y - w.Hy - bt;
        link(hN(c.x), c.j, { con: k, x: c.x, r: c.r, y: rows[c.r].top }, dy / DOWN + (ok ? 0 : T_LAD), dy / UP + (ok ? 0 : T_LAD));
      }
      w.bands.forEach((b, i) => {
        for (let r = 0; r + 1 < rows.length; r++) if (J[r][i] && J[r + 1][i]) {
          const dy = rows[r + 1].y - rows[r].y, ok = has(`l${r}_${i}`);
          link(J[r][i], J[r + 1][i], { lad: `l${r}_${i}`, r, b: i }, dy / DOWN + (ok ? 0 : T_LAD), dy / UP + (ok ? 0 : T_LAD));
        }
      });
      const put = (a) => {
        if (a.on === "H") return hN(a.x);
        if (a.on === "row") return pN(a.r, a.x);
        const it = a.on === "con" && E.get(a.k), n = node({ t: "M", x: it ? it.x : w.bands[a.b].x, y: a.y });
        if (a.on === "lad") {
          const k = { lad: `l${a.r}_${a.b}`, r: a.r, b: a.b }, top = J[a.r][a.b], foot = J[a.r + 1] && J[a.r + 1][a.b];
          if (top) n.e.push({ to: top, k, c: (a.y - top.y) / UP });
          if (foot) n.e.push({ to: foot, k, c: (foot.y - a.y) / DOWN });
        } else if (it) {
          const k = { con: a.k, x: it.x, r: it.r, y: it.y }, c = cons.find((v) => v.x === it.x && v.r === it.r);
          n.e.push({ to: Hs.find((h) => h.x === it.x) || hN(it.x), k, c: Math.max(0, a.y - w.Hy - bt) / UP });
          if (c) n.e.push({ to: c.j, k, c: Math.max(0, c.j.y - a.y) / DOWN });
        }
        return n;
      };
      const s = put(S), g = put(T);
      const line = (l) => {
        l.sort((a, b) => a.x - b.x);
        for (let i = 0; i + 1 < l.length; i++) { const d = (l[i + 1].x - l[i].x) / WALK; link(l[i], l[i + 1], { walk: 1 }, d, d); }
      };
      line(Hs); R.forEach(line);
      const gs = new Float64Array(N.length).fill(Infinity), from = [], open = new Set([s]), done = new Uint8Array(N.length);
      const h = (n) => Math.abs(n.x - g.x) / WALK + Math.abs(n.y - g.y) / DOWN;
      let found = false;
      gs[s.i] = 0;
      while (open.size) {
        let u = null, f = Infinity;
        for (const n of open) { const v = gs[n.i] + h(n); if (v < f) { f = v; u = n; } }
        open.delete(u);
        if (u === g) { found = true; break; }
        done[u.i] = 1;
        for (const e of u.e) {
          const v = e.to, c = gs[u.i] + e.c + (needP(v) ? T_PLANK : 0);
          if (!done[v.i] && c < gs[v.i]) { gs[v.i] = c; from[v.i] = { u, e }; open.add(v); }
        }
      }
      let end = g;
      if (!found) {
        let best = Infinity;
        for (const n of N) if (gs[n.i] < Infinity) { const d = Math.hypot(n.x - g.x, n.y - g.y); if (d < best) { best = d; end = n; } }
        if (end === g) return null;
      }
      const path = [];
      for (let n = end; n !== s; n = from[n.i].u) path.unshift({ n, ...from[n.i] });
      const list = toSteps(path, bt);
      if (!found && "HJP".includes(end.t)) list.push(walkTo(end.r, end.t === "H" ? clamp(g.x, w.sx0, w.hx1) : rowX(end.r, g.x)));
      return { steps: list, lost: !found };
    }
    function rowX(r, x) {
      let best = x, d = Infinity;
      for (const c of G.rows[r].cs) { const v = clamp(x, c[0] + 14, c[1] - 14); if (Math.abs(v - x) < d) { d = Math.abs(v - x); best = v; } }
      return best;
    }
    const dur = (what) => what.reduce((a, v) => a + (v.kind !== "p" ? T_LAD : what.length > 1 ? 0.3 : T_PLANK), 0);
    function toSteps(path, bt) {
      const w = G, list = [];
      for (const { n, e, u } of path) {
        const k = e.k, down = n.y > u.y, what = [];
        if (k.walk) {
          if (needP(n)) {
            const b = w.bands[n.b], d = n.x > u.x ? 1 : -1, edge = d > 0 ? b.e[0] + 4 : b.e[1] - 4;
            if ((edge - u.x) * d > 2) list.push(walkTo(n.r, edge));
            list.push({ t: "build", what: [plank(n, d)], d: T_PLANK, face: d });
          }
          list.push(walkTo(n.r, n.x));
          continue;
        }
        if (k.lad) {
          if (!has(k.lad)) what.push({ k: k.lad, kind: "l", r: k.r, b: k.b, grow: down ? 1 : -1 });
          if (needP(n)) what.push(plank(n, 1));
        } else {
          const it = E.get(k.con), j = down ? n : u;
          if (!it || Math.abs(it.bt - bt) >= 1 || it.r !== k.r) what.push({ k: k.con, kind: "c", x: k.x, r: k.r, bt, y: k.y, grow: down ? 1 : -1 });
          if (needP(j)) what.push(plank(j, 1));
        }
        if (what.length) list.push({ t: "build", what, d: dur(what) });
        if (k.lad) { list.push({ t: "climb", f: "doc", x: w.bands[k.b].x, y: n.y, on: { on: "lad", r: k.r, b: k.b } }); continue; }
        const on = { on: "con", k: k.con }, mid = Math.min(w.rows[k.r].y - bt, w.barH + BODY);
        if (down) {
          if (u.y - bt < mid) list.push({ t: "climb", f: "bar", x: k.x, y: mid, on });
          list.push({ t: "climb", f: "doc", x: k.x, y: w.rows[k.r].y, on, land: { on: "row", r: k.r } });
        } else {
          if (u.y - bt > mid) list.push({ t: "climb", f: "doc", x: k.x, y: mid + bt, on });
          list.push({ t: "climb", f: "bar", x: k.x, y: w.Hy, on, land: { on: "H" } });
        }
      }
      return list;
    }

    /* 움직이기: 움직일 때만 rAF. 모험 그림은 오른쪽만 있고 ~칸은 뒤집어 그린다 */
    let P = { f: "bar", x: 0, y: 0 }, at = null, dir = 1, steps = [], sI = 0, cur = null, goal = null, lost = false, homeX = 0;
    let rafE = 0, lastE = 0, frozen = false, seqE = null, fallE = null, shownE = -1, walked = 0, climbed = 0, arrived = 0, pend = null, nudE = 0, flipE = false;
    const halt = () => { steps = []; sI = 0; cur = seqE = fallE = pend = null; };
    const CLIMB = [...F.climb, F.climb[0], ~F.climb[1]];
    const cellE = (c) => {
      if (c === shownE) return;
      const f = c < 0, k = f ? ~c : c, n = k >= F.runR[0] && k <= F.ham[1] ? (f ? -4 : 4) : 0;   // 챙이 길어 4 px 뒤로 그린 칸
      shownE = c; ex.style.backgroundPosition = `${-(k % COLS) * CW}px ${-Math.floor(k / COLS) * CH}px`;
      if (n !== nudE || f !== flipE) { nudE = n; flipE = f; putE(); }
    };
    const face = (c, d) => cellE(d > 0 ? c : ~c), sec = (a) => a.map(([c, n]) => [c, n / 12]);
    const say = (s) => { if (ex.dataset.s !== s) ex.dataset.s = s; };
    exWhere = () => ({ p: ex.parentNode, x: Math.round(P.x) - 20, y: Math.round(P.y) - 54 });
    const layer = (f) => (f === "bar" ? barL : docL);
    function putE() {
      if (ex.parentNode !== layer(P.f)) layer(P.f).append(ex);
      ex.style.transform = `translate(${Math.round(P.x) - 20 + nudE}px,${Math.round(P.y) - 54}px)${flipE ? " scaleX(-1)" : ""}`;
    }
    const docY = () => (P.f === "doc" ? P.y : P.y + barTop());
    const goE = () => { if (!rafE && !frozen && out) { lastE = 0; rafE = requestAnimationFrame(loopE); } };
    const stopE = () => { cancelAnimationFrame(rafE); rafE = 0; };
    const busy = () => !!(cur || sI < steps.length || seqE || fallE);
    function loopE(t) {
      const dt = Math.min(0.05, lastE ? (t - lastE) / 1000 : 1 / 60);
      rafE = 0; lastE = t;
      if (tickE(dt, t)) rafE = requestAnimationFrame(loopE); else sweep(t, { x: P.x, y: docY() });
    }
    const playE = (s, then) => { seqE = { s, i: 0, left: s[0][1], then }; cellE(s[0][0]); };
    function tickE(dt, t) {
      if (fallE) {
        fallE.v = Math.min(900, fallE.v + 1800 * dt);
        P.y = Math.min(fallE.y, P.y + fallE.v * dt); P.x += clamp(fallE.x - P.x, -120 * dt, 120 * dt);
        cellE(F.climb[1]); putE(); say("fall");
        if (P.y >= fallE.y) { const f = fallE; fallE = null; P.x = f.x; at = f.at; putE(); playE([[F.stand, 0.15]], replan); }
        return true;
      }
      if (seqE) {
        seqE.left -= dt;
        while (seqE && seqE.left <= 0) {
          if (++seqE.i >= seqE.s.length) { const th = seqE.then; seqE = null; if (th) th(); break; }
          seqE.left += seqE.s[seqE.i][1]; cellE(seqE.s[seqE.i][0]);
        }
        return busy();
      }
      if (!cur) {
        if (sI >= steps.length) return arriveE();
        cur = steps[sI++]; cur.t0 = t; say(cur.t);
        const o = cur.on;
        if (cur.t === "build") {
          for (const v of cur.what) { const it = E.get(v.k); if (!it || (v.kind === "c" && it.bt !== v.bt)) { drop(v.k, true); make(v.k, v, v.grow); } }
          cur.left = cur.d;
        } else {
          if (P.f !== cur.f) { const bt = barTop(); P = { f: cur.f, x: P.x, y: P.y + (cur.f === "doc" ? bt : -bt) }; }
          if (cur.t === "climb" && o.on === "lad" && !has(`l${o.r}_${o.b}`)) {
            steps.splice(--sI, 0, { t: "build", what: [{ k: `l${o.r}_${o.b}`, kind: "l", r: o.r, b: o.b, grow: cur.y > P.y ? 1 : -1 }], d: T_LAD });
            cur = null; return true;
          }
        }
      }
      if (cur.t === "walk") {
        const d = cur.x - P.x, m = Math.min(Math.abs(d), WALK * dt);
        if (Math.abs(d) > 0.5) dir = Math.sign(d);
        P.x += Math.sign(d) * m; P.y = cur.y; walked += m; at = { ...cur.on, x: P.x };
        face(F.runR[Math.floor(walked / 6) % 6], dir); putE();
        if (Math.abs(cur.x - P.x) < 0.5) { P.x = cur.x; cur = null; pending(); }
      } else if (cur.t === "climb") {
        const d = cur.y - P.y, m = Math.min(Math.abs(d), (d < 0 ? UP : DOWN) * dt), o = cur.on;
        P.x = cur.x; P.y += Math.sign(d) * m; climbed += m; at = { ...o, y: docY() };
        cellE(CLIMB[Math.floor(climbed / (d < 0 ? 4.4 : 8.8)) % 4]); putE();
        if (Math.abs(cur.y - P.y) < 0.5) {
          P.y = cur.y;
          at = cur.land ? { ...cur.land, x: P.x } : o.on === "lad" ? { on: "row", r: Math.abs(P.y - G.rows[o.r].y) < 1 ? o.r : o.r + 1, x: P.x } : at;
          cur = null; pending();
        }
      } else {
        cur.left -= dt; face(F.ham[Math.floor((t - cur.t0) / 150) % 2], cur.face || dir);
        if (cur.left <= 0) { cur = null; pending(); }
      }
      return true;
    }
    function arriveE() {
      halt(); arrived = now(); idleCheck();
      if (goal && goal.on === "H" && at && at.on === "H") return homeAgain();
      const turn = dir > 0 ? F.turnR : F.turnL;
      say(lost ? "lost" : "stand");
      playE(lost ? [[turn, 0.1], ...sec(ASK), [F.stand, 0.1]] : [[turn, 0.12], [F.stand, 0.6], [F.blink, 0.1], [F.stand, 0.1]], blinkLater);
      lost = false;
      return true;
    }
    let blinkT = 0;
    function blinkLater() {
      clearTimeout(blinkT);
      if (out && !busy()) blinkT = setTimeout(() => {
        if (!out || rafE || busy()) return;
        cellE(F.blink);
        blinkT = setTimeout(() => { if (!rafE && !busy()) cellE(F.stand); blinkLater(); }, 130);
      }, 2500 + Math.random() * 3000);
    }

    /* 목표와 정책 */
    let mouse = null, movedAt = 0, dwellT = 0, outT = 0, idleT = 0, calmUntil = 0, recent = [], scrolling = false, scrollT = 0;
    const enabled = () => !sulk && fine.matches && !still.matches && wide && innerWidth >= 900 && innerHeight >= 560;
    const SKIP = ".fb-chat,.fb-fab,.fb-find,.fb-findfab,.fb-sel,dialog,.fb-dlg,.fb-rme,#mascot";
    function target() {
      if (!mouse) return null;
      const w = geo(), vt = barTop() + w.barH, vb = scrollY + innerHeight, y = mouse.y + scrollY;
      if (y < vt || !w.rows.length) return { on: "H", x: clamp(mouse.x, w.sx0, w.sx1) };
      let best = null;
      w.rows.forEach((row, i) => {
        if (row.y - BODY < vt - 4 || row.y > vb - 4) return;
        const own = y >= row.top - 48 && y < (w.rows[i + 1] ? w.rows[i + 1].top - 48 : Infinity), d = own ? -1 : Math.abs(row.y - y);
        if (!best || d < best.d) best = { d, r: i };
      });
      return best && { on: "row", r: best.r, x: rowX(best.r, mouse.x) };
    }
    const same = (a, b) => a && b && a.on === b.on && (a.on === "H" || a.r === b.r);
    const gapBetween = (T, x0) => T.on === "row" && G.bands.some((b, i) => G.rows[T.r].J[i] && b.x > Math.min(x0, T.x) && b.x < Math.max(x0, T.x) && !has(`p${T.r}_${i}`));
    function decide(fromScroll) {
      dwellT = 0;
      if (!enabled() || frozen || scrolling) return;
      const T = target();
      if (!T) return;
      if (!out) { if (T.on === "row") leave(T); } else retarget(T, fromScroll !== true);
    }
    function retarget(T, byMouse) {
      if (same(T, goal) && Math.abs(T.x - goal.x) < SAME && !gapBetween(T, goal.x)) {
        if (Math.abs(T.x - goal.x) < DEAD) return;
        const last = steps.at(-1);
        goal = T;
        if (busy() && !seqE) { if (last && last.t === "walk" && same(last.on, T)) last.x = T.x; else pend = T; }
        else if (at && same(at, T)) { seqE = null; steps = [walkTo(T.r, T.x)]; sI = 0; lost = false; goE(); }
        return;
      }
      if (byMouse) {
        const t = now();
        recent = recent.filter((v) => t - v < 4000); recent.push(t);
        if (recent.length >= 3) { recent = []; return fluster(); }
      }
      goal = T;
      if (!cur || cur.t === "walk") { cur = null; replan(); } else pend = T;   // 사다리는 하던 칸을 마친다
    }
    function pending() {
      const p = pend;
      pend = null;
      if (typeof p === "function") p(); else if (p) replan();
    }
    function replan() {
      pend = seqE = null; arrived = 0;
      if (!goal || !at) return;
      const r = route(at, goal);
      steps = r ? r.steps : []; sI = 0; cur = null; lost = !r || r.lost; ex.dataset.n++;
      goE();
    }
    function fluster() {
      ex.dataset.f++; calmUntil = now() + CALM;
      const stopHere = () => {
        steps = []; sI = 0; cur = goal = null; say("fluster");
        playE([[dir > 0 ? F.turnR : F.turnL, 0.1], ...sec([...PUZZLED_IN, ...PUZZLED, ...PUZZLED]), [F.breath, 0.4], [F.stand, 0.1]], blinkLater);
        goE();
      };
      if (cur && cur.t !== "walk") { steps = steps.slice(0, sI); pend = stopHere; } else stopHere();
    }
    function leave(T) {
      const w = geo();
      out = true; cancelAnimationFrame(raf); raf = 0;
      P = { f: "bar", x: clamp(w.sx0 + me.x, w.sx0, w.hx1), y: w.Hy }; at = { on: "H", x: P.x }; homeX = P.x;
      dir = T.x >= P.x ? 1 : -1; shownE = -1; cellE(shown); putE();
      ex.hidden = false; el.classList.remove("on");
      goal = T; replan();
    }
    function goHome() {
      if (!out) return;
      if (offscreen()) return homeAgain();
      const T = { on: "H", x: clamp(homeX, G.sx0, G.sx1) };
      goal = T; pend = null; recent = [];
      if (!cur || cur.t === "walk") { cur = null; replan(); } else pend = T;
    }
    function homeAgain() {
      stopE(); clearTimeout(blinkT); halt(); goal = null;
      const x = at && at.on === "H" ? at.x : homeX;
      me.x = me.goal = 2 * Math.round(clamp(x - geo().sx0, 0, world.span()[1]) / 2); me.dir = dir; me.chase = false;
      mode = "walk"; mood = ""; place();
      ex.hidden = true; say("home"); dropAll();
      out = false; el.classList.add("on"); run();
      if (sulk) goSpot();                                    // 삐져서 돌아왔으면 숨을 자리로 이어 간다
      return false;
    }
    function offscreen() {
      const vt = barTop() + G.barH, vb = scrollY + innerHeight;
      return P.f !== "bar" && (P.y <= vt + 2 || P.y - BODY >= vb - 2);
    }

    /* 스크롤: 멈췄다가, 화면 밖이면 가장자리 사다리로 들어온다 */
    addEventListener("scroll", () => {
      scrolling = true; clearTimeout(scrollT); scrollT = setTimeout(scrollEnd, 180);
      if (out && !frozen) { frozen = true; stopE(); }
    }, { passive: true });
    function scrollEnd() {
      scrolling = false; clearTimeout(dwellT);
      if (mouse) dwellT = setTimeout(() => decide(true), out ? 300 : DWELL);
      if (!out) return;
      frozen = false; reattach();
      if (offscreen()) return reenter();
      if (pend && sI < steps.length) return goE();
      if (busy() && (!cur || cur.t === "walk") && goal && !seqE && !fallE) { cur = null; replan(); }
      goE();
    }
    function reattach() {
      const bt = barTop();
      for (const it of [...E.values()]) if (it.kind === "c" && Math.abs(it.bt - bt) >= 1) {
        if (!(at && at.on === "con" && at.k === it.k)) { drop(it.k); continue; }
        const on = { on: "con", k: it.k };
        it.bt = NaN;
        if (P.f === "bar") { it.els[1].classList.add("fb-gone"); steps = [{ t: "climb", f: "bar", x: it.x, y: G.Hy, on, land: { on: "H" } }]; }
        else steps = [{ t: "climb", f: "doc", x: it.x, y: it.y + SINK, on, land: { on: "row", r: it.r } }];
        sI = 0; cur = null; pend = goal;
      }
    }
    function reenter() {
      const T = target();
      if (!T || T.on === "H") return homeAgain();
      const w = G, vt = barTop() + w.barH, vb = scrollY + innerHeight, above = P.y <= vt + 2, edge = above ? vt : vb;
      let best = null;
      w.bands.forEach((b, i) => {
        for (let r = 0; r + 1 < w.rows.length; r++) {
          const y0 = w.rows[r].y, y1 = w.rows[r + 1].y;
          if (!w.rows[r].J[i] || !w.rows[r + 1].J[i] || !(y0 < edge && y1 > edge)) continue;
          const d = Math.abs(b.x - T.x) + Math.abs((above ? y1 : y0) - w.rows[T.r].y) / 2;
          if (!best || d < best.d) best = { d, r, i, y: above ? vt : vb + BODY + 2 };
        }
      });
      if (!best) return homeAgain();
      dropAll(true); halt();
      make(`l${best.r}_${best.i}`, { kind: "l", r: best.r, b: best.i }, above ? 1 : -1);
      P = { f: "doc", x: w.bands[best.i].x, y: best.y }; at = { on: "lad", r: best.r, b: best.i, y: best.y };
      cellE(F.climb[0]); putE(); say("enter");
      goal = T; replan();
    }

    /* 배치가 바뀌면 서 있던 카드를 따라간다(없으면 떨어지거나 집으로) */
    let layT = 0;
    const soon = () => { dirty = true; clearTimeout(layT); layT = setTimeout(relayout, 120); };
    function relayout() {
      if (!out) return;
      if (!enabled()) return homeAgain();
      const was = { ...P }, wasY = docY(), row = was.f === "doc" && G && G.rows.find((w) => Math.abs(w.y - wasY) < 3);
      const c = row && row.cs.find((c) => was.x >= c[0] - 12 && was.x <= c[1] + 12), k = c && (was.x - c[0]) / Math.max(1, c[1] - c[0]);
      measure(); dropAll(); stopE(); halt();
      if (was.f === "bar") { P = { f: "bar", x: clamp(was.x, G.sx0, G.hx1), y: G.Hy }; at = { on: "H", x: P.x }; putE(); return replan(); }
      const kr = c && c[2].isConnected ? G.rows.findIndex((w) => w.cs.some((v) => v[2] === c[2])) : -1;
      if (kr >= 0) {
        const v = G.rows[kr].cs.find((v) => v[2] === c[2]), x = rowX(kr, v[0] + k * (v[1] - v[0]));
        P = { f: "doc", x, y: G.rows[kr].y }; at = { on: "row", r: kr, x };
        if (offscreen()) return homeAgain();
        putE(); return replan();
      }
      const r = G.rows.findIndex((row) => row.y >= wasY - 2 && was.x >= row.L - 10 && was.x <= row.R + 10);
      if (r < 0 || G.rows[r].y - BODY > scrollY + innerHeight || offscreen()) return homeAgain();
      const x = rowX(r, was.x);
      if (Math.abs(G.rows[r].y - wasY) < 1 && Math.abs(x - was.x) < 1) { at = { on: "row", r, x }; return replan(); }
      fallE = { y: G.rows[r].y, x, v: 0, at: { on: "row", r, x } };
      goE();
    }
    if (window.ResizeObserver) { const ro = new ResizeObserver(soon); ro.observe(grid); ro.observe(stage); ro.observe(chips); }
    new MutationObserver(soon).observe(grid, { childList: true });
    chips.addEventListener("scroll", () => { dirty = true; }, { passive: true });
    addEventListener("resize", soon);
    const offNow = () => { if (out && !enabled()) homeAgain(); };
    fine.addEventListener("change", offNow); still.addEventListener("change", offNow);

    /* 마우스: 0.5초 머물면 출발, 9초 가만히 있거나 창을 나가면 집으로 */
    function idleCheck() {
      clearTimeout(idleT);
      if (!out) return;
      const due = Math.max(movedAt + IDLE, arrived ? arrived + 4000 : 0);
      idleT = setTimeout(() => { if (out) { if (busy() || !arrived || now() < movedAt + IDLE - 5) idleCheck(); else goHome(); } }, Math.max(200, due - now()));
    }
    document.addEventListener("pointermove", (e) => {
      if (e.pointerType !== "mouse") return;
      clearTimeout(outT);
      if (e.target.closest && e.target.closest(SKIP)) return;
      if (mouse && Math.abs(e.clientX - mouse.x) + Math.abs(e.clientY - mouse.y) < 6) return;
      mouse = { x: e.clientX, y: e.clientY }; movedAt = now();
      clearTimeout(dwellT); dwellT = setTimeout(decide, now() < calmUntil ? CALM : DWELL);
      idleCheck();
    }, { passive: true });
    document.addEventListener("mouseout", (e) => {
      if (e.relatedTarget) return;
      clearTimeout(dwellT); mouse = null;
      outT = setTimeout(goHome, OUTT);
    });

    /* 모험 중에 찌르면: "?", 간지러워(몸 꼬기), 간지럽다니까(꼬다가 째려보기), 삐지면 그 자리에서 씩씩대고 걸어서 집으로 */
    exAsk = (what) => {
      if (what === "huff") {
        steps = []; sI = 0; cur = goal = pend = null; recent = [];
        playE([...sec(HUFF), [F.stand, 0.1]], goHome); goE();
        return;
      }
      if (busy() && !seqE) return;
      playE([...sec(what === "tickle3" ? TICKLE3 : what ? TICKLE : ASK), [F.stand, 0.1]], blinkLater); goE();
    };
    ex.addEventListener("mousedown", (e) => e.preventDefault());
    ex.addEventListener("click", () => poke(true));
  }
})();
