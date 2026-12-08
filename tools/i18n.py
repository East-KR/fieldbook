#!/usr/bin/env python3
"""Fieldbook 다국어(한국어 원문 + 영어·일본어·간체 중국어) 도구.

  python3 -I tools/i18n.py status                     번역 현황(언어별로 다 된 페이지, 빠진 조각 수)
  python3 -I tools/i18n.py jobs --unit <단위>[,…] [--lang en,ja,zh]
                                                       번역할 조각을 work/i18n/jobs/<lang>/<단위>.json으로 뽑는다
                                                       (이미 번역된 조각과 사전에 있는 문구는 빼고)
  python3 -I tools/i18n.py merge <lang> <단위> <결과.json>…  번역 결과를 검사해 통과한 것만 i18n/에 넣는다.
                                                       떨어진 조각은 work/i18n/jobs/<lang>/<단위>.retry.json(이유 포함)
  python3 -I tools/i18n.py check [--lang …] [--retry] 저장된 번역 전부를 지금 원문으로 다시 검사(--retry: 떨어진 조각을 retry 파일로)
  python3 -I tools/i18n.py flag <lang> <단위> <해시> '<이유>'  읽다 어색한 번역을 다시 번역할 거리로 표시
  python3 -I tools/i18n.py build                      번역 페이지·목록·사전·언어 메뉴·hreflang을 다시 만든다
  python3 -I tools/i18n.py prune                      원문에서 사라진 조각을 번역 파일에서 지운다

단위(unit): ui(화면 글자 사전), _tags(태그·카테고리), _cards(모든 글의 제목·부제·찾기 이름),
           connect(MCP 연결 페이지), <글 이름>(예: 2026-12-04-agent-browser, 글 전체와 질문하기 첫 질문).

구조
- 원문은 한국어 HTML(site/)과 화면 글자 사전(i18n/ui/ko.json) 그대로다. 번역은 원문 조각의 해시 → 번역 글자로
  i18n/<lang>/<단위>.json에 둔다(사전은 i18n/ui/<lang>.json, 키 → 글자, "@src"에 번역할 때의 원문 해시).
  한국어 글이 조금 바뀌면 바뀐 조각만 해시가 달라져 다시 번역할 거리로 나온다.
- 번역 페이지는 이 도구가 한국어 HTML + 번역으로 만든다: /<lang>/site/<같은 파일 이름>. 그림·스크립트·스타일은
  /site/의 것을 같이 쓴다(복사하지 않음). 모든 조각이 번역된 글만 만든다(반쯤 한국어인 페이지는 만들지 않는다).
  한국어 글이 바뀌어 조각이 빠지면 예전에 만든 번역 페이지를 그대로 둔다(status에 "낡은 페이지"로 나온다).
- 번역하지 않는 것: wiki/, llms.txt, /mcp, 그림 속 글자, <pre> 코드 블록과 인라인 코드(안의 한국어 자리 이름만 번역), 명령, 링크 주소.
- 번역은 사람이나 번역 에이전트가 jobs 파일을 읽고 결과 JSON을 merge로 넣는다. 이 도구는 번역 문장을 만들지 않는다.
  merge와 check가 자리표시·숫자·주소·인라인 코드·남은 한국어·언어·길이·용어집(i18n/glossary.json)을 검사한다.
"""
import hashlib
import html as H
import json
import pathlib
import re
import subprocess
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from i18n_html import (HANGUL, Renderer, code_spans, esc_attr, esc_text, parse,  # noqa: E402
                       ph_tree, seg_hash, serialize, strip_ph)
import seo  # noqa: E402  (메타 설명·OG·JSON-LD·sitemap.xml, 2026-12-08)
import assets  # noqa: E402  (글꼴 머리·흐린 글자색·<main>·CSS·JS 버전 이름·연결 페이지 숫자, 2026-12-08 2차)

ROOT = TOOLS.parent
SITE = ROOT / "site"
I18N = ROOT / "i18n"
JOBS = ROOT / "work" / "i18n" / "jobs"
ASSETS_I18N = SITE / "assets" / "i18n"
LANGS = ("en", "ja", "zh")
ALL = ("ko",) + LANGS
HTML_LANG = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hans"}
NATIVE = {"ko": "한국어", "en": "English", "ja": "日本語", "zh": "简体中文"}
ORIGIN = "https://fieldbook-wiki.pages.dev"
POST = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$")
# 사전 문구 중 글 본문 조각과 글자가 같으면 사전 번역을 쓰는 것(117편에 되풀이되는 문구와 글 틀)
MATCH_PREFIX = ("common.", "view.", "toc.", "post.", "ui.close", "nav.")
CJK_STACK = {
    "ja": '"Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic UI","Yu Gothic","Meiryo","Noto Sans CJK JP","Noto Sans JP",system-ui,sans-serif',
    "zh": '"PingFang SC","Hiragino Sans GB","Microsoft YaHei UI","Microsoft YaHei","Noto Sans CJK SC","Noto Sans SC","Source Han Sans SC",system-ui,sans-serif',
}
FONT_STACKS = ('"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif', '"Pretendard",system-ui,sans-serif')
# 한국어·영어 페이지의 글꼴 머리는 assets.font_head()(Pretendard 동적 부분 집합). 일본어·중국어는 fonts()가 시스템 글꼴로 바꾼다
# 검색엔진·AI 크롤러는 옮기지 않는다(서버 functions/_middleware.js와 같은 뜻, 브라우저 쪽은 짧게)
BOOT = ('(function(){var d=document,h=d.documentElement,L=(h.lang||"ko").slice(0,2),K="fb-lang",s=null,l=location,q=l.search,'
        'a=/[?&]fb-auto=1(?:&|$)/.test(q);try{s=localStorage.getItem(K)}catch(e){}'
        'if(a){q=q.replace(/([?&])fb-auto=1(&|$)/,function(m,x,y){return y?x:""});try{history.replaceState(history.state,"",l.pathname+q+l.hash)}catch(e){}}'
        'if(s&&s!==L&&(L==="ko"||a)&&!/bot|crawl|spider|slurp|preview|lighthouse/i.test(navigator.userAgent)){'
        'var t=d.querySelector(\'link[rel="alternate"][hreflang="\'+(s==="zh"?"zh-Hans":s)+\'"]\');'
        'if(t){l.replace(new URL(t.href).pathname+q+l.hash);return}}'
        'd.addEventListener("click",function(e){var x=e.target,c=x.closest&&x.closest("[data-fb-lang]");'
        'if(c)try{localStorage.setItem(K,c.getAttribute("data-fb-lang"))}catch(y){}'
        'var o=d.querySelector("details.fb-lang[open]");if(o&&!o.contains(x))o.open=false});'
        'd.addEventListener("keydown",function(e){var o=e.key==="Escape"&&d.querySelector("details.fb-lang[open]");'
        'if(o){o.open=false;o.querySelector("summary").focus()}})})();')
GLOBE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
         '<path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9M12 3c-2.5 2.6-3.8 5.6-3.8 9s1.3 6.4 3.8 9"/></svg>')


def read_json(p, default=None):
    try:
        return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def write_json(p, data, compact=False):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    txt = json.dumps(data, ensure_ascii=False, separators=(",", ":")) if compact else json.dumps(data, ensure_ascii=False, indent=1)
    if not p.exists() or p.read_text(encoding="utf-8") != txt + "\n":
        p.write_text(txt + "\n", encoding="utf-8")
        return True
    return False


