#!/usr/bin/env python3
"""Write mcp/index.json, the search index the Fieldbook MCP server (mcp/) reads.

python3 -I tools/build_mcp_index.py [--out mcp/index.json] [--wiki wiki]

Reads wiki/ only (never writes there). The index keeps what the server needs to answer in one call:
- nodes (wiki/entities): slug, type, name, description, aliases, tags, status, last_verified, repo, sources,
  Current picture lines, section titles, absolute md and human-page URLs, and the verdict fields
  (metadata goals, use_when, avoid_when, install_risk, cost, and the ## Verdict lines), left out when empty.
- articles (wiki/sources): title, date, tags, repo, summary, the three-line summary, section titles, URLs.
- cautions (wiki/cautions*.md except cautions-history.md, medium and low possibly split by number range): rank number,
  severity, tool slugs, the line, source, as-of and file. Pattern lines too.
- guides (wiki/guides/<goal>.md, type: guide): recommended [[slug]] links from "Pick by situation" in order,
  links under "Avoid or be careful", the Current picture. Empty until the wiki adds guides.
- goals: the goal slugs and their one-line meaning, read from _schema.md ("판정 칸").
- map: the "Where to start" lines of wiki/_index.md.
Bodies beyond the Current picture stay out; the server fetches the md file from GitHub Pages when a section is asked for.
Run it after the wiki changes, then commit mcp/index.json so Pages and deployments pick it up.
"""
import argparse, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "wiki"
BASE = "https://fieldbook-wiki.pages.dev/"
VERSION = 1
CP_CAP = 8000  # bytes of Current picture kept per node; the rest is fetched from Pages on show()
OPTIONAL = ("repo", "home", "license", "goals", "use_when", "avoid_when", "install_risk", "cost", "verdict")
LINK = re.compile(r"\[\[([a-z0-9-]+)\]\]")
SRC_TAG = re.compile(r"\[source:\s*([^|\]]+?)\s*(?:\|\s*as-of:\s*([^\]]+?)\s*)?\]")
FENCE = re.compile(r"^\s*(```|~~~)")


# ---------- frontmatter: a small YAML subset (maps, flow and block lists, quoted scalars) ----------

def _scalar(v):
    v = v.strip()
    if not v:
        return ""
    if v[0] == '"':
        try:
            return json.loads(v)
        except ValueError:
            return v.strip('"')
    if v[0] == "'":
        return v[1:-1].replace("''", "'") if v.endswith("'") else v.strip("'")
    if v[0] == "[" and v.endswith("]"):
        return _flow_list(v)
    if v[0] == "{" and v.endswith("}"):
        try:
            return json.loads(v)
        except ValueError:
            return v
    return v


def _flow_list(v):
    try:
        out = json.loads(v)
        if isinstance(out, list):
            return [str(x) for x in out]
    except ValueError:
        pass
    items, cur, q = [], "", None
    for ch in v[1:-1]:
        if q:
            cur += ch
            if ch == q:
                q = None
        elif ch in "\"'":
            q = ch
            cur += ch
        elif ch == ",":
            items.append(cur)
            cur = ""
        else:
            cur += ch
    items.append(cur)
    return [str(_scalar(x)) for x in items if x.strip()]


def parse_front(text):
    """Return (meta dict, body). Nested maps become dicts; unknown shapes fall back to strings."""
    m = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    lines = m.group(1).splitlines()
    root = {}
    stack = [(-1, root)]  # (indent, container)
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        ind = len(line) - len(line.lstrip(" "))
        while len(stack) > 1 and ind <= stack[-1][0]:
            stack.pop()
        cont = stack[-1][1]
        s = line.strip()
        if s.startswith("- ") or s == "-":
            if isinstance(cont, list):
                cont.append(_scalar(s[1:]))
            i += 1
            continue
        k = re.match(r"([A-Za-z0-9_-]+):\s*(.*)$", s)
        if not k or not isinstance(cont, dict):
            i += 1
            continue
        key, val = k.group(1), k.group(2)
        if val in ("|", ">", "|-", ">-"):
            block, j = [], i + 1
            while j < len(lines) and (not lines[j].strip() or len(lines[j]) - len(lines[j].lstrip(" ")) > ind):
                block.append(lines[j].strip())
                j += 1
            cont.setdefault(key, (" " if val[0] == ">" else "\n").join(block).strip())
            i = j
            continue
        if val == "":
            nxt = next((x for x in lines[i + 1:] if x.strip()), "")
            nind = len(nxt) - len(nxt.lstrip(" "))
            if nxt.strip().startswith("-") and nind >= ind:
                child, depth = [], min(ind, nind - 1)  # "key:\n- a" may sit at the key's own indent
            else:
                child, depth = {}, ind
            cont.setdefault(key, child)
            stack.append((depth, child))
            i += 1
            continue
        cont.setdefault(key, _scalar(val))
        i += 1
    return root, text[m.end():]


