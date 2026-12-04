# Builds the logo-only deliverables (self-contained HTML). Run: python3 build.py
#   ../candidates/direction-{a,b}-*.html, ../taurra-mark-final.html
import base64, hashlib, os, re
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union
from shapely import affinity

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
FONTS = os.path.join(HERE, '..', '..', '..', 'redesign-assets', 'fonts')
RUNA = os.path.join(HERE, '..', '..', 'run-a', 'src')
WM = os.path.join(HERE, '..', '..', '..', 'redesign-assets', 'logo-real.png')

C = dict(carbon='#1E1C1A', chalk='#F9F7F2', pumice='#9D988F', oat='#E8E0D4',
         clay='#B98B6F', umber='#6A5446', sage='#A8B09D', bay='#4E5A4B')

# ---------------- geometry ----------------
def P(g):
    out = ''
    for poly in getattr(g, 'geoms', [g]):
        for ring in [poly.exterior, *poly.interiors]:
            out += 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in ring.coords[:-1]) + 'Z'
    return out

def arch(cx, r, top, bottom):  # round-headed opening, semicircle clipped so it never overshoots the legs
    return unary_union([Point(cx, top + r).buffer(r, 256).intersection(box(cx - r, top, cx + r, top + r)),
                        box(cx - r, top + r, cx + r, bottom)])

def window(cx, r, top, bottom, f):
    """One light of the pair. f = radius of the concave fillet cut at its inner-bottom corner,
    which gives the pier between the lights a flared foot (so it reads as a pedestal, not a T)."""
    w = arch(cx, r, top, bottom)
    if f:
        sx = -1 if cx > 0 else 1; x = cx + sx * r  # inner jamb
        corner = box(min(x, x - sx * f), bottom - f, max(x, x - sx * f), bottom).difference(Point(x - sx * f, bottom - f).buffer(f, 128))
        w = w.difference(corner)
    return w

U = 10  # one module
CUTS = {  # all in modules. r arch radius, p pier, j jamb/lintel, leg, sill, proj ledge overhang, g rim slit, f foot fillet
    'large': dict(r=6, p=2, j=2, leg=8, sill=3, proj=2, g=1, f=3),
    'small': dict(r=6, p=4, j=3, leg=7, sill=4, proj=2, g=2, f=3),
    'micro': dict(r=5, p=5, j=3, leg=8, sill=4, proj=1, g=3, f=0),
}

def basin_window(cut='large'):
    k = {a: b * U for a, b in CUTS[cut].items()}
    r, p, j, leg, sill, proj, g, f = (k[x] for x in 'r p j leg sill proj g f'.split())
    c = r + p / 2; W = 2 * (c + r + j); top = j; bottom = top + r + leg
    body = unary_union([box(-W / 2, 0, W / 2, bottom), box(-W / 2 - proj, bottom, W / 2 + proj, bottom + sill)])
    void = unary_union([window(-c, r, top, bottom, f), window(c, r, top, bottom, f), box(-c, top, c, top + g)])
    return body.difference(void)

MARK = {k: basin_window(k) for k in CUTS}
for k, g in MARK.items():  # self-check: one solid, one connected void (two lights joined by the rim slit), basin attached to ledge
    assert g.is_valid and g.geom_type == 'Polygon' and len(g.interiors) == 1, k
    x0, y0, x1, y1 = g.bounds
    gpx = CUTS[k]['g'] * U * {'large': 64, 'small': 32, 'micro': 16}[k] / (x1 - x0)
    assert gpx >= 0.9, (k, 'rim slit under ~1px at its smallest intended width', gpx)

# --- candidate geometry (rejected + runners-up), same module ---
def niche():  # A2: arched alcove, basin set into its foot
    tile = box(-120, 0, 120, 320); r = 64
    b = Point(0, 170).buffer(r, 256).intersection(box(-r, 170, r, 170 + r))
    return tile.difference(arch(0, r, 34, 170)).difference(b.buffer(8, 128)).union(b)

def drop_door():  # A3: water drop with a doorway cut into its base
    d = unary_union([Point(0, 200).buffer(90, 256), Polygon([(0, 0), (-77.9, 155), (77.9, 155)])]).convex_hull
    return d.difference(arch(0, 34, 150, 330))

def bracket_pair():  # B1: two shelf brackets meeting make an arch
    s = 150; b = box(0, 0, s, s).difference(Point(s, s).buffer(s - 30, 256))
    return unary_union([b, affinity.scale(b, -1, 1, origin=(s + 4, 0))])

