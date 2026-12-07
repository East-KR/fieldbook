// Harness Dispatch — Interactive Meta-Game View for HKUDS/Game-Anything.
// Uses flat-vector style tokens, responsive desktop/mobile world layouts,
// instant <16ms click feedback, nonverbal incident-to-station cues, and live AI auto-play demo.
(async function () {
  let t = await window.GAI18n;
  const K = window.GAKernel(window.GAME_RULES);
  const RULES = window.GAME_RULES;
  const params = new URLSearchParams(location.search);
  const FAST = params.has('fast');
  const EMBED = params.has('embed');
  if (EMBED) document.body.classList.add('embed');

  const canvas = document.getElementById('stage');
  const g = canvas.getContext('2d');
  const hotspots = document.getElementById('hotspots');
  const bubbles = document.getElementById('bubbles');
  const hud = document.getElementById('hud');
  const hudActions = document.getElementById('hud-actions');
  const ceremony = document.getElementById('ceremony');

  function role(name) {
    return getComputedStyle(document.documentElement).getPropertyValue(`--ga-${name}`).trim() || '#163346';
  }

  // Optional CC0 contact sound + gentle Web Audio feedback
  let audioCtx = null;
  function playTone(freq, dur, type = 'triangle') {
    if (FAST) return;
    try {
      audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type;
      osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
      gain.gain.setValueAtTime(0.06, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + dur);
    } catch (_) {}
  }

  // Responsive dual-mode world coordinate system (desktop landscape vs phone portrait)
  const cam = { s: 1, ox: 0, oy: 0, W: 1280, H: 720, portrait: false, w: 1600, h: 900 };
  function resize() {
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    cam.W = Math.max(320, innerWidth);
    cam.H = Math.max(420, innerHeight);
    cam.portrait = cam.W < 680;
    cam.w = cam.portrait ? 440 : 1600;
    cam.h = cam.portrait ? 820 : 900;
    canvas.width = Math.round(cam.W * dpr);
    canvas.height = Math.round(cam.H * dpr);
    canvas.style.width = `${cam.W}px`;
    canvas.style.height = `${cam.H}px`;
    cam.s = Math.min(cam.W / cam.w, cam.H / cam.h);
    cam.ox = (cam.W - cam.w * cam.s) / 2;
    cam.oy = (cam.H - cam.h * cam.s) / 2;
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  const toScreen = (x, y) => ({ x: cam.ox + x * cam.s, y: cam.oy + y * cam.s });

  function stationPos(id) {
    if (cam.portrait) {
      const map = {
        skills:      { x: 84,  y: 516, w: 112, h: 86 },
        kits:        { x: 220, y: 516, w: 112, h: 86 },
        'agent-api': { x: 356, y: 516, w: 112, h: 86 },
        cli:         { x: 148, y: 626, w: 124, h: 86 },
        hub:         { x: 292, y: 626, w: 124, h: 86 },
      };
      return map[id];
    }
    const map = {
      skills:      { x: 230,  y: 555, w: 210, h: 140 },
      kits:        { x: 515,  y: 575, w: 210, h: 140 },
      'agent-api': { x: 800,  y: 585, w: 210, h: 140 },
      cli:         { x: 1085, y: 575, w: 210, h: 140 },
      hub:         { x: 1370, y: 555, w: 210, h: 140 },
    };
    return map[id];
  }

  function directorPos() {
    return cam.portrait ? { x: 220, y: 422 } : { x: 800, y: 428 };
  }

  // Visual animation particles, ripples, and eased values
  const shown = new Map();
  const ripples = [];
  const particles = [];
  let flashTime = 0;
  let flashColor = '#387664';
  let activeFlashStation = null;
  let aiTimer = null;

  function ease(key, target, k = 0.22) {
    const v = shown.has(key) ? shown.get(key) : target;
    const n = FAST ? target : v + (target - v) * k;
    shown.set(key, n);
    return n;
  }

  function spawnBurst(wx, wy, color, count = 14) {
    ripples.push({ x: wx, y: wy, r: 16, maxR: cam.portrait ? 78 : 145, color, alpha: 0.95 });
    for (let i = 0; i < count; i++) {
      const ang = (i / count) * Math.PI * 2 + (i % 3) * 0.2;
      const spd = (cam.portrait ? 1.5 : 3.2) + (i % 4) * (cam.portrait ? 0.6 : 1.1);
      particles.push({
        x: wx, y: wy,
        vx: Math.cos(ang) * spd,
        vy: Math.sin(ang) * spd - (cam.portrait ? 1.0 : 2.0),
        size: cam.portrait ? 5 : 9,
        color,
        life: 1.0,
      });
    }
  }

  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function drawStationIcon(id, x, y, r, ink, accent) {
    g.save();
    g.translate(x, y);
    g.strokeStyle = ink;
    g.fillStyle = accent;
    g.lineWidth = Math.max(2, r * 0.11);
    g.lineCap = 'round';
    g.lineJoin = 'round';
    if (id === 'skills') {
      // Open handbook icon
      g.beginPath();
      g.moveTo(0, -r * 0.55);
      g.quadraticCurveTo(-r * 0.55, -r * 0.7, -r * 0.9, -r * 0.45);
      g.lineTo(-r * 0.9, r * 0.55);
      g.quadraticCurveTo(-r * 0.5, r * 0.35, 0, r * 0.55);
      g.quadraticCurveTo(r * 0.5, r * 0.35, r * 0.9, r * 0.55);
      g.lineTo(r * 0.9, -r * 0.45);
      g.quadraticCurveTo(r * 0.55, -r * 0.7, 0, -r * 0.55);
      g.fill(); g.stroke();
      g.beginPath(); g.moveTo(0, -r * 0.55); g.lineTo(0, r * 0.55); g.stroke();
    } else if (id === 'kits') {
      // Modular palette / template blocks
      roundRect(g, -r * 0.8, -r * 0.65, r * 0.72, r * 0.72, r * 0.14); g.fill(); g.stroke();
      g.fillStyle = role('mid');
      roundRect(g, r * 0.08, -r * 0.65, r * 0.72, r * 0.72, r * 0.14); g.fill(); g.stroke();
      g.fillStyle = role('ground');
      roundRect(g, -r * 0.8, r * 0.15, r * 1.6, r * 0.52, r * 0.14); g.fill(); g.stroke();
    } else if (id === 'agent-api') {
      // Neural agent head / nodes
      roundRect(g, -r * 0.75, -r * 0.55, r * 1.5, r * 1.15, r * 0.3); g.fill(); g.stroke();
      g.fillStyle = role('surface');
      g.beginPath(); g.arc(-r * 0.28, 0, r * 0.18, 0, Math.PI * 2); g.arc(r * 0.28, 0, r * 0.18, 0, Math.PI * 2); g.fill();
      g.beginPath(); g.moveTo(0, -r * 0.55); g.lineTo(0, -r * 0.88); g.stroke();
      g.fillStyle = role('danger');
      g.beginPath(); g.arc(0, -r * 0.94, r * 0.14, 0, Math.PI * 2); g.fill();
    } else if (id === 'cli') {
      // Verification shield + checkmark
      g.beginPath();
      g.moveTo(0, -r * 0.85);
      g.lineTo(r * 0.78, -r * 0.5);
      g.lineTo(r * 0.65, r * 0.35);
      g.lineTo(0, r * 0.85);
      g.lineTo(-r * 0.65, r * 0.35);
      g.lineTo(-r * 0.78, -r * 0.5);
      g.closePath();
      g.fill(); g.stroke();
      g.strokeStyle = role('on-accent');
      g.lineWidth = Math.max(2.5, r * 0.15);
      g.beginPath(); g.moveTo(-r * 0.32, 0); g.lineTo(-r * 0.06, r * 0.28); g.lineTo(r * 0.38, -r * 0.26); g.stroke();
    } else if (id === 'hub') {
      // Launch rocket / globe
      g.beginPath();
      g.moveTo(0, -r * 0.92);
      g.quadraticCurveTo(r * 0.58, -r * 0.3, r * 0.42, r * 0.45);
      g.lineTo(-r * 0.42, r * 0.45);
      g.quadraticCurveTo(-r * 0.58, -r * 0.3, 0, -r * 0.92);
      g.fill(); g.stroke();
      g.fillStyle = role('surface');
      g.beginPath(); g.arc(0, -r * 0.15, r * 0.2, 0, Math.PI * 2); g.fill(); g.stroke();
      g.fillStyle = role('danger');
      g.beginPath(); g.moveTo(-r * 0.24, r * 0.48); g.lineTo(0, r * 0.9); g.lineTo(r * 0.24, r * 0.48); g.closePath(); g.fill();
    }
    g.restore();
  }

  function drawWorkflowRail(S, now) {
    const step = RULES.workflowStep(S);
    const y = cam.portrait ? 78 : 96;
    const x0 = cam.portrait ? 34 : 170;
    const x1 = cam.portrait ? cam.w - 34 : cam.w - 170;
    const ink = role('ink');
    const accent = role('accent');
    const success = role('success');

    // Rail backdrop
    g.strokeStyle = ink + '28';
    g.lineWidth = cam.portrait ? 5 : 8;
    g.lineCap = 'round';
    g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.stroke();

    // Active progress fill
    const frac = (step - 1) / 8;
    g.strokeStyle = success;
    g.beginPath(); g.moveTo(x0, y); g.lineTo(x0 + (x1 - x0) * frac, y); g.stroke();

    const labelsKo = ['명세', '스타일', '템플릿', '그레이박스', '슬라이스', '피드백', '검증', '패킹', '배포'];
    const labelsEn = ['Spec', 'Style', 'Init', 'Greybox', 'Slice', 'Revise', 'Verify', 'Pack', 'Hub'];
    const labels = t.lang === 'en' ? labelsEn : labelsKo;

    for (let i = 0; i < 9; i++) {
      const nx = x0 + ((x1 - x0) * i) / 8;
      const reached = i + 1 <= step;
      const current = i + 1 === step;
      const r = cam.portrait ? (current ? 9 : 6) : (current ? 15 : 11);
      g.fillStyle = reached ? success : role('surface');
      g.strokeStyle = ink;
      g.lineWidth = cam.portrait ? 1.5 : 2.5;
      g.beginPath(); g.arc(nx, y, r, 0, Math.PI * 2); g.fill(); g.stroke();
      if (current) {
        const pulse = 1 + Math.sin(now / 260) * 0.28;
        g.strokeStyle = accent + '88';
        g.lineWidth = 2;
        g.beginPath(); g.arc(nx, y, r * 1.45 * pulse, 0, Math.PI * 2); g.stroke();
      }
      if (!cam.portrait) {
        g.fillStyle = reached ? ink : ink + '88';
        g.font = `700 16px ${role('font')}`;
        g.textAlign = 'center';
        g.fillText(`${i + 1}.${labels[i]}`, nx, y + 32);
      }
    }
  }

  function drawGaugeBoard(S, now) {
    const ink = role('ink');
    const surface = role('surface');
    const success = role('success');
    const danger = role('danger');
    const mid = role('mid');
    const inc = RULES.currentIncident(S);

    const bx = cam.portrait ? 22 : 120;
    const by = cam.portrait ? 104 : 142;
    const bw = cam.portrait ? cam.w - 44 : 580;
    const bh = cam.portrait ? 138 : 196;

    g.fillStyle = surface;
    g.strokeStyle = ink;
    g.lineWidth = cam.portrait ? 2 : 3;
    roundRect(g, bx, by, bw, bh, cam.portrait ? 12 : 18);
    g.fill(); g.stroke();

    const rows = [
      { key: 'feel',     label: t('gauge.feel'),     color: mid },
      { key: 'clarity',  label: t('gauge.clarity'),  color: role('accent') },
      { key: 'fidelity', label: t('gauge.fidelity'), color: success },
      { key: 'agent',    label: t('gauge.agent'),    color: role('night') },
    ];

    const padX = cam.portrait ? 14 : 26;
    const labelW = cam.portrait ? 66 : 112;
    const barX = bx + padX + labelW;
    const barW = bw - padX * 2 - labelW - (cam.portrait ? 34 : 52);
    const rowH = (bh - (cam.portrait ? 20 : 34)) / 4;

    rows.forEach((row, idx) => {
      const val = ease(`gauge.${row.key}`, S.gauges[row.key]);
      const ry = by + (cam.portrait ? 14 : 22) + idx * rowH;
      const barH = cam.portrait ? 16 : 24;
      const underAttack = S.incidentActive && inc.drainKey === row.key;

      g.fillStyle = underAttack ? danger : ink;
      g.font = `700 ${cam.portrait ? 12 : 18}px ${role('font')}`;
      g.textAlign = 'left';
      g.textBaseline = 'middle';
      g.fillText(row.label, bx + padX, ry + barH / 2);

      // Track
      g.fillStyle = ink + '14';
      roundRect(g, barX, ry, barW, barH, barH / 2);
      g.fill();

      // Fill
      const ok = S.gauges[row.key] >= S.gateMin;
      g.fillStyle = ok ? success : (underAttack ? danger : row.color);
      roundRect(g, barX, ry, Math.max(8, (barW * val) / 100), barH, barH / 2);
      g.fill();

      // Gate target line
      const tx = barX + (barW * S.gateMin) / 100;
      g.strokeStyle = ink;
      g.lineWidth = cam.portrait ? 2 : 3;
      g.beginPath(); g.moveTo(tx, ry - 3); g.lineTo(tx, ry + barH + 3); g.stroke();

      // Numeric readout
      g.fillStyle = ok ? success : ink;
      g.textAlign = 'right';
      g.fillText(`${Math.round(val)}`, bx + bw - padX, ry + barH / 2);
    });
  }

  function drawGateAndIncidentPanel(S, now) {
    const ink = role('ink');
    const surface = role('surface');
    const success = role('success');
    const danger = role('danger');
    const inc = RULES.currentIncident(S);

    const bx = cam.portrait ? 22 : 900;
    const by = cam.portrait ? 256 : 142;
    const bw = cam.portrait ? cam.w - 44 : 580;
    const bh = cam.portrait ? 78 : 196;

    g.fillStyle = surface;
    g.strokeStyle = S.incidentActive ? danger : (S.verified ? success : ink);
    g.lineWidth = cam.portrait ? 2 : 3;
    roundRect(g, bx, by, bw, bh, cam.portrait ? 12 : 18);
    g.fill(); g.stroke();

    // 6 Verify Gate Lamps
    const lamps = [
      { id: 'feel', ok: S.gauges.feel >= S.gateMin },
      { id: 'ux', ok: S.gauges.clarity >= S.gateMin },
      { id: 'notext', ok: S.gauges.clarity >= S.gateMin - 5 && !S.incidentActive },
      { id: 'dom', ok: S.dominancePenaltyCount < 2 && S.gauges.fidelity >= S.gateMin - 5 },
      { id: 'truth', ok: S.gauges.fidelity >= S.gateMin },
      { id: 'rl', ok: S.gauges.agent >= S.gateMin },
    ];
    const lampY = by + (cam.portrait ? 24 : 48);
    const stepX = (bw - (cam.portrait ? 36 : 64)) / 6;
    lamps.forEach((l, i) => {
      const lx = bx + (cam.portrait ? 28 : 54) + i * stepX;
      const lr = cam.portrait ? 8 : 13;
      g.fillStyle = l.ok ? success : ink + '24';
      g.strokeStyle = ink;
      g.lineWidth = cam.portrait ? 1.5 : 2;
      g.beginPath(); g.arc(lx, lampY, lr, 0, Math.PI * 2); g.fill(); g.stroke();
      if (!cam.portrait) {
        g.fillStyle = ink;
        g.font = `700 13px ${role('font')}`;
        g.textAlign = 'center';
        g.fillText(l.id, lx, lampY + 28);
      }
    });

    // Incident / Verify Banner inside panel
    const bannerY = by + (cam.portrait ? 54 : 132);
    const pulse = 0.5 + 0.5 * Math.sin(now / 220);
    g.fillStyle = S.incidentActive ? danger + (pulse > 0.5 ? '26' : '14') : (S.verified ? success + '22' : role('ground') + '88');
    roundRect(g, bx + (cam.portrait ? 10 : 22), bannerY - (cam.portrait ? 15 : 26), bw - (cam.portrait ? 20 : 44), cam.portrait ? 32 : 58, 10);
    g.fill();

    // Non-text alert dot
    const dotX = bx + (cam.portrait ? 26 : 48);
    g.fillStyle = S.incidentActive ? danger : success;
    g.beginPath(); g.arc(dotX, bannerY + (cam.portrait ? 1 : 3), cam.portrait ? 6 : 11, 0, Math.PI * 2); g.fill();

    g.fillStyle = S.incidentActive ? danger : ink;
    g.font = `700 ${cam.portrait ? 12 : 20}px ${role('font')}`;
    g.textAlign = 'left';
    g.textBaseline = 'middle';
    const text = S.incidentActive ? t(`incident.${inc.id}`) : (S.verified ? t('hud.verified') + ' ✓' : t('incident.clear'));
    g.fillText(text, dotX + (cam.portrait ? 14 : 24), bannerY + (cam.portrait ? 1 : 3));
  }

  function drawDirectorAndCopilot(S, now) {
    const pos = directorPos();
    const bob = Math.sin(now / 360) * (cam.portrait ? 3 : 6);
    const ink = role('ink');
    const accent = role('accent');
    const surface = role('surface');
    const r = cam.portrait ? 18 : 34;

    // Shadow
    g.fillStyle = ink + '22';
    g.beginPath(); g.ellipse(pos.x, pos.y + r * 1.45, r * 1.15, r * 0.28, 0, 0, Math.PI * 2); g.fill();

    // Body
    g.fillStyle = S.director.mood === 'alert' ? role('danger') : (S.director.mood === 'joy' ? role('success') : accent);
    g.strokeStyle = ink;
    g.lineWidth = cam.portrait ? 2 : 3;
    roundRect(g, pos.x - r * 0.72, pos.y - r * 0.1 + bob, r * 1.44, r * 1.4, r * 0.35);
    g.fill(); g.stroke();

    // Head
    g.fillStyle = surface;
    g.beginPath(); g.arc(pos.x, pos.y - r * 0.55 + bob, r * 0.68, 0, Math.PI * 2); g.fill(); g.stroke();

    // Eyes
    g.fillStyle = ink;
    g.beginPath();
    g.arc(pos.x - r * 0.22, pos.y - r * 0.6 + bob, r * 0.1, 0, Math.PI * 2);
    g.arc(pos.x + r * 0.22, pos.y - r * 0.6 + bob, r * 0.1, 0, Math.PI * 2);
    g.fill();

    // RL Co-Pilot orbiting drone when active (K4)
    if (S.copilotActive) {
      const ang = now / 700;
      const rx = pos.x + Math.cos(ang) * (cam.portrait ? 66 : 120);
      const ry = pos.y - (cam.portrait ? 6 : 18) + Math.sin(ang * 2) * (cam.portrait ? 10 : 18);
      g.fillStyle = role('mid');
      g.strokeStyle = ink;
      g.lineWidth = 2;
      g.beginPath(); g.arc(rx, ry, cam.portrait ? 10 : 18, 0, Math.PI * 2); g.fill(); g.stroke();
      g.fillStyle = role('on-accent');
      g.beginPath(); g.arc(rx, ry, cam.portrait ? 4 : 7, 0, Math.PI * 2); g.fill();
    }
  }

  function drawStations(S, now) {
    const inc = RULES.currentIncident(S);
    const readyToShip = S.verified && RULES.allGaugesReady(S);
    const ink = role('ink');
    const surface = role('surface');
    const danger = role('danger');
    const success = role('success');
    const accent = role('accent');

    // Animated signal arcs from center console to recommended station(s) (nonverbal notext cue!)
    const origin = directorPos();
    for (const st of RULES.STATIONS) {
      const p = stationPos(st.id);
      const isAlertFix = S.incidentActive && inc.fixStations.includes(st.id);
      const isShipCue = readyToShip && st.id === 'hub';
      const isVerifyCue = !S.verified && RULES.allGaugesReady(S) && st.id === 'cli';
      if (isAlertFix || isShipCue || isVerifyCue) {
        g.save();
        g.strokeStyle = isShipCue || isVerifyCue ? success : danger;
        g.lineWidth = cam.portrait ? 2.5 : 4;
        g.setLineDash([8, 8]);
        g.lineDashOffset = -(now / 28);
        g.beginPath();
        g.moveTo(origin.x, origin.y + (cam.portrait ? 20 : 35));
        g.lineTo(p.x, p.y - p.h * 0.35);
        g.stroke();
        g.restore();
      }
    }

    for (const st of RULES.STATIONS) {
      const p = stationPos(st.id);
      const isAlertFix = S.incidentActive && inc.fixStations.includes(st.id);
      const isShipCue = readyToShip && st.id === 'hub';
      const isVerifyCue = !S.verified && RULES.allGaugesReady(S) && st.id === 'cli';
      const isFlashing = activeFlashStation === st.id && (now - flashTime) < 280;
      const isRepeated = S.lastStation === st.id;

      const hoverBob = Math.sin(now / 520 + st.layer * 1.1) * (cam.portrait ? 1.5 : 3);
      const y = p.y + hoverBob;

      // Ground shadow
      g.fillStyle = ink + '1c';
      g.beginPath();
      g.ellipse(p.x, p.y + p.h * 0.45, p.w * 0.44, p.h * 0.12, 0, 0, Math.PI * 2);
      g.fill();

      // Pulsing outer ring if recommended
      if (isAlertFix || isShipCue || isVerifyCue) {
        const pulse = 1 + Math.sin(now / 210) * 0.08;
        g.strokeStyle = (isShipCue || isVerifyCue ? success : danger) + 'aa';
        g.lineWidth = cam.portrait ? 3 : 5;
        roundRect(g, p.x - (p.w * 0.52) * pulse, y - (p.h * 0.48) * pulse, p.w * 1.04 * pulse, p.h * 0.92 * pulse, cam.portrait ? 14 : 22);
        g.stroke();
      }

      // Workbench card base
      g.fillStyle = isFlashing ? role('ground') : surface;
      g.strokeStyle = isAlertFix ? danger : (isShipCue || isVerifyCue ? success : (isRepeated ? role('mid') : ink));
      g.lineWidth = (isAlertFix || isShipCue || isVerifyCue) ? (cam.portrait ? 3 : 4) : (cam.portrait ? 2 : 3);
      roundRect(g, p.x - p.w * 0.48, y - p.h * 0.44, p.w * 0.96, p.h * 0.84, cam.portrait ? 12 : 18);
      g.fill(); g.stroke();

      // Layer color badge strip
      const layerColors = { skills: role('accent'), kits: role('mid'), 'agent-api': role('night'), cli: role('success'), hub: role('danger') };
      g.fillStyle = layerColors[st.id] || accent;
      roundRect(g, p.x - p.w * 0.48, y - p.h * 0.44, p.w * 0.96, cam.portrait ? 10 : 16, cam.portrait ? 6 : 10);
      g.fill();

      // Station icon
      drawStationIcon(
        st.id,
        p.x,
        y - p.h * 0.04,
        cam.portrait ? 18 : 34,
        ink,
        isAlertFix ? danger : (layerColors[st.id] || accent)
      );

      // Verification seal stamp on CLI/Hub
      if (st.id === 'cli' && S.verified) {
        g.fillStyle = success;
        g.beginPath(); g.arc(p.x + p.w * 0.34, y - p.h * 0.24, cam.portrait ? 8 : 14, 0, Math.PI * 2); g.fill();
      }
      if (st.id === 'hub' && S.shipped > 0) {
        for (let k = 0; k < S.shipped; k++) {
          g.fillStyle = success;
          g.beginPath();
          g.arc(p.x - p.w * 0.28 + k * (cam.portrait ? 14 : 24), y - p.h * 0.24, cam.portrait ? 5 : 9, 0, Math.PI * 2);
          g.fill();
        }
      }
    }
  }

  function drawEffects() {
    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.r += (rp.maxR - rp.r) * 0.18 + 2;
      rp.alpha -= 0.055;
      if (rp.alpha <= 0) { ripples.splice(i, 1); continue; }
      g.save();
      g.globalAlpha = Math.max(0, rp.alpha);
      g.strokeStyle = rp.color;
      g.lineWidth = cam.portrait ? 3 : 5;
      g.beginPath(); g.arc(rp.x, rp.y, rp.r, 0, Math.PI * 2); g.stroke();
      g.restore();
    }
    for (let i = particles.length - 1; i >= 0; i--) {
      const pt = particles[i];
      pt.x += pt.vx; pt.y += pt.vy; pt.vy += 0.16;
      pt.life -= 0.045;
      if (pt.life <= 0) { particles.splice(i, 1); continue; }
      g.save();
      g.globalAlpha = Math.max(0, pt.life);
      g.fillStyle = pt.color;
      g.fillRect(pt.x - pt.size / 2, pt.y - pt.size / 2, pt.size, pt.size);
      g.restore();
    }
  }

  function drawEnding(now) {
    const st = K.api.status();
    if (st === 'playing') return;
    if (st === 'won') {
      const grd = g.createRadialGradient(cam.W / 2, cam.H * 0.45, 20, cam.W / 2, cam.H * 0.45, cam.W * 0.72);
      grd.addColorStop(0, role('surface') + 'ee');
      grd.addColorStop(0.55, role('ground') + 'cc');
      grd.addColorStop(1, role('success') + '55');
      g.fillStyle = grd;
      g.fillRect(0, 0, cam.W, cam.H);

      // Emerald victory medallion + rotating rays (distinct from loss in notext!)
      const cx = cam.W / 2, cy = cam.H * 0.44, R = Math.min(cam.W, cam.H) * 0.16;
      g.save();
      g.translate(cx, cy);
      for (let i = 0; i < 12; i++) {
        const a = (i / 12) * Math.PI * 2 + now / 1800;
        g.fillStyle = i % 2 ? role('success') : role('mid');
        g.fillRect(Math.cos(a) * R * 1.6 - 7, Math.sin(a) * R * 1.6 - 7, 14, 14);
      }
      g.fillStyle = role('success');
      g.strokeStyle = role('ink');
      g.lineWidth = 5;
      g.beginPath(); g.arc(0, 0, R, 0, Math.PI * 2); g.fill(); g.stroke();
      g.strokeStyle = role('on-accent');
      g.lineWidth = Math.max(8, R * 0.18);
      g.lineCap = 'round'; g.lineJoin = 'round';
      g.beginPath(); g.moveTo(-R * 0.42, 0); g.lineTo(-R * 0.1, R * 0.34); g.lineTo(R * 0.45, -R * 0.32); g.stroke();
      g.restore();
    } else {
      // Dramatic dark navy/crimson outage ending (radically distinct in notext!)
      g.fillStyle = role('night') + 'cc';
      g.fillRect(0, 0, cam.W, cam.H);
      const cx = cam.W / 2, cy = cam.H * 0.44, R = Math.min(cam.W, cam.H) * 0.16;
      g.fillStyle = role('danger');
      g.strokeStyle = role('on-accent');
      g.lineWidth = 5;
      g.beginPath(); g.arc(cx, cy, R, 0, Math.PI * 2); g.fill(); g.stroke();
      g.strokeStyle = role('on-accent');
      g.lineWidth = Math.max(8, R * 0.18);
      g.lineCap = 'round';
      g.beginPath();
      g.moveTo(cx - R * 0.42, cy - R * 0.42); g.lineTo(cx + R * 0.42, cy + R * 0.42);
      g.moveTo(cx + R * 0.42, cy - R * 0.42); g.lineTo(cx - R * 0.42, cy + R * 0.42);
      g.stroke();
    }
  }

  function drawWorld(now) {
    const S = K.S;
    // Sky / Drafting paper background
    g.fillStyle = role('sky');
    g.fillRect(0, 0, cam.W, cam.H);

    // Subtle blueprint grid
    g.strokeStyle = role('ink') + '0c';
    g.lineWidth = 1;
    const step = 40;
    for (let x = 0; x < cam.W; x += step) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, cam.H); g.stroke(); }
    for (let y = 0; y < cam.H; y += step) { g.beginPath(); g.moveTo(0, y); g.lineTo(cam.W, y); g.stroke(); }

    g.save();
    g.translate(cam.ox, cam.oy);
    g.scale(cam.s, cam.s);

    // Studio ground mat
    g.fillStyle = role('ground');
    const groundY = cam.portrait ? 485 : 470;
    roundRect(g, cam.portrait ? 10 : 80, groundY, cam.w - (cam.portrait ? 20 : 160), cam.h - groundY - (cam.portrait ? 68 : 115), 24);
    g.fill();

    // Subtle live ambient pulse on floor so `life` idle motion is clearly visible
    const waveX = (cam.w * 0.5) + Math.sin(now / 900) * (cam.w * 0.22);
    g.fillStyle = role('surface') + '55';
    g.beginPath(); g.arc(waveX, groundY + 18, cam.portrait ? 12 : 20, 0, Math.PI * 2); g.fill();

    // Instant click screen-edge flash for <16ms `feel` confirmation
    if (now - flashTime < 180) {
      g.save();
      g.globalAlpha = 0.25 * (1 - (now - flashTime) / 180);
      g.fillStyle = flashColor;
      g.fillRect(0, 0, cam.w, cam.h);
      g.restore();
    }

    drawWorkflowRail(S, now);
    drawGaugeBoard(S, now);
    drawGateAndIncidentPanel(S, now);
    drawStations(S, now);
    drawDirectorAndCopilot(S, now);
    drawEffects();

    g.restore();
    drawEnding(now);
  }

  function layout() {
    const S = K.S;
    const inc = RULES.currentIncident(S);
    const readyToShip = S.verified && RULES.allGaugesReady(S);
    const legal = K.api.legalActions();

    hotspots.innerHTML = '';
    hudActions.innerHTML = '';

    for (const a of legal) {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('data-ga-action', a.id);

      if (a.at) {
        const p = stationPos(a.at);
        const tl = toScreen(p.x - p.w * 0.45, p.y - p.h * 0.42);
        const bw = Math.max(56, p.w * 0.90 * cam.s);
        const bh = Math.max(52, p.h * 0.84 * cam.s);
        const st = RULES.STATIONS.find((x) => x.id === a.at);
        const isAlert = S.incidentActive && inc.fixStations.includes(a.at);
        const isReady = (readyToShip && a.at === 'hub') || (!S.verified && RULES.allGaugesReady(S) && a.at === 'cli');

        b.className = 'hotspot' + (isAlert ? ' alert' : '') + (isReady ? ' ready' : '');
        if (a.id === 'run-cli' && S.turn === 0) b.setAttribute('data-ga-prompt', 'run-cli');
        else if (S.turn === 1 && a.id === 'run-agent-api') b.setAttribute('data-ga-prompt', 'run-agent-api');
        b.style.left = `${tl.x}px`;
        b.style.top = `${tl.y}px`;
        b.style.width = `${bw}px`;
        b.style.height = `${bh}px`;

        const mark = document.createElement('span');
        mark.className = 'mark';
        mark.setAttribute('aria-hidden', 'true');
        mark.textContent = String(st.layer);

        const tag = document.createElement('span');
        tag.className = 'tag ga-tooltip';
        tag.textContent = t(`station.${a.at}`);

        b.append(mark, tag);
        hotspots.appendChild(b);
      } else {
        b.className = 'ga-button';
        b.textContent = t('action.endSprint');
        hudActions.appendChild(b);
      }
    }

    // Utility controls (non-game-action UI controls so ga verify only clicks game actions)
    const status = K.api.status();
    if (status !== 'playing') {
      const retry = document.createElement('button');
      retry.type = 'button';
      retry.className = 'ga-button';
      retry.setAttribute('data-ga-restart', '');
      retry.setAttribute('data-ga-ui', 'restart');
      retry.textContent = t('action.retry');
      hudActions.replaceChildren(retry);
    }

    // AI Demo toggle + Lang toggle + optional Codex button
    if (status === 'playing') {
      const aiBtn = document.createElement('button');
      aiBtn.type = 'button';
      aiBtn.className = 'ga-button';
      aiBtn.setAttribute('data-ui-ai', '');
      aiBtn.textContent = aiTimer ? t('action.autoStop') : t('action.autoPlay');
      hudActions.appendChild(aiBtn);
    }

    const langBtn = document.createElement('button');
    langBtn.type = 'button';
    langBtn.className = 'ga-button';
    langBtn.setAttribute('data-ui-lang', '');
    langBtn.textContent = t.lang === 'ko' ? 'EN' : 'KO';
    hudActions.appendChild(langBtn);

    if (EMBED) {
      const codexBtn = document.createElement('button');
      codexBtn.type = 'button';
      codexBtn.className = 'ga-button';
      codexBtn.setAttribute('data-ui-codex', '');
      codexBtn.textContent = t('action.codex');
      hudActions.appendChild(codexBtn);
    }

    // Director speech bubble (placed cleanly in the open studio corridor, never covering boards)
    const dp = directorPos();
    const scr = toScreen(dp.x, cam.portrait ? 386 : 405);
    const bubble = document.createElement('div');
    bubble.className = 'bubble ga-dialogue';
    bubble.setAttribute('data-ga-feedback', '');
    if (S.turn === 0) bubble.setAttribute('data-ga-goal', '');
    if (S.lastAction) bubble.setAttribute('data-ga-confirmed', S.lastAction);
    bubble.textContent = t(S.director.line);
    bubble.style.top = `${Math.max(58, scr.y)}px`;
    bubbles.replaceChildren(bubble);
    const inset = bubble.offsetWidth / 2 + 8;
    bubble.style.left = `${Math.max(inset, Math.min(scr.x, cam.W - inset))}px`;

    // Top HUD text (concise to stay well under 80 words!)
    const baseText = t('hud.summary', {
      sprint: Math.min(S.sprint, S.maxSprints),
      maxSprints: S.maxSprints,
      shipped: S.shipped,
      targetShips: S.targetShips,
      budget: S.budget,
      score: S.score,
    });
    const suffix = status !== 'playing'
      ? ` · ${t(`ending.${status}`)}`
      : ` · ${S.verified ? t('hud.verified') : t('hud.unverified')}`;
    hud.textContent = baseText + suffix;
  }

  function triggerCeremony(text) {
    if (FAST) return;
    ceremony.textContent = text;
    ceremony.classList.remove('go');
    void ceremony.offsetWidth;
    ceremony.classList.add('go');
  }

  // Built-in informed policy mirror for live AI Demo button
  const INCIDENT_FIX = {
    'input-lag': ['kits', 'cli'],
    'notext-trap': ['skills', 'kits'],
    'dominance-exploit': ['agent-api', 'cli'],
    'rule-drift': ['skills', 'cli'],
    'rl-overfit': ['agent-api'],
    'pack-bloat': ['cli', 'hub'],
  };
  function chooseInformedAction() {
    const o = RULES.env.observe(K.S);
    const legal = K.api.legalActions();
    const can = (id) => legal.some((a) => a.id === id);
    const ready = o.feel >= o.gateMin && o.clarity >= o.gateMin && o.fidelity >= o.gateMin && o.agent >= o.gateMin;
    if (o.verified && ready && can('run-hub')) return 'run-hub';
    if (!o.verified && ready && can('run-cli')) return 'run-cli';
    if (o.incidentActive && o.actionsLeft > 0) {
      const fixes = INCIDENT_FIX[o.incident] || [];
      const nr = fixes.find((s) => s !== o.lastStation && can(`run-${s}`) && (s !== 'hub' || (o.verified && ready)));
      if (nr) return `run-${nr}`;
      const any = fixes.find((s) => can(`run-${s}`) && (s !== 'hub' || (o.verified && ready)));
      if (any) return `run-${any}`;
    }
    if (o.actionsLeft > 0 && o.budget >= 2) {
      const deficits = [
        { val: o.agent, st: 'agent-api' },
        { val: o.feel, st: 'kits' },
        { val: o.fidelity, st: 'skills' },
        { val: o.clarity, st: 'skills' },
      ].sort((a, b) => a.val - b.val);
      if (!o.copilot && o.agent >= 48 && o.lastStation !== 'agent-api' && can('run-agent-api')) return 'run-agent-api';
      for (const d of deficits) if (d.st !== o.lastStation && can(`run-${d.st}`)) return `run-${d.st}`;
      if (o.lastStation !== 'cli' && can('run-cli')) return 'run-cli';
      for (const d of deficits) if (can(`run-${d.st}`)) return `run-${d.st}`;
    }
    return 'end-sprint';
  }

  function stopAi() {
    if (aiTimer) { clearInterval(aiTimer); aiTimer = null; }
  }

  function toggleAi() {
    if (aiTimer) { stopAi(); layout(); return; }
    aiTimer = setInterval(() => {
      if (K.api.status() !== 'playing') { stopAi(); layout(); return; }
      K.api.step(chooseInformedAction());
    }, 620);
    layout();
  }

  document.body.addEventListener('click', async (e) => {
    const restartEl = e.target.closest('[data-ga-restart]');
    if (restartEl) {
      stopAi();
      K.api.reset(Number(params.get('seed')) || 1);
      drawWorld(performance.now());
      return;
    }
    if (e.target.closest('[data-ui-ai]')) {
      toggleAi();
      return;
    }
    if (e.target.closest('[data-ui-lang]')) {
      const next = t.lang === 'ko' ? 'en' : 'ko';
      t = await window.GAI18nLoad(next);
      document.documentElement.lang = next;
      layout();
      drawWorld(performance.now());
      return;
    }
    if (e.target.closest('[data-ui-codex]')) {
      window.parent?.postMessage({ type: 'fb-open-codex', layer: K.S.lastStation || 'architecture' }, '*');
      return;
    }
    const actEl = e.target.closest('[data-ga-action]');
    if (actEl) {
      const id = actEl.getAttribute('data-ga-action');
      actEl.classList.add('flash');
      K.api.step(id);
      drawWorld(performance.now()); // synchronous immediate pixel feedback (<16ms!)
    }
  });

  // Keyboard shortcuts: 1-5 layers, Space next sprint, R restart, A AI demo
  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const map = { '1': 'run-skills', '2': 'run-kits', '3': 'run-agent-api', '4': 'run-cli', '5': 'run-hub' };
    if (map[e.key]) { K.api.step(map[e.key]); drawWorld(performance.now()); }
    else if (e.key === ' ' || e.key === 'Enter') {
      if (K.api.status() === 'playing') { e.preventDefault(); K.api.step('end-sprint'); drawWorld(performance.now()); }
    } else if (e.key === 'r' || e.key === 'R') {
      stopAi(); K.api.reset(Number(params.get('seed')) || 1); drawWorld(performance.now());
    } else if (e.key === 'a' || e.key === 'A') {
      if (K.api.status() === 'playing') toggleAi();
    }
  });

  K.on((ev, act) => {
    if (ev === 'reset' || ev === 'restore') {
      stopAi();
      shown.clear();
    }
    if (ev === 'step') {
      flashTime = performance.now();
      activeFlashStation = act?.at || null;
      const targetPos = act?.at ? stationPos(act.at) : directorPos();
      flashColor = role('mid');
      for (const e of K.S.events || []) {
        if (e.kind === 'incident-fixed') {
          flashColor = role('success');
          spawnBurst(targetPos.x, targetPos.y, role('success'), 18);
          triggerCeremony(t('ceremony.match'));
          playTone(660, 0.14);
        } else if (e.kind === 'verified') {
          flashColor = role('success');
          spawnBurst(targetPos.x, targetPos.y, role('accent'), 16);
          triggerCeremony(t('ceremony.verified'));
          playTone(740, 0.15);
        } else if (e.kind === 'ship-success') {
          flashColor = role('success');
          spawnBurst(targetPos.x, targetPos.y, role('success'), 28);
          triggerCeremony(t('ceremony.shipped'));
          playTone(880, 0.22);
        } else if (e.kind === 'ship-reject') {
          flashColor = role('danger');
          spawnBurst(targetPos.x, targetPos.y, role('danger'), 16);
          triggerCeremony(t('ceremony.rejected'));
          playTone(210, 0.2, 'sawtooth');
        } else if (e.kind === 'copilot-online') {
          spawnBurst(targetPos.x, targetPos.y, role('mid'), 20);
          triggerCeremony(t('ceremony.copilot'));
          playTone(784, 0.16);
        } else if (e.kind === 'station-act') {
          spawnBurst(targetPos.x, targetPos.y, role('mid'), 8);
          playTone(480, 0.08);
        } else if (e.kind === 'new-sprint') {
          spawnBurst(directorPos().x, directorPos().y, role('accent'), 10);
          playTone(520, 0.09);
        }
      }
      if (EMBED) {
        window.parent?.postMessage({
          type: 'fb-game-state',
          sprint: K.S.sprint,
          shipped: K.S.shipped,
          score: K.S.score,
          status: K.api.status(),
          lastStation: K.S.lastStation,
          verified: K.S.verified,
          workflowStep: RULES.workflowStep(K.S),
          gatesPassed: RULES.gatesPassedCount(K.S),
        }, '*');
      }
    }
    layout();
    drawWorld(performance.now());
  });

  function frame(now) {
    drawWorld(now);
    requestAnimationFrame(frame);
  }
  addEventListener('resize', () => { resize(); layout(); drawWorld(performance.now()); });
  resize();
  K.api.reset(Number(params.get('seed')) || 1);
  window.__GA__ = K.api;
  layout();
  drawWorld(performance.now());
  requestAnimationFrame(frame);
})();