def pick(meta, key, default=""):
    """Top level first, then metadata (the schema nests type/tags/status there)."""
    if key in meta and meta[key] not in ("", None):
        return meta[key]
    md = meta.get("metadata")
    if isinstance(md, dict) and key in md and md[key] not in ("", None):
        return md[key]
    return default


def as_list(v):
    if v in ("", None, "none"):
        return []
    if isinstance(v, list):
        return [str(x) for x in v if str(x).strip()]
    if isinstance(v, dict):
        return [f"{k}: {x}" for k, x in v.items()]
    return [str(v)]


def as_text(v):
    if v in (None, "none"):
        return ""
    if isinstance(v, list):
        return "; ".join(str(x) for x in v)
    if isinstance(v, dict):
        return ", ".join(f"{k} {x}" for k, x in v.items())
    return str(v)


def none_to_empty(v):
    v = as_text(v)
    return "" if v.lower() == "none" else v


# ---------- body helpers ----------

def headings(body):
    out, fenced = [], False
    for line in body.splitlines():
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced and line.startswith("## "):
            out.append(line[3:].strip())
    return out


def section_lines(body, name):
    out, inside, fenced = [], False, False
    for line in body.splitlines():
        if FENCE.match(line):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip().lower().startswith(name.lower())
            continue
        if inside and line.strip():
            out.append(line.rstrip())
    return out


def url(p):
    return BASE + "wiki/" + p.relative_to(W).as_posix()


def human_url(source_slug):
    """The blog page for an article, if site/ has it."""
    return BASE + f"site/{source_slug}.html" if (ROOT / "site" / f"{source_slug}.html").exists() else ""


# ---------- builders ----------

def build_nodes():
    nodes = []
    for p in sorted((W / "entities").glob("*.md")):
        meta, body = parse_front(p.read_text(encoding="utf-8"))
        cp_all = [l for l in section_lines(body, "Current picture") if not l.startswith("다른 섹션")]
        cp, size = [], 0
        for l in cp_all:
            size += len(l.encode()) + 1
            if size > CP_CAP and cp:
                break
            cp.append(l)
        sources = as_list(pick(meta, "sources", []))
        aliases = as_list(meta.get("aliases", []))
        node = {
            "slug": p.stem,
            "type": str(pick(meta, "type", "other")),
            "name": aliases[0] if aliases else p.stem,
            "desc": str(meta.get("description", "")),
            "aliases": aliases,
            "tags": as_list(pick(meta, "tags", [])),
            "status": str(pick(meta, "status", "")),
            "lv": str(pick(meta, "last_verified", "")),
            "repo": none_to_empty(pick(meta, "repo", "")),
            "home": none_to_empty(pick(meta, "homepage", "")),
            "license": none_to_empty(pick(meta, "license", "")),
            "sources": sources,
            "cp": cp,
            "sections": [h for h in headings(body) if h.lower() != "current picture"],
            "goals": as_list(pick(meta, "goals", [])),
            "use_when": as_text(pick(meta, "use_when", "")),
            "avoid_when": as_text(pick(meta, "avoid_when", "")),
            "install_risk": as_text(pick(meta, "install_risk", "")),
            "cost": as_text(pick(meta, "cost", "")),
            "verdict": section_lines(body, "Verdict"),
            "md": url(p),
            "html": [h for h in (human_url(s) for s in sources) if h][:3],  # the rest: articles[].html
        }
        if len(cp) < len(cp_all):
            node["cp_more"] = len(cp_all) - len(cp)
        nodes.append({k: v for k, v in node.items() if v or k not in OPTIONAL})
    return nodes


