"""Convert Fieldbook posts (site/*.html) into wiki sources (wiki/sources/*.md).

uv run --quiet --with markdownify python -I tools/html2md.py [site/<file>.html ...]
With no arguments it converts every dated post in site/. The markdown keeps the article text, code
and real outputs; images become one-line placeholders with their caption. Frontmatter carries
title, date, repo, tags and reading time so an agent can filter without opening the body.
"""
import html, json, pathlib, re, sys
from markdownify import markdownify

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE, OUT = ROOT / "site", ROOT / "wiki" / "sources"


def plain(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def summary_md(body):
    """요약 보기(.fb-summary, tools/summary.py)를 '## 요약' 절로 바꾼다. 보기 토글과 버튼은 뺀다."""
    body = re.sub(r"<!--fb-viewbar-->.*?<!--/fb-viewbar-->", "", body, flags=re.S)
    body = re.sub(r'<div class="fb-viewbar"[^>]*>.*?</div>', "", body, flags=re.S)
    body = re.sub(r'<div class="fs-more">.*?</div>', "", body, flags=re.S)
    body = re.sub(r'<section class="fb-summary"[^>]*>', "<h2>요약</h2>", body)
    body = body.replace("</section>", "")
    body = re.sub(r'<p class="fs-h"[^>]*>(.*?)</p>', r"<h3>\1</h3>", body, flags=re.S)
    body = re.sub(r'<div class="fs-verdict[^"]*"><span class="fs-badge">(.*?)</span><p>(.*?)</p></div>',
                  r"<p><strong>판정: \1</strong> \2</p>", body, flags=re.S)
    body = re.sub(r'(<ul class="fs-facts">.*?</ul>)', lambda m: m.group(1).replace("</b>", "</b>: "), body, flags=re.S)
    body = re.sub(r'(<ol class="fs-flow[^"]*">.*?</ol>)', lambda m: m.group(1).replace("</b><span>", "</b>: <span>"), body, flags=re.S)
    body = re.sub(r'<div class="fs-num"><strong>(.*?)<em>(.*?)</em></strong><p>(.*?)</p></div>',
                  lambda m: f"<li>{(m.group(1) + ' ' + m.group(2)).strip()}: {m.group(3)}</li>", body, flags=re.S)
    body = re.sub(r'<div class="fs-nums">((?:\s*<li>.*?</li>)*)\s*</div>', r"<ul>\1</ul>", body, flags=re.S)
    body = re.sub(r'<b class="fs-name">(.*?)</b>', r"<p><strong>\1</strong></p>", body, flags=re.S)
    body = re.sub(r'<li><span class="st [a-z]+">(.*?)</span><b>(.*?)</b><p>(.*?)</p></li>', r"<li><strong>\2</strong> [\1]: \3</li>", body, flags=re.S)
    body = re.sub(r'<span class="lv [a-z]+">(.*?)</span><span>(.*?)</span>', r"[\1] \2", body, flags=re.S)
    return body


def convert(path):
    s = path.read_text(encoding="utf-8")
    a = re.search(r"<article>(.*?)</article>", s, re.S).group(1)
    title = plain(re.search(r"<h1[^>]*>(.*?)</h1>", a, re.S).group(1))
    sub = plain((re.search(r'<p class="sub">(.*?)</p>', a, re.S) or [None, ""])[1])
    tags = [plain(t) for t in re.findall(r'<span class="tag">(.*?)</span>', a, re.S)]
    minutes = int((re.search(r"읽는 데 (\d+)분", a) or [None, 0])[1])
    repo = re.search(r"github\.com/([\w.-]+/[\w.-]+)", a)
    a = re.sub(r'<a class="llm"[^>]*>.*?</a>', "", a, flags=re.S)
    byline = plain((re.search(r'<div class="byline">(.*?)</div>', a, re.S) or [None, ""])[1])
    body = a
    body = re.sub(r'<div class="tags">.*?</div>', "", body, flags=re.S)
    body = re.sub(r"<h1[^>]*>.*?</h1>", "", body, flags=re.S)
    body = re.sub(r'<p class="sub">.*?</p>', "", body, flags=re.S)
    body = re.sub(r'<div class="byline">.*?</div>', "", body, flags=re.S)
    body = re.sub(r'<div class="end">.*?</div>', "", body, flags=re.S)
    body = summary_md(body)

    def fig(m):
        alt = plain((re.search(r'alt="([^"]*)"', m.group(0)) or [None, ""])[1])
        cap = plain((re.search(r"<figcaption>(.*?)</figcaption>", m.group(0), re.S) or [None, ""])[1])
        return f"<p><em>[그림] {html.escape(cap or alt)}</em></p>"

    body = re.sub(r"<figure[^>]*>.*?</figure>", fig, body, flags=re.S)
    body = re.sub(r'<div class="tldr">\s*<strong>(.*?)</strong>', r"<h2>\1</h2><div>", body, flags=re.S)
    body = re.sub(r'<div class="callout">\s*<strong>(.*?)</strong>', r"<blockquote><p><strong>주의: \1</strong></p><p>", body, flags=re.S)
    body = re.sub(r'(<blockquote><p><strong>주의:.*?)</div>', r"\1</p></blockquote>", body, flags=re.S)
    body = re.sub(r'<pre class="out">', '<p><em>실행 결과</em></p><pre>', body)
    body = re.sub(r"<details>\s*<summary>(.*?)</summary>", r"<h2>\1</h2>", body, flags=re.S)
    body = body.replace("</details>", "")
    body = body.replace("<wbr>", "")
    md = markdownify(body, heading_style="ATX", bullets="-", code_language="")
    md = md.replace(str(pathlib.Path.home()) + "/", "~/")  # HOME_RE: no username in the wiki
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    slug = path.stem
    front = {
        "name": slug,
        "description": f"원문 글: {title}. {sub}",
        "metadata": {
            "type": "article",
            "title": title,
            "date": slug[:10],
            "repo": repo.group(1) if repo else "none",
            "tags": tags,
            "reading_minutes": minutes,
            "byline": byline,
            "human_page": f"../../site/{path.name}",
        },
    }
    fm = "---\n" + f"name: {slug}\n" + f"description: {json.dumps(front['description'], ensure_ascii=False)}\n" + "metadata:\n"
    for k, v in front["metadata"].items():
        fm += f"  {k}: {json.dumps(v, ensure_ascii=False)}\n"
    fm += "---\n\n"
    out = OUT / f"{slug}.md"
    out.write_text(fm + f"# {title}\n\n{sub}\n\n" + md + "\n", encoding="utf-8")
    return out


OUT.mkdir(parents=True, exist_ok=True)
files = [pathlib.Path(p) for p in sys.argv[1:]] or sorted(SITE.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-*.html"))
for f in files:
    o = convert(f)
    print(f"{o.relative_to(ROOT)}  {o.stat().st_size/1024:.0f} KB")
