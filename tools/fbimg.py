"""Fieldbook 그림 파일: 글 HTML 속 그림을 site/img/로 빼고 <img>를 경로로 바꾼다.

embed.py(글 넣기), build_index.py(목록 썸네일), check_images.py(검사)가 이 모듈을 쓴다.

규칙 (2026-12-08):
- 위치: site/img/<글 파일 이름(.html 뺀 것)>/<내용 해시 16자>.<확장자>. HTML에서는 img/<글>/<해시>.<확장자>.
  이름이 파일 내용의 sha256 앞 16자라 같은 그림은 한 번만 저장되고, 내용이 바뀌면 주소도 바뀐다.
  그래서 _headers에서 /site/img/*를 1년 immutable로 캐시한다. 한 번 올린 파일은 고쳐 쓰지 않는다.
- 목록 썸네일: 같은 폴더의 t1-<원본 그림 내용 해시 16자>.webp. 카드(16:9, object-fit:cover, 위·가운데 기준)에
  보이는 부분만 잘라 가로 800px(카드 폭의 2배 안팎)로 줄인 손실 WebP. 원본과 썸네일 규칙(THUMB_VERSION)이
  같으면 늘 같은 파일이 나온다. 썸네일 규칙을 바꾸면 THUMB_VERSION을 올린다(t2-...).
- SVG 도식 썸네일(2026-12-16): 이름 규칙은 같다(t1-<SVG 내용 해시>.webp, 800×450 손실 WebP). 자르지 않고 담는다.
  Chromium(Playwright, tools/capture.py와 같은 버전)으로 글에서처럼 <img>에 넣어 흰 바탕에 그린다. 글꼴도 브라우저가
  고르는 시스템 글꼴 그대로다. 최종 크기의 2배 이상(적어도 기기 배율 2)으로 그린 뒤 비율을 지켜 줄여
  가장자리 SVG_PAD를 뺀 800×450 안에 통째로 넣고, 남는 자리는 도식 바탕색(그린 그림 가장자리 띠에서 가장 많은 색)으로 채운다.
  uv·Playwright·캐시된 Chromium 중 하나라도 없으면 만들지 않고(False) 카드는 글자 표지로 남는다(브라우저를 내려받지 않는다).
- 형식: PNG·JPEG는 무손실 WebP, 손실 WebP(q90, 모자라면 q95), 원본 중 가장 작은 것. ICC 프로필은 WebP에 옮긴다.
  sRGB·ICC 없이 gAMA/cHRM만 있는 PNG는 브라우저가 감마를 적용해 그리므로 원본 그대로 둔다.
  손실은 글자가 뭉개지지 않을 때만 후보가 된다: 회색조 SSIM(8px 창) 평균 0.995 이상, 가장 나쁜 0.1% 창 0.95 이상,
  PSNR 40dB 이상. 움직이는 PNG·GIF는 무손실 animated WebP와 원본 중 작은 쪽. SVG·WebP는 그대로.
- <img>에는 width/height(그림 픽셀 크기, 이미 있으면 그대로)를 넣고, 글의 첫 그림 말고는 loading="lazy"를 단다.
  모두 decoding="async".
- 큰 data: 그림(10KB 넘음)은 site/ HTML에 두지 않는다(check_images.py, audit.py가 막는다).

의존성: Pillow, numpy. 없으면 ensure_deps()가 uv로 같은 스크립트를 다시 띄운다.
"""
from __future__ import annotations

import base64
import hashlib
import html as _html
import io
import os
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

PILLOW = "pillow==13.0.0"
NUMPY = "numpy==2.5.5"
HASH_LEN = 16
THUMB_VERSION = 1
THUMB_W, THUMB_H = 800, 450
THUMB_Q = 82
PLAYWRIGHT = "playwright==1.63.0"  # tools/capture.py와 같은 버전(이 맥에 캐시된 Chromium 빌드를 쓴다)
SVG_PAD = 20  # SVG 도식 썸네일 가장자리 여백(px, 800×450 기준)
SVG_RENDER_TIMEOUT = 180  # 초. uv가 playwright를 처음 받을 때를 포함한다
DATA_MAX = 10 * 1024  # site/ HTML에 남아도 되는 data: 그림 한 개의 최대 크기(문자 수)
LOSSY_QS = (90, 95)
SSIM_MEAN, SSIM_LOW, PSNR_MIN = 0.995, 0.95, 40.0
ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

