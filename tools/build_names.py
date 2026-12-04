#!/usr/bin/env python3
"""글 찾기 목록(왼쪽 아래 버튼)에 쓸 이름표를 만든다: site/assets/post-names.json

  python3 -I tools/build_names.py

summaries/names.tsv("<이름(날짜 뺀 글 파일 이름)>\t<도구 이름이나 핵심 낱말>")와 site/의 글 제목을 묶는다.
이름이 없는 글은 제목의 쉼표 앞부분을 쓴다. 새 글을 쓰면 names.tsv에 한 줄을 더한다
(오픈소스면 그 이름, 개념 글이면 핵심 낱말이나 짧은 문구).
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
names = {}
for line in (ROOT / "summaries" / "names.tsv").read_text(encoding="utf-8").splitlines():
    if "\t" in line:
        k, v = line.split("\t", 1)
        names[k.strip()] = v.strip()
out = []
for f in sorted((ROOT / "site").glob("[0-9][0-9][0-9][0-9]-*.html")):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", f.read_text(encoding="utf-8"), re.S)
    title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else f.stem
    key = f.stem[11:]
    if key not in names:
        print(f"! names.tsv에 없음: {key} (제목 앞부분을 씀)")
    out.append({"slug": f.stem, "name": names.get(key) or re.split(r",|, ", title)[0].strip(), "title": title})
dest = ROOT / "site" / "assets" / "post-names.json"
dest.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
print(f"{len(out)} posts -> {dest.relative_to(ROOT)}")