def h_text(s):
    """사전 글자의 해시(번역할 때의 원문을 기억해 바뀌면 다시 번역)."""
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]


# ── 사전과 번역 묶음 ──────────────────────────────────────────────

def ko_ui():
    return read_json(I18N / "ui" / "ko.json", {})


def load_pool(lang):
    pool = {}
    d = I18N / lang
    for f in sorted(d.glob("*.json")) if d.is_dir() else []:
        pool.update(read_json(f, {}))
    return pool


def tag_names():
    """글 태그와 카테고리 이름 전부(한국어)."""
    names = []
    for f in sorted(SITE.glob("[0-9][0-9][0-9][0-9]-*.html")):
        for t in re.findall(r'<span class="tag">(.*?)</span>', f.read_text(encoding="utf-8"), re.S):
            names.append(H.unescape(re.sub(r"<[^>]+>", "", t)).strip())
    for c in read_json(TOOLS / "categories.json", []):
        names.append(c["name"])
        names.extend(c["tags"])
    return list(dict.fromkeys(names))


def load_ui(lang, strict=False):
    """그 언어의 화면 글자 사전. 한국어 키를 기준으로, 번역이 없으면 strict가 아니면 한국어로 둔다.
    태그·카테고리 이름은 "tag.<한국어>" 키로 더한다."""
    ko = ko_ui()
    if lang == "ko":
        d = dict(ko)
        for t in tag_names():
            d["tag." + t] = t
        return d
    tl = read_json(I18N / "ui" / f"{lang}.json", {})
    d, missing = {}, []
    for k, v in ko.items():
        if k in tl:
            d[k] = tl[k]
        else:
            missing.append(k)
            d[k] = v
    if strict and missing:
        raise SystemExit(f"i18n/ui/{lang}.json에 없는 키 {len(missing)}개: {', '.join(missing[:8])}")
    pool = load_pool(lang)
    for t in tag_names():
        tr = pool.get(seg_hash(esc_text(t)))
        d["tag." + t] = H.unescape(tr) if tr else t
    return d


def matcher(lang):
    """조각 글자가 사전 문구와 같으면 그 번역을 돌려주는 함수. 템플릿("읽는 데 {n}분")도 맞춰 본다."""
    ko, tl = ko_ui(), load_ui(lang)
    exact, temps = {}, []
    for k, v in ko.items():
        if not k.startswith(MATCH_PREFIX):
            continue
        if "{" in v:
            # {n}은 숫자만 받는다("구분"의 "구"를 {n}으로 잡아 "구 min"이 되지 않게)
            rx = "^" + re.sub(r"\\\{(\w+)\\\}", lambda m: f"(?P<{m.group(1)}>" + (r"\d[\d,.]*" if m.group(1) == "n" else ".+?") + ")", re.escape(esc_text(v))) + "$"
            temps.append((re.compile(rx), k))
        else:
            exact.setdefault(esc_text(v), k)

    def match(src):
        k = exact.get(src)
        if k:
            return esc_text(tl[k]), k
        for rx, k in temps:
            m = rx.match(src)
            if m:
                return esc_text(re.sub(r"\{(\w+)\}", lambda x: m.groupdict().get(x.group(1), x.group(0)), tl[k])), k
        return None, None
    return match


# ── 페이지와 조각 ─────────────────────────────────────────────────

def skip_el(el):
    c = el.classes
    return el.tag == "nav" or "fb-viewbar" in c


def in_detail(el):
    p = el.parent
    while p is not None:
        if "fb-detail" in p.classes:
            return True
        p = p.parent
    return False


def strip_blocks(s):
    """한국어 페이지에 넣었던 다국어 덩어리(머리의 hreflang·스크립트, 메뉴의 언어 바꾸기, 사전 스크립트)를 뺀다."""
    s = re.sub(r"<!--fb-i18n-->.*?<!--/fb-i18n-->\n?", "", s, flags=re.S)
    s = re.sub(r"<!--fb-lang-->.*?<!--/fb-lang-->", "", s, flags=re.S)
    s = re.sub(r'<script src="(?:/site/)?assets/i18n/\w+\.js" defer></script>\n?', "", s)
    return s


def segments(html_text):
    """[(해시, 조각, 종류)] — 사전 문구도 포함(골라내는 건 부르는 쪽)."""
    out = []
    Renderer(lambda src, kind: out.append((seg_hash(src), src, kind)) or None, skip_el).node(parse(strip_blocks(html_text)))
    return out


def ask_questions():
    return read_json(SITE / "assets" / "ask-questions.json", {})


def post_names():
    return read_json(SITE / "assets" / "post-names.json", [])


def unit_sources(unit):
    """단위의 원문 조각 [(해시, 조각, 종류)] (중복 없이)."""
    segs = []
    if unit == "_tags":
        segs = [(seg_hash(esc_text(t)), esc_text(t), "tag") for t in tag_names() if HANGUL.search(t)]
    elif unit == "_cards":
        names = {n["slug"]: n["name"] for n in post_names()}
        for f in sorted(SITE.glob("[0-9][0-9][0-9][0-9]-*.html")):
            for h, src, kind in segments(f.read_text(encoding="utf-8")):
                if kind in ("h1",):
                    segs.append((h, src, "card-title"))
            m = re.search(r'<p class="sub">(.*?)</p>', f.read_text(encoding="utf-8"), re.S)
            if m:
                for h, src, kind in segments(f'<p class="sub">{m.group(1)}</p>'):
                    segs.append((h, src, "card-sub"))
            n = names.get(f.stem)
            if n and HANGUL.search(n):
                segs.append((seg_hash(esc_text(n)), esc_text(n), "finder-name"))
    elif unit == "connect":
        segs = segments((SITE / "connect.html").read_text(encoding="utf-8"))
    elif POST.match(unit):
        page = (SITE / f"{unit}.html").read_text(encoding="utf-8")
        segs = segments(page)
        for label in viewbar_labels(page):
            segs.append((seg_hash(label), label, "span.st"))
        for q in ask_questions().get(unit, []):
            segs.append((seg_hash(esc_text(q)), esc_text(q), "ask-question"))
    else:
        raise SystemExit(f"모르는 단위: {unit}")
    seen, out = set(), []
    for x in segs:
        if x[0] not in seen:
            seen.add(x[0])
            out.append(x)
    return out


def shared_hashes():
    """여러 단위가 같이 쓰는 조각(태그, 카드 제목·부제)은 그 단위 쪽에서만 번역한다."""
    return {h for u in ("_tags", "_cards") for h, _, _ in unit_sources(u)}


# ── 검사 ─────────────────────────────────────────────────────────

GLOSSARY = read_json(I18N / "glossary.json", {"keep": [], "terms": []})
NUM = re.compile(r"\d+(?:[.,]\d+)*")
URL = re.compile(r"https?://[^\s<>\"')\]가-힣]*[^\s<>\"')\]가-힣.,:;!?]")
KANA = re.compile(r"[぀-ヿ]")
HAN = re.compile(r"[一-鿿]")
QUOTED = re.compile(r"""'[^']*'|"[^"]*"|‘[^’]*’|“[^”]*”|「[^」]*」|『[^』]*』|（[^）]*）|\([^)]*\)""")
RATIO = {"en": (0.75, 5.5), "ja": (0.45, 3.2), "zh": (0.28, 2.3)}


