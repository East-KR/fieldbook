// 전체 글 질문(scope "site")에서 근거로 줄 글을 고른다. functions/api/ask.js와 tools/test_pick.mjs가 같이 쓴다.
// onRequest를 내보내지 않으니 Pages Functions의 경로가 되지 않는다. 의존성 없는 순수 함수만 둔다.
//
// 고르는 방법
// 1) 이름: 질문에서 구분 기호(공백·하이픈·점·밑줄 등)를 지운 뒤 글의 이름(찾기 버튼 이름, slug, 제목 앞부분)을 찾는다.
//    "json-render랑", "pen dev", "pendev", "pen.dev는"이 모두 같은 글에 닿는다. 영문 이름은 앞뒤가 낱말 경계여야 한다(rea ≠ react).
// 2) 낱말: 영문과 한글이 붙은 낱말은 나눠 쓰고, 한글 조사와 "~해줘" 같은 끝을 떼고, 묻는 말(뭐야, 알려줘, 비슷한 …)은 뺀다.
//    제목·이름·slug 4점, 태그 3점, 요약 1점. 짧은 영문(ui, ai, rea)은 낱말 경계에서만 센다.
// 3) 날짜: "12월 6일", "2026-12-06"이 있으면 그 날짜 글만, "최근·최신·새로·이번 주 + 글" 같은 말이 있으면 최신 글만 후보로 두고
//    주제어 점수, 그다음 날짜순으로 고른다. 이때 후보 목록(pool)도 함께 돌려준다(ask.js가 날짜와 제목을 근거로 넣는다).
// 4) 앞선 질문(history)도 보되 지금 질문을 두 배로 친다. 날짜·최근 판단은 지금 질문으로만 한다.

const norm = (s) => String(s ?? "").toLowerCase().replace(/[^0-9a-z가-힣]+/g, "");
const isHangul = (c) => c >= "가" && c <= "힣";
const cls = (c) => (isHangul(c) ? "h" : "a");

// 한글 낱말 끝에서 떼는 조사와 말끝. 짧은 낱말을 망가뜨리지 않게 세 글자 이상일 때만 뗀다(두 번까지).
const SUFFIX = /(해주세요|하려면|에서는|으로는|이라는|이랑|이나|이야|한테|에게|처럼|보다|까지|부터|께서|라는|해줘|해요|하고|에서|으로|에는|랑|나|야|은|는|이|가|을|를|의|에|로|와|과|도|만|요|죠)$/;
// 묻는 말과 일반어. 주제가 아니라서 점수에 넣지 않는다.
const STOP = new Set(
  ("글 글들 관련 관련된 있어 있어요 있나 있나요 있을까 있는 없어 뭐 뭐야 뭐가 뭔가 무엇 무슨 어떤 어떻게 어때 어떤가 어떨까 " +
    "알려 알려줘 알려주세요 주세요 줘 해줘 설명 설명해 요약 정리 비교 추천 소개 자세히 좀 그냥 비슷 비슷한 비슷해 같은 다른 " +
    "도구 툴 차이 차이가 차이점 중에 중 하나 것 거 그거 이거 수 있는지 하는 하면 할까 해 해봤어 써봤어 써 본 쓴 쓰는 " +
    "블로그 fieldbook 올라온 올라왔어 올라와 올린 나온 나왔어 새로 최근 최근에 최신 요즘 이번 이번주 주에 오늘 어제 신규 새 " +
    "the and or vs what how is are about tool tools post posts").split(/\s+/)
);
// 자주 나올 한글 표기 몇 개만 영문 이름으로 바꿔 함께 찾는다(과하게 늘리지 않는다).
const ALIAS = {
  펜닷데브: "pen.dev", 펜데브: "pen.dev", 플레이라이트: "playwright", 스토리북: "storybook", 비테스트: "vitest",
  버셀: "vercel", 앤트로픽: "anthropic", 클로드: "claude", 코덱스: "codex", 리액트: "react", 마스트라: "mastra", 앵귤러: "angular",
};
const RECENT = /최근|최신|요즘|새로|새\s*글|새글|신규|이번\s*주|latest|recent|newest|new post/i;
const POSTISH = /글|포스트|post|article|올라|올린|나온|나왔|추가|업데이트|썼|쓴|발행|소개|뭐\s*있|목록/i;
const RECENT_MIN = 8; // 최신 날짜부터 거슬러 올라가며 후보가 이 수 이상이 될 때까지 모은다.
// "X랑 비슷한 도구", "X 대안", "X랑 Y 차이"처럼 견주는 질문이면 짚은 글 말고 남은 자리를 X와 가까운 글로 채운다.
const SIMILAR = /비슷|대안|대신|비교|차이|견주|말고|같은\s*(도구|거|것|글)|다른\s*(도구|거|것|글)|\bvs\b|alternative|similar/i;
const GENERIC_TAGS = new Set(["AI", "AI×FE", "FE", "문서 정리"]);

