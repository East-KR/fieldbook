"""Fieldbook 페이지 공통 조각: 글꼴 머리, 흐린 글자색, <main>, CSS·JS 버전 이름, MCP 연결 페이지 숫자 (2026-12-08, 검색 노출 2차).

tools/i18n.py build(그리고 build_index.py의 목록)가 쓴다. 글꼴 CSS를 다시 만들 때만 혼자 돌린다(맨 아래 fontcss).

- 글꼴: Pretendard 동적 부분 집합. 글꼴을 통째로(굵기마다 약 0.8MB) 받지 않고, 페이지에 나오는 글자가 든 묶음만 받는다
  (글 한 편 약 3.8MB → 0.7MB, 영어 글 0.2MB). @font-face 목록(site/assets/pretendard.css)은 사이트에 둔다(build_font_css).
  jsDelivr CSS를 첫 화면 전에 따로 받지 않아도 돼서 첫 그리기가 빨라진다. 글꼴 파일은 jsDelivr에서 받는다.
  하나만 예외: 메뉴·태그 칩의 라틴 글자(SemiBold 91번 묶음, 20KB)는 사이트에 두고 미리 받고(preload) font-display:optional로 쓴다.
  늦게 와서 바뀌면 영어 페이지의 메뉴 줄바꿈이 달라져 본문이 아래로 밀렸다(모바일 CLS 0.317). optional은 첫 그리기 전에 오면 쓰고,
  못 오면 그 페이지 동안은 바꾸지 않는다.
  font_head(prefix)가 머리 조각(<!--fb-font-->…<!--/fb-font-->)을 만든다. upgrade()가 예전 머리(OLD_FONT_HEADS)와 예전 조각을
  지금 것으로 바꾸고, 일본어·중국어 페이지는 i18n.fonts()가 조각을 시스템 글꼴로 바꾼다.
- MUTE: 흐린 글자색. #8a8a90은 흰 바탕에서 3.43:1이라 WCAG 4.5:1에 못 미쳤다. #6b6b72는 흰 바탕 5.29:1, #f4f4f6 위 4.81:1.
  upgrade()는 <style> 안의 --mute 값만 바꾼다(본문 글자 속 색 이름은 그대로).
- main 랜드마크: 글 틀의 <article>을 <main>으로 감싼다(화면은 그대로, 스크린 리더와 Lighthouse landmark-one-main).
- 버전 이름: VERSIONED(CSS·JS)를 site/assets/<이름>.<내용 해시 10자>.<확장자>로 복사하고, 페이지의 <link href>·<script src>만
  그 이름으로 바꾼다(본문 글자와 코드 속 파일 이름은 그대로). 이름이 내용을 따르므로 _headers가 1년 immutable로 캐시한다.
  바뀐 파일만 새 이름이 된다. 어느 페이지도 쓰지 않는 옛 이름 파일은 지운다. 언어 사전(assets/i18n/<언어>.js)은 번역이
  공개될 때마다 바뀌어 버전 이름을 붙이지 않는다(붙이면 번역 한 편마다 그 언어 페이지 전부가 바뀐다).
  스크립트가 스스로 부르는 파일(views.js가 부르는 ask.js·finder.js)은 원래 이름 그대로 받는다(원래 이름 파일도 남겨 둔다).
- stats(): MCP 연결 페이지의 "글 N편 · 위키 노드 N개 · 주의점 N개"(data-fb-stat) 숫자.
"""
import hashlib
import pathlib
import re

TOOLS = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS.parent
ASSETS = ROOT / "site" / "assets"

CDN = "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9"
PRECONNECT = '<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>'
OLD_FONT_HEADS = (PRECONNECT + "\n" + f'<link rel="stylesheet" href="{CDN}/dist/web/static/pretendard.min.css">',)
FONT_DIR = "fonts/pretendard-1.3.9"  # site/assets/ 아래. Pretendard는 SIL OFL 1.1(같은 폴더의 LICENSE.txt)
WEIGHTS = {"400": "Regular", "500": "Medium", "600": "SemiBold", "700": "Bold", "800": "ExtraBold"}  # 사이트가 쓰는 굵기
LOCAL = (("600", "91"),)  # 사이트에 두고 미리 받아 optional로 쓰는 묶음(굵기, 묶음 번호): 메뉴·태그 칩의 라틴 글자
FONT_BLOCK = re.compile(r"<!--fb-font-->.*?<!--/fb-font-->", re.S)
# 글 목록(한국어·영어)은 예전 전체 글꼴을 그대로 쓴다. 2026-12-08 Lighthouse 모바일(로컬 A/B, 같은 서버)에서 부분 집합으로 바꾸면
# 목록의 LCP(첫 카드 썸네일)가 한국어 2.33→2.48초, 영어 2.10→2.18초로 늦어졌다(목록 스크립트가 카드를 다시 그려 LCP가 스크립트 뒤로
# 밀리고, 먼저 받는 글꼴 묶음이 그 스크립트와 겹친다). 정한 기준(목록은 LCP가 나빠지지 않을 때만)에 따라 목록은 바꾸지 않았다.
LIST_FONT_HEAD = OLD_FONT_HEADS[0]

