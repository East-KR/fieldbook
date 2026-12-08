"""Build site/index.html (Fieldbook's list page) from the posts in site/.

python3 -I tools/build_index.py [site_dir]
Reads each <YYYY-MM-DD>-<name>.html post (template structure), takes title, subtitle, tags, reading time,
repo, body text (for full-text search) and the first image as a thumbnail, and writes a light, PC-width list page
with search and tag filters. Run it after every new or changed post.
Each card's meta line ends with an empty view-count slot (.fb-vc[data-v]) that assets/counter.js fills after load.

Thumbnails (2026-12-08) are files, not data: URIs: site/img/<post>/t1-<hash of the source image>.webp, only the part the
16:9 card shows (object-fit:cover, top/center), 800px wide (about 2x the card), lossy WebP (tools/fbimg.py make_thumb).
An existing thumbnail file is reused; a missing one needs Pillow (re-run through uv automatically). Old t*- files that
no card uses any more are deleted. The first three cards load eagerly, the rest lazily, all with width/height.
At the end it runs tools/check_images.py (fails on a data: image over 10KB in site/, a missing image file, and so on).
"""
import html, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fbimg  # noqa: E402

DIR = pathlib.Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "site"


def text(fragment):
    fragment = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", fragment, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def thumb(post, src):
    """첫 그림(img/<글>/<해시>.<확장자>)으로 만든 카드 썸네일의 site/ 기준 경로. SVG나 없는 그림이면 None."""
    f = DIR / src
    if not src.startswith("img/") or not f.is_file():
        return None
    b = f.read_bytes()
    if fbimg.kind_of(b) in ("svg", "bin"):
        return None  # 예전에도 SVG 첫 그림은 썸네일 없이 글자 표지를 썼다
    out = DIR / "img" / post / fbimg.thumb_name(b)
    if not out.exists():
        fbimg.ensure_deps(sys.argv[1:])
        if not fbimg.make_thumb(f, out):
            return None
    return out.relative_to(DIR).as_posix()