def hang():  # B2: the paddle's domed top edge with its real trapezoid hang-hole
    dome = Point(0, 600).buffer(560, 512).intersection(box(-170, 40, 170, 230))
    return dome.difference(Polygon([(-62, 95), (62, 95), (30, 150), (-30, 150)]).buffer(9, 64))

def quadrant():  # B3: ledge, quarter-disc support, one mounting point
    return unary_union([box(0, 0, 230, 28), Point(0, 0).buffer(170, 256).intersection(box(0, 0, 999, 999))]).difference(Point(40, 60).buffer(12, 64))

# ---------------- svg helpers ----------------
def svg(g, fill, h=None, w=None, pad=0, cls='mk', extra=''):
    x0, y0, x1, y1 = g.bounds
    vb = f'{x0 - pad:.1f} {y0 - pad:.1f} {x1 - x0 + 2 * pad:.1f} {y1 - y0 + 2 * pad:.1f}'
    size = f'height="{h}"' if h else f'width="{w}"'
    return f'<svg class="{cls}" viewBox="{vb}" {size} role="img" aria-label="Taurra mark"><path d="{P(g)}" fill="{fill}" fill-rule="evenodd"/>{extra}</svg>'

def mark(fill, h=None, w=None, cut=None):
    if cut is None:
        px = w if w else h * 1.8
        cut = 'large' if px >= 64 else 'small' if px >= 24 else 'micro'
    return svg(MARK[cut], fill, h=h, w=w)

# ---------------- page shell ----------------
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
FONT_CSS = ''
for fam, fn, style, w in [('Newsreader', 'Newsreader-normal', 'normal', '200 800'), ('Newsreader', 'Newsreader-italic', 'italic', '200 800'),
                          ('Hanken Grotesk', 'HankenGrotesk-normal', 'normal', '100 900'), ('Hanken Grotesk', 'HankenGrotesk-italic', 'italic', '100 900')]:
    FONT_CSS += f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(FONTS, fn + '.woff2'))}) format('woff2')}}\n"
for fn, style, w in [('DMMono-400-normal', 'normal', 400), ('DMMono-400-italic', 'italic', 400), ('DMMono-500-normal', 'normal', 500)]:
    FONT_CSS += f"@font-face{{font-family:'DM Mono';font-style:{style};font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(RUNA, fn + '.woff2'))}) format('woff2')}}\n"

WM_BYTES = open(WM, 'rb').read()
WM_B64 = base64.b64encode(WM_BYTES).decode()
WM_AR = 829 / 194
def wordmark(h, light=False):  # the real file, bytes untouched; on dark grounds a filter floods it Chalk
    st = ' style="filter:url(#toChalk)"' if light else ''
    return f'<img class="wm" src="data:image/png;base64,{WM_B64}" width="{h * WM_AR:.1f}" height="{h}" alt="Taurra"{st}>'

