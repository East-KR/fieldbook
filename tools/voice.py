#!/usr/bin/env python3
"""Fieldbook 글 말투 다듬기 도구.

사이트 글(site/*.html)에서 산문 조각(문단, 목록 항목, 캡션, 제목, 표 칸, 주의 상자)만
뽑아 JSON으로 내보내고, 다듬은 조각을 같은 자리에 다시 넣는다. 코드 블록, 이미지,
부록(details), 요약 영역은 건드리지 않는다. 바꾼 조각은 안의 링크·코드·숫자가 그대로인지
검사한다.

  python3 -I tools/voice.py extract site/<글>.html work/<이름>/voice/segments.json
  python3 -I tools/voice.py text site/<글>.html > prose.txt
  python3 -I tools/voice.py apply site/<글>.html work/<이름>/voice/rewritten.json [--dry-run]
  python3 -I tools/voice.py score site/<글>.html work/<이름>/voice/<before|after>   # im-not-ai 점수

rewritten.json 형식: {"segments": [{"id": 3, "html": "..."}, ...]} (바꾼 조각만 넣어도 된다)
"""
from __future__ import annotations

import difflib
import html as htmllib
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

PROSE_TAGS = {"p", "li", "figcaption", "h2", "h3", "td", "th", "blockquote"}
BLOCK_CHILDREN = {"p", "ul", "ol", "pre", "div", "figure", "table", "blockquote", "details", "h2", "h3", "img"}
VOID = {"br", "img", "hr", "meta", "link", "input", "source", "wbr", "col"}
HANGUL = re.compile(r"[가-힣]")


class _Scan(HTMLParser):
    def __init__(self, src: str):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.line_starts = [0]
        for m in re.finditer(r"\n", src):
            self.line_starts.append(m.end())
        self.stack: list[dict] = []  # open elements
        self.segments: list[dict] = []
        self.in_article = 0
        self.skip_depth = 0  # inside details / pre / summary view / script / style

    def _off(self) -> int:
        line, col = self.getpos()
        return self.line_starts[line - 1] + col

    def handle_starttag(self, tag, attrs):
        start = self._off()
        text = self.get_starttag_text() or ""
        end = start + len(text)
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if tag in VOID:
            return
        node = {"tag": tag, "cls": cls, "start": start, "inner": end, "block_child": False}
        for parent in self.stack:
            if tag in BLOCK_CHILDREN:
                parent["block_child"] = True
        if tag == "article":
            self.in_article += 1
        skip = tag in {"details", "pre", "script", "style", "nav"} or "fb-summary" in cls or "byline" in cls or "tags" in cls or "end" in cls
        node["skip"] = skip
        if skip:
            self.skip_depth += 1
        self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        if tag not in VOID:
            # 드물게 <x/> 형태: 빈 요소로 본다
            pass

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # 가장 가까운 같은 태그를 닫는다
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                node = self.stack[i]
                del self.stack[i:]
                break
        else:
            return
        end_off = self._off()
        if node.get("skip"):
            self.skip_depth -= 1
        if tag == "article":
            self.in_article -= 1
            return
        if not self.in_article or self.skip_depth:
            return
        is_prose = tag in PROSE_TAGS or (tag == "div" and "callout" in node["cls"])
        if tag == "p" and "sub" in node["cls"]:
            is_prose = True
        if not is_prose or node["block_child"]:
            return
        inner = self.src[node["inner"]:end_off]
        plain = htmllib.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        if not HANGUL.search(plain):
            return
        if tag in {"td", "th"} and len(plain) < 12:
            return
        self.segments.append({"tag": tag, "cls": node["cls"], "a": node["inner"], "b": end_off, "html": inner, "text": plain})


def scan(path: Path) -> tuple[str, list[dict]]:
    src = path.read_text(encoding="utf-8")
    p = _Scan(src)
    p.feed(src)
    p.close()
    segs = sorted(p.segments, key=lambda s: s["a"])
    # 겹치는 조각(바깥 조각 안에 든 조각)은 바깥을 버린다
    out: list[dict] = []
    for s in segs:
        if out and s["a"] < out[-1]["b"]:
            continue
        out.append(s)
    for i, s in enumerate(out):
        s["id"] = i
    return src, out


def cmd_extract(page: str, dest: str) -> None:
    _, segs = scan(Path(page))
    data = {"page": page, "segments": [{"id": s["id"], "tag": s["tag"], "html": s["html"]} for s in segs]}
    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    Path(dest).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    chars = sum(len(s["text"]) for s in segs)
    print(f"{len(segs)} segments, {chars} chars -> {dest}")


def cmd_text(page: str) -> None:
    _, segs = scan(Path(page))
    for s in segs:
        print(s["text"])
        print()


TAG_RE = re.compile(r"<(/?)([a-zA-Z0-9]+)([^>]*)>")
CODE_RE = re.compile(r"<code[^>]*>(.*?)</code>", re.S)
HREF_RE = re.compile(r'href="([^"]*)"')
NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")
LATIN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_.\-/@+]*[A-Za-z0-9]|[A-Za-z]")


def _sig(h: str) -> dict:
    text = htmllib.unescape(re.sub(r"<[^>]+>", " ", h))
    return {
        "tags": Counter(m.group(2).lower() for m in TAG_RE.finditer(h) if not m.group(1)),
        "code": Counter(c.strip() for c in CODE_RE.findall(h)),
        "href": Counter(HREF_RE.findall(h)),
        "num": Counter(NUM_RE.findall(text)),
        "latin": Counter(w.lower() for w in LATIN_RE.findall(text)),
    }