MUTE, OLD_MUTE = "#6b6b72", "#8a8a90"

VERSIONED = ("site.css", "views.css", "views.js", "ask.js", "counter.js", "finder.js", "mascot.js", "request.js", "pretendard.css")
_REF = re.compile(r'(<(?:link|script)\b[^>]*?\s(?:href|src)=")((?:/site/)?assets/)([a-z0-9-]+)(?:\.[0-9a-f]{10})?\.(css|js)(")')
_STYLE = re.compile(r"(<style\b[^>]*>)(.*?)(</style>)", re.S | re.I)


def font_head(prefix="assets/"):
    """글꼴 머리 조각. prefix는 그 페이지에서 site/assets/로 가는 주소(한국어 글 "assets/", 번역 페이지 "/site/assets/")."""
    pre = "".join(f'<link rel="preload" as="font" type="font/woff2" crossorigin href="{prefix}{FONT_DIR}/Pretendard-{WEIGHTS[w]}.subset.{n}.woff2">\n'
                  for w, n in LOCAL)
    return f'<!--fb-font-->{pre}{PRECONNECT}\n<link rel="stylesheet" href="{prefix}pretendard.css"><!--/fb-font-->'


def build_font_css(dyn_css):
    """jsDelivr의 pretendard-dynamic-subset.css(v1.3.9)에서 site/assets/pretendard.css를 만든다.
    쓰는 다섯 굵기만, woff2만, 묶음 번호 순서로(같은 unicode-range가 이웃해 압축이 잘 된다).
    LOCAL 묶음은 사이트의 파일과 font-display:optional(미리 받아 첫 화면에 바로 쓰고, 늦으면 그 페이지 동안은 바꾸지 않는다:
    글꼴이 바뀌며 메뉴 줄바꿈이 달라지는 일이 없다). 나머지는 jsDelivr 파일과 swap."""
    rows = []
    for f in re.findall(r"@font-face\{(.*?)\}", dyn_css):
        w = re.search(r"font-weight:(\d+)", f).group(1)
        if w not in WEIGHTS:
            continue
        src = re.search(r"url\(\.\./\.\./\.\./([^)]+?\.subset\.(\d+)\.woff2)\)", f)
        rng = re.search(r"unicode-range:([^;}]+)", f).group(1).strip()
        n = src.group(2)
        if (w, n) in LOCAL:
            url, disp = f"{FONT_DIR}/{src.group(1).rsplit('/', 1)[1]}", "optional"
        else:
            url, disp = f"{CDN}/{src.group(1)}", "swap"
        rows.append((int(n), int(w), f"@font-face{{font-family:Pretendard;font-style:normal;font-display:{disp};font-weight:{w};"
                                      f"src:url({url}) format('woff2');unicode-range:{rng}}}"))
    head = ("/* Pretendard v1.3.9 동적 부분 집합(SIL OFL 1.1, https://github.com/orioncactus/pretendard). tools/assets.py가 만든다. "
            "고치지 말고 다시 만든다. */\n")
    return head + "\n".join(r[2] for r in sorted(rows)) + "\n"


def upgrade(s, prefix="assets/"):
    """예전 틀로 만든 페이지(한국어 글·연결 페이지·글 틀)를 지금 틀로: 글꼴 머리, --mute 색, <main>. 여러 번 해도 같다.
    글꼴 머리의 CSS 이름은 원래 이름이 되므로 페이지에 쓰기 전에 version_refs()를 다시 한다."""
    for old in OLD_FONT_HEADS:
        s = s.replace(old, font_head(prefix))
    s = FONT_BLOCK.sub(lambda m: font_head(prefix), s)
    s = _STYLE.sub(lambda m: m.group(1) + m.group(2).replace("--mute:" + OLD_MUTE, "--mute:" + MUTE) + m.group(3), s)
    if "<main" not in s and s.count("<article>") == 1 and '<aside class="toc"' in s:
        s = re.sub(r'(<div class="layout">\s*)<article>', r"\1<main><article>", s, count=1)
        s = re.sub(r'</article>(\s*<aside class="toc")', r"</article></main>\1", s, count=1)
    return s


def hashed_name(name, data):
    stem, ext = name.rsplit(".", 1)
    return f"{stem}.{hashlib.sha256(data).hexdigest()[:10]}.{ext}"


