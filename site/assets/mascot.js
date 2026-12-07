/* 글 목록 검색줄 오른쪽의 작은 탐험가. 그림은 pixelcore 스킬로 만든 스프라이트(assets/mascot.png:
 * 20×30 칸이 12×4, 2배로 보인다). 걷다가 멈춰 필드북을 읽고, 검색어를 넣으면 돋보기를 들고, 결과가 0건이면
 * 고개를 갸웃하고, 누르면 폴짝 뛴다. 검색·필터 동작은 건드리지 않고 #q와 #empty를 읽기만 한다.
 * 움직임 줄이기 설정이면 멈춘 한 장, 탭이 안 보이면 멈춘다. 좁은 화면에서는 CSS가 숨긴다.
 */
(() => {
  const el = document.getElementById("mascot"), stage = el && el.parentElement;
  const q = document.getElementById("q"), empty = document.getElementById("empty");
  if (!el || !stage || !q) return;
  const COLS = 12, CW = 20, K = 2, TICK = 1000 / 12;
  const R = (a, n) => Array.from({ length: n }, (_, i) => a + i);
  const F = { walkR: R(0, 12), walkL: R(12, 12), stand: [24], turnR: [25], turnL: [26], read: R(27, 6),
    search: R(33, 4), puzzled: R(37, 3), jump: R(40, 4), blink: [44], breath: [45], wave: [46, 47] };
  // [칸, 몇 틱 머무나]: 12틱 = 1초
  const READ = [[0, 3], [1, 12], [2, 3], [1, 9], [3, 3], [4, 3], [1, 12], [5, 3], [1, 6]].map(([i, n]) => [F.read[i], n]);
  const SEARCH = [[0, 4], [1, 4], [0, 4], [1, 4], [2, 4], [3, 4], [2, 4], [3, 4]].map(([i, n]) => [F.search[i], n]);
  const PUZZLED_IN = [[F.puzzled[0], 3], [F.puzzled[1], 2]], PUZZLED = [[F.puzzled[2], 6], [F.puzzled[1], 6]];
  const JUMP = [[F.jump[0], 2], [F.jump[1], 2], [F.jump[2], 3], [F.jump[1], 1], [F.jump[3], 2], [F.stand[0], 1]];
  const WAVE = [[F.wave[0], 4], [F.wave[1], 4]];
  const PAUSE = [[F.stand[0], 5], [F.blink[0], 1], [F.breath[0], 4], [F.stand[0], 2]];   // 책을 덮고 잠깐 섰다가 걷는다

  let x = 0, dir = 1, target = 0, step = 0, mode = "", seq = [], si = 0, left = 0, loop = true, then = null;
  let shown = -1, raf = 0, last = 0, acc = 0, mood = "", wide = true, ready = false;

  const maxX = () => Math.max(0, Math.floor(stage.clientWidth / K) - CW);
  const draw = (cell) => {
    if (cell === shown) return;
    shown = cell;
    el.style.backgroundPosition = `${-(cell % COLS) * CW * K}px ${-Math.floor(cell / COLS) * 30 * K}px`;
  };
  const place = () => { el.style.transform = `translateX(${x * K}px)`; };
  const play = (s, o = {}) => { seq = s; si = 0; left = s[0][1]; loop = o.loop !== false; then = o.then || null; draw(s[0][0]); };
  const turn = () => [dir > 0 ? F.turnR[0] : F.turnL[0], 2];
  const front = (s, o) => { const w = mode === "walk"; mode = o.mode; play(w ? [turn(), ...s] : s, o); };
  const want = () => {                                       // 검색창과 결과에서 지금 어떤 모습이어야 하나
    const v = q.value.trim().toLowerCase();
    if (v === "east") return "wave";
    if (empty && !empty.hidden) return "puzzled";
    return v ? "search" : "idle";
  };
  const rest = () => play(PAUSE, { loop: false, then: walk });
  const read = () => front(READ, { mode: "read", loop: false, then: () => (Math.random() < 0.5 ? play(READ, { loop: false, then: rest }) : rest()) });
  function walk() {
    const m = maxX();
    let t = Math.floor(Math.random() * (m + 1));
    if (Math.abs(t - x) < 16) t = x + 16 <= m ? x + 16 + Math.floor(Math.random() * 24) : Math.max(0, x - 16 - Math.floor(Math.random() * 24));
    target = Math.min(m, Math.max(0, t));
    if (target === x) return read();
    dir = target > x ? 1 : -1; mode = "walk"; seq = []; step = 0; walkTick();
  }
  function walkTick() {
    x += dir; place();
    draw((dir > 0 ? F.walkR : F.walkL)[step++ % 12]);
    if (x === target) read();
  }
  function settle(m) {                                       // 바뀐 기분으로 넘어간다
    mood = m;
    if (m === "search") front(SEARCH, { mode: "search" });
    else if (m === "puzzled") front(PUZZLED_IN, { mode: "puzzled", loop: false, then: () => play(PUZZLED) });
    else if (m === "wave") front(WAVE, { mode: "wave" });
    else read();
  }
  function tick() {
    const m = want();
    if (m !== mood && mode !== "jump") return settle(m);
    if (x > maxX()) { x = maxX(); place(); if (mode === "walk") return read(); }
    if (mode === "walk") return walkTick();
    if (--left > 0) return;
    si++;
    if (si >= seq.length) {
      if (!loop) { const t = then; then = null; return t ? t() : settle(want()); }
      si = 0;
    }
    left = seq[si][1]; draw(seq[si][0]);
  }
  function frame(now) {
    acc += Math.min(500, now - (last || now)); last = now;
    while (acc >= TICK) { acc -= TICK; tick(); }
    raf = requestAnimationFrame(frame);
  }
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const run = () => {
    if (!ready) return;
    cancelAnimationFrame(raf); raf = 0; last = 0; acc = 0;
    if (still.matches) { draw(F.read[1]); return; }        // 움직임 줄이기: 책 읽는 한 장
    if (!document.hidden && wide) raf = requestAnimationFrame(frame);   // 탭이 안 보이거나 숨겨질 만큼 좁으면 쉰다
  };
  const fits = () => stage.clientWidth > 110;                // CSS의 @container (max-width:110px)와 같은 선
  if (window.ResizeObserver) new ResizeObserver(() => { if (fits() !== wide) { wide = !wide; run(); } }).observe(stage);
  el.addEventListener("mousedown", (e) => e.preventDefault());   // 눌러도 검색창 포커스를 가져가지 않는다
  el.addEventListener("click", () => {
    if (still.matches || mode === "jump") return;
    const w = mode === "walk";
    mode = "jump"; play(w ? [turn(), ...JUMP] : JUMP, { loop: false, then: () => { mode = ""; settle(want()); } });
  });
  document.addEventListener("visibilitychange", run);
  still.addEventListener("change", run);

  const img = new Image();
  img.src = "assets/mascot.png";
  (img.decode ? img.decode() : Promise.resolve()).catch(() => {}).then(() => {
    x = Math.min(maxX(), Math.round(maxX() * 0.3)); place();
    mood = want();
    if (mood === "idle") { mode = "read"; play(READ, { loop: false, then: rest }); } else settle(mood);
    if (still.matches) draw(F.read[1]);
    wide = fits(); ready = true;
    el.classList.add("on");
    run();
  });
})();
