// Pure deterministic simulation rules for "하네스 출하 작전 · Harness Dispatch".
// Shared identically between browser play (window.__GA__) and headless RL/arena (ga env / ga verify).
// No DOM, no Math.random, no Date — only state S and the seeded tools passed by GAKernel.
(() => {
  const STATIONS = [
    { id: 'skills',    layer: 1, x: 260,  y: 590, cost: 2, primary: 'fidelity', secondary: 'clarity',  fixes: ['rule-drift', 'notext-trap'] },
    { id: 'kits',      layer: 2, x: 530,  y: 660, cost: 2, primary: 'feel',     secondary: 'clarity',  fixes: ['input-lag', 'notext-trap'] },
    { id: 'agent-api', layer: 3, x: 800,  y: 685, cost: 2, primary: 'agent',    secondary: 'fidelity', fixes: ['dominance-exploit', 'rl-overfit'] },
    { id: 'cli',       layer: 4, x: 1070, y: 660, cost: 2, primary: 'verify',   secondary: 'feel',     fixes: ['input-lag', 'rule-drift'] },
    { id: 'hub',       layer: 5, x: 1340, y: 590, cost: 2, primary: 'ship',     secondary: 'score',    fixes: ['pack-bloat'] },
  ];

  const INCIDENTS = [
    { id: 'input-lag',         drainKey: 'feel',     drain: 14, fixStations: ['kits', 'cli'] },
    { id: 'notext-trap',       drainKey: 'clarity',  drain: 14, fixStations: ['skills', 'kits'] },
    { id: 'dominance-exploit', drainKey: 'fidelity', drain: 14, fixStations: ['agent-api', 'cli'] },
    { id: 'rule-drift',        drainKey: 'fidelity', drain: 15, fixStations: ['skills', 'cli'] },
    { id: 'rl-overfit',        drainKey: 'agent',    drain: 14, fixStations: ['agent-api'] },
    { id: 'pack-bloat',        drainKey: 'feel',     drain: 12, fixStations: ['hub', 'cli'] },
  ];

  const DIFF_CONFIG = {
    1: { maxSprints: 8,  budget: 26, targetShips: 1, gateMin: 46, startGauge: 44 },
    2: { maxSprints: 8,  budget: 22, targetShips: 2, gateMin: 60, startGauge: 38 },
    3: { maxSprints: 9,  budget: 23, targetShips: 3, gateMin: 65, startGauge: 35 },
  };

  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

  function pickIncidentQueue(t, count) {
    const queue = [];
    for (let i = 0; i < count; i++) {
      // Ensure every incident family can appear; avoid back-to-back duplicates
      let idx = t.int(0, INCIDENTS.length - 1);
      if (i > 0 && INCIDENTS[idx].id === queue[i - 1]) {
        idx = (idx + 1 + t.int(0, INCIDENTS.length - 2)) % INCIDENTS.length;
      }
      queue.push(INCIDENTS[idx].id);
    }
    return queue;
  }

  function currentIncident(S) {
    const id = S.incidentQueue[Math.min(S.sprint - 1, S.incidentQueue.length - 1)] || 'input-lag';
    return INCIDENTS.find((x) => x.id === id) || INCIDENTS[0];
  }

  function gatesPassedCount(S) {
    let n = 0;
    if (S.gauges.feel >= S.gateMin) n++;
    if (S.gauges.clarity >= S.gateMin) n++;
    if (S.gauges.clarity >= S.gateMin - 5 && !S.incidentActive) n++;
    if (S.dominancePenaltyCount < 2 && S.gauges.fidelity >= S.gateMin - 5) n++;
    if (S.gauges.fidelity >= S.gateMin) n++;
    if (S.gauges.agent >= S.gateMin) n++;
    return n;
  }

  function allGaugesReady(S) {
    return S.gauges.feel >= S.gateMin &&
      S.gauges.clarity >= S.gateMin &&
      S.gauges.fidelity >= S.gateMin &&
      S.gauges.agent >= S.gateMin;
  }

  function workflowStep(S) {
    if (S.shipped >= S.targetShips) return 9;
    let step = 1;
    if (S.usedStations.skills) step = Math.max(step, 2);
    if (S.usedStations.kits) step = Math.max(step, 3);
    if (S.gauges.feel >= 50 && S.gauges.clarity >= 50) step = Math.max(step, 4);
    if (S.usedStations['agent-api']) step = Math.max(step, 5);
    if (S.shipped >= 1) step = Math.max(step, 6);
    if (S.verified) step = Math.max(step, 7);
    if (S.verified && allGaugesReady(S)) step = Math.max(step, 8);
    return step;
  }

  function stationObj(id) { return STATIONS.find((s) => s.id === id); }

  window.GAME_RULES = {
    STATIONS,
    INCIDENTS,
    init(seed, t) {
      const cfg = DIFF_CONFIG[2];
      const queue = pickIncidentQueue(t, 12);
      return {
        sprint: 1,
        maxSprints: cfg.maxSprints,
        budget: cfg.budget,
        maxBudget: cfg.budget,
        gateMin: cfg.gateMin,
        targetShips: cfg.targetShips,
        shipped: 0,
        verified: false,
        actionsThisSprint: 0,
        maxActionsPerSprint: 2,
        lastStation: null,
        dominancePenaltyCount: 0,
        copilotActive: false,
        combo: 0,
        score: 0,
        incidentQueue: queue,
        incidentActive: true,
        incidentResolvedCount: 0,
        usedStations: { skills: false, kits: false, 'agent-api': false, cli: false, hub: false },
        rulesTriggered: { K1: false, K2: false, K3: false, K4: false, K5: false },
        gauges: {
          feel: cfg.startGauge + t.int(0, 6),
          clarity: cfg.startGauge + t.int(0, 6),
          fidelity: cfg.startGauge + t.int(0, 6),
          agent: cfg.startGauge - 2 + t.int(0, 6),
        },
        director: { id: 'director', x: 800, y: 410, line: 'director.start', mood: 'ready' },
        events: [],
        lastAction: null,
        difficulty: 2,
        pressure: 10,
      };
    },

    phase(S) {
      if (S.shipped >= S.targetShips) return 'shipped';
      if (S.verified && allGaugesReady(S)) return 'ready-to-ship';
      if (S.sprint >= S.maxSprints - 1) return 'final-sprint';
      return S.incidentActive ? 'triage' : 'build';
    },

    actions(S) {
      const list = [];
      const canAct = S.actionsThisSprint < S.maxActionsPerSprint && S.budget >= 2;
      if (canAct) {
        // Progressive onboarding on Turn 0: expose <= 4 choices (incident fixers + cli + end-sprint)
        if (S.turn === 0) {
          const inc = currentIncident(S);
          const openingIds = new Set([...inc.fixStations, 'cli', 'skills']);
          const chosen = STATIONS.filter((st) => openingIds.has(st.id)).slice(0, 3);
          for (const st of chosen) {
            list.push({ id: `run-${st.id}`, at: st.id, family: st.id });
          }
        } else {
          for (const st of STATIONS) {
            list.push({ id: `run-${st.id}`, at: st.id, family: st.id });
          }
        }
      }
      list.push({ id: 'end-sprint', idle: true, family: 'sprint' });
      return list;
    },

    tags(S, a) {
      const out = [];
      const inc = currentIncident(S);
      if (a.at) {
        out.push(`layer-${a.at}`);
        // K1: Match active incident with its fixing layer
        if (S.incidentActive) {
          out.push(inc.fixStations.includes(a.at) ? 'K1:follow' : 'K1:violate');
        }
        // K2: Verify with CLI before shipping on GameHub
        if (a.at === 'hub') {
          out.push(S.verified && allGaugesReady(S) ? 'K2:follow' : 'K2:violate');
        } else if (a.at === 'cli' && !S.verified && allGaugesReady(S)) {
          out.push('K2:follow');
        }
        // K3: Anti-dominance (avoid repeating same station back-to-back)
        if (S.lastStation) {
          out.push(S.lastStation === a.at ? 'K3:violate' : 'K3:follow');
        }
        // K4: Bring RL Agent Co-Pilot online (and avoid neglecting agent gauge below gateMin)
        if (a.at === 'agent-api' && !S.copilotActive) {
          out.push('K4:follow');
        } else if (!S.copilotActive && S.gauges.agent < S.gateMin && a.at !== 'agent-api') {
          out.push('K4:violate');
        }
      } else {
        out.push('advance-sprint');
        if (S.incidentActive && S.actionsThisSprint < S.maxActionsPerSprint && S.budget >= 2) {
          out.push('K1:violate');
        }
      }
      return out;
    },

    apply(S, a, t) {
      S.events = [];
      S.lastAction = a.id;
      const inc = currentIncident(S);

      if (a.at) {
        const st = stationObj(a.at);
        S.budget = Math.max(0, S.budget - st.cost);
        S.actionsThisSprint += 1;
        S.usedStations[st.id] = true;

        // K3: Anti-Dominance diminishing return when spamming same station consecutively
        const repeated = S.lastStation === st.id;
        const mult = repeated ? 0.6 : 1.0;
        if (repeated) {
          S.dominancePenaltyCount += 1;
          S.rulesTriggered.K3 = true;
          S.events.push({ kind: 'dominance-warn', at: st.id });
        }

        // K1: Incident match check (2x repair + budget refund + combo)
        const matched = S.incidentActive && inc.fixStations.includes(st.id);
        if (matched) {
          S.incidentActive = false;
          S.incidentResolvedCount += 1;
          S.combo += 1;
          S.budget = Math.min(S.maxBudget, S.budget + 2);
          S.score += 12 + S.combo * 3;
          S.gauges[inc.drainKey] = clamp(S.gauges[inc.drainKey] + Math.round(18 * mult), 0, 100);
          S.rulesTriggered.K1 = true;
          S.events.push({ kind: 'incident-fixed', at: st.id, incident: inc.id });
        }

        // Station-specific Layer effects
        if (st.id === 'skills') {
          S.gauges.fidelity = clamp(S.gauges.fidelity + Math.round(18 * mult), 0, 100);
          S.gauges.clarity = clamp(S.gauges.clarity + Math.round(14 * mult), 0, 100);
          S.score += 6;
          S.director.line = matched ? 'director.matchSkills' : (repeated ? 'director.dominanceWarn' : 'director.skills');
          S.director.mood = matched ? 'joy' : (repeated ? 'warn' : 'work');
        } else if (st.id === 'kits') {
          S.gauges.feel = clamp(S.gauges.feel + Math.round(20 * mult), 0, 100);
          S.gauges.clarity = clamp(S.gauges.clarity + Math.round(13 * mult), 0, 100);
          S.score += 6;
          S.director.line = matched ? 'director.matchKits' : (repeated ? 'director.dominanceWarn' : 'director.kits');
          S.director.mood = matched ? 'joy' : (repeated ? 'warn' : 'work');
        } else if (st.id === 'agent-api') {
          S.gauges.agent = clamp(S.gauges.agent + Math.round(22 * mult), 0, 100);
          S.gauges.fidelity = clamp(S.gauges.fidelity + Math.round(10 * mult), 0, 100);
          S.score += 7;
          if (S.gauges.agent >= 65 && !S.copilotActive) {
            S.copilotActive = true;
            S.rulesTriggered.K4 = true;
            S.events.push({ kind: 'copilot-online', at: st.id });
          }
          S.director.line = matched ? 'director.matchAgent' : (S.copilotActive ? 'director.copilotOn' : 'director.agent');
          S.director.mood = matched || S.copilotActive ? 'joy' : 'work';
        } else if (st.id === 'cli') {
          // ga verify: locks verification seal + boosts lowest non-agent browser/rule gauge
          const keys = ['feel', 'clarity', 'fidelity'];
          let lowest = keys[0];
          for (const k of keys) if (S.gauges[k] < S.gauges[lowest]) lowest = k;
          S.gauges[lowest] = clamp(S.gauges[lowest] + Math.round(16 * mult), 0, 100);
          S.gauges.feel = clamp(S.gauges.feel + Math.round(8 * mult), 0, 100);
          S.verified = true;
          S.score += 9;
          S.events.push({ kind: 'verified', at: st.id });
          S.director.line = matched ? 'director.matchCli' : 'director.cliVerified';
          S.director.mood = 'joy';
        } else if (st.id === 'hub') {
          // K2: Verify-before-ship gate (ga verify + all gauges >= gateMin required)
          if (S.verified && allGaugesReady(S)) {
            S.shipped += 1;
            S.verified = false; // next milestone requires fresh verification
            S.budget = Math.min(S.maxBudget, S.budget + 4);
            S.score += 35 + S.budget;
            S.rulesTriggered.K2 = true;
            S.events.push({ kind: 'ship-success', at: st.id, shipped: S.shipped });
            S.director.line = S.shipped >= S.targetShips ? 'director.victory' : 'director.shipSuccess';
            S.director.mood = 'joy';
            // Mild regression challenge for the next release slice
            if (S.shipped < S.targetShips) {
              S.gauges.feel = clamp(S.gauges.feel - 8, 25, 100);
              S.gauges.clarity = clamp(S.gauges.clarity - 8, 25, 100);
              S.gauges.fidelity = clamp(S.gauges.fidelity - 8, 25, 100);
              S.gauges.agent = clamp(S.gauges.agent - 6, 25, 100);
            }
          } else {
            // Rejected by CI Gate!
            S.combo = 0;
            S.score = Math.max(0, S.score - 5);
            S.rulesTriggered.K2 = true;
            S.events.push({ kind: 'ship-reject', at: st.id });
            S.director.line = !S.verified ? 'director.rejectUnverified' : 'director.rejectLowGauge';
            S.director.mood = 'alert';
          }
        }

        S.lastStation = st.id;
        S.events.push({ kind: 'station-act', at: st.id, matched, repeated });
      } else {
        // End Sprint (idle action): evaluate unresolved incident decay + copilot synergy + next sprint
        if (S.incidentActive) {
          S.gauges[inc.drainKey] = clamp(S.gauges[inc.drainKey] - inc.drain, 0, 100);
          S.combo = 0;
          S.verified = false;
          S.rulesTriggered.K5 = true;
          S.events.push({ kind: 'incident-drain', key: inc.drainKey, amount: inc.drain });
        }
        // K4: Agent Co-Pilot passive synergy
        if (S.copilotActive) {
          S.gauges.fidelity = clamp(S.gauges.fidelity + 6, 0, 100);
          S.gauges.agent = clamp(S.gauges.agent + 4, 0, 100);
          S.rulesTriggered.K4 = true;
          S.events.push({ kind: 'copilot-assist' });
        }
        // Natural slight drift so stalling forever cannot win
        S.gauges.feel = clamp(S.gauges.feel - 3, 0, 100);
        S.gauges.clarity = clamp(S.gauges.clarity - 3, 0, 100);

        S.sprint += 1;
        S.pressure = S.sprint * 12 + S.shipped * 8;
        S.actionsThisSprint = 0;
        S.lastStation = null;
        if (S.sprint <= S.maxSprints) {
          S.budget = Math.min(S.maxBudget, S.budget + 2);
          S.incidentActive = true;
          S.director.line = 'director.newSprint';
          S.director.mood = 'ready';
        }
        S.events.push({ kind: 'new-sprint', sprint: S.sprint });
      }
    },

    status(S) {
      if (S.shipped >= S.targetShips) return 'won';
      if (S.sprint > S.maxSprints) return 'lost';
      if (S.budget < 2 && S.sprint >= S.maxSprints) return 'lost';
      return 'playing';
    },

    progress(S) {
      const shipFrac = (S.shipped / S.targetShips) * 0.7;
      const gaugeAvg = (S.gauges.feel + S.gauges.clarity + S.gauges.fidelity + S.gauges.agent) / (4 * S.gateMin);
      return clamp(shipFrac + Math.min(1, gaugeAvg) * 0.22 + (S.verified ? 0.08 : 0), 0, 1);
    },

    workflowStep,
    gatesPassedCount,
    allGaugesReady,
    currentIncident,

    env: {
      observe(S) {
        const inc = currentIncident(S);
        return {
          sprint: Math.min(S.sprint, S.maxSprints),
          maxSprints: S.maxSprints,
          budget: S.budget,
          shipped: S.shipped,
          targetShips: S.targetShips,
          verified: S.verified ? 1 : 0,
          actionsLeft: Math.max(0, S.maxActionsPerSprint - S.actionsThisSprint),
          incidentActive: S.incidentActive ? 1 : 0,
          incident: inc.id,
          lastStation: S.lastStation || 'none',
          copilot: S.copilotActive ? 1 : 0,
          gateMin: S.gateMin,
          feel: S.gauges.feel,
          clarity: S.gauges.clarity,
          fidelity: S.gauges.fidelity,
          agent: S.gauges.agent,
        };
      },
      task({ difficulty }) {
        const d = DIFF_CONFIG[difficulty] ? difficulty : 2;
        return { difficulty: d, ...DIFF_CONFIG[d] };
      },
      setup(S, { spec }) {
        S.difficulty = spec.difficulty;
        S.maxSprints = spec.maxSprints;
        S.budget = spec.budget;
        S.maxBudget = spec.budget;
        S.targetShips = spec.targetShips;
        S.gateMin = spec.gateMin;
        const delta = spec.startGauge - DIFF_CONFIG[2].startGauge;
        S.gauges.feel = clamp(S.gauges.feel + delta, 15, 95);
        S.gauges.clarity = clamp(S.gauges.clarity + delta, 15, 95);
        S.gauges.fidelity = clamp(S.gauges.fidelity + delta, 15, 95);
        S.gauges.agent = clamp(S.gauges.agent + delta, 15, 95);
      },
      verify(S) {
        const outcome = window.GAME_RULES.status(S);
        return {
          success: outcome === 'won',
          outcome,
          score: S.score + (outcome === 'won' ? S.budget * 5 : 0),
          shipped: S.shipped,
          resolved: S.incidentResolvedCount,
        };
      },
      counterfactual(S) {
        const variants = [
          { ...S, seed: (S.seed ^ 1) >>> 0 },
          { ...S, _rng: (S._rng ^ 1) >>> 0 },
        ];
        if (S.sprint < S.maxSprints) {
          const flippedQueue = S.incidentQueue.map((id, idx) => {
            if (idx < S.sprint) return id;
            const pos = INCIDENTS.findIndex((x) => x.id === id);
            return INCIDENTS[(pos + 2) % INCIDENTS.length].id;
          });
          variants.push({ ...S, incidentQueue: flippedQueue });
        }
        return variants;
      },
    },
  };
})();