# 한 자리 서수·관용구(제3자, 2차 정보, 1위, 3번째…)는 언어마다 글자로 풀어 쓰는 게 자연스러워 숫자 검사에서 뺀다.
ORDINAL_AFTER = ("차", "위", "등", "번째", "순위")
RANGE_UNIT = re.compile(r"\s*[~～\-–]\s*[\d,.]+\s*(?:만|억|천)")


def nums(s):
    out = []
    for m in NUM.finditer(s):
        nxt = s[m.end():m.end() + 1]
        if nxt in ("월", "만", "억", "천"):
            continue
        # 범위의 앞쪽 수(11~13만의 11)도 뒤 단위를 같이 받으므로 110,000처럼 풀어 쓸 수 있다
        if RANGE_UNIT.match(s, m.end()):
            continue
        g = m.group(0)
        if len(g) == 1 and (s[max(0, m.start() - 1):m.start()] == "제" or s[m.end():].startswith(ORDINAL_AFTER)):
            continue
        out.append(g.replace(",", ""))
    return out


def code_ok(v, t):
    """인라인 코드는 글자 그대로. 단, 코드 안 한국어 자리 이름(<세션>, <이름>)은 번역해도 되고, 기호 뼈대만 같으면 된다."""
    norm = lambda x: re.sub(r"\s+", " ", x).strip()
    if not HANGUL.search(v):
        return norm(t) == norm(v)
    skel = lambda x: re.sub(r"[\w\s가-힣぀-ヿ一-鿿]+", "", x)
    return skel(t) == skel(v) and not HANGUL.search(t)


def check_seg(src, t, lang, kind):
    """(오류, 경고). 오류가 있으면 그 조각은 다시 번역한다."""
    err, warn = [], []
    if not isinstance(t, str) or not t.strip():
        return ["비었음"], warn
    if kind.startswith("attr") and re.search(r"</?[xc]\d+/?>", t):
        err.append("속성 번역에 자리표시가 들어감")
    try:
        if ph_tree(src) != ph_tree(t):
            err.append("자리표시(<xN>, <cN>) 구성이나 짝이 원문과 다름")
    except ValueError as e:
        err.append(f"자리표시 오류: {e}")
    a, b = code_spans(src), code_spans(t)
    for k, v in a.items():
        if not code_ok(v, b.get(k, "")):
            err.append(f"<c{k}> 코드 내용이 바뀜" + (" (코드 안 한국어 자리 이름만 번역하고 기호는 그대로)" if HANGUL.search(v) else ""))
    ps, pt = strip_ph(src), strip_ph(t)
    tn = set(nums(pt))
    missing = [n for n in dict.fromkeys(nums(ps)) if n not in tn]
    if missing:
        err.append("숫자가 빠짐: " + ", ".join(missing[:6]))
    for u in URL.findall(ps):
        if u not in pt:
            err.append(f"주소가 바뀜: {u}")
    # 한국어가 남았나(원문에서 따옴표나 괄호로 인용한 한국어는 그대로 둬도 된다)
    quoted = " ".join(QUOTED.findall(ps))
    left = [w for w in re.findall(r"[가-힣]+", pt) if w not in quoted]
    if left:
        err.append("한국어가 남음: " + ", ".join(dict.fromkeys(left[:6])))
    # 언어가 맞나
    body = QUOTED.sub(" ", pt)
    if lang == "en" and (KANA.search(body) or HAN.search(body)):
        err.append("영어 번역에 일본어·중국어 글자가 섞임")
    if HANGUL.search(ps) and lang == "ja" and not (KANA.search(pt) or HAN.search(pt)) and len(ps) > 6:
        err.append("일본어가 아님")
    if lang == "zh" and KANA.search(body):
        err.append("중국어 번역에 가나가 섞임")
    if HANGUL.search(ps) and lang == "zh" and not HAN.search(pt) and len(ps) > 6:
        err.append("중국어가 아님")
    # 길이
    if len(ps) >= 25:
        r = len(pt) / max(1, len(ps))
        lo, hi = RATIO[lang]
        if r < lo:
            err.append(f"너무 짧음(원문의 {r:.2f}배): 빠진 내용이 있을 수 있음")
        elif r > hi:
            warn.append(f"너무 김(원문의 {r:.2f}배)")
    # 용어집: 그대로 둘 이름은 그대로, 정한 용어는 권장(경고)
    for name in GLOSSARY.get("keep", []):
        if re.search(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])", ps) and name not in pt:
            err.append(f"이름이 바뀜: {name}")
    for term in GLOSSARY.get("terms", []):
        if term["ko"] in ps and term.get(lang) and term[lang].lower() not in pt.lower():
            warn.append(f"용어: {term['ko']} → {term[lang]}")
    return err, warn


def check_ui(ko, t, lang):
    err = []
    if not isinstance(t, str) or (ko.strip() and not t.strip()):
        return ["비었음"]
    if sorted(re.findall(r"\{\w+\}", ko)) != sorted(re.findall(r"\{\w+\}", t)):
        err.append("{자리} 구성이 다름")
    if sorted(re.findall(r"</?\w+>", ko)) != sorted(re.findall(r"</?\w+>", t)):
        err.append("태그 구성이 다름")
    for u in URL.findall(ko):
        if u not in t:
            err.append(f"주소가 바뀜: {u}")
    if [w for w in re.findall(r"[가-힣]+", t)]:
        err.append("한국어가 남음")
    for n in dict.fromkeys(nums(ko)):
        if n not in set(nums(t)):
            err.append(f"숫자가 빠짐: {n}")
    return err


# ── 번역거리 뽑기와 결과 넣기 ───────────────────────────────────────

def missing_items(unit, lang):
    if unit == "ui":
        ko = ko_ui()
        tl = read_json(I18N / "ui" / f"{lang}.json", {})
        src = tl.get("@src", {})
        return [{"id": k, "ko": v, "kind": "ui"} for k, v in ko.items() if k not in tl or src.get(k) != h_text(v)]
    pool = load_pool(lang)
    match = matcher(lang)
    shared = shared_hashes() if unit not in ("_tags", "_cards") else set()
    items = []
    for h, src, kind in unit_sources(unit):
        if h in pool or h in shared or match(src)[0] is not None:
            continue
        items.append({"id": h, "ko": src, "kind": kind})
    return items


def cmd_jobs(args):
    units = opt(args, "--unit", "").split(",")
    langs = opt(args, "--lang", ",".join(LANGS)).split(",")
    for lang in langs:
        for unit in filter(None, units):
            items = missing_items(unit, lang)
            p = JOBS / lang / f"{unit}.json"
            write_json(p, {"lang": lang, "unit": unit, "items": items})
            print(f"{lang} {unit}: {len(items)}개, {sum(len(i['ko']) for i in items)}자 → {p.relative_to(ROOT)}")


def unit_file(lang, unit):
    return I18N / "ui" / f"{lang}.json" if unit == "ui" else I18N / lang / f"{unit}.json"


