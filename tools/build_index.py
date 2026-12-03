"""Build site/index.html (Fieldbook's list page) from the posts in site/.

python3 -I tools/build_index.py [site_dir]
Reads each <YYYY-MM-DD>-<name>.html post (template structure), takes title, subtitle, tags, reading time,
repo, body text (for full-text search) and the first image as a thumbnail (resized with macOS sips),
and writes a light, PC-width list page with search and tag filters. Run it after every new or changed post.
"""
import base64, html, json, pathlib, re, subprocess, sys, tempfile

DIR = pathlib.Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "site"


def text(fragment):
    fragment = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", fragment, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def thumb(src):
    m = re.match(r"data:image/(\w+);base64,(.*)", src, re.S)
    if not m:
        return None
    with tempfile.TemporaryDirectory() as d:
        raw = pathlib.Path(d, "in." + m.group(1))
        out = pathlib.Path(d, "out.jpg")
        raw.write_bytes(base64.b64decode(m.group(2)))
        r = subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "72", "--resampleWidth", "760", str(raw), "--out", str(out)], capture_output=True)
        if r.returncode != 0 or not out.exists():
            return None
        return "data:image/jpeg;base64," + base64.b64encode(out.read_bytes()).decode()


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
    img = re.search(r'<img[^>]+src="(data:image/[^"]+)"', a)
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
        "thumb": thumb(img.group(1)) if img else None,
    })
CATS = json.loads((pathlib.Path(__file__).resolve().parent / "categories.json").read_text(encoding="utf-8"))
for p in posts:
    p["cats"] = [c["name"] for c in CATS if set(c["tags"]) & set(p["tags"])]
    p["docs"] = "문서 정리" in p["tags"]