IMG_TAG = re.compile(r"<img\b(?:[^>\"']|\"[^\"]*\"|'[^']*')*>", re.I)
ATTR = re.compile(r"""\s([^\s=/>"']+)(?:\s*=\s*("[^"]*"|'[^']*'|[^\s>"']+))?""")
DATA_URI = re.compile(r"data:image/([\w.+-]+)(?:;[\w=.-]+)*?;base64,([A-Za-z0-9+/=\s]+)")
BIG_DATA = re.compile(r"data:image/[\w.+-]+[;,][^\"'\s)<>]{%d,}" % DATA_MAX)


def ensure_deps(argv=None):
    """Pillow·numpy가 없으면 uv로 이 스크립트를 다시 실행한다(python3 -I tools/x.py 그대로 쓰게)."""
    try:
        import numpy  # noqa: F401
        import PIL  # noqa: F401
        return
    except ImportError:
        if os.environ.get("FB_IMG_REEXEC"):
            raise SystemExit("Pillow/numpy를 불러오지 못했어요: uv run --no-project --with %s --with %s python -I ..." % (PILLOW, NUMPY))
    env = dict(os.environ, FB_IMG_REEXEC="1")
    script = os.path.abspath(sys.argv[0])
    args = ["uv", "run", "--no-project", "--quiet", "--with", PILLOW, "--with", NUMPY, "python", "-I", script, *(argv if argv is not None else sys.argv[1:])]
    sys.stdout.flush()
    os.execvpe("uv", args, env)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()[:HASH_LEN]


# ── 크기 읽기(의존성 없이) ──────────────────────────────────────────

def svg_size(b: bytes):
    s = b[:4096].decode("utf-8", "replace")
    m = re.search(r"<svg\b[^>]*>", s, re.S)
    if not m:
        return None
    tag = m.group(0)

    def num(name):
        a = re.search(r'\s%s\s*=\s*["\']\s*([\d.]+)\s*(px)?\s*["\']' % name, tag)
        return float(a.group(1)) if a else None
    w, h = num("width"), num("height")
    vb = re.search(r'viewBox\s*=\s*["\']\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', tag)
    if w and h:
        return round(w), round(h)
    if vb:
        vw, vh = float(vb.group(1)), float(vb.group(2))
        if w:
            return round(w), round(w * vh / vw)
        if h:
            return round(h * vw / vh), round(h)
        return round(vw), round(vh)
    return None


def size_of(b: bytes):
    """PNG·JPEG·GIF·WebP·SVG의 (가로, 세로). 모르면 None."""
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", b[16:24])
    if b[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", b[6:10])
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        c = b[12:16]
        if c == b"VP8X":
            return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
        if c == b"VP8L":
            v = int.from_bytes(b[21:25], "little")
            return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
        if c == b"VP8 ":
            return struct.unpack("<H", b[26:28])[0] & 0x3FFF, struct.unpack("<H", b[28:30])[0] & 0x3FFF
    if b[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(b):
            if b[i] != 0xFF:
                i += 1
                continue
            mk = b[i + 1]
            if mk in (0xD8, 0x01) or 0xD0 <= mk <= 0xD7:
                i += 2
                continue
            ln = struct.unpack(">H", b[i + 2:i + 4])[0]
            if 0xC0 <= mk <= 0xCF and mk not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", b[i + 5:i + 9])
                return w, h
            i += 2 + ln
        return None
    if b"<svg" in b[:4096]:
        return svg_size(b)
    return None


def kind_of(b: bytes) -> str:
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    if b[:2] == b"\xff\xd8":
        return "jpg"
    if b[:6] in (b"GIF87a", b"GIF89a"):
        return "gif"
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        return "webp"
    if b"<svg" in b[:4096]:
        return "svg"
    return "bin"


# ── 줄이기 ─────────────────────────────────────────────────────────

def _box(a, k=8):
    import numpy as np
    c = np.pad(a.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)


def quality(ref, test):
    """(SSIM 평균, 가장 나쁜 0.1% 창의 SSIM, PSNR). ref/test는 같은 크기의 RGB PIL 이미지."""
    import numpy as np
    a = np.asarray(ref, dtype=np.float64)
    b = np.asarray(test, dtype=np.float64)
    mse = ((a - b) ** 2).mean()
    psnr = 99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)
    x = np.asarray(ref.convert("L"), dtype=np.float64)
    y = np.asarray(test.convert("L"), dtype=np.float64)
    if min(x.shape) < 8:
        return 1.0, 1.0, psnr
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    mx, my = _box(x), _box(y)
    sxx, syy, sxy = _box(x * x) - mx * mx, _box(y * y) - my * my, _box(x * y) - mx * my
    m = ((2 * mx * my + c1) * (2 * sxy + c2)) / ((mx * mx + my * my + c1) * (sxx + syy + c2))
    return float(m.mean()), float(np.percentile(m, 0.1)), float(psnr)


def _on_white(im):
    from PIL import Image
    if im.mode == "RGBA":
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.getchannel("A"))
        return bg
    return im.convert("RGB")


