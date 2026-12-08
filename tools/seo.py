"""Fieldbook 검색·AI 검색 노출용 머리 태그와 sitemap.xml (2026-12-08, claude-seo로 점검한 뒤 더함).

tools/i18n.py build가 부른다(tools/build_index.py 끝에서 돈다). 따로 부를 일은 없다.

- head_tags(page, key, lang, avail, dates): 한 페이지의 <head>에 넣을 태그 문자열.
  메타 설명(없을 때만), Open Graph·Twitter 카드, 글의 마크다운 원문 링크(한국어 글), JSON-LD.
  i18n.py가 canonical·hreflang과 같은 <!--fb-i18n--> 덩어리 안에 넣는다. 그 덩어리는 번역 조각을 뽑기 전에
  strip_blocks()가 빼므로, 여기서 넣은 글자는 번역 거리가 되지 않는다. 번역 페이지는 번역된 h1과 p.sub에서
  다시 만든다(그래서 언어마다 그 언어의 설명이 들어간다).
- 화면에는 아무것도 보이지 않는다. 날짜(datePublished·dateModified)는 JSON-LD와 sitemap 안에만 있다(오너: 화면에 날짜 없음).
- dateModified·lastmod는 git 날짜로 잡는다: 한국어 글은 파일 이름 날짜, wiki/sources/<글>.md, summaries/<글>.json의
  마지막 커밋 날짜 중 가장 늦은 것, 번역은 거기에 i18n/<lang>/<글>.json을 더한다. 페이지 HTML 자신의 날짜는 쓰지 않는다
  (태그를 넣으면 HTML이 바뀌어 날짜가 또 바뀌는 고리를 피한다). 아직 커밋하지 않은 파일은 오늘 날짜다.
- write_sitemap(avail, dates): 저장소 루트 sitemap.xml. 모든 언어 페이지와 xhtml:link hreflang, lastmod.
  robots.txt(손으로 둔 파일)가 이 주소를 알린다.
"""
import datetime
import html as H
import json
import pathlib
import re
import subprocess

TOOLS = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS.parent
SITE = ROOT / "site"
ORIGIN = "https://fieldbook-wiki.pages.dev"
NAME = "Fieldbook"
AUTHOR = {"@type": "Person", "@id": ORIGIN + "/#east", "name": "East", "url": "https://github.com/East-KR"}
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
HTML_LANG = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hans"}
OG_LOCALE = {"ko": "ko_KR", "en": "en_US", "ja": "ja_JP", "zh": "zh_CN"}
DEFAULT_IMAGE = ("/site/assets/og.png", 1200, 630)
THUMB_SIZE = (800, 450)  # build_index.py 카드 썸네일(fbimg.make_thumb)
POST = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$")
ALL = ("ko", "en", "ja", "zh")


def _text(fragment):
    fragment = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", fragment, flags=re.S)
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def _attr(s):
    return H.escape(s, quote=True)


def page_path(key, lang):
    base = "/site/" if lang == "ko" else f"/{lang}/site/"
    return base if key == "index" else base + key


# ── 날짜 ──────────────────────────────────────────────────────────

def git_dates():
    """{저장소 기준 경로: 'YYYY-MM-DD'} 마지막 커밋 날짜. 아직 커밋하지 않았거나 바뀐 파일은 오늘. git 밖이면 {}."""
    specs = ["wiki/sources", "summaries", "i18n", "site/connect.html"]
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotepath=false", "log", "--format=%x00%cs",
                            "--name-only", "--no-renames", "--", *specs], capture_output=True, text=True, check=False)
        st = subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotepath=false", "status", "--porcelain",
                             "--untracked-files=all", "--", *specs], capture_output=True, text=True, check=False)
    except OSError:
        return {}
    if r.returncode != 0:
        return {}
    out, cur = {}, None
    for line in r.stdout.splitlines():
        if line.startswith("\x00"):
            cur = line[1:].strip()
        elif line.strip() and cur:
            out.setdefault(line.strip(), cur)
    today = datetime.date.today().isoformat()
    for line in st.stdout.splitlines():
        path = line[3:].strip().strip('"')
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        out[path] = today
    return out


def modified(key, lang, gd):
    """그 페이지 내용이 마지막으로 바뀐 날(위 규칙). 모르면 None."""
    if POST.match(key):
        ds = [key[:10], gd.get(f"wiki/sources/{key}.md"), gd.get(f"summaries/{key}.json")]
    elif key == "connect":
        ds = [gd.get("site/connect.html")]
    else:
        return None
    if lang != "ko":
        ds.append(gd.get(f"i18n/{lang}/{key}.json"))
    ds = [d for d in ds if d]
    return max(ds) if ds else None


# ── 머리 태그 ─────────────────────────────────────────────────────

def _image(key, page):
    """(절대 주소, 너비, 높이). 글은 목록 카드 썸네일(site/img/<글>/t1-*.webp), 없으면 사이트 기본 그림."""
    if POST.match(key):
        ts = sorted((SITE / "img" / key).glob("t1-*.webp"))
        if ts:
            return (f"{ORIGIN}/site/img/{key}/{ts[0].name}",) + THUMB_SIZE
    return (ORIGIN + DEFAULT_IMAGE[0],) + DEFAULT_IMAGE[1:]


def _outside_block(page):
    return re.sub(r"<!--fb-i18n-->.*?<!--/fb-i18n-->", "", page, flags=re.S)