def cmd_merge(args):
    lang, unit = args[0], args[1]
    got = {}
    for result in args[2:]:  # 결과 파일 여러 개(나눠 쓴 조각)를 한 번에
        part = read_json(pathlib.Path(result), {})
        if isinstance(part, dict) and "items" in part and isinstance(part["items"], list):
            part = {i["id"]: i.get("text", i.get("t")) for i in part["items"]}
        got.update(part)
    job = read_json(JOBS / lang / f"{unit}.json", {"items": []})["items"]
    retry = read_json(JOBS / lang / f"{unit}.retry.json", {"items": []})["items"]
    want = {i["id"]: i for i in job + retry}
    if unit == "ui":
        ko = ko_ui()
        for k in ko:
            want.setdefault(k, {"id": k, "ko": ko[k], "kind": "ui"})
    else:
        for h, src, kind in unit_sources(unit):
            want.setdefault(h, {"id": h, "ko": src, "kind": kind})
    f = unit_file(lang, unit)
    store = read_json(f, {})
    ok, bad, warns = 0, [], 0
    for k, t in got.items():
        it = want.get(k)
        if not it:
            continue
        if unit == "ui":
            e, w = check_ui(it["ko"], t, lang), []
        else:
            e, w = check_seg(it["ko"], t, lang, it["kind"])
        if e:
            bad.append({**it, "previous": t, "errors": e})
            continue
        warns += bool(w)
        store[k] = t
        if unit == "ui":
            store.setdefault("@src", {})[k] = h_text(it["ko"])
        ok += 1
    still = [i for i in job if i["id"] not in store] if unit != "ui" else [i for i in job if i["id"] not in store or store.get("@src", {}).get(i["id"]) != h_text(i["ko"])]
    ids_bad = {b["id"] for b in bad}
    for i in still:
        if i["id"] not in ids_bad:
            bad.append({**i, "errors": ["번역 결과에 없음"]})
    if unit == "ui":
        store = {"@src": store.pop("@src", {}), **{k: store[k] for k in ko_ui() if k in store}}
    write_json(f, store)
    rp = JOBS / lang / f"{unit}.retry.json"
    if bad:
        write_json(rp, {"lang": lang, "unit": unit, "items": bad})
    elif rp.exists():
        rp.unlink()
    print(f"{lang} {unit}: 넣음 {ok}, 다시 번역 {len(bad)}, 경고 {warns} → {f.relative_to(ROOT)}")
    for b in bad[:12]:
        print(f"  ! {b['id']}: {'; '.join(b['errors'])} | {b['ko'][:70]}")
    return 1 if bad else 0


def add_retry(lang, unit, item):
    """다시 번역할 조각을 retry 파일에 더한다(같은 id는 바꿔 쓴다)."""
    rp = JOBS / lang / f"{unit}.retry.json"
    cur = read_json(rp, {"lang": lang, "unit": unit, "items": []})
    cur["items"] = [i for i in cur["items"] if i["id"] != item["id"]] + [item]
    write_json(rp, cur)


def cmd_flag(args):
    """사람이 읽다 어색한 번역을 다시 번역하게 표시한다: flag <lang> <unit> <id> '<이유>'"""
    lang, unit, h, why = args[0], args[1], args[2], " ".join(args[3:]) or "다시 다듬기"
    store = read_json(unit_file(lang, unit), {})
    srcs = {k: {"ko": v, "kind": "ui"} for k, v in ko_ui().items()} if unit == "ui" else {x: {"ko": src, "kind": kind} for x, src, kind in unit_sources(unit)}
    if h not in srcs:
        sys.exit(f"{unit}에 {h} 없음")
    add_retry(lang, unit, {"id": h, **srcs[h], "previous": store.get(h), "errors": [why]})
    print(f"{lang} {unit} {h}: 다시 번역 표시")


def cmd_check(args):
    langs = opt(args, "--lang", ",".join(LANGS)).split(",")
    retry = "--retry" in args  # 실패한 조각을 retry 파일로 내보낸다(번역가가 고치도록)
    total = 0
    for lang in langs:
        tl = read_json(I18N / "ui" / f"{lang}.json", {})
        for k, v in ko_ui().items():
            if k in tl:
                e = check_ui(v, tl[k], lang)
                if e:
                    total += 1
                    print(f"{lang} ui {k}: {'; '.join(e)}")
        for f in sorted((I18N / lang).glob("*.json")) if (I18N / lang).is_dir() else []:
            unit = f.stem
            store = read_json(f, {})
            for h, src, kind in unit_sources(unit):
                if h in store:
                    e, w = check_seg(src, store[h], lang, kind)
                    if e:
                        total += 1
                        print(f"{lang} {unit} {h}: {'; '.join(e)} | {src[:60]}")
                        if retry:
                            add_retry(lang, unit, {"id": h, "ko": src, "kind": kind, "previous": store[h], "errors": e})
    print(f"검사 오류 {total}")
    return 1 if total else 0


def cmd_prune(args):
    for lang in LANGS:
        for f in sorted((I18N / lang).glob("*.json")) if (I18N / lang).is_dir() else []:
            keep = {h for h, _, _ in unit_sources(f.stem)}
            store = read_json(f, {})
            new = {k: v for k, v in store.items() if k in keep}
            if len(new) != len(store):
                write_json(f, new)
                print(f"{f.relative_to(ROOT)}: {len(store) - len(new)}개 지움")


# ── 페이지 짓기 ───────────────────────────────────────────────────

def page_path(key, lang, pretty=True):
    """페이지 주소(사이트 루트 기준). pretty면 Pages가 최종으로 주는 꼴(.html 없음), 아니면 파일 이름 그대로."""
    base = "/site/" if lang == "ko" else f"/{lang}/site/"
    if key == "index":
        return base if pretty else base + "index.html"
    return base + key + ("" if pretty else ".html")


def cjk_style(lang):
    return (f'<style>:root{{--fb-font:{CJK_STACK[lang]}}}'
            'html body{word-break:normal;line-break:strict}</style>')  # 글 틀의 body{keep-all}보다 뒤에 와도 이기게


