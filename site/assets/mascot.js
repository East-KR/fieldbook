/* 글 목록 검색줄 오른쪽의 작은 탐험가. 그림은 pixelcore 스킬로 만든 스프라이트(assets/mascot.png: 40×60 칸이 12×5,
 * 1 CSS px에 1 px). 머리가 몸의 절반인 꼬마가 너무 큰 모자를 쓰고 몸만 한 책을 안고 뒤뚱뒤뚱 걷는다. 가끔 발이 걸려
 * 휘청하고, 오래 걸으면 땀을 닦는다. 걷다가 멈춰 필드북을 펼쳐 읽고, 검색어를 넣으면 돋보기를 들고, 결과가 0건이면 머리에 손을 얹고
 * "?", 누르면 고개를 들고 "?" 말풍선을 띄운다. 마우스가 있는 넓은 화면에서는 마우스의 가로 위치 쪽으로 걸어가고
 * (띠 끝을 넘으면 끝에서 그쪽을 바라본다), 도착해 마우스가 3.5초 멈춰 있으면 다시 책을 읽는다. 검색·필터 동작은 건드리지 않고
 * #q와 #empty를 읽기만 한다. 움직임 줄이기면 책 읽는 한 장, 탭이 안 보이면 멈춘다. 좁은 화면에서는 CSS가 숨긴다.
 */
(() => {
  const el = document.getElementById("mascot"), stage = el && el.parentElement;
  const q = document.getElementById("q"), empty = document.getElementById("empty");
  if (!el || !stage || !q) return;
  const COLS = 12, CW = 40, CH = 60, TICK = 1000 / 12;
  const R = (a, n) => Array.from({ length: n }, (_, i) => a + i);
  const F = { walkR: R(0, 8), tripR: R(8, 4), walkL: R(12, 8), tripL: R(20, 4), phew: [48, 49], stand: 24, turnR: 25, turnL: 26, read: R(27, 6), search: R(33, 4),
    puzzled: R(37, 3), ask: [40, 41], lookR: 42, lookL: 43, blink: 44, breath: 45, wave: [46, 47] };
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
  let shown = -1, raf = 0, last = 0, acc = 0, wide = true, ready = false, nudge = 0, walked = 0, calm = 0;
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const fine = matchMedia("(hover: hover) and (pointer: fine)");                 // 마우스가 있는 화면만 따라 걷는다

  const draw = (cell) => {
    if (cell === shown) return;
    shown = cell;
    el.style.backgroundPosition = `${-(cell % COLS) * CW}px ${-Math.floor(cell / COLS) * CH}px`;
    const n = NUDGE[cell] || 0;
    if (n !== nudge) { nudge = n; place(); }
  };
  const place = () => { el.style.transform = `translateX(${me.x + nudge}px)`; };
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
  const canFollow = () => fine.matches && !still.matches && wide && mood === "idle" && mode !== "ask" && world.visible();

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
    if (still.matches) { draw(F.read[1]); return; }        // 움직임 줄이기: 책 읽는 한 장
    if (!document.hidden && wide) raf = requestAnimationFrame(frame);   // 탭이 안 보이거나 숨겨질 만큼 좁으면 쉰다
  };
  const fits = () => stage.clientWidth > 110;                // CSS의 @container (max-width:110px)와 같은 선
  if (window.ResizeObserver) new ResizeObserver(() => { if (fits() !== wide) { wide = !wide; run(); } }).observe(stage);
  addEventListener("pointermove", (e) => { if (e.pointerType === "mouse") { ptr.x = e.clientX; ptr.t = performance.now(); } }, { passive: true });
  el.addEventListener("mousedown", (e) => e.preventDefault());   // 눌러도 검색창 포커스를 가져가지 않는다
  el.addEventListener("click", () => {
    if (still.matches || mode === "ask") return;
    front(ASK, { mode: "ask", loop: false, then: () => { mode = ""; settle(want()); } });
  });
  document.addEventListener("visibilitychange", run);
  still.addEventListener("change", run);

  const img = new Image();
  img.src = "assets/mascot.png";
  (img.decode ? img.decode() : Promise.resolve()).catch(() => {}).then(() => {
    const [, b] = world.span();
    me.x = me.goal = 2 * Math.round((b * 0.3) / 2); place();
    mood = want();
    if (mood === "idle") { mode = "read"; play(READ, { loop: false, then: rest }); } else settle(mood);
    if (still.matches) draw(F.read[1]);
    wide = fits(); ready = true;
    el.classList.add("on");
    run();
  });
})();
