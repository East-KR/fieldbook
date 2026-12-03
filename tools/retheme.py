"""Bring existing posts up to the current template: its <style>, the .layout wrapper with the TOC aside, and the TOC script.

python3 -I tools/retheme.py site/<date>-<name>.html [...]
Safe to run again: it replaces the style and script each time and wraps the article only once.
"""
import pathlib, re, sys

TPL = pathlib.Path(__file__).with_name("template.html").read_text(encoding="utf-8")
STYLE = re.search(r"<style>.*?</style>", TPL, re.S).group(0)
SCRIPT = re.search(r"<script>.*?</script>", TPL, re.S).group(0)

for name in sys.argv[1:]:
    p = pathlib.Path(name)
    s = p.read_text(encoding="utf-8")
    if s.count("<style>") != 1 or s.count("<article>") != 1:
        print("SKIP (unexpected structure):", p)
        continue
    s = re.sub(r"<style>.*?</style>", lambda m: STYLE, s, count=1, flags=re.S)
    if '<div class="layout">' not in s:
        s = s.replace("<article>", '<div class="layout">\n<article>', 1)
        s = s.replace("</article>", '</article>\n<aside class="toc" aria-label="목차"></aside>\n</div>', 1)
    s = re.sub(r"\n?<script>\n\{\nconst art=.*?</script>", "", s, flags=re.S)
    s = s.replace("</body>", "\n" + SCRIPT + "\n</body>", 1)
    s = s.replace("← OSS 써보기 목록으로", "← Fieldbook 목록으로").replace("← OSS 써보기<", "← Fieldbook<")
    stem = p.stem if p.name != "report.html" else p.parent.name
    if stem[:4].isdigit() and 'class="llm"' not in s:
        tool = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)
        tool = re.sub(r"-src$", "", tool)
        src = stem if stem[:4].isdigit() else None
        links = f'\n    <a class="llm" href="../wiki/sources/{src}.md">LLM용 마크다운</a>\n    <a class="llm" href="../wiki/entities/{tool}.md">위키 노드</a>\n  </div>'
        s = re.sub(r'(<div class="byline">.*?)\n  </div>', lambda m: m.group(1) + links, s, count=1, flags=re.S)
    if '<meta name="color-scheme"' not in s:
        s = s.replace('<meta name="viewport"', '<meta name="color-scheme" content="light">\n<meta name="viewport"', 1)
    p.write_text(s, encoding="utf-8")
    print("updated", p)