def head_block(key, lang, avail, page=None, dates=None):
    """머리에 넣는 것: canonical, (번역이 있으면) hreflang, 언어 고르기 스크립트.
    page(그 페이지 HTML)를 주면 검색용 태그(메타 설명·OG·JSON-LD, tools/seo.py)도 같은 덩어리에 넣는다."""
    out = [f'<link rel="canonical" href="{ORIGIN}{page_path(key, lang)}">']
    langs = [l for l in ALL if l == "ko" or key in avail.get(l, ())]
    if len(langs) > 1:
        for l in langs:
            out.append(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{ORIGIN}{page_path(key, l)}">')
        if "en" in langs:
            out.append(f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{page_path(key, "en")}">')
    tags = seo.head_tags(page, key, lang, avail, dates or {}) if page else ""
    if tags:
        out.append(tags)
    out.append(f"<script>{BOOT}</script>")
    return "<!--fb-i18n-->" + "\n".join(out) + "<!--/fb-i18n-->\n"


def lang_switch(key, lang, avail, uis):
    cur = uis[lang]
    links = []
    for l in ALL:
        has = l == "ko" or key in avail.get(l, ())
        href = page_path(key if has else "index", l, pretty=False)
        note = "" if has else f"<small>{H.escape(uis[l]['nav.list'])}</small>"
        cur_attr = ' aria-current="true"' if l == lang else ""
        title = "" if has else f' title="{esc_attr(uis[l]["lang.listOnly"])}"'
        links.append(f'<a href="{href}" lang="{HTML_LANG[l]}" hreflang="{HTML_LANG[l]}" data-fb-lang="{l}"{cur_attr}{title}>{NATIVE[l]}{note}</a>')
    return ('<!--fb-lang--><details class="fb-lang"><summary aria-label="' + esc_attr(cur["lang.menu"]) + '">' + GLOBE
            + f'<span>{NATIVE[lang]}</span></summary><div class="fb-langmenu">' + "".join(links) + "</div></details><!--/fb-lang-->")


def add_head(s, block):
    s = re.sub(r"<!--fb-i18n-->.*?<!--/fb-i18n-->\n?", "", s, flags=re.S)
    m = re.search(r'<meta name="viewport"[^>]*>\n?', s)
    at = m.end() if m else s.index("</head>")
    return s[:at] + block + s[at:]


def add_switch(s, sw):
    s = re.sub(r"<!--fb-lang-->.*?<!--/fb-lang-->", "", s, flags=re.S)
    # 글: <span class="fb-navlinks">…</span></nav>, 목록·연결: <nav class="fb-navlinks" …>…</nav>
    m = re.search(r'(<span class="fb-navlinks">.*?)(</span></nav>)', s, re.S) or re.search(r'(<nav class="fb-navlinks"[^>]*>.*?)(</nav>)', s, re.S)
    if not m:
        return s
    return s[:m.end(1)] + sw + s[m.end(1):]


def add_dict_script(s, lang):
    s = re.sub(r'<script src="(?:/site/)?assets/i18n/\w+\.js" defer></script>\n?', "", s)
    pre = "assets/" if lang == "ko" else "/site/assets/"
    m = re.search(r'<script src="%s(?!i18n/)[\w-]+(?:\.[0-9a-f]{10})?\.js" defer></script>' % re.escape(pre), s)  # 버전 이름(assets.py)도
    if not m:
        return s
    return s[:m.start()] + f'<script src="{pre}i18n/{lang}.js" defer></script>\n' + s[m.start():]


def translate_scripts(s, lang, rev, uis):
    """글 안의 인라인 스크립트(목차, MCP 연결의 버튼 등)에 있는 한국어 글자 상수를 사전 번역으로 바꾼다."""
    left = []

    def fix_script(m):
        body = m.group(0)
        if re.search(r"<script\b[^>]*\bsrc=", body) or "application/json" in body[:80]:
            return body

        def lit(x):
            v = x.group(1)
            if not HANGUL.search(v):
                return x.group(0)
            k = rev.get(v)
            if not k:
                left.append(v)
                return x.group(0)
            return json.dumps(uis[lang][k], ensure_ascii=False)
        # 주석은 그대로 두고 따옴표 글자만
        return re.sub(r'"((?:[^"\\\n]|\\.)*)"', lit, body)
    s = re.sub(r"<script\b[^>]*>.*?</script>", fix_script, s, flags=re.S)
    return s, left


def rewrite_paths(s, lang, avail):
    """번역 페이지(/<lang>/site/)에서 /site/의 자원을 같이 쓰게 주소를 바꾼다."""
    s = re.sub(r'(\s(?:href|src)=")assets/', r"\1/site/assets/", s)
    s = re.sub(r'(\s(?:href|src)=")img/', r"\1/site/img/", s)
    # 글에 넣은 게임(site/games/). 게임은 한국어·영어만 있어 번역 페이지에서는 영어로 연다
    s = re.sub(r'(\s(?:href|src)=")games/([^"?]*)\?lang=ko', r"\1/site/games/\2?lang=en", s)
    s = re.sub(r'(\s(?:href|src)=")games/', r"\1/site/games/", s)
    s = re.sub(r'(\s(?:href|src)=")\.\./', r"\1/", s)
    s = s.replace("url(assets/", "url(/site/assets/")

    def post_link(m):
        slug = m.group(2)
        if slug in avail.get(lang, ()):
            return m.group(0)
        return f'{m.group(1)}/site/{slug}.html{m.group(3) or ""}"'
    s = re.sub(r'(\shref=")(\d{4}-\d{2}-\d{2}-[a-z0-9-]+)\.html(#[^"]*)?"', post_link, s)
    return s


def nav_labels(s, ui):
    """번역 페이지의 메뉴(번역기는 nav를 건너뛴다) 글자."""
    ko = ko_ui()
    for k in ("nav.list", "nav.connect", "nav.request"):
        s = re.sub(r"(<(?:a|button)\b[^>]*>)%s(</(?:a|button)>)" % re.escape(ko[k]), lambda m, k=k: m.group(1) + H.escape(ui[k]) + m.group(2), s)
    s = s.replace(f'aria-label="{ko["nav.aria"]}"', f'aria-label="{esc_attr(ui["nav.aria"])}"')
    return s


VIEW_BTN = re.compile(r"(<button[^>]*data-v=\"(?:summary|full)\"[^>]*>)([^<]*)<small>(\d+)분</small>")


def viewbar_labels(page):
    """보기 버튼 중 사전에 없는 이름(글마다 바꾼 것). 번역 조각으로 뽑는다."""
    ko = ko_ui()
    m = re.search(r"<!--fb-viewbar-->.*?<!--/fb-viewbar-->", page, re.S)
    if not m:
        return []
    return [b.group(2) for b in VIEW_BTN.finditer(m.group(0))
            if b.group(2) not in (ko["view.summary"], ko["view.full"]) and HANGUL.search(b.group(2))]


def viewbar(s, ui, tr=None):
    ko = ko_ui()

    def button(x):
        label = x.group(2)
        if label == ko["view.summary"]:
            label = H.escape(ui["view.summary"])
        elif label == ko["view.full"]:
            label = H.escape(ui["view.full"])
        elif tr is not None and HANGUL.search(label):
            label = tr(label, "span.st") or label
        return x.group(1) + label + "<small>" + H.escape(ui["view.min"].replace("{n}", x.group(3))) + "</small>"

    def fix(m):
        v = m.group(0)
        v = v.replace(f'aria-label="{ko["view.aria"]}"', f'aria-label="{esc_attr(ui["view.aria"])}"')
        v = VIEW_BTN.sub(button, v)
        v = v.replace(ko["view.hintSummary"], H.escape(ui["view.hintSummary"])).replace(ko["view.hintFull"], H.escape(ui["view.hintFull"]))
        return v
    return re.sub(r"<!--fb-viewbar-->.*?<!--/fb-viewbar-->", fix, s, flags=re.S)


def fonts(s, lang):
    if lang not in CJK_STACK:
        return s
    for head in assets.OLD_FONT_HEADS:
        s = s.replace(head, cjk_style(lang))
    s = assets.FONT_BLOCK.sub(lambda m: cjk_style(lang), s)
    for st in FONT_STACKS:
        s = s.replace(st, "var(--fb-font)")
    return s


def build_translated(key, lang, ctx):
    """한국어 페이지(글 또는 connect) 하나를 번역 페이지로. (HTML, 빠진 조각, 남은 한국어 스크립트 글자)."""
    src = (SITE / f"{key}.html").read_text(encoding="utf-8")
    src = assets.upgrade(strip_blocks(src))
    if ctx.get("stats"):
        src = assets.fill_stats(src, ctx["stats"])
    pool, match, ui = ctx["pool"][lang], ctx["match"][lang], ctx["ui"][lang]
    missing = []

    def tr(seg, kind):
        t, _ = match(seg)
        if t is not None:
            return t
        t = pool.get(seg_hash(seg))
        if t is None:
            missing.append((seg_hash(seg), seg, kind))
        return t

    def heading(el, ko_text):
        return f' data-ko="{esc_attr(ko_text)}"' if in_detail(el) else ""
    out = Renderer(tr, skip_el, heading).node(parse(src))
    out = out.replace('<html lang="ko">', f'<html lang="{HTML_LANG[lang]}">', 1)
    out = out.replace(f'content:"{ko_ui()["post.output"]}"', f'content:{json.dumps(ui["post.output"], ensure_ascii=False)}')
    out = nav_labels(out, ui)
    out = viewbar(out, ui, tr)
    out, left = translate_scripts(out, lang, ctx["rev"], ctx["ui"])
    out = rewrite_paths(out, lang, ctx["avail"])
    out = fonts(out, lang)
    out = add_head(out, head_block(key, lang, ctx["avail"], out, ctx.get("dates")))
    out = add_switch(out, lang_switch(key, lang, ctx["avail"], ctx["ui"]))
    out = add_dict_script(out, lang)
    if ctx.get("vmap"):
        out = assets.version_refs(out, ctx["vmap"])
    return out, missing, left


def complete(key, lang, ctx):
    """그 언어로 모든 조각이 번역됐나."""
    if key in ("index",):
        return True
    if not (I18N / lang / f"{key}.json").exists():
        return False
    _, missing, _ = build_translated(key, lang, ctx)
    return not missing


def runtime_dict(lang, ui, pages=None):
    keys = {k: v for k, v in ui.items() if not k.startswith(("common.", "tag.", "root.", "nf."))}
    out = ("/* Fieldbook 화면 글자 사전(" + NATIVE[lang] + "). tools/i18n.py build가 i18n/ui/" + lang
           + ".json에서 만든다. 고치려면 그 파일을 고친다. */\nwindow.FB_I18N=" + json.dumps(keys, ensure_ascii=False, separators=(",", ":")) + ";\n")
    if pages is not None:  # 이 언어로 번역된 글(질문하기 답의 글 링크를 번역 글로 걸지, 한국어 원문으로 걸지 고를 때 쓴다)
        out += "window.FB_I18N_PAGES=" + json.dumps(sorted(pages), separators=(",", ":")) + ";\n"
    return out


def visible_hangul(html_text):
    """보이는 글자에 남은 한국어(코드 블록·인라인 코드·스크립트·스타일·속성 data-ko 제외)."""
    t = re.sub(r"<!--fb-lang-->.*?<!--/fb-lang-->", " ", html_text, flags=re.S)  # 언어 메뉴의 "한국어"는 일부러 둔다
    t = re.sub(r"<(script|style|pre|code|svg)\b.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.findall(r"[가-힣][가-힣\s]*", H.unescape(t))


def card_for(p, lang, ctx, translated):
    """번역 목록의 카드. 번역된 글은 번역 페이지에서 읽고, 아니면 제목·부제만 번역해서 한국어 원문으로 잇는다."""
    import build_index  # noqa: E402
    pool = ctx["pool"][lang]
    tr = lambda t: H.unescape(pool.get(seg_hash(esc_text(t)), esc_text(t)))  # noqa: E731
    if translated:
        q = build_index.read_post(ROOT / lang / "site" / p["file"], SITE, with_thumb=False)
        q.update({"min": p["min"], "thumb": p["thumb"], "cats": p["cats"], "tags": p["tags"], "repo": p["repo"], "short": p["short"]})
        return q
    # 제목·부제는 _cards 단위와 같은 원문(글 HTML의 h1과 p.sub, 인라인 코드 포함)으로 찾는다. 카드에는 글자만 쓴다.
    raw = (SITE / p["file"]).read_text(encoding="utf-8")
    plain_tr = lambda seg: H.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</?[xc]\d+/?>", "", pool.get(seg[0], seg[1]))))  # noqa: E731
    h1 = [x for x in segments(raw) if x[2] == "h1"]
    title = plain_tr(h1[0]) if h1 and HANGUL.search(p["title"]) else p["title"]
    m = re.search(r'<p class="sub">(.*?)</p>', raw, re.S)
    sub_segs = segments(f'<p class="sub">{m.group(1)}</p>') if m and p["sub"] else []
    sub = plain_tr(sub_segs[0]) if sub_segs else p["sub"]
    return {**p, "file": "/site/" + p["file"], "title": title, "sub": sub, "body": "", "ko": True}


def cmd_build(args):
    import build_index  # noqa: E402
    ko = ko_ui()
    uis = {l: load_ui(l) for l in ALL}
    ctx = {"pool": {l: load_pool(l) for l in LANGS}, "match": {l: matcher(l) for l in LANGS}, "ui": uis,
           "rev": {}, "avail": {}}
    for k, v in ko.items():
        ctx["rev"].setdefault(v, k)
    dates = ctx["dates"] = seo.git_dates()
    # CSS·JS 버전 이름 파일(내용 해시)과 연결 페이지 숫자. 아래 모든 페이지가 이 이름과 숫자를 쓴다
    ctx["vmap"], vwritten = assets.write_versions()
    ctx["stats"] = assets.stats()
    keys = ["connect"] + sorted(p.stem for p in SITE.glob("[0-9][0-9][0-9][0-9]-*.html"))
    # 1) 언어마다 다 번역된 페이지를 고른다(사전이 다 있어야 그 언어를 연다)
    status = {}
    for lang in LANGS:
        tl = read_json(I18N / "ui" / f"{lang}.json", {})
        missing_ui = [k for k in ko if k not in tl]
        if missing_ui:
            print(f"{lang}: 화면 글자 사전이 덜 됐어요({len(missing_ui)}개 없음). 이 언어는 만들지 않아요.")
            ctx["avail"][lang] = set()
            continue
        ctx["avail"][lang] = {"index"}
    # 한국어 글이 바뀌어 조각이 빠졌는데 예전에 만든 번역 페이지가 있으면, 그 페이지를 그대로 둔다(낡은 번역).
    # 공유된 번역 링크가 404로 가지 않게. 바뀐 조각을 다시 번역하면 다음 build가 새로 만든다.
    ctx["stale"] = {l: {} for l in LANGS}
    for lang in LANGS:
        if not ctx["avail"][lang]:
            continue
        for key in keys:
            if (I18N / lang / f"{key}.json").exists():
                _, missing, _ = build_translated(key, lang, {**ctx, "avail": {}})
                if not missing:
                    ctx["avail"][lang].add(key)
                elif (ROOT / lang / "site" / f"{key}.html").exists():
                    ctx["avail"][lang].add(key)
                    ctx["stale"][lang][key] = len(missing)
                    status.setdefault(lang, []).append(f"{key}: 낡은 번역 페이지를 그대로 둠(바뀐 조각 {len(missing)}개를 다시 번역하면 새로 만듦)")
                else:
                    status.setdefault(lang, []).append(f"{key}: 빠진 조각 {len(missing)}(페이지를 만들지 않음)")
    # 2) 번역 페이지 쓰기(목록 제외), 옛 번역 페이지 지우기
    written, problems = [], []
    for lang in LANGS:
        d = ROOT / lang / "site"
        want = set()
        for key in sorted(ctx["avail"][lang] - {"index"}):
            if key in ctx["stale"][lang]:
                # 낡은 번역 페이지는 글은 그대로 두고 글꼴 머리·색·<main>·CSS·JS 이름만 지금 것으로
                p = d / f"{key}.html"
                old = p.read_text(encoding="utf-8")
                new = assets.version_refs(fonts(assets.upgrade(old, "/site/assets/"), lang), ctx["vmap"])
                if new != old:
                    p.write_text(new, encoding="utf-8")
                    written.append(p)
                want.add(f"{key}.html")
                continue
            out, missing, left = build_translated(key, lang, ctx)
            if left:
                problems.append(f"{lang}/{key}: 스크립트에 사전에 없는 한국어 {left[:4]}")
            hv = visible_hangul(out)
            if hv:
                ctx.setdefault("hangul", {})[f"{lang}/{key}"] = hv
            p = d / f"{key}.html"
            p.parent.mkdir(parents=True, exist_ok=True)
            if not p.exists() or p.read_text(encoding="utf-8") != out:
                p.write_text(out, encoding="utf-8")
                written.append(p)
            want.add(p.name)
        for old in d.glob("*.html") if d.is_dir() else []:
            if old.name != "index.html" and old.name not in want:
                old.unlink()
                print(f"지움(번역이 없어짐): {old.relative_to(ROOT)}")
    # 3) 목록: 한국어 목록에는 언어 메뉴·hreflang만, 번역 목록은 새로 만든다
    posts, cats = build_index.collect_posts(SITE)
    ko_list = SITE / "index.html"
    s = ko_list.read_text(encoding="utf-8")
    s2 = add_dict_script(add_switch(add_head(s, head_block("index", "ko", ctx["avail"], s, dates)), lang_switch("index", "ko", ctx["avail"], uis)), "ko")
    s2 = assets.version_refs(s2, ctx["vmap"])
    if s2 != s:
        ko_list.write_text(s2, encoding="utf-8")
        written.append(ko_list)
    for lang in LANGS:
        if not ctx["avail"][lang]:
            continue
        cards = [card_for(p, lang, ctx, p["file"][:-5] in ctx["avail"][lang]) for p in posts]
        search = "/site/" + build_index.write_search(cards, lang, SITE)
        page = build_index.render_list(cards, cats, uis[lang], lang, head=head_block("index", lang, ctx["avail"]),
                                       langsw=lang_switch("index", lang, ctx["avail"], uis), search=search)
        page = add_head(page, head_block("index", lang, ctx["avail"], page, dates))
        page = assets.version_refs(page, ctx["vmap"])
        p = ROOT / lang / "site" / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_text(encoding="utf-8") != page:
            p.write_text(page, encoding="utf-8")
            written.append(p)
        hv = visible_hangul(re.sub(r'<script id="posts".*?</script>', "", page, flags=re.S))
        if hv:
            ctx.setdefault("hangul", {})[f"{lang}/index"] = hv
        # 언어 첫 주소(/en/)와 다른 데로 가는 짧은 안내
        root = root_page(lang, uis[lang])
        rp = ROOT / lang / "index.html"
        if not rp.exists() or rp.read_text(encoding="utf-8") != root:
            rp.write_text(root, encoding="utf-8")
            written.append(rp)
    # 4) 한국어 페이지: 머리(canonical, hreflang, 언어 고르기), 메뉴의 언어 바꾸기, 사전 스크립트
    for key in keys:
        f = SITE / f"{key}.html"
        s = f.read_text(encoding="utf-8")
        s2 = assets.upgrade(s)
        s2 = add_dict_script(add_switch(add_head(s2, head_block(key, "ko", ctx["avail"], s2, dates)), lang_switch(key, "ko", ctx["avail"], uis)), "ko")
        s2 = assets.version_refs(assets.fill_stats(s2, ctx["stats"]), ctx["vmap"])
        if s2 != s:
            f.write_text(s2, encoding="utf-8")
            written.append(f)
    tpl = TOOLS / "template.html"
    if tpl.exists():
        s = tpl.read_text(encoding="utf-8")
        s2 = assets.upgrade(s)  # 글 틀은 원래 CSS·JS 이름 그대로 둔다(새 글은 빌드가 버전 이름으로 바꾼다)
        s2 = add_dict_script(add_switch(add_head(s2, head_block("template", "ko", {})), lang_switch("template", "ko", {}, uis)), "ko")
        s2 = s2.replace(f'<link rel="canonical" href="{ORIGIN}/site/template">', f'<link rel="canonical" href="{ORIGIN}/site/__POST__">')
        if s2 != s:
            tpl.write_text(s2, encoding="utf-8")
    # 5) 화면 사전, 목록(manifest), 글 찾기 이름, 질문하기 첫 질문, 404
    ASSETS_I18N.mkdir(parents=True, exist_ok=True)
    for lang in ALL:
        if lang != "ko" and not ctx["avail"][lang]:
            continue
        js = runtime_dict(lang, uis[lang], None if lang == "ko" else ctx["avail"][lang] - {"index"})
        p = ASSETS_I18N / f"{lang}.js"
        if not p.exists() or p.read_text(encoding="utf-8") != js:
            p.write_text(js, encoding="utf-8")
            written.append(p)
    names = post_names()
    manifest = {"langs": [l for l in LANGS if ctx["avail"][l]], "pages": {}, "titles": {}}
    for lang in LANGS:
        if not ctx["avail"][lang]:
            continue
        manifest["pages"][lang] = sorted(ctx["avail"][lang])
        pool = ctx["pool"][lang]
        titles, fnames = {}, []
        for n in names:
            segs = segments(f"<h1>{H.escape(n['title'])}</h1>")
            t = H.unescape(re.sub(r"</?[xc]\d+/?>", "", pool.get(segs[0][0], segs[0][1]))) if segs else n["title"]
            if t != n["title"] or not HANGUL.search(n["title"]):
                titles[n["slug"]] = t
            nm = H.unescape(pool.get(seg_hash(esc_text(n["name"])), esc_text(n["name"]))) if HANGUL.search(n["name"]) else n["name"]
            fnames.append({"slug": n["slug"], "name": nm, "title": t,
                           "href": f"{n['slug']}.html" if n["slug"] in ctx["avail"][lang] else f"/site/{n['slug']}.html"})
        manifest["titles"][lang] = titles
        if write_json(ASSETS_I18N / f"post-names.{lang}.json", fnames, compact=True):
            written.append(ASSETS_I18N / f"post-names.{lang}.json")
        aq = {}
        for slug, qs in ask_questions().items():
            if slug in ctx["avail"][lang]:
                aq[slug] = [H.unescape(pool.get(seg_hash(esc_text(q)), esc_text(q))) for q in qs]
        if write_json(ASSETS_I18N / f"ask-questions.{lang}.json", aq, compact=True):
            written.append(ASSETS_I18N / f"ask-questions.{lang}.json")
    if write_json(ASSETS_I18N / "manifest.json", manifest, compact=True):
        written.append(ASSETS_I18N / "manifest.json")
    # 6) sitemap.xml(모든 언어 페이지, hreflang, lastmod). robots.txt가 이 주소를 알린다
    if seo.write_sitemap(keys, ctx["avail"], dates):
        written.append(ROOT / "sitemap.xml")
    # 404: 루트(한국어)와 /en/·/ja/·/zh/ 아래에 하나씩. Pages는 가장 가까운 404.html을 준다
    for lang in ALL:
        nf = not_found_page(uis, lang)
        p = ROOT / "404.html" if lang == "ko" else ROOT / lang / "404.html"
        if not p.exists() or p.read_text(encoding="utf-8") != nf:
            p.write_text(nf, encoding="utf-8")
            written.append(p)
    # 어느 페이지도 쓰지 않는 옛 CSS·JS 버전 이름 파일
    written += vwritten
    for old in assets.prune_versions(ctx["vmap"]):
        print(f"지움(옛 버전 이름): {old.relative_to(ROOT)}")
    for name in assets.headers_missing():
        problems.append(f"_headers에 {name}의 1년 캐시 규칙(/site/assets/{name.rsplit('.', 1)[0]}.*.{name.rsplit('.', 1)[1]})이 없음")
    # 보고
    for lang in LANGS:
        print(f"{lang}: 번역된 페이지 {len(ctx['avail'][lang])}개 ({', '.join(sorted(ctx['avail'][lang]))})")
        for x in status.get(lang, []):
            print(f"  · {x}")
    for k, v in ctx.get("hangul", {}).items():
        print(f"  · {k}: 보이는 글자에 한국어 {len(v)}곳(인용·고유명사인지 확인): {', '.join(dict.fromkeys(x.strip() for x in v))[:160]}")
    for x in problems:
        print("  ! " + x)
    print(f"쓴 파일 {len(written)}개")
    return 1 if problems else 0


def root_page(lang, ui):
    return f"""<!doctype html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>Fieldbook</title>
<meta http-equiv="refresh" content="0; url=site/index.html">
<link rel="canonical" href="{ORIGIN}/{lang}/site/">
<style>
body{{margin:0;font:17px/1.7 system-ui,sans-serif;color:#1d1d1f;background:#fff}}
main{{max-width:640px;margin:15vh auto;padding:0 24px}}
h1{{font-size:32px;margin:0 0 12px}}
a{{color:#d6002a}}
p{{margin:0 0 10px;color:#4a4a4f}}
</style>
<link rel="icon" href="/site/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/site/assets/apple-touch-icon.png">
</head>
<body>
<main>
  <h1><img src="/site/assets/logo.svg" alt="" width="30" height="30" style="vertical-align:-0.16em;margin-right:.32em;border-radius:22%">Fieldbook</h1>
  <p>{H.escape(ui["site.tagline"])} {H.escape(ui["root.moving"]).replace("{link}", f'<a href="site/index.html">{H.escape(ui["root.listLink"])}</a>')}</p>
  <p>{H.escape(ui["root.llm"])} <a href="/llms.txt">llms.txt</a> · <a href="/wiki/SKILL.md">{H.escape(ui["root.wikiHow"])}</a> · <a href="/wiki/_index.md">{H.escape(ui["root.wikiList"])}</a></p>
</main>
</body>
</html>
"""


def not_found_page(uis, lang="ko"):
    """없는 주소에 주는 404 페이지(언어마다 하나). 글자는 그 언어로 HTML에 바로 써 둬서 스크립트 없이도 보인다.
    스크립트는 두 가지만 더한다: 주소의 언어가 이 페이지와 다르면(가까운 404가 루트 것일 때) 그 언어 글자로 바꾸고,
    번역 글 주소(/en/site/<글>)면 "아직 번역되지 않았어요"와 한국어 원문 링크를 보인다."""
    t = {l: {k: uis[l][k] for k in ("nf.title", "nf.body", "nf.notTranslated", "nf.readKo", "nf.toList")} for l in ALL}
    u = t[lang]
    home = "/site/index.html" if lang == "ko" else f"/{lang}/site/index.html"
    font = "system-ui,\"Apple SD Gothic Neo\",sans-serif" if lang not in CJK_STACK else CJK_STACK[lang]
    return rf"""<!doctype html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="robots" content="noindex">
<title>{H.escape(u["nf.title"])} · Fieldbook</title>
<style>
body{{margin:0;font:17px/1.7 {font};color:#1d1d1f;background:#fff}}
main{{max-width:640px;margin:15vh auto;padding:0 24px}}
h1{{font-size:28px;line-height:1.3;margin:0 0 12px}}
a{{color:#d6002a}}
p{{margin:0 0 10px;color:#4a4a4f}}
</style>
<link rel="icon" href="/site/assets/favicon.svg" type="image/svg+xml">
</head>
<body>
<main>
<h1 id="t">{H.escape(u["nf.title"])}</h1>
<p id="b">{H.escape(u["nf.body"])}</p>
<p id="l"><a href="{home}">{H.escape(u["nf.toList"])}</a></p>
</main>
<script>
(function(){{
var T={json.dumps(t, ensure_ascii=False)};
var m=location.pathname.match(/^\/(en|ja|zh)\//),L=m?m[1]:"ko",u=T[L];
var p=location.pathname.match(/\/site\/(\d{{4}}-\d{{2}}-\d{{2}}-[a-z0-9-]+)(?:\.html)?$/);
if(L==="{lang}"&&!(p&&L!=="ko"))return;
document.documentElement.lang={{zh:"zh-Hans"}}[L]||L;
var t=document.getElementById("t"),b=document.getElementById("b"),l=document.getElementById("l");
t.textContent=p&&L!=="ko"?u["nf.notTranslated"]:u["nf.title"];
document.title=t.textContent+" · Fieldbook";
b.textContent=p&&L!=="ko"?"":u["nf.body"];
b.hidden=!b.textContent;
l.textContent="";
function a(h,x){{var e=document.createElement("a");e.href=h;e.textContent=x;l.appendChild(e);l.appendChild(document.createTextNode(" · "));}}
if(p&&L!=="ko")a("/site/"+p[1]+".html",u["nf.readKo"]);
a((L==="ko"?"":"/"+L)+"/site/index.html",u["nf.toList"]);
if(l.lastChild)l.removeChild(l.lastChild);
}})();
</script>
</body>
</html>
"""


def cmd_status(args):
    uis = {l: load_ui(l) for l in ALL}
    ctx = {"pool": {l: load_pool(l) for l in LANGS}, "match": {l: matcher(l) for l in LANGS}, "ui": uis, "rev": {}, "avail": {}}
    keys = ["connect"] + sorted(p.stem for p in SITE.glob("[0-9][0-9][0-9][0-9]-*.html"))
    for lang in LANGS:
        done, part = [], []
        stale = []
        for key in keys:
            if (I18N / lang / f"{key}.json").exists():
                _, missing, _ = build_translated(key, lang, ctx)
                if not missing:
                    done.append(key)
                elif (ROOT / lang / "site" / f"{key}.html").exists():
                    stale.append(f"{key}({len(missing)} 바뀜)")
                else:
                    part.append(f"{key}({len(missing)} 빠짐)")
        tl = read_json(I18N / "ui" / f"{lang}.json", {})
        print(f"{lang}: 사전 {len([k for k in ko_ui() if k in tl])}/{len(ko_ui())}, 다 된 페이지 {len(done)}, "
              f"낡은 페이지(예전 번역을 그대로 보여 줌) {stale}, 덜 된 페이지 {part}")


def opt(args, name, default):
    if name in args:
        i = args.index(name)
        return args[i + 1]
    return default


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    cmd, args = sys.argv[1], sys.argv[2:]
    return {"jobs": cmd_jobs, "merge": cmd_merge, "check": cmd_check, "flag": cmd_flag, "build": cmd_build,
            "prune": cmd_prune, "status": cmd_status}[cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())
