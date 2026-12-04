#!/usr/bin/env python3
"""글마다 채팅창에 먼저 보여 줄 질문을 모아 site/assets/ask-questions.json을 만든다.

  python3 -I tools/build_questions.py

summaries/<글>.json의 "questions"(그 글에 맞는 질문 4개, 24자 안팎)를 읽는다. 없는 글은 빠지고,
채팅창(site/assets/ask.js)은 그런 글에 공통 질문을 보여 준다.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
out = {}
for f in sorted((ROOT / "summaries").glob("[0-9]*.json")):
    q = [str(x).strip() for x in json.loads(f.read_text(encoding="utf-8")).get("questions", []) if str(x).strip()]
    if q:
        out[f.stem] = q[:4]
dest = ROOT / "site" / "assets" / "ask-questions.json"
dest.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
print(f"{len(out)} posts -> {dest.relative_to(ROOT)}")
