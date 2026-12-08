#!/usr/bin/env python3
"""IndexNow로 바뀐 주소를 검색엔진(Bing, Naver, Yandex, Seznam 등 IndexNow 참여 엔진)에 알린다(2026-12-08).

  python3 -I tools/indexnow.py                     알릴 주소만 보여 준다(보내지 않음)
  python3 -I tools/indexnow.py --since 2026-12-08  sitemap.xml의 lastmod가 이 날 이후인 주소만
  python3 -I tools/indexnow.py --submit [--since …]  실제로 보낸다(api.indexnow.org, 한 번에 최대 10,000개)

- 키는 저장소 루트의 <32자 16진수>.txt 파일이다(파일 내용 = 키). 배포된 사이트에서 그 파일이 열려야 엔진이 받아 준다.
- 보내는 것은 공개 주소 목록뿐이다. 계정·API 키는 필요 없다. Google은 IndexNow를 쓰지 않는다(Search Console의 sitemap 제출로).
- 배포가 끝난 뒤(새 주소가 200일 때) 보낸다. 같은 주소를 자주 다시 보내지 않는다.
- 보내지 않는다(2026-12-08 결정). 새 글 절차에도 넣지 않는다. 결정이 바뀌기 전에는 --submit 하지 않는다.
"""
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOST = "fieldbook-wiki.pages.dev"
ENDPOINT = "https://api.indexnow.org/indexnow"


def key():
    ks = [p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem) and p.read_text().strip() == p.stem]
    if len(ks) != 1:
        raise SystemExit(f"키 파일(<32자 16진수>.txt)이 하나여야 해요: {[p.name for p in ks]}")
    return ks[0].stem


def urls(since=None):
    xml = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    out = []
    for block in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>(.*?)</loc>", block).group(1)
        lm = re.search(r"<lastmod>(.*?)</lastmod>", block)
        if since and (not lm or lm.group(1) < since):
            continue
        out.append(loc)
    return out


def main(argv):
    since = argv[argv.index("--since") + 1] if "--since" in argv else None
    k, us = key(), urls(since)
    print(f"key {k}, {len(us)} URLs" + (f" (lastmod >= {since})" if since else ""))
    for u in us[:20]:
        print("  " + u)
    if len(us) > 20:
        print(f"  … {len(us) - 20} more")
    if "--submit" not in argv:
        print("dry run: nothing sent (add --submit to send)")
        return 0
    body = json.dumps({"host": HOST, "key": k, "keyLocation": f"https://{HOST}/{k}.txt", "urlList": us[:10000]}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow", r.status, r.read()[:300].decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        print("IndexNow", e.code, e.read()[:300].decode("utf-8", "replace"))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