def write_versions():
    """VERSIONED를 내용 해시 이름으로 복사한다. {원래 이름: 버전 이름}과 새로 쓴 파일 목록."""
    vmap, written = {}, []
    for name in VERSIONED:
        f = ASSETS / name
        if not f.is_file():
            continue
        data = f.read_bytes()
        out = ASSETS / hashed_name(name, data)
        if not out.exists() or out.read_bytes() != data:
            out.write_bytes(data)
            written.append(out)
        vmap[name] = out.name
    return vmap, written


def version_refs(s, vmap):
    """<link href>·<script src>의 site/assets CSS·JS를 버전 이름으로(이미 옛 버전 이름이어도).
    같은 파일을 두 번 부르게 되면(다른 도구가 원래 이름으로 한 번 더 넣은 경우) 뒤의 것을 지운다."""
    def sub(m):
        v = vmap.get(f"{m.group(3)}.{m.group(4)}")
        return m.group(1) + m.group(2) + v + m.group(5) if v else m.group(0)
    s = _REF.sub(sub, s)
    seen = set()

    def dedupe(m):
        key = m.group(2)
        if key in seen:
            return ""
        seen.add(key)
        return m.group(0)
    names = "|".join(re.escape(v) for v in vmap.values())
    if names:
        s = re.sub(r'(<script src="|<link rel="stylesheet" href=")((?:/site/)?assets/(?:%s))"(?: defer)?>(?:</script>)?\n?' % names, dedupe, s)
    return s


def has_ref(page, name):
    """페이지가 site/assets의 그 CSS·JS(원래 이름이든 버전 이름이든)를 이미 부르나. 글에 태그를 더하는 도구가 쓴다."""
    stem, ext = name.rsplit(".", 1)
    return bool(re.search(r'<(?:link|script)\b[^>]*\s(?:href|src)="(?:/site/)?assets/%s(?:\.[0-9a-f]{10})?\.%s"' % (re.escape(stem), ext), page))


def prune_versions(vmap):
    """어느 HTML도 쓰지 않는 옛 버전 이름 파일을 지운다. 지운 파일 목록."""
    used = set(vmap.values())
    pages = [p for d in ("site", "en/site", "ja/site", "zh/site") for p in (ROOT / d).glob("*.html")]
    for p in pages:
        used.update(m.group(3) + "." + h + "." + m.group(4)
                    for m in _REF.finditer(p.read_text(encoding="utf-8"))
                    for h in re.findall(r"\.([0-9a-f]{10})\.", m.group(0)))
    removed = []
    for name in VERSIONED:
        stem, ext = name.rsplit(".", 1)
        for old in ASSETS.glob(f"{stem}.??????????.{ext}"):
            if re.fullmatch(rf"{re.escape(stem)}\.[0-9a-f]{{10}}\.{ext}", old.name) and old.name not in used:
                old.unlink()
                removed.append(old)
    return removed


def headers_missing():
    """_headers에 1년 캐시 규칙이 없는 버전 파일(있으면 빌드가 알린다)."""
    h = (ROOT / "_headers").read_text(encoding="utf-8")
    out = []
    for name in VERSIONED:
        stem, ext = name.rsplit(".", 1)
        if not re.search(rf"^/site/assets/{re.escape(stem)}\.\*\.{ext}\n\s+Cache-Control: public, max-age=31536000, immutable", h, re.M):
            out.append(name)
    return out


def stats():
    """MCP 연결 페이지에 보이는 숫자. 글은 한국어 글 수(글 목록 카드 수와 같다. 100KB에서 나눈 원문 -2.md는 한 편),
    노드와 주의점은 build_mcp_index.py와 같은 셈(주의점 = 번호 있는 줄)."""
    import build_mcp_index as m  # noqa: E402
    posts = [p for p in (ROOT / "site").glob("*.html") if re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+", p.stem)]
    return {"articles": len(posts), "nodes": len(m.build_nodes()),
            "cautions": sum(1 for x in m.build_cautions() if x["n"])}


_STAT = re.compile(r'(<span data-fb-stat="(articles|nodes|cautions)">)[^<]*(</span>)')


def fill_stats(s, st):
    return _STAT.sub(lambda m: f"{m.group(1)}{st[m.group(2)]}{m.group(3)}", s)


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["fontcss"] and len(sys.argv) == 3:
        # 받아 둔 jsDelivr CSS로 다시 만든다: curl -o /tmp/d.css <CDN>/dist/web/static/pretendard-dynamic-subset.css
        out = ASSETS / "pretendard.css"
        out.write_text(build_font_css(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
    else:
        print(__doc__)
