"""Fieldbook 다국어: HTML을 번역 조각(segment)으로 나누고, 번역으로 다시 짜는 핵심 모듈.

tools/i18n.py가 쓴다. 혼자서는 돌리지 않는다.

- parse(html) -> 나무(El). serialize(나무)는 원문과 바이트까지 같다(roundtrip 검사).
- render(나무, tr) -> HTML. 블록 요소 안의 인라인 덩어리(run)마다, 글자에 한글이 있으면 조각 하나를 만든다.
  조각 글자: 인라인 태그는 <x1>…</x1>, 빈 태그는 <x2/>, 인라인 코드는 <c3>…</c3>(내용은 번역하지 않고 원문을 다시 넣는다).
  tr(src, kind)가 번역을 돌려주면 그걸로 바꾸고, None이면 원문 그대로 둔다(추출할 때는 tr이 조각을 모으기만 한다).
- 속성(alt, title, aria-label, placeholder, meta content)은 값에 한글이 있으면 따로 조각이 된다.
- 번역하지 않는 곳: <pre>, <script>, <style>, <svg>, <textarea>, 인라인 <code>의 내용, 그리고 skip(el)이 True인 요소.
- 빌드가 채우는 숫자(<span data-fb-stat="…">, MCP 연결 페이지의 글·노드·주의점 수)는 빈 자리표시 <xN/>가 되고 내용은 조각에 들지 않는다.
"""
import hashlib
import html as H
import re

HANGUL = re.compile(r"[가-힣ᄀ-ᇿ㄰-㆏]")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
INLINE = {"a", "b", "strong", "em", "i", "u", "s", "small", "sub", "sup", "mark", "kbd", "abbr", "br", "code",
          "span", "q", "cite", "time", "var", "del", "ins", "wbr", "img"}
# 인라인 태그지만 글자 조각을 따로 두는 것(배지·태그·이름표). 문장 속에 섞이지 않고 혼자 서 있다.
BLOCKISH = {"tag", "st", "lv", "fs-badge", "fs-name", "fb-vc"}
ATTRS = ("alt", "title", "aria-label", "placeholder")
META_CONTENT = re.compile(r'\b(?:name|property)\s*=\s*"(?:description|og:title|og:description|twitter:title|twitter:description)"', re.I)

TOK = re.compile(r"""
 (?P<comment><!--.*?-->)
|(?P<opaque><(?P<otag>script|style|pre|textarea|svg)\b[^>]*>.*?</(?P=otag)\s*>)
|(?P<end></(?P<etag>[a-zA-Z][\w-]*)\s*>)
|(?P<start><(?P<stag>[a-zA-Z][\w-]*)(?P<attrs>(?:\s+[^\s=>/]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+))?)*)\s*(?P<sc>/?)>)
|(?P<decl><![^>]*>)
|(?P<text>[^<]+|<)
""", re.S | re.X | re.I)
CLASS = re.compile(r"""\sclass\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)


class El:
    __slots__ = ("tag", "start", "end", "children", "parent")

    def __init__(self, tag, start, parent=None):
        self.tag, self.start, self.end, self.children, self.parent = tag, start, "", [], parent

    @property
    def classes(self):
        m = CLASS.search(self.start)
        return set((m.group(1) or m.group(2) or "").split()) if m else set()

    def attr(self, name):
        m = re.search(r"""\s%s\s*=\s*(?:"([^"]*)"|'([^']*)')""" % re.escape(name), self.start, re.I)
        return H.unescape(m.group(1) if m.group(1) is not None else m.group(2)) if m else None


class Raw:
    """글자(text)나 주석·선언·통째로 두는 요소(opaque)."""
    __slots__ = ("kind", "raw", "tag")

    def __init__(self, kind, raw, tag=""):
        self.kind, self.raw, self.tag = kind, raw, tag


def parse(s):
    root = El("#root", "")
    stack = [root]
    for m in TOK.finditer(s):
        cur = stack[-1]
        if m.group("start") is not None:
            tag = m.group("stag").lower()
            el = El(tag, m.group(0), cur)
            cur.children.append(el)
            if tag not in VOID and not m.group("sc"):
                stack.append(el)
        elif m.group("end") is not None:
            tag = m.group("etag").lower()
            for i in range(len(stack) - 1, 0, -1):
                if stack[i].tag == tag:
                    stack[i].end = m.group(0)
                    del stack[i:]
                    break
            else:
                cur.children.append(Raw("raw", m.group(0)))
        elif m.group("opaque") is not None:
            cur.children.append(Raw("opaque", m.group(0), m.group("otag").lower()))
        elif m.group("text") is not None:
            cur.children.append(Raw("text", m.group(0)))
        else:
            cur.children.append(Raw("raw", m.group(0)))
    return root


def serialize(n):
    if isinstance(n, Raw):
        return n.raw
    return n.start + "".join(serialize(c) for c in n.children) + n.end