posts = []
for f in sorted(DIR.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-*.html")):
    s = f.read_text(encoding="utf-8")
    art = re.search(r"<article>(.*?)</article>", s, re.S)
    if not art:
        continue
    a = art.group(1)
    date = f.name[:10]
    y, mo, d = date.split("-")
    repo = re.search(r"github\.com/([\w.-]+/[\w.-]+)", a)
    body = re.sub(r"<(pre|details|figure|nav)[^>]*>.*?</\1>", " ", a, flags=re.S)
    body = re.sub(r'<div class="(tags|byline)">.*?</div>', " ", body, flags=re.S)
    img = re.search(r'<img\b[^>]*?\ssrc="((?:img/|data:image/)[^"]+)"', a)
    posts.append({
        "file": f.name,
        "date": date,
        "dateLabel": f"{int(y)}년 {int(mo)}월 {int(d)}일",
        "title": text(re.search(r"<h1[^>]*>(.*?)</h1>", a, re.S).group(1)),
        "sub": text((re.search(r'<p class="sub">(.*?)</p>', a, re.S) or [None, ""])[1]),
        "tags": [text(t) for t in re.findall(r'<span class="tag">(.*?)</span>', a, re.S)],
        "min": int((re.search(r"읽는 데 (\d+)분", a) or [None, 0])[1]),
        "repo": repo.group(1) if repo else "",
        "short": (repo.group(1).split("/")[1] if repo else f.stem[11:]),
        "body": text(body)[:20000],
        "thumb": thumb(f.stem, img.group(1)) if img else None,
    })
CATS = json.loads((pathlib.Path(__file__).resolve().parent / "categories.json").read_text(encoding="utf-8"))
for p in posts:
    p["cats"] = [c["name"] for c in CATS if set(c["tags"]) & set(p["tags"])]
uncat = [p["file"] for p in posts if not p["cats"]]
known = {t for c in CATS for t in c["tags"]} | {"AI", "AI×FE", "FE", "문서 정리"}
unmapped = sorted({t for p in posts for t in p["tags"]} - known)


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


has_git, git_added = git_added_times(DIR)


def post_sort_key(p):
    """글 작성 순서(최신순, 최근 글이 최상단) 정렬 키.

    1) git 저장소: 아직 커밋되지 않은 새 글은 최상단(1, mtime), 커밋된 글은 추가 커밋 시각·순서(0, ts, seq).
       같은 커밋에 여러 글이 함께 추가된 경우(일괄 추가/초기 마이그레이션)에는 파일명 날짜 내림차순 → 파일명 내림차순.
    2) git 밖(폴백): 파일명 날짜 내림차순 → mtime 내림차순 → 파일명 내림차순."""
    mtime = (DIR / p["file"]).stat().st_mtime
    if has_git:
        if p["file"] in git_added:
            ts, seq = git_added[p["file"]]
            return (0, ts, seq, p["date"], p["file"])
        return (1, mtime, 0, p["date"], p["file"])
    return (0, p["date"], mtime, p["file"])


posts.sort(key=post_sort_key, reverse=True)
latest = posts[0]["dateLabel"] if posts else ""
data = json.dumps(posts, ensure_ascii=False).replace("</", "<\\/")
cats_json = json.dumps(CATS, ensure_ascii=False).replace("</", "<\\/")

PAGE = r"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="light">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fieldbook</title>
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>
:root{color-scheme:light;--bg:#fff;--ink:#1d1d1f;--sub:#4a4a4f;--mute:#8a8a90;--line:#ebebef;--code:#f5f6f8;--accent:#d6002a;--tint:#fff3f5}
*{box-sizing:border-box;min-width:0}
html{background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 "Pretendard","Apple SD Gothic Neo",system-ui,sans-serif;word-break:keep-all;overflow-wrap:break-word;overflow-x:clip;-webkit-font-smoothing:antialiased}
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
.fb-mascot i{position:absolute;left:0;bottom:-4px;width:40px;height:60px;background:url(assets/mascot.png) 0 0/480px 300px no-repeat;image-rendering:pixelated;opacity:0;pointer-events:none;cursor:pointer}
.fb-mascot i.on{opacity:1;pointer-events:auto}
@container (max-width:110px){.fb-mascot i{display:none}}
@media(min-width:701px){.search{flex-grow:999}}
@media(max-width:700px){.fb-mascot{display:none}}
@media(max-width:1100px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:700px){.wrap{padding:0 20px}header{padding-top:36px;padding-bottom:22px}.grid{grid-template-columns:minmax(0,1fr);gap:40px;padding-top:32px}.bar{position:static}.bar .wrap{gap:6px;padding-top:14px}.row{flex-wrap:wrap;gap:12px}.search{flex:1 1 100%;max-width:none}.tools{margin-left:0;width:100%;justify-content:space-between;gap:10px}.tagpill{order:-1}.count{margin-left:auto}.tabs{gap:22px;margin:0 -20px}.tab:first-child{margin-left:20px}.tab:last-child{margin-right:20px}.tab{font-size:14.5px}}
</style>
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<header><div class="wrap head">
  <h1><img class="fb-logo" src="assets/logo.svg" alt="" width="30" height="30" style="vertical-align:-0.16em;margin-right:.32em;border-radius:22%">Fieldbook</h1>
  <nav class="fb-navlinks" aria-label="사이트 메뉴"><a href="index.html" aria-current="page">글 목록</a><a href="connect.html">MCP 연결</a><button type="button" data-fb-request>주제 요청</button></nav>
</div></header>

<div class="bar"><div class="wrap">
  <div class="row">
    <div class="search">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input id="q" type="search" placeholder="제목, 본문, 태그로 검색" autocomplete="off" aria-label="글 검색">
      <button class="clear" id="clear" type="button" aria-label="검색어 지우기" hidden>×</button>
    </div>
    <div class="fb-mascot" aria-hidden="true"><i id="mascot"></i></div>
    <div class="tools" id="tools" hidden>
      <button type="button" class="tagpill" id="tagpill" hidden></button>
      <div class="count" id="count" aria-live="polite"></div>
    </div>
  </div>
  <div class="tabs" id="chips" role="group" aria-label="카테고리로 거르기"><span class="fb-sktabs" aria-hidden="true"><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i><i class="fb-sk"></i></span></div>
</div></div>

<main class="wrap">
  <div class="grid" id="grid"><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div><div class="fb-skcard" aria-hidden="true"><i class="fb-sk img"></i><i class="fb-sk t"></i><i class="fb-sk l"></i><i class="fb-sk l"></i></div></div>
  <div class="empty" id="empty" hidden>
    <div>조건에 맞는 글이 없어요.</div>
    <button type="button" id="reset">검색과 필터 지우기</button>
  </div>
</main>

<script src="assets/request.js" defer></script>
<script src="assets/ask.js" defer></script>
<script src="assets/finder.js" defer></script>
<script src="assets/mascot.js" defer></script>
<script src="assets/counter.js" defer></script>
<script id="posts" type="application/json">__DATA__</script>
<script id="cats" type="application/json">__CATS__</script>
<script>
{
const P=JSON.parse(document.getElementById("posts").textContent);
P.forEach(p=>{p.head=(p.title+" "+p.sub+" "+p.tags.join(" ")+" "+p.repo).toLowerCase();p.hay=(p.head+" "+p.body).toLowerCase();});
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
  const items=[["","전체",P.length,""],...CATS.map(c=>[c.name,c.name,P.filter(p=>p.cats.includes(c.name)).length,c.tags.join(", ")])];
  $("chips").innerHTML=items.map(([v,l,n,t])=>`<button type="button" class="tab" data-c="${esc(v)}" aria-pressed="${v===cat}"${t?` title="${esc(t)}"`:""}>${esc(l)}<span>${n}</span></button>`).join("");fade();
  const tp=$("tagpill");tp.hidden=!tag;tp.textContent=tag?`태그: ${tag} ×`:"";tp.title="태그 필터 지우기";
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
  const on=!!(cat||tag||words.length);$("tools").hidden=!on;$("count").innerHTML=on?`<b>${list.length}</b>편 / ${P.length}편`:"";
  if(q.trim().toLowerCase()==="east") $("count").append(" · East");
  $("grid").innerHTML=list.map((p,i)=>{
    const bodyOnly=words.length&&!words.every(w=>p.head.includes(w));
    const sn=bodyOnly?snippet(p.body,words):"";
    const th=p.thumb?`<img src="${esc(p.thumb)}" alt="" width="800" height="450"${i<3?"":' loading="lazy"'} decoding="async">`:`<div class="cover"><b>${esc(p.short)}</b><small>${esc(p.repo)}</small></div>`;
    return `<article class="card"><div class="thumb">${th}</div>
<div class="ctags">${p.tags.map(t=>`<button type="button" class="ctag" data-t="${esc(t)}">${hl(t,words)}</button>`).join("")}</div>
<h2><a href="${esc(p.file)}">${hl(p.title,words)}</a></h2>
<p class="s">${hl(p.sub,words)}</p>${sn?`<p class="snip"><b>본문</b>${hl(sn,words)}</p>`:""}
<p class="by"><span>${p.repo?esc(p.repo)+" · ":""}읽는 데 ${p.min}분</span><span class="fb-vc" data-v="${esc(p.file.replace(/\.html$/,""))}"></span></p></article>`;
  }).join("");
  if(window.fbCount)fbCount();
  $("empty").hidden=list.length>0;
  $("clear").hidden=!q;
  chips();sync();
}
$("q").addEventListener("input",e=>{q=e.target.value.trim();render();});
$("clear").addEventListener("click",()=>{q="";$("q").value="";render();$("q").focus();});
$("reset").addEventListener("click",()=>{q="";cat="";tag="";$("q").value="";render();});
$("chips").addEventListener("click",e=>{const b=e.target.closest(".tab");if(!b)return;cat=b.dataset.c;if(!cat)tag="";render();showTab();});
$("chips").addEventListener("scroll",fade,{passive:true});addEventListener("resize",fade);
$("tagpill").addEventListener("click",()=>{tag="";render();});
$("grid").addEventListener("click",e=>{const b=e.target.closest(".ctag");if(!b)return;e.preventDefault();tag=b.dataset.t===tag?"":b.dataset.t;render();scrollTo({top:0,behavior:"smooth"});});
addEventListener("keydown",e=>{if(e.key==="/"&&document.activeElement!==$("q")){e.preventDefault();$("q").focus();}});
render();showTab();
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{fade();showTab();});
}
</script>
</body>
</html>
"""

out = DIR / "index.html"
out.write_text(PAGE.replace("__DATA__", data).replace("__CATS__", cats_json), encoding="utf-8")
print(f"wrote {out} ({len(posts)} posts, {out.stat().st_size/1024:.0f} KB)")
# 어느 카드도 쓰지 않는 옛 썸네일(t*- 파일)을 지운다
keep = {p["thumb"] for p in posts if p["thumb"]}
for t in (DIR / "img").glob("*/t[0-9]*-*.webp"):
    if t.relative_to(DIR).as_posix() not in keep:
        t.unlink()
        print(f"removed old thumbnail {t.relative_to(DIR)}")
if uncat:
    print("WARNING posts with no category (add their tags to tools/categories.json):", ", ".join(uncat))
if unmapped:
    print("note: tags not in any category (fine, they stay as card tags):", ", ".join(unmapped))
for p in posts:
    print(f"  {p['file']}: {p['min']}분, tags={p['tags']}, thumb={'yes' if p['thumb'] else 'no'}, body={len(p['body'])}자")
sys.stdout.flush()
check = subprocess.run([sys.executable, "-I", str(pathlib.Path(__file__).resolve().parent / "check_images.py"), str(DIR)])
sys.exit(check.returncode)