def optimize(data: bytes):
    """그림 바이트를 받아 (바이트, 확장자, 가로, 세로, 방법)을 돌려준다."""
    k = kind_of(data)
    if k in ("svg", "webp", "bin"):
        wh = size_of(data) or (None, None)
        return data, k, wh[0], wh[1], "as-is"
    from PIL import Image, ImageOps
    im = Image.open(io.BytesIO(data))
    w, h = im.size
    if getattr(im, "is_animated", False) and im.n_frames > 1:
        return _animated(data, im, k)
    if im.mode == "CMYK":
        return data, k, w, h, "as-is (CMYK)"
    if k == "png" and ("gamma" in im.info or "chromaticity" in im.info) and "srgb" not in im.info and "icc_profile" not in im.info:
        # gAMA/cHRM만 있는 PNG는 Chrome이 감마를 적용해 그린다(WebP로 바꾸면 평균 7단계 밝아졌다). 원본 그대로 둔다
        return data, k, w, h, "as-is (gAMA)"
    icc = im.info.get("icc_profile")
    if k == "jpg":  # 브라우저는 EXIF 방향대로 돌려 그린다. WebP에도 돌린 픽셀을 넣는다
        im = ImageOps.exif_transpose(im)
        w, h = im.size
    alpha = im.mode in ("RGBA", "LA", "PA") or (im.mode == "P" and "transparency" in im.info)
    src = im.convert("RGBA" if alpha else "RGB")
    extra = {"icc_profile": icc} if icc else {}
    cands = [(len(data), data, k, "original")]
    buf = io.BytesIO()
    src.save(buf, "WEBP", lossless=True, quality=100, method=6, **extra)
    cands.append((buf.tell(), buf.getvalue(), "webp", "webp-lossless"))
    ref = _on_white(src)
    for q in LOSSY_QS:
        buf = io.BytesIO()
        src.save(buf, "WEBP", quality=q, method=6, **extra)
        lossy = buf.getvalue()
        if len(lossy) >= min(c[0] for c in cands):
            break  # 손실인데도 크면 볼 것 없음(q를 올리면 더 커진다)
        sm, low, ps = quality(ref, _on_white(Image.open(io.BytesIO(lossy)).convert(src.mode)))
        if sm >= SSIM_MEAN and low >= SSIM_LOW and ps >= PSNR_MIN:
            cands.append((len(lossy), lossy, "webp", f"webp-q{q}"))
            break
    size, b, ext, how = min(cands, key=lambda c: (c[0], c[3] != "webp-lossless"))
    return b, ext, w, h, how


def _animated(data: bytes, im, k):
    """움직이는 PNG·GIF: 무손실 animated WebP와 원본 중 작은 쪽. 프레임은 Pillow가 합성한 전체 프레임."""
    from PIL import ImageSequence
    frames, durs, t, done = [], [], 0.0, 0
    for fr in ImageSequence.Iterator(im):
        frames.append(fr.convert("RGBA"))
        t += float(fr.info.get("duration", im.info.get("duration", 100)) or 100)
        durs.append(round(t) - done)  # 정수 ms로 나누되 전체 길이는 원본과 같게
        done = round(t)
    w, h = im.size
    buf = io.BytesIO()
    frames[0].save(buf, "WEBP", save_all=True, append_images=frames[1:], duration=durs,
                   loop=int(im.info.get("loop", 0) or 0), lossless=True, quality=100, method=6)
    if buf.tell() < len(data):
        return buf.getvalue(), "webp", w, h, f"webp-anim-lossless({len(frames)}f)"
    return data, k, w, h, f"as-is (animated {len(frames)}f)"