// 찾기 버튼 이름·slug·제목 앞부분에서 이름 열쇠를 만든다(구분 기호를 지운 꼴, 3자 이상).
function nameKeys(a) {
  const keys = new Set();
  const add = (s) => { const k = norm(s); if (k.length >= 3) keys.add(k); };
  const name = String(a.name || "");
  const base = name.replace(/\([^)]*\)/g, " ").trim();
  add(name);
  add(base);
  for (const m of name.matchAll(/\(([^)]*)\)/g)) if (/^[\x20-\x7e]+$/.test(m[1])) add(m[1]); // 괄호 속 영문 별칭(Addy Osmani, UI SDK)
  if (base.includes("/")) add(base.split("/").pop()); // NVIDIA/auto-ontology → auto-ontology
  add(a.slug.slice(11));
  if (a.title.includes(",")) add(a.title.split(",")[0]);
  return [...keys];
}

// 질문을 구분 기호 없는 꼴로 바꾸고, 글자마다 앞에 구분 기호가 있었는지 적어 둔다(낱말 경계 판단용).
function squash(text) {
  let q = "";
  const sep = [];
  let gap = true;
  for (const ch of String(text).toLowerCase()) {
    if (/[0-9a-z가-힣]/.test(ch)) { q += ch; sep.push(gap); gap = false; } else gap = true;
  }
  sep.push(true);
  return { q, sep };
}

function findNames(text, entries) {
  const { q, sep } = squash(text);
  const edge = (i) => i <= 0 || i >= q.length || sep[i] || cls(q[i - 1]) !== cls(q[i]);
  const hits = [];
  for (const e of entries) {
    for (const k of e.keys) {
      let i = q.indexOf(k);
      while (i >= 0) {
        const j = i + k.length;
        // 시작은 늘 낱말 경계, 끝은 영문·숫자로 끝나는 이름만 경계를 본다(한글 이름 뒤에는 조사가 붙는다).
        if (edge(i) && (isHangul(k[k.length - 1]) || edge(j))) hits.push({ a: e.a, i, j });
        i = q.indexOf(k, i + 1);
      }
    }
  }
  // 다른 글의 더 긴 이름 안에 든 짧은 이름은 버린다("rex·orca·herdr" 안의 "orca·herdr").
  return new Set(hits.filter((h) => !hits.some((o) => o.a !== h.a && o.i <= h.i && o.j >= h.j && o.j - o.i > h.j - h.i)).map((h) => h.a));
}

