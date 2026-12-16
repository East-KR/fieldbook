"""Normalize the byline of Fieldbook posts: no publish date, and the order "links · 읽는 데 N분 · 조회 N · version · LLM links".

python3 -I tools/fix_byline.py [site/<post>.html ...]   (default: every dated post in site/)

Owner preference (2026-12-04): the creation date is not shown on the human site. The date stays in the file name
and in the wiki metadata (as-of), where LLMs need it. Idempotent: running it twice changes nothing.

View count (2026-12-08): right after "읽는 데 N분" it keeps an empty slot <span class="fb-vc" data-fb-views="<post>">
and adds <script src="assets/counter.js" defer> before </body>. counter.js (server: functions/api/views.js, D1) counts
the view and fills the slot after the page loads. The slot has a fixed width from the start (site.css), so the number
arriving later does not push the byline. html2md ignores the empty slot, so wiki sources do not change.

Several links (2026-12-16): "읽는 데 N분" and the slot go after the last plain link, so all links stay together in front
(3 of the 5 posts with two or more links were written that way). Before, they went after the first link only, and
the script kept moving the second link of those posts behind the view count.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = re.compile(r"\s*<span>\d{4}년 \d{1,2}월 \d{1,2}일</span>")
READ = re.compile(r"\s*<span>읽는 데 \d+분</span>")
LINK = re.compile(r'(\s*<a (?![^>]*class="llm")[^>]*>.*?</a>)', re.S)
SLOT = re.compile(r'\s*<span class="fb-vc"[^>]*></span>')
SCRIPT = '<script src="assets/counter.js" defer></script>'


def fix(html, slug=None):
    m = re.search(r'(<div class="byline">)(.*?)(</div>)', html, re.S)
    if not m:
        return html
    body = SLOT.sub("", DATE.sub("", m.group(2)))
    slot = f'<span class="fb-vc" data-fb-views="{slug}"></span>' if slug else ""
    r = READ.search(body)
    if r:
        read = r.group(0)
        if slot:
            read += read[:len(read) - len(read.lstrip())] + slot
        rest = body[:r.start()] + body[r.end():]
        links = list(LINK.finditer(rest))
        if links:
            end = links[-1].end()
            body = rest[:end] + read + rest[end:]
        else:
            body = read + rest
    elif slot:
        body = body.rstrip() + "\n    " + slot + "\n  "
    html = html[:m.start(2)] + body + html[m.end(2):]
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import assets  # noqa: E402  (버전 이름 counter.<해시>.js도 있는 것으로 본다)
    if slug and not assets.has_ref(html, "counter.js") and "</body>" in html:
        i = html.rindex("</body>")
        html = html[:i] + SCRIPT + "\n" + html[i:]
    return html


def main():
    files = [pathlib.Path(a) for a in sys.argv[1:]] or sorted((ROOT / "site").glob("[0-9][0-9][0-9][0-9]-*.html"))
    changed = 0
    for f in files:
        s = f.read_text(encoding="utf-8")
        t = fix(s, f.stem)
        if t != s:
            f.write_text(t, encoding="utf-8")
            changed += 1
            print("fixed", f.name)
    print(f"{changed} of {len(files)} posts changed")


if __name__ == "__main__":
    main()
