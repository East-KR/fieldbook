"""Inline local images into a report so it opens as one file.

python3 -I embed.py <draft.html> <final.html>
Every src="..." pointing at a local png/jpg/jpeg/webp/gif/svg (relative to the draft) becomes a data: URI.
"""
import base64, mimetypes, pathlib, re, sys

src, dst = map(pathlib.Path, sys.argv[1:3])
base = src.parent
text = src.read_text(encoding="utf-8")
missing = []


def repl(m):
    ref = m.group(2)
    if ref.startswith(("data:", "http:", "https:")):
        return m.group(0)
    f = (base / ref).resolve()
    if not f.exists():
        missing.append(ref)
        return m.group(0)
    mime = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
    return f'{m.group(1)}"data:{mime};base64,{base64.b64encode(f.read_bytes()).decode()}"'


out = re.sub(r'(src=)"([^"]+\.(?:png|jpe?g|webp|gif|svg))"', repl, text, flags=re.I)
dst.write_text(out, encoding="utf-8")
size = dst.stat().st_size / 1048576
print(f"wrote {dst} ({size:.1f} MB)")
if missing:
    print("MISSING images:", ", ".join(missing))
    sys.exit(1)
if size > 15:
    print("WARNING: over 15 MB, shrink screenshots (fewer, or --width 1100)")