function terms(text) {
  const out = [];
  for (let w of String(text).toLowerCase().match(/[0-9a-z][0-9a-z.+#_-]*|[가-힣]+/g) || []) {
    if (isHangul(w[0])) {
      for (let k = 0; k < 2 && w.length > 2; k++) w = w.replace(SUFFIX, "");
      if (ALIAS[w]) out.push(ALIAS[w]);
    } else w = w.replace(/[._-]+$/, "");
    if (w.length >= 2 && !STOP.has(w)) out.push(w);
  }
  return [...new Set(out)];
}

const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
function matcher(t) {
  const tn = norm(t);
  // 짧은 영문은 앞뒤에 영문 글자가 붙지 않은 곳에서만(ui가 build·gpui에, rea가 react에 걸리지 않게. a2ui처럼 숫자 뒤는 센다).
  if (/^[0-9a-z.+#_-]+$/.test(t) && tn.length <= 3) {
    const re = new RegExp(`(^|[^a-z])${esc(t)}(?![a-z])`);
    return (f) => re.test(f.raw);
  }
  return (f) => f.raw.includes(t) || (tn.length >= 2 && f.norm.includes(tn));
}

// "2026-12-06", "12월 6일", "2026년 12월 6일" → "2026-12-06" 또는 "-12-06"(해 없이). 찾은 부분은 주제어에서 뺀다.
const ISO_DATE = /(20\d\d)-(\d\d)-(\d\d)/;
const KO_DATE = /(?:(20\d\d)\s*년\s*)?(\d{1,2})\s*월\s*(\d{1,2})\s*일/;
function parseDate(q) {
  let m = q.match(ISO_DATE);
  if (m) return { date: `${m[1]}-${m[2]}-${m[3]}`, rest: q.replace(m[0], " ") };
  m = q.match(KO_DATE);
  if (m) return { date: `${m[1] || ""}-${m[2].padStart(2, "0")}-${m[3].padStart(2, "0")}`, rest: q.replace(m[0], " ") };
  return { date: "", rest: q };
}

// articles: [{slug, title, name, tags, summary, tldr, date}]
export function makePicker(articles) {
  const field = (s) => { const raw = String(s ?? "").toLowerCase(); return { raw, norm: norm(raw) }; };
  const entries = articles.map((a) => ({
    a,
    keys: nameKeys(a),
    head: [field(a.title), field(a.name), field(a.slug.slice(11).replace(/-/g, " "))],
    tags: field((a.tags || []).join(" ")),
    body: field(`${a.summary || ""} ${a.tldr || ""}`),
  }));
  const byDate = [...articles].sort((x, y) => (y.date || "").localeCompare(x.date || ""));
  // 글마다 요약에서 이름이 나오는 다른 글(처음 쓸 때 한 번 만든다).
  let mentions = null;
  const mentionsOf = (a) => {
    if (!mentions) mentions = new Map(entries.map((e) => [e.a, findNames(`${e.a.summary} ${e.a.tldr}`, entries)]));
    return mentions.get(a);
  };
  // 짚은 글 x와 다른 글 y가 얼마나 가까운가: 서로의 요약에 이름이 나오면 4점씩, 겹치는 태그마다 3점.
  // (요약에 이름이 나와도 견준 게 아니라 써 본 도구일 수 있어서 태그보다 조금만 더 친다.)
  const near = (x, y) => {
    let s = (mentionsOf(x).has(y) ? 4 : 0) + (mentionsOf(y).has(x) ? 4 : 0);
    const tx = new Set((x.tags || []).filter((t) => !GENERIC_TAGS.has(t)));
    for (const t of y.tags || []) if (tx.has(t)) s += 3;
    return s;
  };

  // 한 덩어리 글(지금 질문 또는 앞선 질문들)의 점수표. 한글 표기 별칭(펜닷데브 → pen.dev)은 이름 찾기에도 쓴다.
  const scorer = (text) => {
    const ts = terms(text);
    const ms = ts.map(matcher);
    const named = findNames(text + " " + ts.filter((t) => /^[0-9a-z]/.test(t)).join(" "), entries);
    const score = (e) => {
      let s = named.has(e.a) ? 20 : 0;
      for (const m of ms) s += e.head.reduce((n, f) => n + (m(f) ? 4 : 0), 0) + (m(e.tags) ? 3 : 0) + (m(e.body) ? 1 : 0);
      return s;
    };
    return { score, named, topical: ts.length > 0 };
  };

  return function pick(question, { history = "", n = 4 } = {}) {
    const { date, rest } = parseDate(question);
    const now = scorer(rest), before = history ? scorer(history) : null;
    const scored = entries.map((e) => ({ a: e.a, s: now.score(e) * 2 + (before ? before.score(e) : 0), named: now.named.has(e.a) }));
    let pool = null, label = "";
    if (date) {
      pool = byDate.filter((a) => (date.startsWith("-") ? a.date.endsWith(date) : a.date === date));
      label = `${date.replace(/^-/, "")}에 올라온 글`;
    } else if (!now.named.size && RECENT.test(question) && (POSTISH.test(question) || !now.topical)) {
      const dates = [...new Set(byDate.map((a) => a.date))];
      pool = [];
      for (const d of dates) { pool.push(...byDate.filter((a) => a.date === d)); if (pool.length >= RECENT_MIN) break; }
      label = "최근 올라온 글(최신순)";
    }
    const first = scored.filter((x) => x.named).sort((x, y) => y.s - x.s).map((x) => x.a);
    if (pool) {
      const inPool = new Set(pool);
      const rank = new Map(pool.map((a, i) => [a, i]));
      // 이름을 짚은 글이 먼저, 그다음 후보 안에서 주제어 점수 → 날짜순.
      const others = scored.filter((x) => inPool.has(x.a) && !x.named).sort((x, y) => y.s - x.s || rank.get(x.a) - rank.get(y.a)).map((x) => x.a);
      return { picked: [...first, ...others].slice(0, n), pool, label };
    }
    if (first.length && first.length < n && SIMILAR.test(question)) {
      // 견주는 질문: 짚은 글 다음 자리는 그 글과 가까운 글(+ 질문 낱말 점수).
      const others = scored.filter((x) => !x.named).map((x) => ({ a: x.a, s: x.s + first.reduce((t, f) => t + near(f, x.a), 0) }));
      return { picked: [...first, ...others.filter((x) => x.s > 0).sort((x, y) => y.s - x.s).map((x) => x.a)].slice(0, n), pool: null, label: "" };
    }
    return { picked: scored.filter((x) => x.s > 0).sort((x, y) => y.s - x.s).slice(0, n).map((x) => x.a), pool: null, label: "" };
  };
}

// mcp/index.json의 articles와 site/assets/post-names.json(찾기 버튼 이름)을 묶는다.
export function buildArticles(index, names) {
  const nameOf = new Map((names || []).map((x) => [x.slug, x.name]));
  return (index.articles || []).map((a) => ({
    slug: a.slug,
    title: a.title,
    name: nameOf.get(a.slug) || a.title.split(",")[0],
    date: String(a.date || a.slug.slice(0, 10)),
    summary: String(a.summary || ""),
    tags: a.tags || [],
    tldr: (a.tldr || []).join(" "),
  }));
}
