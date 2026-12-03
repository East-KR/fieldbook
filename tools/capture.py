"""Headless screenshots for OSS analysis reports.

Run with:
  uv run --quiet --with playwright==1.63.0 python -I capture.py url  <url> <out.png> [--width 1280] [--height 800] [--full] [--wait 1500] [--selector CSS]
  uv run --quiet --with playwright==1.63.0 python -I capture.py html <file.html> <out.png> [same options]
  uv run --quiet --with playwright==1.63.0 python -I capture.py term <output.txt> <out.png> --cmd "<command as typed>" [--title "..."] [--max-lines 60]

`term` renders the real output of a command (saved to a text file) as a terminal window.
Never retype or invent output: pass the file the command actually wrote.
"""
import argparse, html, pathlib, re, sys
from playwright.sync_api import sync_playwright

ANSI = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*\x07")

TERM_PAGE = """<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:#fff;padding:24px;font:14px/1.6 "SF Mono",Menlo,monospace}}
.win{{background:#fbfbfc;color:#24292f;border:1px solid #e3e3e8;border-radius:10px;overflow:hidden;max-width:{width}px}}
.bar{{background:#f1f1f4;color:#6a6a72;padding:8px 14px;font:12px system-ui,sans-serif;display:flex;gap:8px;align-items:center;border-bottom:1px solid #e3e3e8}}
.dot{{width:11px;height:11px;border-radius:50%;display:inline-block}}
pre{{margin:0;padding:16px 18px;white-space:pre-wrap;word-break:break-word}}
.cmd{{color:#0a7d3b;font-weight:600}}.cmd::before{{content:"$ ";color:#8a8a90}}.more{{color:#8a8a90}}
</style><div class="win"><div class="bar"><span class="dot" style="background:#ff5f57"></span><span class="dot" style="background:#febc2e"></span><span class="dot" style="background:#28c840"></span><span>{title}</span></div><pre><span class="cmd">{cmd}</span>
{body}</pre></div>"""


def shoot(target, out, a, is_html=False):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": a.width, "height": a.height}, device_scale_factor=2)
        if is_html:
            pg.goto(pathlib.Path(target).resolve().as_uri())
        else:
            pg.goto(target, wait_until="networkidle", timeout=60000)
        if a.wait:
            pg.wait_for_timeout(a.wait)
        if a.selector:
            pg.locator(a.selector).first.screenshot(path=out)
        else:
            pg.screenshot(path=out, full_page=a.full)
        b.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["url", "html", "term"])
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=800)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--wait", type=int, default=0)
    ap.add_argument("--selector")
    ap.add_argument("--cmd", default="")
    ap.add_argument("--title", default="Terminal")
    ap.add_argument("--max-lines", type=int, default=60)
    a = ap.parse_args()
    if a.mode == "url":
        shoot(a.src, a.out, a)
    elif a.mode == "html":
        shoot(a.src, a.out, a, is_html=True)
    else:
        text = ANSI.sub("", pathlib.Path(a.src).read_text(encoding="utf-8", errors="replace")).rstrip("\n")
        lines = text.split("\n")
        extra = ""
        if len(lines) > a.max_lines:
            extra = f'\n<span class="more">… {len(lines) - a.max_lines}줄 생략</span>'
            lines = lines[: a.max_lines]
        page = TERM_PAGE.format(width=min(a.width, 1100) - 48, title=html.escape(a.title), cmd=html.escape(a.cmd), body=html.escape("\n".join(lines)) + extra)
        tmp = pathlib.Path(a.out).with_suffix(".term.html")
        tmp.write_text(page, encoding="utf-8")
        a.selector = a.selector or ".win"
        a.width = min(a.width, 1100)
        shoot(str(tmp), a.out, a, is_html=True)
        tmp.unlink()
    print("saved", a.out)


if __name__ == "__main__":
    sys.exit(main())