def store(data: bytes, ext: str, folder: Path, prefix: str = "") -> Path:
    """folder/<prefix><해시>.<ext>에 쓴다(이미 있으면 그대로). 쓴 파일 경로를 돌려준다."""
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / f"{prefix}{sha(data)}.{ext}"
    if not p.exists():
        p.write_bytes(data)
    return p


def thumb_name(src_bytes: bytes) -> str:
    return f"t{THUMB_VERSION}-{sha(src_bytes)}.webp"


def make_thumb(src: Path, out: Path) -> bool:
    """카드(16:9, cover, 위·가운데)에 보이는 부분만 잘라 800×450 이하 손실 WebP로.
    SVG는 자르지 않고 통째로 담는다(make_svg_thumb). 만들지 못하면 False."""
    b = src.read_bytes()
    if kind_of(b) == "svg":
        return make_svg_thumb(b, out)
    if kind_of(b) == "bin":
        return False
    from PIL import Image, ImageOps
    im = Image.open(io.BytesIO(b))
    im.seek(0)
    info = dict(im.info)
    if kind_of(b) == "jpg":
        im = ImageOps.exif_transpose(im)
    im = _on_white(im.convert("RGBA")) if im.mode in ("RGBA", "LA", "PA", "P") else im.convert("RGB")
    icc = info.get("icc_profile")
    if not icc and "gamma" in info and "srgb" not in info:
        # gAMA만 있는 PNG: 브라우저처럼 감마를 sRGB로 옮겨 둔다(썸네일 WebP에는 감마 정보가 없다)
        g = float(info["gamma"]) or 0.45455

        def to_srgb(v):
            lin = (v / 255) ** (1 / g)
            return round(255 * (12.92 * lin if lin <= 0.0031308 else 1.055 * lin ** (1 / 2.4) - 0.055))
        im = im.point([to_srgb(v) for v in range(256)] * 3)
    w, h = im.size
    if w * 9 > h * 16:  # 카드보다 넓다: 높이에 맞추고 가운데를 남긴다
        nw = round(h * 16 / 9)
        x0 = (w - nw) // 2
        box = (x0, 0, x0 + nw, h)
    else:  # 카드보다 길다: 폭에 맞추고 위쪽을 남긴다
        box = (0, 0, w, round(w * 9 / 16))
    im = im.crop(box)
    if im.width > THUMB_W:
        im = im.resize((THUMB_W, THUMB_H), Image.LANCZOS)
    out.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=THUMB_Q, method=6, **({"icc_profile": icc} if icc else {}))
    out.write_bytes(buf.getvalue())
    return True


def render_svg(b: bytes, w: int, h: int, scale: float):
    """SVG를 글에서처럼 <img width=w height=h>로 넣어 흰 바탕에 그린 PNG 바이트(기기 배율 scale).
    Chromium은 uv로 띄운 Playwright(PLAYWRIGHT)가 캐시에서 찾는다. 못 그리면 None."""
    with tempfile.TemporaryDirectory(prefix="fb-svg-") as d:
        src, out = Path(d) / "in.svg", Path(d) / "out.png"
        src.write_bytes(b)
        cmd = ["uv", "run", "--no-project", "--quiet", "--with", PLAYWRIGHT, "python", "-I", os.path.abspath(__file__),
               "render-svg", str(src), str(out), str(w), str(h), repr(scale)]
        env = dict(os.environ, PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD="1")
        try:
            r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=SVG_RENDER_TIMEOUT)
        except (OSError, subprocess.TimeoutExpired) as e:
            print(f"  SVG 렌더링 못 함({e.__class__.__name__}): 글자 표지로 둬요", file=sys.stderr)
            return None
        if r.returncode != 0 or not out.is_file():
            tail = (r.stderr or r.stdout).strip().splitlines()[-1:] or [""]
            print(f"  SVG 렌더링 못 함(exit {r.returncode}, 글자 표지로 둬요): {tail[0].strip()[:200]}", file=sys.stderr)
            return None
        return out.read_bytes()


