"""Build Fieldbook's list pages: site/index.html (Korean) and <lang>/site/index.html for translated languages.

python3 -I tools/build_index.py [site_dir]
Reads each <YYYY-MM-DD>-<name>.html post (template structure), takes title, subtitle, tags, reading time,
repo, body text (for full-text search) and the first image as a thumbnail, and writes a light, PC-width list page
with search and tag filters. Run it after every new or changed post.
Each card's meta line ends with an empty view-count slot (.fb-vc[data-v]) that assets/counter.js fills after load.

Thumbnails (2026-12-08) are files, not data: URIs: site/img/<post>/t1-<hash of the source image>.webp, only the part the
16:9 card shows (object-fit:cover, top/center), 800px wide (about 2x the card), lossy WebP (tools/fbimg.py make_thumb).
When the first image is an SVG diagram (2026-12-16), it is drawn by Chromium the way the post shows it (an <img> on white,
Playwright run through uv, the cached Chromium build, never a download), at 2x or more, then scaled down whole, not
cropped, into 800x450 with an edge margin; the leftover space takes the diagram's background color (fbimg.make_svg_thumb).
If that renderer is missing, the card keeps its text cover as before.
An existing thumbnail file is reused; a missing one needs Pillow (re-run through uv automatically). Old t*- files that
no card uses any more are deleted. The first three cards load eagerly, the rest lazily, all with width/height.

Search text (2026-12-08, i18n): the full body text used by search is no longer inside the page. It goes to
site/assets/search/<lang>.<content hash>.json (one file per language, 1-year immutable cache via _headers) and the list
fetches it the first time the search box is used or when the browser is idle after load. Cards stay in the page.
Screen text comes from the language dictionary (i18n/ui/<lang>.json); translated lists are built by tools/i18n.py build,
which calls render_list() here. At the end this script runs tools/i18n.py build (translated pages, language menu,
hreflang) and tools/check_images.py (fails on a data: image over 10KB in site/, a missing image file, and so on).
"""
import hashlib, html, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fbimg  # noqa: E402

TOOLS = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS.parent
DIR = ROOT / "site"
CJK_FONT_LANGS = ("ja", "zh")


def text(fragment):
    fragment = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", fragment, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def thumb(site, post, src):
    """첫 그림(img/<글>/<해시>.<확장자>)으로 만든 카드 썸네일의 site/ 기준 경로. 없는 그림이거나 만들지 못하면 None.
    스크린샷은 카드에 보이는 부분만 자르고, SVG 도식(2026-12-16부터)은 브라우저로 그려 자르지 않고 통째로 담는다
    (fbimg.make_thumb). 렌더러(uv·Playwright·캐시된 Chromium)가 없으면 None이라 그 카드는 글자 표지로 남는다."""
    src = re.sub(r"^/site/", "", src)
    f = site / src
    if not src.startswith("img/") or not f.is_file():
        return None
    b = f.read_bytes()
    if fbimg.kind_of(b) == "bin":
        return None
    out = site / "img" / post / fbimg.thumb_name(b)
    if not out.exists():
        fbimg.ensure_deps(sys.argv[1:])
        if not fbimg.make_thumb(f, out):
            return None
    return out.relative_to(site).as_posix()


def read_post(f, site=DIR, with_thumb=True):
    """글 HTML 하나에서 카드와 검색에 쓸 것을 읽는다(한국어 원문이나 번역된 글 모두)."""
    s = f.read_text(encoding="utf-8")
    art = re.search(r"<article>(.*?)</article>", s, re.S)
    if not art:
        return None
    a = art.group(1)
    repo = re.search(r"github\.com/([\w.-]+/[\w.-]+)", a)
    body = re.sub(r"<(pre|details|figure|nav)[^>]*>.*?</\1>", " ", a, flags=re.S)
    body = re.sub(r'<div class="(tags|byline)">.*?</div>', " ", body, flags=re.S)
    img = re.search(r'<img\b[^>]*?\ssrc="((?:/site/img/|img/|data:image/)[^"]+)"', a)
    return {
        "file": f.name,
        "title": text(re.search(r"<h1[^>]*>(.*?)</h1>", a, re.S).group(1)),
        "sub": text((re.search(r'<p class="sub">(.*?)</p>', a, re.S) or [None, ""])[1]),
        "tags": [text(t) for t in re.findall(r'<span class="tag">(.*?)</span>', a, re.S)],
        "min": int((re.search(r"읽는 데 (\d+)분", a) or [None, 0])[1]),  # 번역된 글은 i18n.py가 원문 값으로 채운다
        "repo": repo.group(1) if repo else "",
        "short": (repo.group(1).split("/")[1] if repo else f.stem[11:]),
        "body": text(body)[:20000],
        "thumb": (thumb(site, f.stem, img.group(1)) if with_thumb else None) if img else None,
    }