uncat = [p["file"] for p in posts if not p["cats"]]
known = {t for c in CATS for t in c["tags"]} | {"AI", "AI×FE", "FE", "문서 정리"}
unmapped = sorted({t for p in posts for t in p["tags"]} - known)
posts.sort(key=lambda p: (p["date"], p["file"]), reverse=False)
posts.sort(key=lambda p: p["date"], reverse=True)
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
.bar{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.bar .wrap{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr) auto;gap:14px 28px;align-items:center;padding-top:16px;padding-bottom:16px}
.search{position:relative}
.search svg{position:absolute;left:14px;top:50%;width:18px;height:18px;transform:translateY(-50%);fill:none;stroke:var(--mute);stroke-width:2;pointer-events:none}
.search input{width:100%;font:inherit;font-size:16px;color:var(--ink);background:#fff;border:1px solid #d9d9df;border-radius:12px;padding:11px 40px 11px 42px}
.search input:focus{outline:2px solid var(--accent);outline-offset:0;border-color:transparent}
.search input::placeholder{color:var(--mute)}
.search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none;display:none}
.clear{position:absolute;right:6px;top:50%;transform:translateY(-50%);width:32px;height:32px;border:0;border-radius:8px;background:transparent;color:var(--mute);font-size:18px;cursor:pointer}
.clear:hover{background:var(--code);color:var(--ink)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{font:inherit;font-size:14px;font-weight:600;min-height:36px;padding:5px 14px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--sub);cursor:pointer}
.chip span{font-weight:400;color:var(--mute);margin-left:5px}
.chip:hover{border-color:var(--accent);color:var(--accent)}
.chip[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:#fff}
.chip[aria-pressed=true] span{color:#c9c9cf}
.chip:focus-visible,.ctag:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.count{font-size:14px;color:var(--mute);white-space:nowrap}
.side{display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}
.seg button{font:inherit;font-size:13px;padding:6px 12px;border:0;border-left:1px solid var(--line);background:#fff;color:var(--sub);cursor:pointer;white-space:nowrap}
.seg button:first-child{border-left:0}
.seg button[aria-pressed=true]{background:var(--ink);color:#fff}
.seg button:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
.tagpill{font:inherit;font-size:13px;font-weight:600;color:var(--accent);background:var(--tint);border:0;border-radius:999px;padding:4px 12px;cursor:pointer;white-space:nowrap}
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
.by{margin:auto 0 0;font-size:13.5px;color:var(--mute)}
.empty{padding:90px 0 120px;text-align:center;color:var(--sub)}
.empty button{font:inherit;font-weight:600;margin-top:14px;padding:9px 18px;border-radius:10px;border:1px solid var(--line);background:#fff;cursor:pointer}
@media(max-width:1100px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.bar .wrap{grid-template-columns:minmax(0,1fr) auto}.chips{grid-column:1/-1;order:3}}
@media(max-width:700px){.wrap{padding:0 20px}header{padding-top:40px}.grid{grid-template-columns:minmax(0,1fr);gap:40px}.bar{position:static}}
</style>
</head>
<body>
<header><div class="wrap head">
  <h1>Fieldbook</h1>
  <nav class="llm" aria-label="LLM용 자료"><span>LLM용</span><a href="../llms.txt">llms.txt</a><a href="../wiki/_index.md">위키 목록</a><a href="../wiki/SKILL.md">읽는 법</a></nav>
</div></header>

<div class="bar"><div class="wrap">
  <div class="search">
    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
    <input id="q" type="search" placeholder="제목, 본문, 태그로 검색" autocomplete="off" aria-label="글 검색">
    <button class="clear" id="clear" type="button" aria-label="검색어 지우기" hidden>×</button>
  </div>
  <div class="chips" id="chips" role="group" aria-label="카테고리로 거르기"></div>
  <div class="side">
    <div class="seg" id="run" role="group" aria-label="직접 실행 여부">
      <button type="button" data-r="" aria-pressed="true">전체</button>
      <button type="button" data-r="run" aria-pressed="false" title="직접 설치하고 실행해 본 글">직접 써 봄</button>
      <button type="button" data-r="docs" aria-pressed="false" title="문서·코드·공식 이미지로 정리한 부분이 있는 글">문서 정리</button>
    </div>
    <button type="button" class="tagpill" id="tagpill" hidden></button>
    <div class="count" id="count" aria-live="polite"></div>
  </div>
</div></div>

<main class="wrap">
  <div class="grid" id="grid"></div>
  <div class="empty" id="empty" hidden>
    <div>조건에 맞는 글이 없어요.</div>
    <button type="button" id="reset">검색과 필터 지우기</button>
  </div>
</main>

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
let cat="",tag="",run="",q="";
try{const h=new URLSearchParams(location.hash.slice(1));cat=h.get("cat")||"";tag=h.get("tag")||"";run=h.get("run")||"";q=h.get("q")||"";
if(cat&&!CATS.some(c=>c.name===cat))cat="";if(tag&&!tagSet.has(tag))tag="";if(!["","run","docs"].includes(run))run="";}catch(e){}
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
const runOk=p=>!run||(run==="docs"?p.docs:!p.docs);
function chips(){
  const base=P.filter(runOk);
  const items=[["","전체",base.length,""],...CATS.map(c=>[c.name,c.name,base.filter(p=>p.cats.includes(c.name)).length,c.tags.join(", ")])];
  $("chips").innerHTML=items.map(([v,l,n,t])=>`<button type="button" class="chip" data-c="${esc(v)}" aria-pressed="${v===cat}"${t?` title="${esc(t)}"`:""}>${esc(l)}<span>${n}</span></button>`).join("");
  document.querySelectorAll("#run button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.r===run)));
  const tp=$("tagpill");tp.hidden=!tag;tp.textContent=tag?`태그: ${tag} ×`:"";tp.title="태그 필터 지우기";
}
function sync(){
  const h=new URLSearchParams();if(cat)h.set("cat",cat);if(tag)h.set("tag",tag);if(run)h.set("run",run);if(q)h.set("q",q);
  try{history.replaceState(null,"",h.toString()?"#"+h.toString():location.pathname+location.search);}catch(e){}
}
function render(){
  const words=q.toLowerCase().split(/\s+/).filter(Boolean);
  const list=P.filter(p=>runOk(p)&&(!cat||p.cats.includes(cat))&&(!tag||p.tags.includes(tag))&&words.every(w=>p.hay.includes(w)));
  $("count").textContent=(cat||tag||run||words.length)?`${list.length}편 / 전체 ${P.length}편`:`전체 ${P.length}편`;
  $("grid").innerHTML=list.map(p=>{
    const bodyOnly=words.length&&!words.every(w=>p.head.includes(w));
    const sn=bodyOnly?snippet(p.body,words):"";
    const th=p.thumb?`<img src="${p.thumb}" alt="" loading="lazy">`:`<div class="cover"><b>${esc(p.short)}</b><small>${esc(p.repo)}</small></div>`;
    return `<article class="card"><div class="thumb">${th}</div>
<div class="ctags">${p.tags.map(t=>`<button type="button" class="ctag" data-t="${esc(t)}">${hl(t,words)}</button>`).join("")}</div>
<h2><a href="${esc(p.file)}">${hl(p.title,words)}</a></h2>
<p class="s">${hl(p.sub,words)}</p>${sn?`<p class="snip"><b>본문</b>${hl(sn,words)}</p>`:""}
<p class="by">${esc(p.dateLabel)} · 읽는 데 ${p.min}분 · ${esc(p.repo)}</p></article>`;
  }).join("");
  $("empty").hidden=list.length>0;
  $("clear").hidden=!q;
  chips();sync();
}
$("q").addEventListener("input",e=>{q=e.target.value.trim();render();});
$("clear").addEventListener("click",()=>{q="";$("q").value="";render();$("q").focus();});
$("reset").addEventListener("click",()=>{q="";cat="";tag="";run="";$("q").value="";render();});
$("chips").addEventListener("click",e=>{const b=e.target.closest(".chip");if(!b)return;cat=b.dataset.c;if(!cat)tag="";render();});
$("run").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;run=b.dataset.r;render();});
$("tagpill").addEventListener("click",()=>{tag="";render();});
$("grid").addEventListener("click",e=>{const b=e.target.closest(".ctag");if(!b)return;e.preventDefault();tag=b.dataset.t===tag?"":b.dataset.t;render();scrollTo({top:0,behavior:"smooth"});});
addEventListener("keydown",e=>{if(e.key==="/"&&document.activeElement!==$("q")){e.preventDefault();$("q").focus();}});
render();
}
</script>
</body>
</html>
"""

out = DIR / "index.html"
out.write_text(PAGE.replace("__DATA__", data).replace("__CATS__", cats_json), encoding="utf-8")
print(f"wrote {out} ({len(posts)} posts, {out.stat().st_size/1024:.0f} KB)")
if uncat:
    print("WARNING posts with no category (add their tags to tools/categories.json):", ", ".join(uncat))
if unmapped:
    print("note: tags not in any category (fine, they stay as card tags):", ", ".join(unmapped))
for p in posts:
    print(f"  {p['file']}: {p['min']}분, tags={p['tags']}, thumb={'yes' if p['thumb'] else 'no'}, body={len(p['body'])}자")