def _render_svg_main(argv):
    """render_svg가 uv로 띄우는 쪽: render-svg <in.svg> <out.png> <w> <h> <scale>."""
    from playwright.sync_api import sync_playwright
    src, out, w, h, scale = argv[0], argv[1], int(argv[2]), int(argv[3]), float(argv[4])
    uri = "data:image/svg+xml;base64," + base64.b64encode(Path(src).read_bytes()).decode("ascii")
    page_html = ('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#fff}'
                 f'img{{display:block}}</style></head><body><img src="{uri}" width="{w}" height="{h}" alt=""></body></html>')
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            page.set_content(page_html, wait_until="load")
            page.evaluate("async () => { const i = document.images[0]; await i.decode();"
                          " if (!i.naturalWidth) throw new Error('SVG did not load'); await document.fonts.ready; }")
            page.screenshot(path=out, clip={"x": 0, "y": 0, "width": w, "height": h}, animations="disabled")
        finally:
            browser.close()


def _border_color(im):
    """도식 바탕색: 그림 가장자리 띠(짧은 변의 4%)에서 가장 많은 색.
    가장자리에 테두리 선이 있는 도식(예: 회색 2px 테두리 안이 흰색)에서도 선 색이 아니라 안쪽 바탕색이 잡히게 띠를 넓게 본다."""
    from collections import Counter
    w, h = im.size
    k = max(2, round(min(w, h) * 0.04))
    c = Counter()
    for box in ((0, 0, w, k), (0, h - k, w, h), (0, k, k, h - k), (w - k, k, w, h - k)):
        part = im.crop(box)
        for n, color in part.getcolors(max(1, part.width * part.height)) or []:
            c[color] += n
    return c.most_common(1)[0][0]


