"""글의 그림을 site/img/<글>/로 빼고 <img>를 그 경로로 바꾼다(그림을 HTML 안에 넣지 않는다).

python3 -I tools/embed.py <draft.html> site/<날짜>-<이름>.html   # 초안의 로컬 그림(src="shots/x.png")을 넣어 글을 만든다
python3 -I tools/embed.py site/<글>.html [...]                  # 이미 있는 글을 제자리에서 고친다(data: 그림 → 파일)
python3 -I tools/embed.py --all                                  # site/의 모든 글
(-v를 붙이면 그림마다 원래 크기 → 파일 이름, 크기, 고른 형식을 찍는다)

- 그림 위치·이름·형식 규칙은 tools/fbimg.py 맨 위에 있다: site/img/<글 파일 이름>/<내용 해시 16자>.<webp|png|jpg|svg>,
  PNG·JPEG는 무손실/손실 WebP·원본 중 가장 작은 것(손실은 글자 보존 검사를 통과할 때만).
- <img>에 width/height, 첫 그림 말고는 loading="lazy", 모두 decoding="async"를 넣는다. alt·캡션은 그대로.
- 그 글 폴더에서 더는 쓰지 않는 그림은 지운다(목록 썸네일 t*- 파일은 build_index.py가 맡는다).
- http(s) 그림은 건드리지 않는다. 글에는 핫링크하지 말고 내려받아 shots/에 둔 뒤 로컬 경로로 쓴다.
- Pillow·numpy가 필요하다. 없으면 uv로 알아서 다시 띄운다.
끝나면 쓴 글의 크기와 그림 수를 출력하고, 빠진 그림이나 10KB 넘는 data: 그림이 남으면 exit 1.
"""
import concurrent.futures as cf
import hashlib
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fbimg  # noqa: E402

fbimg.ensure_deps()


class Precomputed:
    """미리 병렬로 줄여 둔 결과를 rewrite()에 넘기는 map."""

    def __init__(self, done):
        self.done = done

    def map(self, fn, items):
        return [self.done[hashlib.sha256(b).hexdigest()].result() for b in items]


def targets(argv):
    if argv == ["--all"]:
        return [(f, f) for f in sorted(fbimg.SITE.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-*.html"))]
    if len(argv) == 2 and pathlib.Path(argv[1]).resolve().parent == fbimg.SITE and pathlib.Path(argv[0]).resolve().parent != fbimg.SITE:
        return [(pathlib.Path(argv[0]), pathlib.Path(argv[1]))]
    return [(pathlib.Path(a), pathlib.Path(a)) for a in argv]


def main(argv):
    verbose = "-v" in argv
    argv = [a for a in argv if a != "-v"]
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    pairs = targets(argv)
    bad = 0
    for src, dst in pairs:
        if dst.resolve().parent != fbimg.SITE:
            print(f"! 결과는 site/ 바로 아래 글이어야 해요: {dst}")
            return 2
    pages = [(src, dst.resolve(), src.read_text(encoding="utf-8")) for src, dst in pairs]
    with cf.ProcessPoolExecutor(max_workers=os.cpu_count()) as pool:
        done = {}
        for src, dst, page in pages:
            jobs, _ = fbimg.collect(page, src.resolve().parent)
            for _, data, _ in jobs:
                if data is not None:
                    key = hashlib.sha256(data).hexdigest()
                    if key not in done:
                        done[key] = pool.submit(fbimg.optimize, data)
        pre = Precomputed(done)
        for src, dst, page in pages:
            stem = dst.stem
            out, missing, used = fbimg.rewrite(page, stem, src.resolve().parent, pool=pre, log=print if verbose else None)
            if out != page or src.resolve() != dst:
                dst.write_text(out, encoding="utf-8")
            gone = fbimg.prune(stem, used)
            big = fbimg.big_data_uris(out)
            size = dst.stat().st_size
            imgs = sum(p.stat().st_size for p in used)
            print(f"wrote site/{dst.name} ({size/1024:.0f} KB HTML, {len(used)} images {imgs/1048576:.2f} MB in site/img/{stem}/"
                  + (f", removed {len(gone)} unused" if gone else "") + ")")
            if missing:
                print("  MISSING images:", ", ".join(missing))
                bad = 1
            if big:
                print(f"  ! data: 그림이 {len(big)}개 남았어요(10KB 넘음). <img src> 밖(CSS·JSON 등)에 있는 그림인지 보세요.")
                bad = 1
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
