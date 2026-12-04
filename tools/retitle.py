#!/usr/bin/env python3
"""글 제목(<title>과 <h1>)을 짧은 제목으로 바꾼다.

  python3 -I tools/retitle.py work/_titles/titles.tsv [site/<글>.html ...]

titles.tsv: 한 줄에 "<글 파일 이름(확장자 없이)>\t<새 제목>". 글을 주지 않으면 표에 있는 글을 모두 바꾼다.
제목은 30자 안팎으로, 도구 이름과 핵심 하나만.
바꾼 뒤 html2md, build_index, build_llms, build_mcp_index를 다시 돌린다.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    table = {}
    for line in pathlib.Path(argv[1]).read_text(encoding="utf-8").splitlines():
        if line.strip():
            k, v = line.split("\t", 1)
            table[k.strip()] = v.strip()
    files = [pathlib.Path(a) for a in argv[2:]] or [ROOT / "site" / f"{k}.html" for k in table]
    n = 0
    for f in files:
        t = table.get(f.stem)
        if not t:
            print(f"! no title for {f.stem}")
            continue
        s = f.read_text(encoding="utf-8")
        e = html.escape(t, quote=False)
        new = re.sub(r"<title>.*?</title>", f"<title>{e}</title>", s, count=1, flags=re.S)
        new = re.sub(r"<h1([^>]*)>.*?</h1>", lambda m: f"<h1{m.group(1)}>{e}</h1>", new, count=1, flags=re.S)
        if new != s:
            f.write_text(new, encoding="utf-8")
            n += 1
    print(f"{n} of {len(files)} files retitled")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