def build_articles():
    arts = []
    for p in sorted((W / "sources").glob("*.md"), reverse=True):
        meta, body = parse_front(p.read_text(encoding="utf-8"))
        title = str(pick(meta, "title", p.stem))
        summary = str(meta.get("description", ""))
        if summary.startswith("원문 글: "):
            summary = summary[len("원문 글: "):]
            if summary.startswith(title):
                summary = summary[len(title):].lstrip(". ")
        tldr = [l for l in section_lines(body, "세 줄 요약") if l.lstrip().startswith(("- ", "* ", "1", "2", "3"))]
        arts.append({
            "slug": p.stem,
            "title": title,
            "date": str(pick(meta, "date", "")),
            "tags": as_list(pick(meta, "tags", [])),
            "repo": none_to_empty(pick(meta, "repo", "")),
            "summary": summary,
            "tldr": tldr,
            "sections": [h for h in headings(body) if h != "세 줄 요약"][:30],
            "md": url(p),
            "html": human_url(p.stem),
        })
    return arts


def caution_files():
    """wiki/cautions*.md in rank order (cautions.md, cautions-medium*.md, cautions-low*.md), without cautions-history.md.
    medium and low are split by number range when a file nears 100 KB (cautions-medium-2.md, cautions-low-2.md, ...)."""
    def order(p):
        if p.name == "cautions-patterns.md":  # unnumbered pattern lines moved out of cautions.md (100 KB limit)
            return (0, 2)
        sev = 0 if p.name == "cautions.md" else 1 if p.name.startswith("cautions-medium") else 2
        part = re.search(r"-(\d+)\.md$", p.name)
        return (sev, int(part.group(1)) if part else 1)
    return sorted((p for p in W.glob("cautions*.md") if p.name != "cautions-history.md"), key=order)


def build_cautions():
    out = []
    for p in caution_files():
        name = p.name
        head, fenced = "", False
        for line in p.read_text(encoding="utf-8").splitlines():
            if FENCE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            if line.startswith("## "):
                head = line[3:].strip().lower()
                continue
            num = re.match(r"(\d+)\.\s+(.*)$", line)
            sev = head if head in ("high", "medium", "low") else ""
            if num and sev:
                text = num.group(2)
            elif line.startswith("- ") and "패턴" in head:
                text, sev = line[2:], "pattern"
            else:
                continue
            lead = text.split(" — ", 1)[0] if " — " in text else ""
            tools = LINK.findall(lead) or (LINK.findall(text) if sev == "pattern" else [])
            tags = SRC_TAG.findall(text)
            clean = SRC_TAG.sub("", text).rstrip()
            out.append({
                "n": int(num.group(1)) if num and sev != "pattern" else None,
                "sev": sev,
                "tools": list(dict.fromkeys(tools)),
                "text": clean,
                "src": ", ".join(dict.fromkeys(s.strip() for s, _ in tags)),
                "asof": max((d.strip() for _, d in tags if d), default=""),
                "f": name,
            })
    return out


def sub_lines(lines, name):
    """Lines under a '### <name>' heading inside a list of section lines (stops at the next ###)."""
    out, inside = [], False
    for line in lines:
        if line.startswith("### "):
            if inside:
                break
            inside = line[4:].strip().lower().startswith(name.lower())
            continue
        if inside and line.strip():
            out.append(line.rstrip())
    return out


NOT_TOOLS = {"cautions", "cautions-medium", "cautions-low", "cautions-history", "_index", "_index-by-source"}


def not_tools():
    """Links that are wiki files, not tools: the index files and every cautions*.md and _index*.md (_index-2.md, _index-by-source*.md and other split files included)."""
    return NOT_TOOLS | {p.stem for p in W.glob("cautions*.md")} | {p.stem for p in W.glob("_index*.md")}