CSS = f'''{FONT_CSS}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--carbon:{C['carbon']};--chalk:{C['chalk']};--pumice:{C['pumice']};--oat:{C['oat']};--clay:{C['clay']};--umber:{C['umber']};--sage:{C['sage']};--bay:{C['bay']};
--serif:'Newsreader',serif;--sans:'Hanken Grotesk',sans-serif;--mono:'DM Mono',monospace;--line:rgba(30,28,26,.14)}}
body{{width:1440px;margin:0 auto;background:var(--chalk);color:var(--carbon);font:400 15px/1.6 var(--sans);-webkit-font-smoothing:antialiased;font-optical-sizing:auto}}
.mk{{display:block;flex:none;overflow:visible}}.wm{{display:block;flex:none}}
.sec{{padding:120px 72px 96px}}
.head{{display:grid;grid-template-columns:240px 1fr auto;align-items:end;gap:24px;margin-bottom:56px;border-top:1px solid var(--carbon);padding-top:18px}}
.head .no{{font:400 11px var(--mono);letter-spacing:.1em;text-transform:uppercase;align-self:start}}
.head h2{{font:300 64px/1 var(--serif);letter-spacing:-.025em}}.head h2 i{{font-weight:300}}
.head .aside{{font:400 11px/1.5 var(--mono);letter-spacing:.08em;text-transform:uppercase;text-align:right;color:var(--umber);max-width:320px}}
.cap{{display:flex;justify-content:space-between;gap:24px;margin-top:12px;font:400 10.5px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--umber)}}
.lbl{{position:absolute;font:400 10.5px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase}}
.big{{display:grid;grid-template-columns:820px 1fr;gap:16px}}
.big .stage{{background:var(--oat);height:760px;position:relative;display:flex;align-items:center;justify-content:center}}
.big .stage .lbl{{left:20px;bottom:18px;color:var(--umber)}}
.big .say{{background:var(--bay);color:var(--chalk);padding:48px 44px;display:flex;flex-direction:column;justify-content:space-between;gap:36px}}
.big .say q{{quotes:none;font:300 44px/1.1 var(--serif);letter-spacing:-.02em}}
.big .say ol{{list-style:none;display:grid;gap:20px}}
.big .say li{{display:grid;grid-template-columns:34px 1fr;font-size:14.5px;line-height:1.55;color:rgba(249,247,242,.86)}}
.big .say li b{{font:400 10.5px var(--mono);letter-spacing:.1em;color:var(--sage);padding-top:4px}}
.verdict{{display:inline-block;font:500 11px var(--mono);letter-spacing:.12em;text-transform:uppercase;padding:7px 12px;border:1px solid currentColor}}
.tiers{{display:flex;align-items:flex-end;gap:56px;border:1px solid var(--line);padding:48px 56px 64px;position:relative;margin-top:16px}}
.tiers .lbl{{bottom:18px;color:var(--umber)}}
.prose{{display:grid;grid-template-columns:240px 1fr 1fr;gap:24px 48px;margin-top:56px;font-size:15px;line-height:1.65}}
.prose h3{{font:400 11px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--umber)}}
.prose p+p{{margin-top:12px}}
'''

SVG_DEFS = f'<svg width="0" height="0" style="position:absolute"><filter id="toChalk" color-interpolation-filters="sRGB"><feFlood flood-color="{C["chalk"]}"/><feComposite in2="SourceAlpha" operator="in"/></filter></svg>'

def head(no, title, aside): return f'<div class="head"><div class="no">{no}</div><h2>{title}</h2><div class="aside">{aside}</div></div>'

def page(title, body, extra_css=''):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}{extra_css}</style></head><body>{SVG_DEFS}{body}</body></html>'

def check(path, html):
    """Self-checks before writing: no external requests, no off-palette colour, no exclamation marks in copy, wordmark bytes intact."""
    assert not re.search(r'https?://|//[a-z0-9.-]+\.[a-z]{2,}/', html), (path, 'external reference')
    assert not re.search(r'url\((?!data:|#)', html), (path, 'non-data url()')
    hexes = {h.upper() for h in re.findall(r'#[0-9A-Fa-f]{6}\b', html)}
    assert hexes <= {v.upper() for v in C.values()}, (path, hexes - {v.upper() for v in C.values()})
    text = re.sub(r'<style>.*?</style>|<[^>]+>', ' ', html, flags=re.S)
    assert '!' not in text, (path, 'exclamation mark in copy')
    for m in re.findall(r'data:image/png;base64,([A-Za-z0-9+/=]+)', html):
        assert base64.b64decode(m) == WM_BYTES, (path, 'wordmark bytes altered')
    open(path, 'w').write(html)
    print(f'ok {os.path.relpath(path, ROOT)}  {len(html) / 1e6:.2f} MB')