def git_added_times(site_dir):
    """각 글이 현재 파일로 추가된 git 커밋 시각(author timestamp)과 커밋 순서를 돌려준다.

    --diff-filter=A --no-renames만 보므로 글을 나중에 수정/보강(M)해도 맨 위로 올라가지 않고,
    삭제 후 재집필해 다시 추가된 글은 현재 파일이 추가된 커밋 시각을 쓴다.
    git 저장소가 아니거나 조회에 실패하면 (False, {})를 돌려준다."""
    try:
        r = subprocess.run(
            ["git", "-C", str(site_dir), "-c", "core.quotepath=false",
             "log", "--relative", "--diff-filter=A", "--no-renames",
             "--format=COMMIT|%at", "--name-only", "--", "*.html"],
            capture_output=True, text=True, check=False,
        )
    except OSError:
        return False, {}
    if r.returncode != 0:
        return False, {}
    added = {}
    commit_idx = 0
    cur = None
    for line in r.stdout.splitlines():
        if line.startswith("COMMIT|"):
            cur = (int(line.split("|", 1)[1]), -commit_idx)
            commit_idx += 1
        elif line.strip() and cur is not None:
            name = line.strip()
            if "/" not in name and name not in added:
                added[name] = cur
    return True, added


def collect_posts(site=DIR):
    """한국어 글 전부를 목록 순서(최신 글이 위)로. 카드 필드와 검색 본문(body)을 함께 담는다."""
    posts = []
    for f in sorted(site.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-*.html")):
        p = read_post(f, site)
        if p:
            posts.append(p)
    cats = json.loads((TOOLS / "categories.json").read_text(encoding="utf-8"))
    for p in posts:
        p["cats"] = [c["name"] for c in cats if set(c["tags"]) & set(p["tags"])]
    has_git, git_added = git_added_times(site)

    def post_sort_key(p):
        """글 작성 순서(최신순, 최근 글이 최상단) 정렬 키.

        1) git 저장소: 아직 커밋되지 않은 새 글은 최상단(1, mtime), 커밋된 글은 추가 커밋 시각·순서(0, ts, seq).
           같은 커밋에 여러 글이 함께 추가된 경우(일괄 추가/초기 마이그레이션)에는 파일명 날짜 내림차순 → 파일명 내림차순.
        2) git 밖(폴백): 파일명 날짜 내림차순 → mtime 내림차순 → 파일명 내림차순."""
        mtime = (site / p["file"]).stat().st_mtime
        date = p["file"][:10]
        if has_git:
            if p["file"] in git_added:
                ts, seq = git_added[p["file"]]
                return (0, ts, seq, date, p["file"])
            return (1, mtime, 0, date, p["file"])
        return (0, date, mtime, p["file"])

    posts.sort(key=post_sort_key, reverse=True)
    return posts, cats


def write_search(posts, lang, site=DIR):
    """검색용 본문을 site/assets/search/<lang>.<해시>.json으로 쓰고, 같은 언어의 옛 파일은 지운다. 주소(site/ 기준)를 돌려준다."""
    d = site / "assets" / "search"
    d.mkdir(parents=True, exist_ok=True)
    data = json.dumps({p["file"].split("/")[-1]: p["body"] for p in posts if p.get("body")}, ensure_ascii=False, separators=(",", ":"))
    h = hashlib.sha256(data.encode("utf-8")).hexdigest()[:12]
    out = d / f"{lang}.{h}.json"
    if not out.exists():
        out.write_text(data, encoding="utf-8")
    for old in d.glob(f"{lang}.*.json"):
        if old != out:
            old.unlink()
    return out.relative_to(site).as_posix()


def static_cards(cards, U):
    """검색·필터 없이 처음 그리는 카드들(아래 PAGE의 render()와 같은 마크업). 스크립트를 돌리지 않는 크롤러·AI 도구도
    글 링크를 따라가게, 뼈대 카드 대신 HTML에 미리 넣는다. 스크립트가 돌면 render()가 같은 내용으로 다시 그린다(2026-12-08)."""
    e = lambda x: html.escape(str(x), quote=True)  # noqa: E731
    tl = lambda t: (U.get("tags") or {}).get(t, t)  # noqa: E731
    out = []
    for i, p in enumerate(cards):
        th = (f'<img src="{e(p["thumb"])}" alt="" width="800" height="450"{"" if i < 3 else " loading=\"lazy\""} decoding="async">'
              if p.get("thumb") else f'<div class="cover"><b>{e(p.get("short", ""))}</b><small>{e(p.get("repo", ""))}</small></div>')
        tags = "".join(f'<button type="button" class="ctag" data-t="{e(t)}">{e(tl(t))}</button>' for t in p.get("tags", []))
        kob = f'<span class="kob" title="{e(U["koOnlyTitle"])}">{e(U["koOnly"])}</span>' if p.get("ko") else ""
        repo = p.get("repo", "")
        rm = ("· " if repo else "") + e(U["readMin"].replace("{n}", str(p.get("min", 0))))
        slug = re.sub(r"\.html$", "", p["file"].split("/")[-1])
        out.append(f'<article class="card"><div class="thumb">{th}</div>\n<div class="ctags">{tags}</div>\n'
                   f'<h2><a href="{e(p["file"])}">{e(p["title"])}</a></h2>\n<p class="s">{e(p.get("sub", ""))}</p>\n'
                   f'<p class="by"><span>{kob}{e(repo) + " " if repo else ""}<span class="rm">{rm}</span></span>'
                   f'<span class="fb-vc" data-v="{e(slug)}"></span></p></article>')
    return "".join(out)


def render_list(posts, cats, ui, lang="ko", head="", langsw="", search=""):
    """목록 페이지 HTML. ui는 그 언어의 화면 글자 사전, posts의 file이 /site/로 시작하면 한국어 원문으로 가는 카드."""
    assets = "assets/" if lang == "ko" else "/site/assets/"
    font = '"Pretendard","Apple SD Gothic Neo",system-ui,sans-serif'
    import assets as fb_assets  # noqa: E402  (글꼴 머리. 목록은 전체 글꼴 그대로: tools/assets.py LIST_FONT_HEAD)
    fonts = fb_assets.LIST_FONT_HEAD
    if lang in CJK_FONT_LANGS:
        import i18n  # noqa: E402  (글꼴 묶음은 한 곳에서)
        fonts = i18n.cjk_style(lang)
        font = "var(--fb-font)"
    keep = ("file", "title", "sub", "tags", "min", "repo", "short", "thumb", "cats", "ko")
    cards = []
    for p in posts:
        c = {k: p[k] for k in keep if k in p and p[k] not in (None, False)}
        if "thumb" not in c:
            c["thumb"] = None
        if lang != "ko" and c.get("thumb"):
            c["thumb"] = "/site/" + c["thumb"]
        cards.append(c)
    U = {"all": ui["list.all"], "count": ui["list.count"], "tagPill": ui["list.tagPill"], "tagClear": ui["list.tagClear"],
         "snippet": ui["list.snippet"], "readMin": ui["post.readMin"], "koOnly": ui["list.koOnly"],
         "koOnlyTitle": ui["list.koOnlyTitle"], "search": search}
    if lang != "ko":
        U["tags"] = {k[4:]: v for k, v in ui.items() if k.startswith("tag.")}
    dump = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")  # noqa: E731
    page = PAGE
    page = re.sub(r"__U_([\w.]+)__", lambda m: html.escape(ui[m.group(1)], quote=True), page)
    for k, v in (("__LANG__", {"zh": "zh-Hans"}.get(lang, lang)), ("__HEAD__", head), ("__FONTS__", fonts),
                 ("__FONT__", font), ("__ASSETS__", assets), ("__L__", lang), ("__LANGSW__", langsw)):
        page = page.replace(k, v)
    page = re.sub(r'(<div class="grid" id="grid">)(?:<div class="fb-skcard".*?</div>)+(</div>)',
                  lambda m: m.group(1) + static_cards(cards, U) + m.group(2), page, count=1, flags=re.S)
    return page.replace("__DATA__", dump(cards)).replace("__CATS__", dump(cats)).replace("__UI__", dump(U))


PAGE = r"""<!doctype html>
<html lang="__LANG__">
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="light">
<meta name="viewport" content="width=device-width,initial-scale=1">
__HEAD__<title>Fieldbook</title>
<meta name="description" content="__U_list.description__">
__FONTS__
<style>
:root{color-scheme:light;--bg:#fff;--ink:#1d1d1f;--sub:#4a4a4f;--mute:#6b6b72;--line:#ebebef;--code:#f5f6f8;--accent:#d6002a;--tint:#fff3f5}
*{box-sizing:border-box;min-width:0}
html{background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 __FONT__;word-break:keep-all;overflow-wrap:break-word;overflow-x:clip;-webkit-font-smoothing:antialiased}
.wrap{max-width:1360px;margin:0 auto;padding:0 40px}
header{padding:40px 0 28px}
.head{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 24px}
.llm{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:14px}
.llm span{color:var(--mute);margin-right:2px}
.llm a{color:var(--sub);text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:5px 12px;font-family:"SF Mono",Menlo,monospace;font-size:13px}
.llm a:hover{border-color:var(--accent);color:var(--accent)}
h1{font-size:30px;line-height:1.2;letter-spacing:-.025em;font-weight:800;margin:0}
.bar{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.96);backdrop-filter:saturate(1.4) blur(10px);-webkit-backdrop-filter:saturate(1.4) blur(10px);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.bar .wrap{display:flex;flex-direction:column;gap:8px;padding-top:18px}
.row{display:flex;align-items:center;gap:16px}
.search{position:relative;flex:1 1 auto;max-width:520px}
.search svg{position:absolute;left:14px;top:50%;width:18px;height:18px;transform:translateY(-50%);fill:none;stroke:var(--mute);stroke-width:2;pointer-events:none}
.search input{width:100%;font:inherit;font-size:15.5px;color:var(--ink);background:#f4f4f6;border:1px solid transparent;border-radius:12px;padding:10px 40px 10px 42px;transition:background .15s,border-color .15s}
.search input:hover{background:#efeff2}
.search input:focus{outline:0;background:#fff;border-color:var(--accent);box-shadow:0 0 0 3px rgba(214,0,42,.12)}
.search input::placeholder{color:var(--mute)}
.search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none;display:none}
.clear{position:absolute;right:6px;top:50%;transform:translateY(-50%);width:30px;height:30px;border:0;border-radius:8px;background:transparent;color:var(--mute);font-size:18px;cursor:pointer}
.clear:hover{background:#e6e6ea;color:var(--ink)}
.tools{margin-left:auto;display:flex;align-items:center;gap:14px}
.tools[hidden]{display:none}
.count{font-size:14px;color:var(--mute);white-space:nowrap;font-variant-numeric:tabular-nums}
.count b{color:var(--ink);font-weight:700}
.tabs{display:flex;gap:28px;overflow-x:auto;scrollbar-width:none;overscroll-behavior-x:contain}
.tabs::-webkit-scrollbar{display:none}
.tabs[data-fade=r]{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 48px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 48px),transparent)}
.tabs[data-fade=l]{-webkit-mask-image:linear-gradient(90deg,transparent,#000 48px);mask-image:linear-gradient(90deg,transparent,#000 48px)}
.tabs[data-fade=lr]{-webkit-mask-image:linear-gradient(90deg,transparent,#000 48px,#000 calc(100% - 48px),transparent);mask-image:linear-gradient(90deg,transparent,#000 48px,#000 calc(100% - 48px),transparent)}
.tab{flex:none;font:inherit;font-size:15px;font-weight:600;color:#6e6e73;background:none;border:0;padding:10px 0 13px;cursor:pointer;white-space:nowrap;box-shadow:inset 0 -2px 0 transparent;transition:color .15s,box-shadow .15s}
.tab span{font-size:12.5px;font-weight:500;color:var(--mute);margin-left:5px;font-variant-numeric:tabular-nums}
.tab:hover{color:var(--ink)}
.tab[aria-pressed=true]{color:var(--ink);box-shadow:inset 0 -2px 0 var(--accent)}
.tab[aria-pressed=true] span{color:var(--accent);font-weight:600}
.tab:focus-visible{outline:2px solid var(--accent);outline-offset:-2px;border-radius:4px}
.ctag:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.tagpill{font:inherit;font-size:13px;font-weight:600;color:var(--accent);background:var(--tint);border:0;border-radius:999px;padding:5px 12px;cursor:pointer;white-space:nowrap}
.tagpill:hover{background:#ffe1e7}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px 36px;padding-top:44px;padding-bottom:110px}
.card{position:relative;display:flex;flex-direction:column}
.thumb{aspect-ratio:16/9;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:var(--code);margin-bottom:18px}
.thumb img{display:block;width:100%;height:100%;object-fit:cover;object-position:top center;transition:transform .35s ease}
.card:hover .thumb img{transform:scale(1.03)}
.cover{height:100%;display:flex;flex-direction:column;justify-content:flex-end;gap:4px;padding:24px 26px;background:var(--tint)}
.cover b{font-size:44px;line-height:1.1;font-weight:800;letter-spacing:-.03em;color:var(--accent)}
.cover small{font-size:14px;color:var(--sub)}
.ctags{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}
.ctag{position:relative;z-index:1;font:inherit;font-size:12.5px;font-weight:600;color:var(--accent);background:var(--tint);border:0;padding:2px 10px;border-radius:999px;cursor:pointer}
.ctag:hover{background:#ffe1e7}
.card h2{font-size:20px;line-height:1.45;letter-spacing:-.015em;font-weight:800;margin:0 0 8px}
.card h2 a{color:inherit;text-decoration:none}
.card h2 a::after{content:"";position:absolute;inset:0}
.card:hover h2{color:var(--accent)}
.s{margin:0 0 10px;color:var(--sub);font-size:15.5px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.snip{margin:0 0 10px;font-size:14px;line-height:1.65;color:var(--sub);background:var(--code);border-radius:8px;padding:9px 12px}
.snip b{font-weight:600;color:var(--mute);margin-right:6px}
mark{background:#ffdfe6;color:inherit;border-radius:3px;padding:0 2px}
.by{margin:auto 0 0;font-size:13.5px;color:var(--mute);display:flex;align-items:flex-start;gap:12px}
.by>span:first-child{flex:1 1 auto}
.empty{padding:90px 0 120px;text-align:center;color:var(--sub)}
.empty button{font:inherit;font-weight:600;margin-top:14px;padding:9px 18px;border-radius:10px;border:1px solid var(--line);background:#fff;cursor:pointer}
/* 검색줄 오른쪽의 작은 탐험가(assets/mascot.js, 그림은 pixelcore로 만든 assets/mascot.png): 자리는 처음부터 잡혀 있고,
   검색창이 먼저 넓어진 뒤 남는 자리만 쓴다. 좁으면 숨긴다 */
.fb-mascot{position:relative;flex:1 1 0;align-self:stretch;container-type:inline-size;pointer-events:none}
.fb-mascot i{position:absolute;left:0;bottom:-4px;width:40px;height:60px;background:url(__ASSETS__mascot.png) 0 0/480px 420px no-repeat;image-rendering:pixelated;opacity:0;pointer-events:none;cursor:pointer}
.fb-mascot i.on{opacity:1;pointer-events:auto}
@container (max-width:110px){.fb-mascot i{display:none}}
.by .rm{white-space:nowrap}
.kob{display:inline-block;white-space:nowrap;font-size:12px;font-weight:600;color:var(--sub);border:1px solid var(--line);border-radius:999px;padding:0 8px;margin-right:6px;vertical-align:1px}
@media(min-width:701px){.search{flex-grow:999}}
@media(max-width:700px){.fb-mascot{display:none}}
@media(max-width:1100px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:700px){.wrap{padding:0 20px}header{padding-top:36px;padding-bottom:22px}.grid{grid-template-columns:minmax(0,1fr);gap:40px;padding-top:32px}.bar{position:static}.bar .wrap{gap:6px;padding-top:14px}.row{flex-wrap:wrap;gap:12px}.search{flex:1 1 100%;max-width:none}.tools{margin-left:0;width:100%;justify-content:space-between;gap:10px}.tagpill{order:-1}.count{margin-left:auto}.tabs{gap:22px;margin:0 -20px}.tab:first-child{margin-left:20px}.tab:last-child{margin-right:20px}.tab{font-size:14.5px}}
</style>
<link rel="icon" href="__ASSETS__favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="__ASSETS__apple-touch-icon.png">
<link rel="stylesheet" href="__ASSETS__site.css">
</head>
<body>
<header><div class="wrap head">
  <h1><img class="fb-logo" src="__ASSETS__logo.svg" alt="" width="30" height="30" style="vertical-align:-0.16em;margin-right:.32em;border-radius:22%">Fieldbook</h1>
  <nav class="fb-navlinks" aria-label="__U_nav.aria__"><a href="index.html" aria-current="page">__U_nav.list__</a><a href="connect.html">__U_nav.connect__</a><button type="button" data-fb-request>__U_nav.request__</button>__LANGSW__</nav>
</div></header>

<div class="bar"><div class="wrap">
  <div class="row">
    <div class="search">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input id="q" type="search" placeholder="__U_list.searchPh__" autocomplete="off" aria-label="__U_list.searchAria__">
      <button class="clear" id="clear" type="button" aria-label="__U_list.clear__" hidden>×</button>
    </div>
    <div class="fb-mascot" aria-hidden="true"><i id="mascot"></i></div>
    <div class="tools" id="tools" hidden>
      <button type="button" class="tagpill" id="tagpill" hidden></button>
      <div class="count" id="count" aria-live="polite"></div>
    </div>
  </div>
  <div class="tabs" id="chips" role="group" aria-label="__U_list.catsAria__"><span class="fb-sktabs" aria-hidden="true"><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i></span></div>
</div></div>

<main class="wrap">
  <div class="grid" id="grid"><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div></div>
  <div class="empty" id="empty" hidden>
    <div>__U_list.empty__</div>
    <button type="button" id="reset">__U_list.reset__</button>
  </div>
</main>

<script src="__ASSETS__i18n/__L__.js" defer></script>
<script src="__ASSETS__request.js" defer></script>
<script src="__ASSETS__ask.js" defer></script>
<script src="__ASSETS__finder.js" defer></script>
<script src="__ASSETS__mascot.js" defer></script>
<script src="__ASSETS__counter.js" defer></script>
<script id="posts" type="application/json">__DATA__</script>
<script id="cats" type="application/json">__CATS__</script>
<script id="ui" type="application/json">__UI__</script>
<script>
{
const P=JSON.parse(document.getElementById("posts").textContent);
const U=JSON.parse(document.getElementById("ui").textContent);
const tl=t=>(U.tags&&U.tags[t])||t;
P.forEach(p=>{p.body="";p.head=(p.title+" "+p.sub+" "+p.tags.map(tl).join(" ")+" "+p.repo).toLowerCase();p.hay=p.head;});
// 본문 전문(검색용)은 따로 받는다: 검색창을 처음 쓸 때나 페이지가 다 뜬 뒤 한가할 때. 받기 전에는 제목·부제·태그로만 찾는다.
let bodies=0;
function loadBodies(){if(bodies||!U.search)return;bodies=1;fetch(U.search).then(r=>r.ok?r.json():Promise.reject(r.status)).then(b=>{P.forEach(p=>{p.body=b[p.file.split("/").pop()]||"";p.hay=(p.head+" "+p.body).toLowerCase();});bodies=2;if(q)render();}).catch(()=>{bodies=0;});}
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const reEsc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");
const CATS=JSON.parse(document.getElementById("cats").textContent);
const tagSet=new Set();P.forEach(p=>p.tags.forEach(t=>tagSet.add(t)));
let cat="",tag="",q="";
try{const h=new URLSearchParams(location.hash.slice(1));cat=h.get("cat")||"";tag=h.get("tag")||"";q=h.get("q")||"";
if(cat&&!CATS.some(c=>c.name===cat))cat="";if(tag&&!tagSet.has(tag))tag="";}catch(e){}
$("q").value=q;
function hl(t,words){
  if(!words.length)return esc(t);
  const re=new RegExp("("+words.map(reEsc).join("|")+")","gi");
  return t.split(re).map((x,i)=>i%2?"<mark>"+esc(x)+"</mark>":esc(x)).join("");
}
function snippet(body,words){
  const low=body.toLowerCase();let i=-1;
  for(const w of words){i=low.indexOf(w);if(i>=0)break;}
  if(i<0)return "";
  const s=Math.max(0,i-50),e=Math.min(body.length,i+90);
  return (s>0?"…":"")+body.slice(s,e)+(e<body.length?"…":"");
}
function chips(){
  const items=[["",U.all,P.length,""],...CATS.map(c=>[c.name,tl(c.name),P.filter(p=>p.cats.includes(c.name)).length,c.tags.map(tl).join(", ")])];
  $("chips").innerHTML=items.map(([v,l,n,t])=>`<button type="button" class="tab" data-c="${esc(v)}" aria-pressed="${v===cat}"${t?` title="${esc(t)}"`:""}>${esc(l)}<span>${n}</span></button>`).join("");fade();
  const tp=$("tagpill");tp.hidden=!tag;tp.textContent=tag?U.tagPill.replace("{tag}",tl(tag)):"";tp.title=U.tagClear;
}
function fade(){const t=$("chips"),l=t.scrollLeft>4,r=t.scrollLeft+t.clientWidth<t.scrollWidth-4;t.dataset.fade=(l?"l":"")+(r?"r":"");}
function showTab(){const t=$("chips"),a=t.querySelector('[aria-pressed="true"]');if(!a)return;const tr=t.getBoundingClientRect(),ar=a.getBoundingClientRect(),x=ar.left-tr.left;if(x<8||ar.right>tr.right-8)t.scrollTo({left:Math.max(0,t.scrollLeft+x-28),behavior:"smooth"});}
function sync(){
  const h=new URLSearchParams();if(cat)h.set("cat",cat);if(tag)h.set("tag",tag);if(q)h.set("q",q);
  try{history.replaceState(null,"",h.toString()?"#"+h.toString():location.pathname+location.search);}catch(e){}
}
function render(){
  const words=q.toLowerCase().split(/\s+/).filter(Boolean);
  const list=P.filter(p=>(!cat||p.cats.includes(cat))&&(!tag||p.tags.includes(tag))&&words.every(w=>p.hay.includes(w)));
  const on=!!(cat||tag||words.length);$("tools").hidden=!on;$("count").innerHTML=on?U.count.replace("{n}",list.length).replace("{total}",P.length):"";
  if(q.trim().toLowerCase()==="east") $("count").append(" · East");
  $("grid").innerHTML=list.map((p,i)=>{
    const bodyOnly=words.length&&!words.every(w=>p.head.includes(w));
    const sn=bodyOnly?snippet(p.body,words):"";
    const th=p.thumb?`<img src="${esc(p.thumb)}" alt="" width="800" height="450"${i<3?"":' loading="lazy"'} decoding="async">`:`<div class="cover"><b>${esc(p.short)}</b><small>${esc(p.repo)}</small></div>`;
    return `<article class="card"><div class="thumb">${th}</div>
<div class="ctags">${p.tags.map(t=>`<button type="button" class="ctag" data-t="${esc(t)}">${hl(tl(t),words)}</button>`).join("")}</div>
<h2><a href="${esc(p.file)}">${hl(p.title,words)}</a></h2>
<p class="s">${hl(p.sub,words)}</p>${sn?`<p class="snip"><b>${esc(U.snippet)}</b>${hl(sn,words)}</p>`:""}
<p class="by"><span>${p.ko?`<span class="kob" title="${esc(U.koOnlyTitle)}">${esc(U.koOnly)}</span>`:""}${p.repo?esc(p.repo)+" ":""}<span class="rm">${p.repo?"· ":""}${esc(U.readMin.replace("{n}",p.min))}</span></span><span class="fb-vc" data-v="${esc(p.file.split("/").pop().replace(/\.html$/,""))}"></span></p></article>`;
  }).join("");
  if(window.fbCount)fbCount();
  $("empty").hidden=list.length>0;
  $("clear").hidden=!q;
  chips();sync();
}
$("q").addEventListener("input",e=>{q=e.target.value.trim();loadBodies();render();});
$("q").addEventListener("focus",loadBodies);
$("q").addEventListener("pointerenter",loadBodies);
$("clear").addEventListener("click",()=>{q="";$("q").value="";render();$("q").focus();});
$("reset").addEventListener("click",()=>{q="";cat="";tag="";$("q").value="";render();});
$("chips").addEventListener("click",e=>{const b=e.target.closest(".tab");if(!b)return;cat=b.dataset.c;if(!cat)tag="";render();showTab();});
$("chips").addEventListener("scroll",fade,{passive:true});addEventListener("resize",fade);
$("tagpill").addEventListener("click",()=>{tag="";render();});
$("grid").addEventListener("click",e=>{const b=e.target.closest(".ctag");if(!b)return;e.preventDefault();tag=b.dataset.t===tag?"":b.dataset.t;render();scrollTo({top:0,behavior:"smooth"});});
addEventListener("keydown",e=>{if(e.key==="/"&&document.activeElement!==$("q")){e.preventDefault();$("q").focus();}});
render();showTab();
if(q)loadBodies();else addEventListener("load",()=>{const go=()=>loadBodies();if("requestIdleCallback" in window)requestIdleCallback(go,{timeout:4000});else setTimeout(go,2000);});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{fade();showTab();});
}
</script>
</body>
</html>
"""


def main():
    import i18n  # noqa: E402
    site = pathlib.Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else DIR
    posts, cats = collect_posts(site)
    uncat = [p["file"] for p in posts if not p["cats"]]
    known = {t for c in cats for t in c["tags"]} | {"AI", "AI×FE", "FE", "문서 정리"}
    unmapped = sorted({t for p in posts for t in p["tags"]} - known)
    ui = i18n.load_ui("ko")
    search = write_search(posts, "ko", site)
    out = site / "index.html"
    out.write_text(render_list(posts, cats, ui, "ko", search=search), encoding="utf-8")
    print(f"wrote {out} ({len(posts)} posts, {out.stat().st_size/1024:.0f} KB, search {search})")
    # 어느 카드도 쓰지 않는 옛 썸네일(t*- 파일)을 지운다
    keep = {p["thumb"] for p in posts if p["thumb"]}
    for t in (site / "img").glob("*/t[0-9]*-*.webp"):
        if t.relative_to(site).as_posix() not in keep:
            t.unlink()
            print(f"removed old thumbnail {t.relative_to(site)}")
    if uncat:
        print("WARNING posts with no category (add their tags to tools/categories.json):", ", ".join(uncat))
    if unmapped:
        print("note: tags not in any category (fine, they stay as card tags):", ", ".join(unmapped))
    for p in posts:
        print(f"  {p['file']}: {p['min']}분, tags={p['tags']}, thumb={'yes' if p['thumb'] else 'no'}, body={len(p['body'])}자")
    sys.stdout.flush()
    # 번역된 글·목록, 언어 메뉴, hreflang (한국어 목록에도 언어 메뉴를 넣는다)
    b = subprocess.run([sys.executable, "-I", str(TOOLS / "i18n.py"), "build"])
    check = subprocess.run([sys.executable, "-I", str(TOOLS / "check_images.py"), str(site)])
    sys.exit(b.returncode or check.returncode)


if __name__ == "__main__":
    main()
