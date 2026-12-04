#!/usr/bin/env python3
"""Fieldbook 글에 그림 위주 요약 보기를 붙인다.

work/<이름>/summary.json을 HTML로 바꿔 site/<글>.html의 byline 바로 뒤에 넣고, 기존 본문은
<div class="fb-detail">로 감싼다. 기본 보기는 요약이고, 토글(site/assets/views.js)로 전체 글을 연다.
다시 돌리면 요약만 바꾼다(멱등).

  python3 -I tools/summary.py render site/<글>.html work/<이름>/summary.json
  python3 -I tools/summary.py check site/<글>.html work/<이름>/summary.json
  python3 -I tools/summary.py text work/<이름>/summary.json      # 요약을 평문으로(말투 점검용)

summary.json 필드 (글자는 평문, `백틱`은 코드로 바뀜):
  oneliner   (필수) 이 도구가 무엇이고 써 보니 어땠는지 한두 문장
  verdict    (필수) {"kind": "try|cond|watch|skip", "label": "써 볼 만해요", "text": "왜 그런지 한두 문장"}
  facts      (필수) [{"k": "실행", "v": "직접 실행"}, ...] 2~6개
  flow       {"title"?, "kind": "line|stack", "steps": [{"t": "제목", "d": "설명"}]} 3~5단계
  shots      {"title"?, "items": [{"fig": 전체 글의 N번째 그림(1부터), "caption": "..."}]} 1~3개
  numbers    {"title"?, "items": [{"n": "12,800 → 1,845", "unit": "토큰", "label": "..."}]} 2~4개
  results    {"title"?, "ok": ["된 것"], "no": ["안 된 것·아쉬운 것"]}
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
LEVELS = {"high": "높음", "mid": "중간", "low": "낮음"}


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


def render(d: dict) -> str:
    v = d["verdict"]
    o = ['<section class="fb-summary" id="summary" aria-label="요약">']
    o.append('<div class="fs-hero">')
    o.append(f'<p class="fs-one">{inline(d["oneliner"])}</p>')
    o.append(f'<div class="fs-verdict v-{v["kind"]}"><span class="fs-badge">{inline(v["label"])}</span><p>{inline(v["text"])}</p></div>')
    o.append('<ul class="fs-facts">' + "".join(f'<li><b>{inline(f["k"])}</b>{inline(f["v"])}</li>' for f in d["facts"]) + "</ul>")
    o.append("</div>")
    if d.get("flow"):
        f = d["flow"]
        o.append(h(f.get("title") or "어떻게 동작하나요"))
        kind = " stack" if f.get("kind") == "stack" else ""
        o.append(f'<ol class="fs-flow{kind}">' + "".join(f'<li><b>{inline(s["t"])}</b><span>{inline(s.get("d", ""))}</span></li>' for s in f["steps"]) + "</ol>")
    if d.get("shots"):
        s = d["shots"]
        items = s["items"]
        o.append(h(s.get("title") or "직접 돌려 본 화면"))
        solo = " solo" if len(items) == 1 else ""
        o.append('<div class="fs-shots">' + "".join(
            f'<figure{solo and ' class="solo"'} data-fb-shot="{int(x["fig"])}"><figcaption>{inline(x["caption"])}</figcaption></figure>' for x in items) + "</div>")
    if d.get("numbers"):
        n = d["numbers"]
        o.append(h(n.get("title") or "숫자로 보면"))
        o.append('<div class="fs-nums">' + "".join(
            f'<div class="fs-num"><strong>{inline(x["n"])}<em>{inline(x.get("unit", ""))}</em></strong><p>{inline(x["label"])}</p></div>' for x in n["items"]) + "</div>")
    if d.get("results"):
        r = d["results"]
        o.append(h(r.get("title") or "써 보니"))
        o.append('<div class="fs-two">'
                 f'<div class="ok"><b class="fs-name">된 것</b>{ul(r.get("ok", []))}</div>'
                 f'<div class="no"><b class="fs-name">안 된 것 · 아쉬운 것</b>{ul(r.get("no", []))}</div></div>')
    if d.get("compare"):
        c = d["compare"]
        o.append(h(c.get("title") or "나란히 놓고 보면"))
        o.append('<div class="fs-compare">' + "".join(
            f'<div><b class="fs-name">{inline(side["name"])}</b>{ul(side["items"])}</div>' for side in (c["a"], c["b"])) + "</div>")
    if d.get("fit"):
        f = d["fit"]
        o.append(h(f.get("title") or "누구에게 맞을까요"))
        o.append('<div class="fs-two">'
                 f'<div class="yes"><b class="fs-name">이럴 때 좋아요</b>{ul(f.get("yes", []))}</div>'
                 f'<div class="meh"><b class="fs-name">이럴 땐 글쎄요</b>{ul(f.get("no", []))}</div></div>')
    if d.get("cautions"):
        o.append(h("설치 전에 알아 둘 것"))
        o.append('<ul class="fs-cautions">' + "".join(
            f'<li><span class="lv {c["level"]}">{LEVELS[c["level"]]}</span><span>{inline(c["text"])}</span></li>' for c in d["cautions"]) + "</ul>")
    if d.get("start"):
        s = d["start"]
        o.append(h(s.get("title") or "바로 시작하려면"))
        if s.get("note"):
            o.append(f"<p>{inline(s['note'])}</p>")
        o.append(f'<div class="fs-start"><pre><code>{html.escape(s["code"])}</code></pre></div>')
    o.append('<div class="fs-more"><button type="button" data-fb-full>과정과 근거까지 전체 글 보기 →</button></div>')
    o.append("</section>")
    return "\n".join(o)


def figures(page: str) -> int:
    # 전체 글 안의 이미지 그림 수
    body = page.split('<div class="fb-detail">', 1)[-1]
    return len(re.findall(r"<figure[^>]*>\s*<img", body))


def validate(d: dict, page: str) -> list[str]:
    errs = []
    for k in ("oneliner", "verdict", "facts"):
        if not d.get(k):
            errs.append(f"{k} 없음")
    if d.get("verdict") and d["verdict"].get("kind") not in KINDS:
        errs.append("verdict.kind는 try|cond|watch|skip")
    if d.get("facts") and not 2 <= len(d["facts"]) <= 6:
        errs.append("facts는 2~6개")
    if d.get("flow") and not 3 <= len(d["flow"].get("steps", [])) <= 5:
        errs.append("flow.steps는 3~5개")
    nfig = figures(page)
    for x in (d.get("shots") or {}).get("items", []):
        if not 1 <= int(x["fig"]) <= nfig:
            errs.append(f"shots.fig {x['fig']}: 전체 글 그림은 {nfig}개")
    for c in d.get("cautions") or []:
        if c.get("level") not in LEVELS:
            errs.append("cautions.level은 high|mid|low")
    return errs


def apply(page: str, sec: str) -> str:
    if HEAD_CSS not in page:
        page = page.replace("</head>", f"{HEAD_CSS}\n{HEAD_JS}\n</head>", 1)
    if TAIL_JS not in page:
        i = page.rindex("</body>")
        page = page[:i] + TAIL_JS + "\n" + page[i:]
    if '<section class="fb-summary"' in page:
        return re.sub(r'<section class="fb-summary".*?</section>', lambda m: sec, page, count=1, flags=re.S)
    m = re.search(r'<div class="byline">.*?</div>\n?', page, re.S)
    if not m:
        raise SystemExit("byline을 찾지 못함")
    a = page.index("</article>")
    end = page.rfind('<div class="end">', m.end(), a)
    b = end if end != -1 else a
    detail = page[m.end():b]
    return (page[:m.end()] + '\n  <div class="fb-viewbar" hidden></div>\n' + sec + '\n<div class="fb-detail">\n'
            + detail + "</div>\n\n  " + page[b:])


def plain(d: dict) -> str:
    out = [d["oneliner"], d["verdict"]["label"] + ". " + d["verdict"]["text"]]
    out += [f'{f["k"]}: {f["v"]}' for f in d["facts"]]
    for s in (d.get("flow") or {}).get("steps", []):
        out.append(f'{s["t"]}. {s.get("d", "")}')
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
    if cmd == "check":
        print("ok")
        return 0
    if cmd == "render":
        page_p.write_text(apply(page, render(d)), encoding="utf-8")
        print(f"rendered summary into {page_p}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