# ---------------- candidate pages ----------------
CANDS = [
    ('a', 1, 'basin-window', 'The basin window', MARK['large'], 'Chosen',
     'Two arched lights in a wall. <i>Between them, a basin.</i>',
     [('01', 'Reading one, at a glance: a twin arched window on a sill. Morning light, a bathroom wall, the room you close the door on.'),
      ('02', 'Reading two, a few seconds later: the pier between the lights is a pedestal basin. Rim, bowl, stem, foot, standing on the ledge. The light falls either side of it.'),
      ('03', 'Built from two circles, one slit and two fillets. No letter of the name is used. The foot fillets exist to stop an early version reading as a T.'),
      ('04', 'The sill projects past the wall: the ledge. Direction B\'s support gesture lives inside the winner, which is what Taurra\'s product does.')],
     'Wins. The only candidate with a real second reading that arrives late, that survives to 16 px as a recognisable shape, and that looks like nothing else on a skincare shelf.'),
    ('a', 2, 'lavabo-niche', 'The lavabo niche', niche(), 'Rejected',
     'An arched alcove <i>with a basin set in its foot.</i>',
     [('01', 'A wall niche with a wash basin, the oldest bathroom there is.'),
      ('02', 'Reads clearly at every size, which is its problem: there is only one reading. Doorway and basin are both visible at once, so there is no second look.'),
      ('03', 'A single arch inside a tile is the default wellness mark of the last three years, and the tile is the same anonymous block that sank the Lull Tile.')],
     'Rejected. One reading, arch trend, rectangle silhouette.'),
    ('a', 3, 'drop-door', 'The drop door', drop_door(), 'Rejected',
     'A water drop <i>with a doorway in its foot.</i>',
     [('01', 'Water plus a way in: the drop is the shower, the doorway is the pause.'),
      ('02', 'At a glance the drop reads as a flame and the doorway as a hearth. Warm water and fire are the stock language of plumbing and heating firms.'),
      ('03', 'Prior art is heavy: flame-and-drop templates are sold for plumbing and heating companies on every logo marketplace.')],
     'Rejected. Reads as a heating engineer.'),
    ('b', 1, 'bracket-pair', 'The bracket pair', bracket_pair(), 'Runner-up',
     'Two shelf brackets meet <i>and make an arch.</i>',
     [('01', 'One bracket is a mounting edge and a supporting quarter arc, nothing else. Two of them, mirrored, close into a doorway.'),
      ('02', 'The strongest B: real support geometry, and a bridge to Direction A.'),
      ('03', 'Breaks the brief\'s one-mounting-point rule, and at 16 px the hairline seam closes, leaving a plain arch, the trend the brief warns against.')],
     'Runner-up. Its idea, support becoming architecture, is carried by the winner\'s ledge.'),
    ('b', 2, 'hang', 'The hang', hang(), 'Rejected',
     'The paddle\'s domed top edge <i>with its real hang-hole.</i>',
     [('01', 'Taken from the product the way Wüsthof took The Cut from factory markings: the soft trapezoid hang-hole in the domed edge, measured from the macros.'),
      ('02', 'Honest and specific, but strangers read a mailbox slot or a handbag. And it is one step from a product silhouette, which the brief rules out.'),
      ('03', 'Kept on file as a possible detail mark, for example a deboss on packaging, not as the signature.')],
     'Rejected. Too close to product, misreads as a mailbox.'),
    ('b', 3, 'quadrant', 'The quadrant', quadrant(), 'Rejected',
     'A ledge, a quarter disc beneath it, <i>one mounting point.</i>',
     [('01', 'Exactly the brief: one mounting point, one supporting arc, nothing decorative.'),
      ('02', 'Exactly the problem: a quarter circle under a bar is generic Bauhaus geometry and an off-the-shelf shelf bracket.'),
      ('03', 'Too close to the cove proposal already set aside in the identity rounds.')],
     'Rejected. Correct, and anonymous.'),
]

def tiers_row(g, fill, sizes=(128, 64, 32, 16)):
    out = []
    for s in sizes:
        out.append(f'<div style="display:flex;flex-direction:column;align-items:flex-start;gap:14px">{svg(g, fill, w=s)}<span style="font:400 10px var(--mono);letter-spacing:.1em;color:var(--umber)">{s} PX</span></div>')
    return ''.join(out)

for d, n, slug, name, g, verdict, line, points, judgement in CANDS:
    dirname = 'Dual-reading mark' if d == 'a' else 'Refined bracket'
    x0, y0, x1, y1 = g.bounds
    stage = svg(g, C['bay'], w=500) if (x1 - x0) / (y1 - y0) > 1 else svg(g, C['bay'], h=500)
    small = MARK['small'] if slug == 'basin-window' else g
    body = f'''<section class="sec" style="padding-top:72px">{head(f"Direction {d.upper()} / {n}", f"{name}", f"{dirname}<br>candidate {d.upper()}{n}")}
<div class="big"><div class="stage">{stage}<span class="lbl">{name}, Bay on Oat</span></div>
<div class="say"><div><span class="verdict">{verdict}</span><q style="display:block;margin-top:28px">{line}</q></div>
<ol>{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in points)}</ol></div></div>
<div class="tiers">{tiers_row(small, C['bay'])}<div style="margin-left:auto;max-width:420px;font:300 22px/1.3 var(--serif)">{judgement}</div><span class="lbl" style="left:56px">Scale check, Bay on Chalk</span></div>
</section>'''
    check(os.path.join(ROOT, 'candidates', f'direction-{d}-{n}-{slug}.html'), page(f'Taurra mark candidate {d.upper()}{n}: {name}', body))

