"""Inline every relative asset in showcase.src.html as a data URI -> ../taurra-identity-showcase.html"""
import base64, pathlib, re

here = pathlib.Path(__file__).parent
MIME = {".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2"}

def inline(m):
    p = (here / m.group(0)).resolve()
    return f"data:{MIME[p.suffix]};base64,{base64.b64encode(p.read_bytes()).decode()}"

html = re.sub(r"(?:\.\./)+(?:redesign-assets|assets)/[\w./-]+", inline, (here / "showcase.src.html").read_text())
assert "../" not in html, "an asset reference was not inlined"
out = here.parent / "taurra-identity-showcase.html"
out.write_text(html)
print(out, f"{len(html) / 1024:.0f} KB")