def seg_hash(src):
    return hashlib.sha1(src.encode("utf-8")).hexdigest()[:12]


def esc_text(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def esc_attr(t):
    return t.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def plain(raw):
    """HTML 글자 → 조각 글자: 엔티티는 풀고 &, <, >만 다시 감싼다. 공백은 하나로."""
    return esc_text(H.unescape(raw))


def has_hangul_text(node):
    """코드와 통째로 두는 요소를 뺀 글자에 한글이 있나."""
    if isinstance(node, Raw):
        return node.kind == "text" and bool(HANGUL.search(H.unescape(node.raw)))
    if node.tag == "code":
        return False
    return any(has_hangul_text(c) for c in node.children)


def is_stat(n):
    """빌드가 채우는 숫자 자리(<span data-fb-stat="…">). 번역 조각에서는 빈 자리표시 <xN/>로, 페이지에는 그대로 둔다."""
    return isinstance(n, El) and n.tag == "span" and "data-fb-stat=" in n.start


def is_inline(n):
    if isinstance(n, Raw):
        return n.kind == "text"
    return n.tag in INLINE and not (n.classes & BLOCKISH)


class Renderer:
    """tr(src, kind) -> 번역 글자 | None. skip(el) -> True면 그 요소는 손대지 않는다(속성도)."""

    def __init__(self, tr, skip=None, on_heading=None):
        self.tr = tr
        self.skip = skip or (lambda el: False)
        self.on_heading = on_heading  # (el, 한국어 글자) -> 시작 태그에 덧붙일 속성 글자

    # ── 속성 ──
    def start_tag(self, el):
        s = el.start
        names = ATTRS + (("content",) if el.tag == "meta" and META_CONTENT.search(s) else ())
        return self._attrs(s, names)

    def _attrs(self, s, names):
        rx = re.compile(r"""\s(%s)\s*=\s*("|')(.*?)\2""" % "|".join(re.escape(n) for n in names), re.I | re.S)

        def sub(m):
            name, q, val = m.group(1), m.group(2), m.group(3)
            v = H.unescape(val)
            if not HANGUL.search(v):
                return m.group(0)
            t = self.tr(re.sub(r"\s+", " ", esc_text(v)).strip(), "attr:" + name.lower())
            if t is None:
                return m.group(0)
            return f" {name}={q}{esc_attr(H.unescape(t))}{q}"
        return rx.sub(sub, s)

    # ── 나무 ──
    def node(self, n):
        if isinstance(n, Raw):
            return n.raw
        if n.tag != "#root" and self.skip(n):
            return serialize(n)
        start = self.start_tag(n) if n.tag != "#root" else ""
        if self.on_heading and n.tag in ("h2", "h3"):
            extra = self.on_heading(n, H.unescape(re.sub(r"<[^>]+>", "", "".join(serialize(c) for c in n.children))).strip())
            if extra:
                start = start[:-1] + extra + ">" if not start.endswith("/>") else start
        return start + self.children(n) + n.end

    def children(self, el):
        out, run = [], []
        kind = el.tag + "".join("." + c for c in sorted(el.classes & BLOCKISH)) if isinstance(el, El) and el.tag != "#root" else el.tag
        for c in el.children:
            if is_inline(c) and not (isinstance(c, El) and self.skip(c)):
                run.append(c)
            else:
                out.append(self.run(run, kind))
                run = []
                out.append(self.node(c))
        out.append(self.run(run, kind))
        return "".join(out)

    def run(self, run, kind):
        if not run:
            return ""
        # 앞뒤 공백은 조각 밖에 둔다
        lead = trail = ""
        nodes = list(run)
        if isinstance(nodes[0], Raw):
            t = nodes[0].raw
            s = t.lstrip()
            lead = t[: len(t) - len(s)]
            nodes[0] = Raw("text", s) if s else None
        if nodes and isinstance(nodes[-1], Raw) and nodes[-1] is not None:
            t = nodes[-1].raw
            s = t.rstrip()
            trail = t[len(s):]
            nodes[-1] = Raw("text", s) if s else None
        nodes = [n for n in nodes if n is not None and not (isinstance(n, Raw) and n.raw == "")]
        if not nodes:
            return lead + trail
        if not any(has_hangul_text(n) for n in nodes):
            return lead + "".join(self.inline_plain(n) for n in nodes) + trail
        top_text = "".join(n.raw for n in nodes if isinstance(n, Raw))
        els = [n for n in nodes if isinstance(n, El)]
        if not top_text.strip() and els:
            # 글자 없이 요소만 늘어선 덩어리(byline, 배지+제목 등): 요소마다 따로 조각을 만든다
            out = []
            for n in nodes:
                if isinstance(n, Raw):
                    out.append(n.raw)
                elif n.tag == "code" or n.tag in VOID:
                    out.append(self.inline_plain(n))
                else:
                    out.append(self.start_tag(n) + self.run(list(n.children), n.tag + "".join("." + c for c in sorted(n.classes & BLOCKISH))) + n.end)
            return lead + "".join(out) + trail
        src, table = self.encode(nodes)
        t = self.tr(src, kind)
        if t is None:
            return lead + "".join(self.inline_plain(n) for n in nodes) + trail
        return lead + self.decode(t, table) + trail

    def inline_plain(self, n):
        """번역하지 않는 인라인 노드: 속성만 번역하고 나머지는 그대로."""
        if isinstance(n, Raw):
            return n.raw
        if n.tag == "code" or self.skip(n):
            return serialize(n)
        return self.start_tag(n) + "".join(self.inline_plain(c) for c in n.children) + n.end

    def encode(self, nodes):
        table = {}
        k = [0]

        def enc(n):
            if isinstance(n, Raw):
                return plain(n.raw)
            k[0] += 1
            i = k[0]
            table[i] = n
            if n.tag == "code":
                return f"<c{i}>" + plain(re.sub(r"<[^>]+>", "", "".join(serialize(c) for c in n.children))) + f"</c{i}>"
            if is_stat(n):
                return f"<x{i}/>"  # 빌드가 채우는 숫자(data-fb-stat): 내용은 조각에 넣지 않아 숫자가 바뀌어도 번역이 그대로 맞는다
            if n.tag in VOID or not n.end:
                return f"<x{i}/>"
            return f"<x{i}>" + "".join(enc(c) for c in n.children) + f"</x{i}>"
        src = "".join(enc(n) for n in nodes)
        return re.sub(r"\s+", " ", src).strip(), table

    PH = re.compile(r"<(/?)([xc])(\d+)(/?)>")

    def decode(self, t, table):
        """번역 글자를 HTML로. 자리표시는 원래 요소로, 코드는 원문으로 되돌린다."""
        out, pos, stack = [], 0, []
        for m in self.PH.finditer(t):
            out.append(fix_text(t[pos:m.start()]) if not (stack and stack[-1][0] == "c") or stack[-1][2] else "")
            pos = m.end()
            close, kind, num, selfclose = m.group(1), m.group(2), int(m.group(3)), m.group(4)
            el = table.get(num)
            if el is None:
                continue
            if kind == "c":
                # 코드는 원문 그대로. 단, 코드 안에 한국어 자리 이름(<세션>)이 있고 요소가 글자만 담았으면 번역본을 쓴다.
                if not close:
                    own = all(isinstance(c, Raw) for c in el.children) and HANGUL.search(plain("".join(c.raw for c in el.children)))
                    out.append(self.start_tag(el) if own else serialize(el))
                    stack.append(("c", num, bool(own)))
                elif stack and stack[-1][:2] == ("c", num):
                    if stack.pop()[2]:
                        out.append(el.end)
                continue
            if selfclose:
                if is_stat(el):
                    out.append(serialize(el))
                    continue
                out.append(self.start_tag(el) if el.tag in VOID or not el.end else self.start_tag(el) + el.end)
            elif not close:
                out.append(self.start_tag(el))
                stack.append(("x", num))
            else:
                out.append(el.end)
                if stack and stack[-1] == ("x", num):
                    stack.pop()
        if not (stack and stack[-1][0] == "c") or stack[-1][2]:
            out.append(fix_text(t[pos:]))
        return "".join(out)


ENTITY = re.compile(r"&(?:#\d+|#x[0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]*);")


def fix_text(t):
    """번역 글자 속 글자를 HTML 글자로: 엔티티는 풀었다가 다시 감싼다(떠도는 < & 도 안전하게)."""
    return esc_text(H.unescape(t))


def placeholders(s):
    """조각 속 자리표시: [(종류, 번호, 열기/닫기/빈)] 순서대로."""
    return [(m.group(2), int(m.group(3)), "self" if m.group(4) else ("close" if m.group(1) else "open"))
            for m in Renderer.PH.finditer(s)]


def ph_tree(s):
    """자리표시의 부모 관계 {번호: 부모 번호 또는 0}. 짝이 안 맞으면 ValueError."""
    parent, stack = {}, [0]
    for kind, num, what in placeholders(s):
        if what == "self":
            parent[num] = stack[-1]
        elif what == "open":
            if num in parent:
                raise ValueError(f"{kind}{num} 두 번 열림")
            parent[num] = stack[-1]
            stack.append(num)
        else:
            if stack[-1] != num:
                raise ValueError(f"{kind}{num} 닫는 자리가 맞지 않음")
            stack.pop()
    if len(stack) != 1:
        raise ValueError("닫히지 않은 자리표시")
    return parent


def code_spans(s):
    return {int(m.group(1)): m.group(2) for m in re.finditer(r"<c(\d+)>(.*?)</c\1>", s, re.S)}


def strip_ph(s):
    """자리표시와 코드 내용을 뺀 글자."""
    s = re.sub(r"<c(\d+)>.*?</c\1>", " ", s, flags=re.S)
    return H.unescape(re.sub(r"</?[xc]\d+/?>", "", s))