# ---------------- final page ----------------
L = MARK['large']; LX0, LY0, LX1, LY1 = L.bounds
k = {a: b * U for a, b in CUTS['large'].items()}
r, p, j, leg, sill, proj, g_, f = (k[x] for x in 'r p j leg sill proj g f'.split())
c = r + p / 2; Wb = 2 * (c + r + j); top = j; bottom = top + r + leg

def construction():
    s = 1.0; ln = f'stroke="{C["umber"]}" stroke-width="0.6" fill="none"'
    dash = f'stroke="{C["umber"]}" stroke-width="0.6" stroke-dasharray="3 3" fill="none"'
    t = lambda x, y, s_, anchor='start': f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font:400 5px var(--mono);letter-spacing:.08em;fill:{C["umber"]}">{s_}</text>'
    e = []
    for x in range(int(LX0), int(LX1) + 1, U):  # module grid
        e.append(f'<line x1="{x}" y1="{LY0 - 14}" x2="{x}" y2="{LY1 + 14}" stroke="{C["umber"]}" stroke-opacity=".18" stroke-width=".4"/>')
    for y in range(int(LY0), int(LY1) + 1, U):
        e.append(f'<line x1="{LX0 - 14}" y1="{y}" x2="{LX1 + 14}" y2="{y}" stroke="{C["umber"]}" stroke-opacity=".18" stroke-width=".4"/>')
    for cx in (-c, c):
        e.append(f'<circle cx="{cx}" cy="{top + r}" r="{r}" {dash}/><circle cx="{cx}" cy="{top + r}" r="1.4" fill="{C["umber"]}"/>')
        sx = 1 if cx < 0 else -1; x = cx + sx * r
        e.append(f'<circle cx="{x - sx * f}" cy="{bottom - f}" r="{f}" {dash}/>')
    e.append(f'<line x1="{LX0 - 14}" y1="{top + r}" x2="{LX1 + 14}" y2="{top + r}" {ln}/>')
    e.append(t(LX1 + 18, top + r + 1.6, 'SPRINGLINE'))
    e.append(t(LX1 + 18, top + g_ / 2 + 1.6, 'RIM SLIT 1U'))
    e.append(f'<line x1="{LX1 + 2}" y1="{top + g_ / 2}" x2="{LX1 + 15}" y2="{top + g_ / 2}" {ln}/>')
    e.append(t(LX1 + 18, bottom + sill / 2 + 1.6, 'LEDGE 3U, OVERHANG 2U'))
    e.append(t(-c, top + r + 12, 'R 6U', 'middle')); e.append(t(c, top + r + 12, 'R 6U', 'middle'))
    e.append(t(LX1 + 18, bottom - f / 2 + 1.6, 'FOOT FILLET R 3U')); e.append(f'<line x1="{c - r + f}" y1="{bottom - f / 2}" x2="{LX1 + 15}" y2="{bottom - f / 2}" {ln}/>')
    e.append(t(0, LY0 - 18, '34U x 19U   1U = R/6', 'middle'))
    pad = 24
    vb = f'{LX0 - pad} {LY0 - pad - 6} {LX1 - LX0 + 2 * pad + 80} {LY1 - LY0 + 2 * pad + 6}'
    return f'<svg viewBox="{vb}" width="1180" style="display:block"><path d="{P(L)}" fill="{C["bay"]}" fill-opacity=".9" fill-rule="evenodd"/>{"".join(e)}</svg>'

def basin_highlight():  # reading two, isolated: the pier island drawn alone in Clay inside a ghosted mark
    pier = box(-c, top + g_, c, bottom).difference(unary_union([window(-c, r, top, bottom, f), window(c, r, top, bottom, f)]))
    ghost = L.difference(pier)
    x0, y0, x1, y1 = L.bounds; pad = 10
    return f'<svg viewBox="{x0 - pad} {y0 - pad} {x1 - x0 + 2 * pad} {y1 - y0 + 2 * pad}" width="300"><path d="{P(ghost)}" fill="{C["bay"]}" fill-opacity=".22" fill-rule="evenodd"/><path d="{P(pier)}" fill="{C["bay"]}"/></svg>', \
           f'<svg viewBox="{x0 - pad} {y0 - pad} {x1 - x0 + 2 * pad} {y1 - y0 + 2 * pad}" width="300"><path d="{P(L)}" fill="{C["bay"]}" fill-opacity=".22" fill-rule="evenodd"/><path d="{P(unary_union([window(-c, r, top, bottom, f), window(c, r, top, bottom, f)]))}" fill="{C["bay"]}"/></svg>'