def head_tags(page, key, lang, avail, dates):
    """page: 그 페이지의 HTML(번역 페이지면 번역된 HTML). avail: {lang: 번역된 페이지 key 집합}. dates: git_dates()."""
    if not page or key == "template":
        return ""
    body = _outside_block(page)
    url = ORIGIN + page_path(key, lang)
    langs = [l for l in ALL if l == "ko" or key in avail.get(l, ())]
    m = re.search(r'<meta name="description" content="([^"]*)"', body)
    desc = H.unescape(m.group(1)) if m else ""
    art = re.search(r"<article>(.*?)</article>", body, re.S)
    title = ""
    if art:
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", art.group(1), re.S)
        title = _text(h1.group(1)) if h1 else ""
        if not desc:
            sub = re.search(r'<p class="sub">(.*?)</p>', art.group(1), re.S)
            desc = _text(sub.group(1)) if sub else ""
    if not title:
        t = re.search(r"<title>(.*?)</title>", body, re.S)
        title = _text(t.group(1)) if t else NAME
    out = []
    if not m and desc:
        out.append(f'<meta name="description" content="{_attr(desc)}">')
    is_post = bool(POST.match(key))
    img, iw, ih = _image(key, body)
    og = [("og:type", "article" if is_post else "website"), ("og:site_name", NAME), ("og:title", title),
          ("og:description", desc), ("og:url", url), ("og:locale", OG_LOCALE[lang])]
    og += [("og:locale:alternate", OG_LOCALE[l]) for l in langs if l != lang]
    og += [("og:image", img), ("og:image:width", str(iw)), ("og:image:height", str(ih))]
    out += [f'<meta property="{k}" content="{_attr(v)}">' for k, v in og if v]
    out.append('<meta name="twitter:card" content="summary_large_image">')
    if is_post and lang == "ko" and (ROOT / "wiki" / "sources" / f"{key}.md").exists():
        out.append(f'<link rel="alternate" type="text/markdown" href="/wiki/sources/{key}.md" title="Markdown">')
    out.append('<script type="application/ld+json">' + _jsonld(body, key, lang, langs, url, title, desc, img, dates)
               .replace("</", "<\\/") + "</script>")
    return "\n".join(out)


def _jsonld(body, key, lang, langs, url, title, desc, img, dates):
    site = {"@type": "WebSite", "@id": ORIGIN + "/#website", "name": NAME, "url": ORIGIN + "/site/"}
    if POST.match(key):
        art = re.search(r"<article>(.*?)</article>", body, re.S)
        a = art.group(1) if art else ""
        tags = [_text(t) for t in re.findall(r'<span class="tag">(.*?)</span>', a, re.S)]
        repo = re.search(r"github\.com/([\w.-]+/[\w.-]+)", a)
        d = {"@context": "https://schema.org", "@type": "BlogPosting", "@id": url + "#article", "url": url,
             "mainEntityOfPage": url, "headline": title[:110], "description": desc, "inLanguage": HTML_LANG[lang],
             "datePublished": key[:10]}
        mod = modified(key, lang, dates)
        if mod:
            d["dateModified"] = max(mod, key[:10])
        d.update({"author": AUTHOR, "publisher": AUTHOR, "license": LICENSE, "image": img, "isPartOf": site})
        if tags:
            d["keywords"] = ", ".join(tags)
        if repo:
            r = repo.group(1).rstrip(".")
            d["about"] = {"@type": "SoftwareSourceCode", "name": r.split("/")[1], "codeRepository": f"https://github.com/{r}"}
        if lang != "ko":
            d["translationOfWork"] = {"@id": ORIGIN + page_path(key, "ko") + "#article"}
        else:
            tr = [{"@id": ORIGIN + page_path(key, l) + "#article", "inLanguage": HTML_LANG[l]} for l in langs if l != "ko"]
            if tr:
                d["workTranslation"] = tr
        del d["@context"]
        crumbs = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": NAME, "item": ORIGIN + page_path("index", lang)},
            {"@type": "ListItem", "position": 2, "name": title[:110], "item": url}]}
        return json.dumps({"@context": "https://schema.org", "@graph": [d, crumbs]}, ensure_ascii=False, separators=(",", ":"))
    graph = [dict(site, description=desc if key == "index" else None, inLanguage=[HTML_LANG[l] for l in ALL],
                  publisher={"@id": AUTHOR["@id"]}, license=LICENSE),
             AUTHOR,
             {"@type": "CollectionPage" if key == "index" else "WebPage", "@id": url, "url": url, "name": title,
              "description": desc, "inLanguage": HTML_LANG[lang], "isPartOf": {"@id": site["@id"]}}]
    graph[0] = {k: v for k, v in graph[0].items() if v is not None}
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


# ── sitemap.xml ───────────────────────────────────────────────────

def write_sitemap(keys, avail, dates):
    """keys: 한국어 페이지 key(connect와 글). 목록(index)은 따로 넣는다. 바뀌었으면 True."""
    rows = []
    post_dates = [modified(k, "ko", dates) or k[:10] for k in keys if POST.match(k)]
    for key in ["index"] + list(keys):
        langs = [l for l in ALL if l == "ko" or key in avail.get(l, ())]
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{HTML_LANG[l]}" href="{ORIGIN}{page_path(key, l)}"/>'
                       for l in langs) if len(langs) > 1 else ""
        if alts and "en" in langs:
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{ORIGIN}{page_path(key, "en")}"/>'
        for l in langs:
            if key == "index":
                lm = max(post_dates) if post_dates else None
            else:
                lm = modified(key, l, dates)
                if lm and POST.match(key):
                    lm = max(lm, key[:10])
            lastmod = f"\n    <lastmod>{lm}</lastmod>" if lm else ""
            rows.append(f"  <url>\n    <loc>{ORIGIN}{page_path(key, l)}</loc>{lastmod}{alts}\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    p = ROOT / "sitemap.xml"
    if p.exists() and p.read_text(encoding="utf-8") == xml:
        return False
    p.write_text(xml, encoding="utf-8")
    return True
