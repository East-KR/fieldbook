"""Add the site menu (MCP 연결, 주제 요청) and the request popup script to Fieldbook posts.

python3 -I tools/add_site_nav.py [site/<post>.html ...]   (default: every dated post in site/ and tools/template.html)
Also adds the favicon links and the logo mark in the nav. Idempotent. The popup and menu styles live in site/assets/request.js.
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OLD = '<nav class="nav"><a href="index.html">← Fieldbook</a></nav>'
NEW = ('<nav class="nav fb-nav"><a href="index.html">← Fieldbook</a><span class="fb-navlinks">'
       '<a href="connect.html">MCP 연결</a><button type="button" data-fb-request>주제 요청</button></span></nav>')
SCRIPT = '<script src="assets/request.js" defer></script>\n</body>'
ICON = ('<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n'
        '<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">')
MARK = '<img class="fb-logo" src="assets/logo.svg" alt="" width="22" height="22">'


def fix(s):
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import assets  # noqa: E402  (버전 이름 site.<해시>.css, request.<해시>.js도 있는 것으로 본다)
    if OLD in s:
        s = s.replace(OLD, NEW)
    if not assets.has_ref(s, "site.css") and "</head>" in s:
        s = s.replace("</head>", '<link rel="stylesheet" href="assets/site.css">\n</head>', 1)
    if 'rel="preconnect"' not in s and "<!--fb-font-->" not in s:
        s = s.replace('<link rel="stylesheet" href="https://cdn.jsdelivr.net', '<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>\n<link rel="stylesheet" href="https://cdn.jsdelivr.net', 1)
    if 'rel="icon"' not in s and "</head>" in s:
        s = s.replace("</head>", ICON + "\n</head>", 1)
    if "fb-logo" not in s:
        s = s.replace('<a href="index.html">← Fieldbook</a>', '<a href="index.html" class="fb-home">' + MARK + 'Fieldbook</a>', 1)
    if '<span class="fb-navlinks"><a href="connect.html">' in s:
        s = s.replace('<span class="fb-navlinks"><a href="connect.html">', '<span class="fb-navlinks"><a href="index.html">글 목록</a><a href="connect.html">', 1)
    if not assets.has_ref(s, "request.js") and "</body>" in s:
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