hl_basin, hl_lights = basin_highlight()

FINAL_CSS = '''
.cover{display:grid;grid-template-columns:860px 580px;height:880px}
.cover .field{background:var(--bay);display:flex;align-items:center;justify-content:center;position:relative}
.cover .field .lbl{left:28px;bottom:24px;color:var(--sage)}
.cover .side{padding:56px 64px 52px;display:flex;flex-direction:column;justify-content:space-between}
.cover .side h1{font:300 italic 46px/1.12 var(--serif);letter-spacing:-.015em;margin-top:40px;max-width:430px}
.cover .toc{display:grid;grid-template-columns:auto 1fr;gap:9px 18px;font:400 11px var(--mono);letter-spacing:.1em;text-transform:uppercase}
.cover .toc span:nth-child(odd){color:var(--umber)}
.reads{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:16px}
.reads>div{background:var(--oat);height:300px;position:relative;display:flex;align-items:center;justify-content:center}
.reads .lbl{left:18px;bottom:16px;right:18px;color:var(--umber)}
.cons{background:var(--chalk);border:1px solid var(--line);padding:40px 60px;display:flex;justify-content:center}
.scale{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.scale>div{border:1px solid var(--line);position:relative;display:flex;align-items:flex-end;gap:44px;padding:56px 48px 64px}
.scale .lbl{bottom:18px;left:48px;color:var(--umber)}
.scale small{display:block;white-space:nowrap;margin-top:12px;font:400 10px var(--mono);letter-spacing:.1em;color:var(--umber)}
.fav{background:var(--oat)}
.tab{width:240px;height:38px;background:var(--chalk);border-radius:10px 10px 0 0;display:flex;align-items:center;gap:10px;padding:0 14px;font:500 12px var(--sans)}
.pairs{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.pairs>div{height:300px;display:flex;align-items:center;justify-content:center;position:relative}
.pairs .lbl{left:16px;bottom:14px}
.lock{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:16px;margin-top:12px}
.lock>div{height:260px;display:flex;align-items:center;justify-content:center;position:relative;gap:26px}
.lock .lbl{left:16px;bottom:14px}
.apps{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:16px}
.apps>div{height:520px;position:relative;overflow:hidden}
.apps .lbl{left:20px;bottom:16px}
.box{position:absolute;left:0;top:0;width:100%;height:100%}
.box svg{position:absolute;left:0;top:0}
.social{background:var(--chalk);border:1px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center}
.social .av{width:150px;height:150px;border-radius:50%;background:var(--bay);display:flex;align-items:center;justify-content:center;margin-bottom:22px}
.social .h{font:500 15px var(--sans)}.social .s{font:400 13px var(--sans);color:var(--umber);margin-top:4px}
.icons{background:var(--oat);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px}
.icons .r{display:flex;gap:26px;align-items:flex-end}
.app{width:96px;height:96px;border-radius:22px;display:flex;align-items:center;justify-content:center}
.icons span.n{display:block;text-align:center;margin-top:8px;font:400 11px var(--sans);color:var(--carbon)}
.rules{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.rules>div{border-top:1px solid var(--carbon);padding-top:16px;font-size:14.5px;line-height:1.6}
.rules b{display:block;font:400 10.5px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--umber);margin-bottom:10px}
'''

LIGHT = ('bay', 'umber', 'carbon')
pairs = [('bay', 'oat'), ('chalk', 'bay'), ('oat', 'umber'), ('bay', 'sage')]
B = []
B.append(f'''<section class="cover"><div class="field">{mark(C['chalk'], w=520)}<span class="lbl">The basin window, Chalk on Bay</span></div>
<div class="side"><div><div style="display:flex;align-items:center;gap:22px">{mark(C['bay'], h=34)}{wordmark(30)}</div>
<h1>Two arched lights in a bathroom wall. Look again, and the pier between them is a basin.</h1></div>
<div class="toc"><span>01</span><span>The mark</span><span>02</span><span>Construction</span><span>03</span><span>Scale</span><span>04</span><span>On colour</span><span>05</span><span>Applications</span><span>06</span><span>Use</span></div>
<div style="font:400 11px/1.6 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--umber)">Logo-mark run, signature only<br>Run A palette and type, unchanged<br>Wordmark logo-real.png, unchanged</div></div></section>''')

