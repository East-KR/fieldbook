"""Normalize the byline of Fieldbook posts: no publish date, and the order "link · 읽는 데 N분 · version · LLM links".

python3 -I tools/fix_byline.py [site/<post>.html ...]   (default: every dated post in site/)

Owner preference (2026-12-04): the creation date is not shown on the human site. The date stays in the file name
and in the wiki metadata (as-of), where LLMs need it. Idempotent: running it twice changes nothing.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = re.compile(r"\s*<span>\d{4}년 \d{1,2}월 \d{1,2}일</span>")
READ = re.compile(r"\s*<span>읽는 데 \d+분</span>")
FIRST_LINK = re.compile(r'(\s*<a (?![^>]*class="llm")[^>]*>.*?</a>)', re.S)


def fix(html):
    m = re.search(r'(<div class="byline">)(.*?)(</div>)', html, re.S)
    if not m:
        return html
    body = DATE.sub("", m.group(2))
    r = READ.search(body)
    if r:
        read = r.group(0)
        rest = body[:r.start()] + body[r.end():]
        link = FIRST_LINK.search(rest)
        if link:
            body = rest[:link.end()] + read + rest[link.end():]
        else:
            body = read + rest
    return html[:m.start(2)] + body + html[m.end(2):]


def main():
    files = [pathlib.Path(a) for a in sys.argv[1:]] or sorted((ROOT / "site").glob("[0-9][0-9][0-9][0-9]-*.html"))
    changed = 0
    for f in files:
        s = f.read_text(encoding="utf-8")
        t = fix(s)
        if t != s:
            f.write_text(t, encoding="utf-8")
            changed += 1
            print("fixed", f.name)
    print(f"{changed} of {len(files)} posts changed")


if __name__ == "__main__":
    main()