def build_guides():
    """wiki/guides/<goal>.md per _schema.md: Current picture, Pick by situation, Avoid or be careful, ..."""
    d = W / "guides"
    out = []
    if not d.is_dir():
        return out
    NOT_TOOLS = not_tools()
    for p in sorted(d.glob("*.md")):
        meta, body = parse_front(p.read_text(encoding="utf-8"))
        if str(pick(meta, "type", "guide")) not in ("guide", ""):
            continue
        pick_sec = section_lines(body, "Pick by situation")
        mainstream = sub_lines(pick_sec, "주류")
        tried = sub_lines(pick_sec, "Fieldbook")
        unneeded = sub_lines(pick_sec, "이 목표엔") or sub_lines(pick_sec, "이 목표와 무관")
        picks_from = "\n".join(tried or pick_sec) or body
        unneeded_slugs = [x for x in dict.fromkeys(LINK.findall("\n".join(unneeded))) if x not in NOT_TOOLS]
        avoid = [x for x in dict.fromkeys(LINK.findall("\n".join(section_lines(body, "Avoid")))) if x not in NOT_TOOLS]
        picks = [x for x in dict.fromkeys(LINK.findall(picks_from)) if x not in NOT_TOOLS and x not in unneeded_slugs]
        name = str(meta.get("name", p.stem))
        out.append({
            "slug": p.stem,
            "name": name,
            "desc": str(meta.get("description", "")),
            "aliases": as_list(meta.get("aliases", [])),
            "goals": list(dict.fromkeys([name, p.stem] + as_list(pick(meta, "goals", [])))),
            "picks": picks,
            "avoid": avoid,
            "mainstream": [SRC_TAG.sub("", l).rstrip() for l in mainstream][:10],
            "unneeded": [SRC_TAG.sub("", l).rstrip() for l in unneeded][:8],
            "unneeded_slugs": unneeded_slugs,
            "cp": section_lines(body, "Current picture"),
            "lines": [l.rstrip() for l in body.splitlines() if l.strip() and not l.startswith("## ")][:60],
            "sections": headings(body),
            "sources": as_list(pick(meta, "sources", [])),
            "lv": str(pick(meta, "last_verified", "")),
            "md": url(p),
        })
    return out


def build_goal_list():
    """The goal slugs defined in _schema.md under "판정 칸" ("- fe-qa: FE 화면 검증·QA…")."""
    p = W / "_schema.md"
    if not p.exists():
        return []
    out, inside = [], False
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("목표 slug"):
            inside = True
            continue
        if inside:
            m = re.match(r"-\s+([a-z0-9-]+):\s*(.+)$", line.strip())
            if m:
                out.append({"slug": m.group(1), "desc": m.group(2).strip()})
            elif line.strip() and out:
                break
    return out


def build_map():
    p = W / "_index.md"
    if not p.exists():
        return []
    _, body = parse_front(p.read_text(encoding="utf-8"))
    return [l[2:] if l.startswith("- ") else l for l in section_lines(body, "Where to start")]


def main():
    global W
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "mcp" / "index.json"))
    ap.add_argument("--wiki", default=str(W), help="wiki folder to read (tests point this at a fixture)")
    a = ap.parse_args()
    W = pathlib.Path(a.wiki).resolve()
    nodes, arts = build_nodes(), build_articles()
    dates = [n["lv"] for n in nodes if n["lv"]] + [x["date"] for x in arts if x["date"]]
    index = {
        "v": VERSION,
        "name": "fieldbook",
        "base": BASE,
        "wiki_as_of": max(dates) if dates else "",
        "nodes": nodes,
        "articles": arts,
        "cautions": build_cautions(),
        "guides": build_guides(),
        "goals": build_goal_list(),
        "map": build_map(),
        "files": {"index": BASE + "wiki/_index.md", "skill": BASE + "wiki/SKILL.md", "llms": BASE + "llms.txt",
                  "cautions": [BASE + f"wiki/{p.name}" for p in caution_files()]},
    }
    text = json.dumps(index, ensure_ascii=False, separators=(",", ":"))
    for m in re.finditer(r"(/Users/|/home/)[A-Za-z0-9._-]+/", text):
        print("warning: the index contains a home path; check the wiki text:", text[max(0, m.start() - 40):m.end() + 20])
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    c = index["cautions"]
    print(f"{out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}: {len(text.encode()) / 1024:.0f} KB, "
          f"{len(nodes)} nodes, {len(arts)} articles, {sum(1 for x in c if x['n'])} cautions "
          f"(+{sum(1 for x in c if not x['n'])} pattern lines), {len(index['guides'])} guides, {len(index['goals'])} goal slugs, "
          f"{sum(1 for n in nodes if n.get('goals'))} nodes with goals, {len(index['map'])} map lines")


if __name__ == "__main__":
    main()