B.append(f'''<section class="sec">{head("01 / The mark", "A window first. <i>Then a basin.</i>", "Direction A, dual reading<br>candidate A1, chosen")}
<div class="big"><div class="stage">{mark(C['bay'], w=600)}<span class="lbl">Bay on Oat, large cut</span></div>
<div class="say"><q>One shape, <i>two rooms</i> of the same quiet.</q>
<ol><li><b>01</b><span>At a glance: a twin arched window set in a wall, resting on a sill. Light, morning, the door you close behind you.</span></li>
<li><b>02</b><span>A few seconds later: the pier between the lights is a pedestal basin. Rim, bowl, stem and foot, standing on the ledge, lit from both sides.</span></li>
<li><b>03</b><span>The ledge projects past the wall. That is Direction B\'s support gesture, kept: Taurra makes the things that hold your ritual on the wall.</span></li>
<li><b>04</b><span>Soft arches, a vessel at the centre, fillets instead of corners, perfect symmetry. Calm and held, without pink or petals.</span></li></ol></div></div>
<div class="reads"><div>{hl_lights}<span class="lbl">Reading one, the lights</span></div><div>{hl_basin}<span class="lbl">Reading two, the basin</span></div>
<div>{mark(C['bay'], w=300)}<span class="lbl">Both, held in one shape</span></div></div></section>''')

B.append(f'''<section class="sec" style="padding-top:40px">{head("02 / Construction", "Two circles, a slit, <i>two fillets.</i>", "Module 1U = arch radius / 6<br>34U wide, 19U tall")}
<div class="cons">{construction()}</div>
<div class="prose"><h3>How it is drawn</h3><div><p>Two round-headed lights of radius 6U sit 2U apart in a wall with 2U jambs and lintel. A 1U slit joins the two crowns: it lifts the basin rim free of the lintel, and it is the line that turns a pier into a vessel.</p>
<p>At the inner foot of each light a 3U fillet flares the pier into a pedestal. Without it the pier reads as a T, which the brief rules out.</p></div>
<div><p>The sill is 3U deep and overhangs the wall by 2U a side. The overhang breaks the rectangle: the silhouette is a wall on a ledge, not a block.</p>
<p>Nothing is taken from the letters of the name. The geometry is circles and straight lines, so it rebuilds exactly in any drawing tool.</p></div></div></section>''')

def tier(cut, w, label, fill=C['bay']):
    return f'<div>{svg(MARK[cut], fill, w=w)}<small>{label}</small></div>'
B.append(f'''<section class="sec" style="padding-top:40px">{head("03 / Scale", "Three cuts, <i>one mark.</i>", "Large above 64 px<br>small 24 to 63, micro below")}
<div class="scale"><div>{tier('large', 300, 'LARGE / 300')}{tier('large', 128, 'LARGE / 128')}{tier('large', 64, 'LARGE / 64')}<span class="lbl">Large cut: 1U slit, 2U pier</span></div>
<div>{tier('small', 48, 'SMALL / 48')}{tier('small', 32, 'SMALL / 32')}{tier('small', 24, 'SMALL / 24')}{tier('micro', 16, 'MICRO / 16')}{tier('micro', 12, 'MICRO / 12')}<span class="lbl">Small and micro: slit and pier thickened, foot dropped at micro</span></div></div>
<div class="scale" style="margin-top:16px"><div class="fav" style="align-items:center;gap:28px">
<div class="tab">{svg(MARK['micro'], C['bay'], w=16)}<span>Taurra</span></div>
<div class="app" style="background:var(--bay);width:32px;height:32px;border-radius:7px">{svg(MARK['micro'], C['chalk'], w=22)}</div>
<div class="app" style="background:var(--bay);width:16px;height:16px;border-radius:3px">{svg(MARK['micro'], C['chalk'], w=12)}</div>
<span class="lbl">Favicon, browser tab and 32 / 16 squares</span></div>
<div style="align-items:center;background:var(--bay);border:none">{svg(MARK['large'], C['chalk'], w=128)}{svg(MARK['small'], C['chalk'], w=32)}{svg(MARK['micro'], C['chalk'], w=16)}{svg(MARK['micro'], C['chalk'], w=12)}<span class="lbl" style="color:var(--sage)">Reversed, Chalk on Bay</span></div></div></section>''')