def check(old: str, new: str) -> list[str]:
    """바꾼 조각이 지켜야 할 것: 링크(같은 href 같은 수), 코드 조각(같은 집합), 숫자(같은 집합),
    영문 낱말(빠진 것 없음), 태그 종류. 같은 숫자·낱말을 한 번 덜 쓰는 것은 괜찮다."""
    a, b = _sig(old), _sig(new)
    probs = []
    if a["href"] != b["href"] or a["tags"].get("a", 0) != b["tags"].get("a", 0):
        probs.append("links changed")
    if set(a["tags"]) != set(b["tags"]):
        probs.append(f"tag kinds {sorted(a['tags'])} -> {sorted(b['tags'])}")
    if set(a["code"]) != set(b["code"]):
        probs.append(f"code lost {sorted(set(a['code']) - set(b['code']))} added {sorted(set(b['code']) - set(a['code']))}")
    if set(a["num"]) != set(b["num"]):
        probs.append(f"numbers lost {sorted(set(a['num']) - set(b['num']))} added {sorted(set(b['num']) - set(a['num']))}")
    lost = set(a["latin"]) - set(b["latin"])
    if lost:
        probs.append(f"latin lost {sorted(lost)}")
    return probs


def warn(old: str, new: str) -> list[str]:
    a, b = _sig(old), _sig(new)
    added = set(b["latin"]) - set(a["latin"])
    return [f"latin added {sorted(added)}"] if added else []


def cmd_apply(page: str, rewritten: str, dry: bool) -> int:
    src, segs = scan(Path(page))
    by_id = {s["id"]: s for s in segs}
    data = json.loads(Path(rewritten).read_text(encoding="utf-8"))
    new_by_id = {int(x["id"]): x["html"] for x in data["segments"]}
    bad = 0
    changed = 0
    old_chars = new_chars = 0
    for sid, h in new_by_id.items():
        if sid not in by_id:
            print(f"! segment {sid} not in page")
            bad += 1
            continue
        old = by_id[sid]["html"]
        if h == old:
            continue
        probs = check(old, h)
        if probs:
            bad += 1
            print(f"! segment {sid}: " + "; ".join(probs))
            continue
        for w in warn(old, h):
            print(f"  segment {sid}: {w}")
        changed += 1
        old_chars += len(by_id[sid]["text"])
        new_chars += len(htmllib.unescape(re.sub(r"<[^>]+>", "", h)).strip())
    total = sum(len(s["text"]) for s in segs)
    before = "\n".join(s["text"] for s in segs)
    after = "\n".join(htmllib.unescape(re.sub(r"<[^>]+>", "", new_by_id.get(s["id"], s["html"]))).strip() for s in segs)
    sim = difflib.SequenceMatcher(None, before, after, autojunk=False).ratio()
    print(f"{changed} changed, {bad} rejected of {len(segs)} segments; prose {total} chars, changed segments {old_chars} -> {new_chars} chars; similarity {sim:.2f}")
    if bad or dry:
        return 1 if bad else 0
    out = []
    pos = 0
    for s in segs:
        out.append(src[pos:s["a"]])
        out.append(new_by_id.get(s["id"], s["html"]))
        pos = s["b"]
    out.append(src[pos:])
    Path(page).write_text("".join(out), encoding="utf-8")
    return 0


IMNOTAI = Path(__file__).resolve().parent.parent / "repos" / "im-not-ai"


def cmd_score(page: str, outdir: str) -> int:
    """산문을 뽑아 im-not-ai shim(prepare_monolith_input.py)으로 재고 핵심 지표를 score.json에 남긴다."""
    import subprocess
    _, segs = scan(Path(page))
    d = Path(outdir)
    d.mkdir(parents=True, exist_ok=True)
    (d / "01_input.txt").write_text("\n\n".join(s["text"] for s in segs) + "\n", encoding="utf-8")
    shim = IMNOTAI / "scripts" / "prepare_monolith_input.py"
    r = subprocess.run([sys.executable, "-I", str(shim), "--run-dir", str(d), "--genre", "blog"], capture_output=True, text=True)
    if r.returncode != 0 or not (d / "00_metrics.json").exists():
        print(r.stderr[-800:])
        return 1
    m = json.loads((d / "00_metrics.json").read_text(encoding="utf-8"))
    out = {
        "risk_band": m.get("risk_band"),
        "lexical_tell_count": (m.get("route_signals") or {}).get("lexical_tell_count"),
        "ending_diversity": (m.get("v2_metrics") or {}).get("ending_diversity"),
        "ending_comma_rate": (m.get("metrics") or {}).get("ending_comma_rate"),
        "char_count": m.get("char_count"),
    }
    (d / "score.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "extract" and len(argv) == 4:
        cmd_extract(argv[2], argv[3])
        return 0
    if cmd == "text":
        cmd_text(argv[2])
        return 0
    if cmd == "score" and len(argv) == 4:
        return cmd_score(argv[2], argv[3])
    if cmd == "apply" and len(argv) >= 4:
        return cmd_apply(argv[2], argv[3], "--dry-run" in argv)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
