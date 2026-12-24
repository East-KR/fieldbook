#!/usr/bin/env python3
"""Fieldbook 글에 그림 위주 요약 보기를 붙인다.

work/<이름>/summary.json을 HTML로 바꿔 site/<글>.html의 byline 바로 뒤에 넣고, 기존 본문은
<div class="fb-detail">로 감싼다. 기본 보기는 요약이고, 토글(site/assets/views.js)로 전체 글을 연다.
다시 돌리면 요약만 바꾼다(멱등).

  python3 -I tools/summary.py render site/<글>.html work/<이름>/summary.json
  python3 -I tools/summary.py check site/<글>.html work/<이름>/summary.json
  python3 -I tools/summary.py text work/<이름>/summary.json      # 요약을 평문으로(말투 점검용)

summary.json 필드 (글자는 평문, `백틱`은 코드로 바뀜):
  oneliner   (필수) 이 도구(또는 글의 주제)가 무엇이고 무엇을 하는지 1~2문장, 60~120자 안팎. 글 맨 위 부제(p.sub)와 같은 핵심을 담는다.
             버전·커밋·스타 수·라이선스·실행 환경(Apple M4 Pro 등)·테스트 개수·검증 항목 나열은 넣지 않는다(byline, verdict, story에 적는다).
             render·check가 이런 낱말이나 긴 문장을 보면 "? "로 알려 준다(막지는 않는다).
  verdict    (필수) {"kind": "try|cond|watch|skip", "label": "도입 권장", "text": "왜 그런지 한두 문장"}
  facts      (쓰지 않음: 요약에 그리지 않는다)
  flow       {"title"?, "kind": "line|stack", "steps": [{"t": "제목", "d": "설명"}]} 3~5단계
  story      (요약의 본문, 4~7블록) [{"h": "제목", "p": ["문단", ...], "fig": N 또는 [{"fig": N, "caption": ".."}],
              "caption"?, "flow"?: {"kind"?, "steps": [..]}, "compare"?: {"a": .., "b": ..}, "numbers"?: {"items": [..]},
              "points"?: ["..."], "code"?: "...", "after"?: ["그림 뒤 문단"]}]
             요약 전체가 7~10분(3,500~5,000자)이 되게 한다. 블록마다 그림·흐름도·비교·숫자 중 하나는 넣는다.
  shots      {"title"?, "items": [{"fig": 전체 글의 N번째 그림(1부터), "caption": "..."}]} 1~3개
  numbers    {"title"?, "items": [{"n": "12,800 → 1,845", "unit": "토큰", "label": "..."}]} 2~4개
  results    {"title"?, "ok": ["된 것"], "no": ["안 된 것과 아쉬운 점"], "ok_label"?, "no_label"?}
             (문서로 정리한 글은 ok_label "좋은 점", no_label "아쉬운 점"처럼 실행을 뜻하지 않는 말로)
  compare    {"title"?, "a": {"name": "...", "items": [...]}, "b": {...}}
  fit        {"title"?, "yes": ["맞는 경우"], "no": ["안 맞는 경우"]}
  cautions   [{"level": "high|mid|low", "text": "..."}]
  start      {"title"?, "code": "명령", "note"?: "한 줄 설명"}
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

HEAD_CSS = '<link rel="stylesheet" href="assets/views.css">'
HEAD_JS = ("<script>(function(d,h){d.classList.add('fb-views');"
           "if(h&&h!=='#'&&h!=='#summary')d.classList.add('fb-full')})(document.documentElement,location.hash)</script>")
TAIL_JS = '<script src="assets/views.js" defer></script>'
KINDS = {"try", "cond", "watch", "skip"}
KIND_LABELS = {"try": "도입 권장", "cond": "조건부 권장", "watch": "관찰 필요", "skip": "도입 비권장"}
LEVELS = {"high": "높음", "mid": "중간", "low": "낮음"}
USES = {"tried": "직접 확인", "partly": "일부 확인", "idea": "아이디어"}


def inline(s: str) -> str:
    parts = re.split(r"`([^`]+)`", s)
    out = []
    for i, p in enumerate(parts):
        out.append(f"<code>{html.escape(p)}</code>" if i % 2 else html.escape(p))
    return "".join(out)


def h(title: str) -> str:
    return f'<p class="fs-h" role="heading" aria-level="2">{inline(title)}</p>'


def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>"


def r_flow(f, default="동작 흐름", head=True):
    o = [h(f.get("title") or default)] if head else []
    kind = " stack" if f.get("kind") == "stack" else ""
    o.append(f'<ol class="fs-flow{kind}">' + "".join(f'<li><b>{inline(s["t"])}</b><span>{inline(s.get("d", ""))}</span></li>' for s in f["steps"]) + "</ol>")
    return o


FIG_RATIO = {}  # 전체 글 N번째 그림의 가로/세로(그림이 들어오기 전에 같은 높이를 잡아 두려고). render 전에 채운다.


def r_shots(items, title=None):
    o = [h(title)] if title else []
    solo = ' class="solo"' if len(items) == 1 else ""

    def ar(n):
        r = FIG_RATIO.get(int(n))
        return f' style="--ar:{r[0]}/{r[1]}"' if r else ""
    o.append('<div class="fs-shots">' + "".join(
        f'<figure{solo} data-fb-shot="{int(x["fig"])}"{ar(x["fig"])}><figcaption>{inline(x["caption"])}</figcaption></figure>' for x in items) + "</div>")
    return o


def figure_ratios(page: str) -> dict:
    """전체 글 N번째 그림(1부터)의 (가로, 세로). <img>의 width/height를 읽는다(tools/embed.py가 넣는다).
    width/height가 없는 옛 글은 PNG data URI의 머리에서 읽고, 그것도 아니면 건너뛴다."""
    import base64
    import struct
    body = page.split('<div class="fb-detail">', 1)[-1]
    out = {}
    for i, m in enumerate(re.finditer(r"""<figure[^>]*>\s*(<img\b(?:[^>"']|"[^"]*"|'[^']*')*>)""", body), 1):
        tag = m.group(1)
        w, hgt = re.search(r'\swidth="(\d+)"', tag), re.search(r'\sheight="(\d+)"', tag)
        if w and hgt and int(w.group(1)) and int(hgt.group(1)):
            out[i] = (int(w.group(1)), int(hgt.group(1)))
            continue
        d = re.search(r'src="data:image/png;base64,([A-Za-z0-9+/]{44})', tag)
        if d:
            try:
                raw = base64.b64decode(d.group(1))
                w2, h2 = struct.unpack(">II", raw[16:24])
                if w2 and h2:
                    out[i] = (w2, h2)
            except Exception:
                pass
    return out


def viewbar(d: dict, page: str) -> str:
    """요약/전체 글 토글. 스크립트가 뜨기 전에도 자리가 잡혀 있게 HTML로 넣어 둔다."""
    chars = len(re.sub(r"\s+", "", plain(d)))
    smin = max(1, round(chars / 500))
    m = re.search(r"읽는 데 (\d+)분", page)
    full = f"<small>{m.group(1)}분</small>" if m else ""
    return ('<!--fb-viewbar--><div class="fb-viewbar"><div class="fb-seg" role="group" aria-label="보기 방식">'
            f'<button type="button" data-v="summary" aria-pressed="true">요약<small>{smin}분</small></button>'
            f'<button type="button" data-v="full" aria-pressed="false">전체 글{full}</button></div>'
            '<p class="fb-viewhint">핵심과 그림만 추린 요약입니다. 실행 과정과 근거는 전체 글에 정리했습니다.</p></div><!--/fb-viewbar-->')


def r_numbers(n, default="주요 수치", head=True):
    o = [h(n.get("title") or default)] if head else []
    o.append('<div class="fs-nums">' + "".join(
        f'<div class="fs-num"><strong>{inline(x["n"])}<em>{inline(x.get("unit", ""))}</em></strong><p>{inline(x["label"])}</p></div>' for x in n["items"]) + "</div>")
    return o


def r_compare(c, default="대안 비교", head=True):
    o = [h(c.get("title") or default)] if head else []
    o.append('<div class="fs-compare">' + "".join(
        f'<div><b class="fs-name">{inline(side["name"])}</b>{ul(side["items"])}</div>' for side in (c["a"], c["b"])) + "</div>")
    return o


def r_story(blocks):
    """요약의 본문. 블록마다 제목, 문단, 그리고 그림(fig)·흐름도(flow)·비교(compare)·숫자(numbers)·목록(points)·코드(code)."""
    o = []
    for b in blocks:
        o.append(h(b["h"]))
        for p in b.get("p", []):
            o.append(f"<p>{inline(p)}</p>")
        if b.get("flow"):
            o += r_flow(b["flow"], head=False)
        if b.get("fig"):
            figs = b["fig"] if isinstance(b["fig"], list) else [{"fig": b["fig"], "caption": b.get("caption", "")}]
            o += r_shots(figs)
        if b.get("compare"):
            o += r_compare(b["compare"], head=False)
        if b.get("numbers"):
            o += r_numbers(b["numbers"], head=False)
        if b.get("points"):
            o.append(ul(b["points"], "fs-points"))
        if b.get("code"):
            o.append(f'<pre><code>{html.escape(b["code"])}</code></pre>')
        for p in b.get("after", []):
            o.append(f"<p>{inline(p)}</p>")
    return o


def render(d: dict) -> str:
    v = d["verdict"]
    v_label = v.get("label") or KIND_LABELS[v["kind"]]
    o = ['<section class="fb-summary" id="summary" aria-label="요약">']
    o.append('<div class="fs-hero">')
    o.append(f'<p class="fs-one">{inline(d["oneliner"])}</p>')
    o.append(f'<div class="fs-verdict v-{v["kind"]}"><span class="fs-badge">{inline(v_label)}</span><p>{inline(v["text"])}</p></div>')
    # facts 칩은 요약에 그리지 않는다. JSON에 있어도 무시한다.
    o.append("</div>")
    if d.get("flow"):
        o += r_flow(d["flow"])
    if d.get("story"):
        o += r_story(d["story"])
    if d.get("shots"):
        o += r_shots(d["shots"]["items"], d["shots"].get("title") or "실행 화면")
    if d.get("numbers"):
        o += r_numbers(d["numbers"])
    if d.get("results"):
        r = d["results"]
        o.append(h(r.get("title") or "검증 결과"))
        o.append('<div class="fs-two">'
                 f'<div class="ok"><b class="fs-name">{inline(r.get("ok_label") or "된 것")}</b>{ul(r.get("ok", []))}</div>'
                 f'<div class="no"><b class="fs-name">{inline(r.get("no_label") or "안 된 것과 아쉬운 점")}</b>{ul(r.get("no", []))}</div></div>')
    if d.get("compare"):
        o += r_compare(d["compare"])
    if d.get("fit"):
        f = d["fit"]
        o.append(h(f.get("title") or "적합한 상황"))
        o.append('<div class="fs-two">'
                 f'<div class="yes"><b class="fs-name">적합한 경우</b>{ul(f.get("yes", []))}</div>'
                 f'<div class="meh"><b class="fs-name">맞지 않는 경우</b>{ul(f.get("no", []))}</div></div>')
    if d.get("uses"):
        o.append(h("활용 시나리오"))
        o.append('<ul class="fs-uses">' + "".join(
            f'<li><span class="st {u["status"]}">{USES[u["status"]]}</span><b>{inline(u["when"])}</b><p>{inline(u["text"])}</p></li>'
            for u in d["uses"]) + "</ul>")
    if d.get("cautions"):
        o.append(h("설치 전 확인 사항"))
        o.append('<ul class="fs-cautions">' + "".join(
            f'<li><span class="lv {c["level"]}">{LEVELS[c["level"]]}</span><span>{inline(c["text"])}</span></li>' for c in d["cautions"]) + "</ul>")
    if d.get("start"):
        s = d["start"]
        o.append(h(s.get("title") or "시작 명령"))
        if s.get("note"):
            o.append(f"<p>{inline(s['note'])}</p>")
        o.append(f'<div class="fs-start"><pre><code>{html.escape(s["code"])}</code></pre></div>')
    o.append('<div class="fs-more"><button type="button" data-fb-full>과정과 근거까지 전체 글 보기 →</button></div>')
    o.append("</section>")
    return "\n".join(o)


def story_figs(d):
    out = []
    for b in d.get("story") or []:
        f = b.get("fig")
        if isinstance(f, list):
            out += [int(x["fig"]) for x in f]
        elif f:
            out.append(int(f))
    return out


def figures(page: str) -> int:
    # 전체 글 안의 이미지 그림 수
    body = page.split('<div class="fb-detail">', 1)[-1]
    return len(re.findall(r"<figure[^>]*>\s*<img", body))


def validate(d: dict, page: str) -> list[str]:
    errs = []
    for k in ("oneliner", "verdict"):
        if not d.get(k):
            errs.append(f"{k} 없음")
    if d.get("verdict") and d["verdict"].get("kind") not in KINDS:
        errs.append("verdict.kind는 try|cond|watch|skip")
    if d.get("flow") and not 3 <= len(d["flow"].get("steps", [])) <= 5:
        errs.append("flow.steps는 3~5개")
    nfig = figures(page)
    for x in (d.get("shots") or {}).get("items", []):
        if not 1 <= int(x["fig"]) <= nfig:
            errs.append(f"shots.fig {x['fig']}: 전체 글 그림은 {nfig}개")
    for n in story_figs(d):
        if not 1 <= n <= nfig:
            errs.append(f"story.fig {n}: 전체 글 그림은 {nfig}개")
    for b in d.get("story") or []:
        if b.get("flow") and not 2 <= len(b["flow"].get("steps", [])) <= 6:
            errs.append("story.flow.steps는 2~6개")
    chars = len(re.sub(r"\s+", "", plain(d)))
    if d.get("story") and chars < 3000:
        errs.append(f"요약이 짧다({chars}자). 7~10분 분량(3,500~5,000자)을 목표로 story를 채운다")
    if chars > 6000:
        errs.append(f"요약이 길다({chars}자). 5,000자 안팎으로 줄인다")
    us = d.get("uses") or []
    if not 3 <= len(us) <= 5:
        errs.append("uses(어디에 써먹을 수 있을까)는 3~5개. 요약에 항상 들어간다")
    for u in us:
        if u.get("status") not in USES or not u.get("when") or not u.get("text"):
            errs.append("uses 항목은 when, text, status(tried|partly|idea)")
    for c in d.get("cautions") or []:
        if c.get("level") not in LEVELS:
            errs.append("cautions.level은 high|mid|low")
    return errs


LEAD_NOISE = [
    (r"\bcommit\b|커밋\s*[0-9a-f]{7}", "커밋"),
    (r"★|스타\s*[\d,]+|별\s*[\d,.만천 ]+개", "스타 수"),
    (r"\bv\d+\.\d+", "버전"),
    (r"Apache-2\.0|\bMIT\b|GPL|BSD", "라이선스"),
    (r"Apple M\d|Apple Silicon", "실행 환경"),
    (r"\d[\d,]*\s*(?:개|건)?\s*(?:단위\s*)?테스트", "테스트 개수"),
]


def lead_warnings(d: dict, page: str) -> list[str]:
    """글 맨 위 부제(p.sub)와 한 줄 요약(oneliner)은 '무엇인지'만 짧게 말한다. 검증 나열이 섞였는지 알려 준다."""
    m = re.search(r'<p class="sub">(.*?)</p>', page, re.S)
    sub = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else ""
    out = []
    for name, s, limit in (("부제(p.sub)", sub, 160), ("oneliner", d.get("oneliner") or "", 200)):
        hits = [label for pat, label in LEAD_NOISE if re.search(pat, s)]
        if hits:
            out.append(f"{name}에 {'·'.join(hits)}: 이 자리에는 도구가 무엇이고 무엇을 하는지만 적는다")
        if len(s) > limit:
            out.append(f"{name}가 길다({len(s)}자). 1~2문장, 60~120자 안팎으로 줄인다")
    return out


def apply(page: str, sec: str, bar: str = "") -> str:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import assets  # noqa: E402  (CSS·JS가 버전 이름(views.<해시>.js)으로 바뀌어 있어도 있는 것으로 본다)
    if not assets.has_ref(page, "views.css"):
        page = page.replace("</head>", f"{HEAD_CSS}\n{HEAD_JS}\n</head>", 1)
    if not assets.has_ref(page, "views.js"):
        i = page.rindex("</body>")
        page = page[:i] + TAIL_JS + "\n" + page[i:]
    if '<section class="fb-summary"' in page:
        page = re.sub(r'<section class="fb-summary".*?</section>', lambda m: sec, page, count=1, flags=re.S)
        if bar:
            page = re.sub(r'<!--fb-viewbar-->.*?<!--/fb-viewbar-->|<div class="fb-viewbar" hidden></div>', lambda m: bar, page, count=1, flags=re.S)
        return page
    m = re.search(r'<div class="byline">.*?</div>\n?', page, re.S)
    if not m:
        raise SystemExit("byline을 찾지 못함")
    a = page.index("</article>")
    end = page.rfind('<div class="end">', m.end(), a)
    b = end if end != -1 else a
    detail = page[m.end():b]
    return (page[:m.end()] + '\n  ' + (bar or '<div class="fb-viewbar" hidden></div>') + '\n' + sec + '\n<div class="fb-detail">\n'
            + detail + "</div>\n\n  " + page[b:])


def plain(d: dict) -> str:
    v_label = d["verdict"].get("label") or KIND_LABELS.get(d["verdict"].get("kind"), "")
    out = [d["oneliner"], v_label + ". " + d["verdict"]["text"]]
    for s in (d.get("flow") or {}).get("steps", []):
        out.append(f'{s["t"]}. {s.get("d", "")}')
    for b in d.get("story") or []:
        out.append(b["h"])
        out += b.get("p", []) + b.get("after", []) + b.get("points", [])
        if b.get("caption"):
            out.append(b["caption"])
        if isinstance(b.get("fig"), list):
            out += [x["caption"] for x in b["fig"]]
        for s in (b.get("flow") or {}).get("steps", []):
            out.append(f'{s["t"]}. {s.get("d", "")}')
        for x in (b.get("numbers") or {}).get("items", []):
            out.append(f'{x["n"]} {x.get("unit", "")} {x["label"]}')
        c = b.get("compare")
        if c:
            out += c["a"]["items"] + c["b"]["items"]
    for x in (d.get("shots") or {}).get("items", []):
        out.append(x["caption"])
    for x in (d.get("numbers") or {}).get("items", []):
        out.append(f'{x["n"]} {x.get("unit", "")} {x["label"]}')
    r = d.get("results") or {}
    out += r.get("ok", []) + r.get("no", [])
    c = d.get("compare")
    if c:
        out += c["a"]["items"] + c["b"]["items"]
    f = d.get("fit") or {}
    out += f.get("yes", []) + f.get("no", [])
    for u in d.get("uses") or []:
        out.append(f'{u["when"]}. {u["text"]}')
    out += [c["text"] for c in d.get("cautions") or []]
    if d.get("start") and d["start"].get("note"):
        out.append(d["start"]["note"])
    return "\n\n".join(out)


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "text":
        print(plain(json.loads(Path(argv[2]).read_text(encoding="utf-8"))))
        return 0
    page_p, js_p = Path(argv[2]), Path(argv[3])
    page = page_p.read_text(encoding="utf-8")
    d = json.loads(js_p.read_text(encoding="utf-8"))
    errs = validate(d, page)
    if errs:
        print("! " + "\n! ".join(errs))
        return 1
    for w in lead_warnings(d, page):
        print("? " + w)
    if cmd == "check":
        print("ok")
        return 0
    if cmd == "render":
        FIG_RATIO.clear()
        FIG_RATIO.update(figure_ratios(page))
        page_p.write_text(apply(page, render(d), viewbar(d, page)), encoding="utf-8")
        print(f"rendered summary into {page_p}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
