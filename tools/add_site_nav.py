"""Add the site menu (MCP 연결, 주제 요청) and the request popup script to Fieldbook posts.

python3 -I tools/add_site_nav.py [site/<post>.html ...]   (default: every dated post in site/ and tools/template.html)
Idempotent. The popup and menu styles live in site/assets/request.js.
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OLD = '<nav class="nav"><a href="index.html">← Fieldbook</a></nav>'
NEW = ('<nav class="nav fb-nav"><a href="index.html">← Fieldbook</a><span class="fb-navlinks">'
       '<a href="connect.html">MCP 연결</a><button type="button" data-fb-request>주제 요청</button></span></nav>')
SCRIPT = '<script src="assets/request.js" defer></script>\n</body>'


def fix(s):
    if OLD in s:
        s = s.replace(OLD, NEW)
    if 'src="assets/request.js"' not in s and "</body>" in s:
        i = s.rindex("</body>")
        s = s[:i] + SCRIPT + s[i + len("</body>"):]
    return s


def main():
    files = [pathlib.Path(a) for a in sys.argv[1:]] or sorted((ROOT / "site").glob("[0-9][0-9][0-9][0-9]-*.html")) + [ROOT / "tools" / "template.html"]
    n = 0
    for f in files:
        s = f.read_text(encoding="utf-8")
        t = fix(s)
        if t != s:
            f.write_text(t, encoding="utf-8")
            n += 1
    print(f"{n} of {len(files)} files changed")


if __name__ == "__main__":
    main()