def make_svg_thumb(b: bytes, out: Path) -> bool:
    """SVG 도식을 자르지 않고 800×450 안에 담은 손실 WebP. 브라우저로 그린 뒤 줄이고, 남는 자리는 바탕색으로 채운다."""
    wh = size_of(b)
    if not wh or min(wh) <= 0:
        return False
    w, h = wh
    fit = min((THUMB_W - 2 * SVG_PAD) / w, (THUMB_H - 2 * SVG_PAD) / h)
    scale = max(2.0, 2 * fit)  # 최종 크기의 2배 이상으로 그린다(글자가 뭉개지지 않게)
    scale = min(scale, 8000 / max(w, h))  # 아주 큰 SVG에서 스크린샷이 너무 커지지 않게
    png = render_svg(b, w, h, round(scale, 4))
    if not png:
        return False
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert("RGB")
    bg = _border_color(im)
    tw, th = max(1, round(w * fit)), max(1, round(h * fit))
    im = im.resize((tw, th), Image.LANCZOS)
    canvas = Image.new("RGB", (THUMB_W, THUMB_H), bg)
    canvas.paste(im, ((THUMB_W - tw) // 2, (THUMB_H - th) // 2))
    out.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    canvas.save(buf, "WEBP", quality=THUMB_Q, method=6)
    out.write_bytes(buf.getvalue())
    return True


# ── <img> 다시 쓰기 ────────────────────────────────────────────────

def parse_attrs(tag: str):
    """<img ...>의 속성을 [[이름, 값(따옴표 뗀 원문, 값 없으면 None)], ...]으로."""
    inner = tag[4:-1]
    if inner.endswith("/"):
        inner = inner[:-1]
    out = []
    for m in ATTR.finditer(inner):
        v = m.group(2)
        if v is not None and v[:1] in "\"'":
            v = v[1:-1]
        out.append([m.group(1), v])
    return out


def build_tag(attrs) -> str:
    parts = []
    for k, v in attrs:
        if v is None:
            parts.append(k)
        elif '"' in v:
            parts.append(f"{k}='{v}'")
        else:
            parts.append(f'{k}="{v}"')
    return "<img " + " ".join(parts) + ">"


def get(attrs, k):
    for a in attrs:
        if a[0].lower() == k:
            return a[1]
    return None


def put(attrs, k, v, after=None):
    for a in attrs:
        if a[0].lower() == k:
            a[1] = v
            return
    if after:
        for i, a in enumerate(attrs):
            if a[0].lower() == after:
                attrs.insert(i + 1, [k, v])
                return
    attrs.append([k, v])


def drop(attrs, k):
    attrs[:] = [a for a in attrs if a[0].lower() != k]


def local_ref(src: str) -> bool:
    return bool(src) and not re.match(r"^(?:[a-z][\w+.-]*:|//|#|assets/|\.\./)", src, re.I)


def collect(page: str, base: Path | None):
    """페이지에서 바꿀 그림을 찾는다: [(태그 위치, 원본 바이트 또는 None, 이미 있는 파일 경로 또는 None)]."""
    jobs, missing = [], []
    art = re.search(r"<article\b.*?</article>", page, re.S)
    lo, hi = (art.start(), art.end()) if art else (0, len(page))
    for m in IMG_TAG.finditer(page, lo, hi):
        attrs = parse_attrs(m.group(0))
        src = get(attrs, "src") or ""
        if src.startswith("data:image/"):
            d = DATA_URI.match(_html.unescape(src))
            if not d:
                raise SystemExit(f"base64가 아닌 data: 그림은 아직 못 다뤄요: {src[:60]}")
            jobs.append((m, base64.b64decode(re.sub(r"\s", "", d.group(2))), None))
        elif src.startswith("img/") and (SITE / src).exists():
            jobs.append((m, None, SITE / src))
        elif local_ref(src) and base is not None:
            f = (base / _html.unescape(src)).resolve()
            if f.exists():
                jobs.append((m, f.read_bytes(), None))
            else:
                missing.append(src)
    return jobs, missing


def rewrite(page: str, stem: str, base: Path | None = None, pool=None, log=None):
    """<article> 안의 그림을 site/img/<stem>/로 빼고 태그를 고친다. (새 페이지, 빠진 그림 목록, 쓴 파일 집합)."""
    jobs, missing = collect(page, base)
    folder = SITE / "img" / stem
    todo = [d for _, d, _ in jobs if d is not None]
    results = list(pool.map(optimize, todo)) if pool and todo else [optimize(d) for d in todo]
    it = iter(results)
    out, pos, used, first = [], 0, set(), True
    for m, data, existing in jobs:
        attrs = parse_attrs(m.group(0))
        if data is not None:
            b, ext, w, h, how = next(it)
            p = store(b, ext, folder)
            if log:
                log(f"  {stem}: {len(data)//1024}K {kind_of(data)} -> {p.name} {len(b)//1024}K ({how})")
        else:
            p = existing
            w, h = size_of(p.read_bytes()) or (None, None)
        used.add(p)
        put(attrs, "src", p.relative_to(SITE).as_posix())
        if w and h and get(attrs, "width") is None and get(attrs, "height") is None:
            put(attrs, "width", str(w), after="src")
            put(attrs, "height", str(h), after="width")
        if first:
            drop(attrs, "loading")  # 첫 그림은 늦추지 않는다
            first = False
        else:
            put(attrs, "loading", "lazy")
        put(attrs, "decoding", "async")
        out.append(page[pos:m.start()])
        out.append(build_tag(attrs))
        pos = m.end()
    out.append(page[pos:])
    return "".join(out), missing, used


def big_data_uris(text: str):
    """10KB 넘는 data: 그림의 (위치, 길이)."""
    return [(m.start(), len(m.group(0))) for m in BIG_DATA.finditer(text)]


def prune(stem: str, keep: set[Path]):
    """site/img/<stem>/에서 keep에 없고 썸네일(t*-)도 아닌 파일을 지운다. 지운 파일 목록."""
    folder = SITE / "img" / stem
    gone = []
    if folder.is_dir():
        for f in folder.iterdir():
            if f.is_file() and f not in keep and not re.match(r"t\d+-", f.name):
                f.unlink()
                gone.append(f)
    return gone


if __name__ == "__main__" and sys.argv[1:2] == ["render-svg"]:
    _render_svg_main(sys.argv[2:])