B.append(f'''<section class="sec" style="padding-top:40px">{head("04 / On colour", "Four grounds, <i>one wall.</i>", "Run A palette only<br>Bay is the home colour")}
<div class="pairs">{''.join(f'<div style="background:{C[g]}">{mark(C[fl], w=200)}<span class="lbl" style="color:{C["chalk"] if g in LIGHT else C["carbon"]}">{fl.title()} on {g.title()}</span></div>' for fl, g in pairs)}</div>
<div class="lock"><div style="background:var(--chalk);border:1px solid var(--line)">{mark(C['bay'], h=64)}{wordmark(56)}<span class="lbl" style="color:var(--umber)">Lockup, Bay mark with the Clay wordmark</span></div>
<div style="background:var(--oat)">{mark(C['bay'], h=44)}{wordmark(38)}<span class="lbl" style="color:var(--umber)">On Oat</span></div>
<div style="background:var(--bay)">{mark(C['chalk'], h=44)}{wordmark(38, light=True)}<span class="lbl" style="color:var(--sage)">On Bay, wordmark flooded Chalk</span></div></div>
<div class="cap"><span>The mark never sits in Clay beside the Clay wordmark</span><span>Mark and wordmark share one centre line</span></div></section>''')

B.append(f'''<section class="sec" style="padding-top:40px">{head("05 / Applications", "Where it <i>lives.</i>", "Packaging corner, avatar, app icon<br>Run A colours only, no product")}
<div class="apps"><div style="background:var(--chalk);border:1px solid var(--line)"><div class="box"><svg width="486" height="520" viewBox="0 0 486 520"><polygon points="60,170 380,170 380,660 60,660" fill="{C['oat']}"/><polygon points="60,170 380,170 456,120 136,120" fill="{C['oat']}"/><polygon points="60,170 380,170 456,120 136,120" fill="{C['chalk']}" fill-opacity=".5"/><polygon points="380,170 456,120 456,610 380,660" fill="{C['oat']}"/><polygon points="380,170 456,120 456,610 380,660" fill="{C['carbon']}" fill-opacity=".09"/><polyline points="60,170 380,170 456,120" fill="none" stroke="{C['carbon']}" stroke-opacity=".12" stroke-width="1"/></svg>
<div style="position:absolute;left:96px;top:214px">{mark(C['bay'], w=140)}</div>
<div style="position:absolute;left:96px;top:322px">{wordmark(32)}</div>
<div style="position:absolute;left:96px;top:380px;font:400 10.5px/1.7 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--umber)">For the slow part of the day<br>Bath and body</div></div>
<span class="lbl" style="color:var(--umber)">Packaging corner, Bay on Oat board</span></div>
<div class="social"><div class="av">{mark(C['chalk'], w=96)}</div><div class="h">taurra</div><div class="s">The pause, kept on the wall</div><span class="lbl" style="color:var(--umber)">Social avatar</span></div>
<div class="icons"><div class="r"><div><div class="app" style="background:var(--bay)">{mark(C['chalk'], w=64)}</div><span class="n">Bay</span></div>
<div><div class="app" style="background:var(--chalk)">{mark(C['bay'], w=64)}</div><span class="n">Chalk</span></div>
<div><div class="app" style="background:var(--umber)">{mark(C['oat'], w=64)}</div><span class="n">Umber</span></div></div>
<div class="r"><div class="app" style="background:var(--bay);width:60px;height:60px;border-radius:14px">{mark(C['chalk'], w=40)}</div><div class="app" style="background:var(--bay);width:40px;height:40px;border-radius:9px">{svg(MARK['small'], C['chalk'], w=28)}</div></div>
<span class="lbl" style="color:var(--umber)">App icon</span></div></div></section>''')

B.append(f'''<section class="sec" style="padding-top:40px">{head("06 / Use", "Four rules, <i>kept short.</i>", "Notes and rejected candidates<br>in logo-notes.md")}
<div class="rules"><div><b>Cut by size</b>Large above 64 px, small from 24 to 63, micro below 24. Never scale the large cut down to favicon.</div>
<div><b>Never fill the slit</b>The rim slit is the whole second reading. If a process cannot hold it, use the next cut down.</div>
<div><b>Ledge stays on</b>Do not crop the sill or square it off. The overhang is what keeps the mark from being a block.</div>
<div><b>One colour only</b>The mark is always a single flat colour from the Run A palette. No outlines, gradients or tints.</div></div></section>''')

check(os.path.join(ROOT, 'taurra-mark-final.html'), page('Taurra mark, final: the basin window', ''.join(B), FINAL_CSS))
print('wordmark sha256', hashlib.sha256(WM_BYTES).hexdigest())
