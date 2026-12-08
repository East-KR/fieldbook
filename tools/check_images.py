"""Fieldbook 그림 검사: 그림이 다시 HTML 안으로 들어오거나, 깨지거나, 배포 한도를 넘지 않게 막는다.

python3 -I tools/check_images.py [site_dir] [--prune]

실패(exit 1)하는 것:
- site/ 아래 HTML에 10KB 넘는 data: 그림이 있다(그림은 tools/embed.py로 site/img/에 파일로 둔다. 아이콘 같은 작은 인라인 SVG는 괜찮다)
- <img src>나 목록 썸네일이 가리키는 로컬 파일이 없다
- site/img/ 그림에 width/height가 없다(그림이 뜰 때 화면이 밀린다)
- site/img/ 파일 이름의 해시가 내용과 다르다(내용 해시 이름이라 1년 immutable 캐시를 건다. 파일을 고쳐 쓰면 안 된다)
- 배포될 파일 하나가 25MiB를 넘거나, 파일 수가 20,000개를 넘는다(Cloudflare Pages 무료 한도)
알려만 주는 것: 어느 HTML도 쓰지 않는 site/img/ 파일(--prune이면 지운다).
"""
import hashlib, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fbimg  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
SITE = pathlib.Path(args[0]).expanduser().resolve() if args else fbimg.SITE
ROOT = SITE.parent
PRUNE = "--prune" in sys.argv
NAME = re.compile(r"^(t\d+-)?([0-9a-f]{%d})\.(webp|png|jpg|gif|svg)$" % fbimg.HASH_LEN)
FILE_MAX = 25 * 1024 * 1024
FILES_MAX = 20000
# 일부러 둔 data: 그림. extract-taste 글의 데모는 도구가 만든 결과물(index.html + canvas.js 두 파일)을 그대로 보여 준다.
ALLOW_DATA = {"site/assets/extract-taste/taste/pressroom/index.html"}


def no_scripts(s):
    """<script> 안(목록의 JSON, JS 문자열)은 지우되 줄 번호는 그대로 둔다."""
    return re.sub(r"(<script\b[^>]*>)(.*?)(</script>)", lambda m: m.group(1) + re.sub(r"[^\n]", " ", m.group(2)) + m.group(3), s, flags=re.S | re.I)

errors, notes, refs = [], [], set()
# 한국어 site/와 번역 페이지(/en/, /ja/, /zh/: tools/i18n.py build). 번역 페이지는 그림을 /site/img/로 같이 쓴다.
pages = sorted(SITE.rglob("*.html")) + sorted(p for lang in ("en", "ja", "zh") for p in (ROOT / lang).rglob("*.html"))


def resolve(f, src):
    return (ROOT / src.lstrip("/")).resolve() if src.startswith("/") else (f.parent / src).resolve()


for f in pages:
    rel = f.relative_to(ROOT).as_posix()
    raw = f.read_text(encoding="utf-8")
    for pos, n in fbimg.big_data_uris(raw):
        line = raw.count("\n", 0, pos) + 1
        if rel in ALLOW_DATA:
            notes.append(f"{rel}:{line}: data: 그림 {n/1024:.0f}KB (허용 목록)")
            continue
        errors.append(f"{rel}:{line}: data: 그림 {n/1024:.0f}KB가 HTML 안에 있어요. python3 -I tools/embed.py {rel}로 파일로 빼세요")
    s = no_scripts(raw)
    for m in fbimg.IMG_TAG.finditer(s):
        attrs = fbimg.parse_attrs(m.group(0))
        src = fbimg.get(attrs, "src") or ""
        if not (fbimg.local_ref(src) or src.startswith("/site/")) or "${" in src:
            continue
        p = resolve(f, src)
        line = s.count("\n", 0, m.start()) + 1
        if not p.is_file():
            errors.append(f"{rel}:{line}: 그림 파일이 없어요: {src}")
            continue
        refs.add(p)
        if src.startswith(("img/", "/site/img/")) and (fbimg.get(attrs, "width") is None or fbimg.get(attrs, "height") is None):
            errors.append(f"{rel}:{line}: width/height가 없어요: {src}")
    if f.name == "index.html" and f.parent.name == "site":
        m = re.search(r'<script id="posts" type="application/json">(.*?)</script>', raw, re.S)
        for post in json.loads(m.group(1).replace("<\\/", "</")) if m else []:
            if post.get("thumb"):
                p = resolve(f, post["thumb"]) if post["thumb"].startswith("/") else (SITE / post["thumb"]).resolve()
                if not p.is_file():
                    errors.append(f"{rel}: 썸네일 파일이 없어요: {post['thumb']}")
                refs.add(p)

count = size = 0
orphans = []
for p in sorted((SITE / "img").rglob("*")) if (SITE / "img").is_dir() else []:
    if not p.is_file():
        continue
    count += 1
    size += p.stat().st_size
    rel = p.relative_to(ROOT).as_posix()
    m = NAME.match(p.name)
    if not m:
        errors.append(f"{rel}: 이름 규칙(<해시 {fbimg.HASH_LEN}자>.<확장자>, 썸네일은 t<버전>-<해시>.webp)에 맞지 않아요")
    elif not m.group(1) and hashlib.sha256(p.read_bytes()).hexdigest()[:fbimg.HASH_LEN] != m.group(2):
        errors.append(f"{rel}: 이름의 해시가 내용과 달라요. 고쳐 쓴 그림은 새 이름으로 저장하세요(embed.py가 해 줘요)")
    if p.resolve() not in refs:
        orphans.append(p)

for p in orphans:
    rel = p.relative_to(ROOT).as_posix()
    if PRUNE:
        p.unlink()
        notes.append(f"지움(쓰는 곳 없음): {rel}")
    else:
        notes.append(f"쓰는 곳 없음: {rel} (--prune으로 지움)")

# 배포될 파일: git이 추적하거나 새로 더할 파일(.gitignore 제외). Pages는 저장소 루트를 그대로 올린다.
deploy = []
r = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard", "-z"], capture_output=True)
if r.returncode == 0:
    deploy = [ROOT / x for x in r.stdout.decode("utf-8", "replace").split("\0") if x]
    deploy = [p for p in deploy if p.is_file()]
    for p in deploy:
        if p.stat().st_size > FILE_MAX:
            errors.append(f"{p.relative_to(ROOT)}: {p.stat().st_size/1048576:.1f}MiB, Pages 파일 하나 한도(25MiB)를 넘어요")
    if len(deploy) > FILES_MAX:
        errors.append(f"배포 파일이 {len(deploy)}개, Pages 한도({FILES_MAX})를 넘어요")

html_total = sum(p.stat().st_size for p in pages)
biggest = max(pages, key=lambda p: p.stat().st_size) if pages else None
print(f"check_images: HTML {len(pages)}개 {html_total/1048576:.1f}MB"
      + (f" (가장 큰 것 {biggest.relative_to(ROOT)} {biggest.stat().st_size/1024:.0f}KB)" if biggest else "")
      + f", site/img 파일 {count}개 {size/1048576:.1f}MB, 배포 파일 {len(deploy)}개/{FILES_MAX}"
      + f", 오류 {len(errors)}")
for n in notes:
    print("  · " + n)
for e in errors:
    print("  ! " + e)
sys.exit(1 if errors else 0)
