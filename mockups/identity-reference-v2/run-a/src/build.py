# Builds ../taurra-brand-guide-a.html (self-contained). Run: python3 build.py
import base64, math, os, sys
import numpy as np
from svgpathtools import parse_path
from shapely.geometry import Polygon
from shapely import affinity
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'taurra-brand-guide-a.html')
FONTS = os.path.join(HERE, '..', '..', '..', 'redesign-assets', 'fonts')

C = dict(carbon='#1E1C1A', chalk='#F9F7F2', pumice='#9D988F', oat='#E8E0D4',
         clay='#B98B6F', umber='#6A5446', sage='#A8B09D', bay='#4E5A4B')

# ---------- geometry (units = wordmark pixels of logo-real.png; x-height = 149, stem = 48) ----------
LULL = {
    'ta': "M40 0V40H0V91A16.77 16.77 0 0 0 9.73 108H40V149H127.33A82.31 82.31 0 0 1 128.96 0Z",
    'au': "M0 0V149H82.83A57.4 57.4 0 0 1 48 100V0Z",
    'ur': "M0 0H48V149H0Z",
    'rr': "M51 0V42H19A31.62 31.62 0 0 0 0 73V149H99V0Z",
    'ra': "M51 0V42H19A31.62 31.62 0 0 0 0 73V149H138.44A82.31 82.31 0 0 1 140.07 0Z",
}
LW = {'ta': 128.96, 'au': 82.83, 'ur': 48, 'rr': 99, 'ra': 140.07}
# The Lull Tile: r·a lull mirrored four ways about the corner where the r's arm meets its stem.
OUTER = "M-138.44 -149H138.44A82.31 82.31 0 0 0 140.07 0A82.31 82.31 0 0 0 138.44 149H-138.44A82.31 82.31 0 0 0 -140.07 0A82.31 82.31 0 0 0 -138.44 -149Z"
WIN = "M51 -42V42H19A31.62 31.62 0 0 0 0 73A31.62 31.62 0 0 0 -19 42H-51V-42H-19A31.62 31.62 0 0 0 0 -73A31.62 31.62 0 0 0 19 -42Z"
MW, MH = 280.14, 298.0
VB = "-140.07 -149 280.14 298"


def poly(d, n=72):
    pts = []
    for seg in parse_path(d):
        k = n if seg.__class__.__name__ == 'Arc' else 2
        for t in np.linspace(0, 1, k, endpoint=False):
            z = seg.point(t); pts.append((z.real, z.imag))
    return Polygon(pts).buffer(0)


def dpath(g):
    out = []
    for p in getattr(g, 'geoms', [g]):
        for ring in [p.exterior, *p.interiors]:
            out.append('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in ring.coords[:-1]) + 'Z')
    return ''.join(out)


ra = poly(LULL['ra'])
pieces = [ra, affinity.scale(ra, -1, 1, origin=(0, 0)), affinity.scale(ra, 1, -1, origin=(0, 0)), affinity.scale(ra, -1, -1, origin=(0, 0))]
tile = unary_union(pieces)
assert tile.symmetric_difference(poly(OUTER).difference(poly(WIN))).area < 1e-6, 'hand path drifted from construction'
GROUT = ''.join(dpath(p.buffer(-4.5, join_style=2)) for p in pieces)
HALF_L = dpath(unary_union([pieces[1], pieces[3]]))
HALF_R = dpath(unary_union([pieces[0], pieces[2]]))
# The Turn: the same four casts rotated instead of mirrored
sw = unary_union([affinity.rotate(ra, a, origin=(140.07, 149)) for a in (0, 90, 180, 270)])
x0, y0, x1, y1 = sw.bounds
sw = affinity.translate(sw, -(x0 + x1) / 2, -(y0 + y1) / 2)
SWB = sw.bounds
SWVB = f"{SWB[0]:.2f} {SWB[1]:.2f} {SWB[2]-SWB[0]:.2f} {SWB[3]-SWB[1]:.2f}"
SWIRL = dpath(sw)
from shapely.geometry import MultiPolygon
TIDE = [dpath(MultiPolygon([g for g in getattr(b, 'geoms', [b]) if g.area > 400])) for b in (tile.buffer(-i * 10, join_style=1) for i in range(4))]  # drop slivers at the bite tips
assert all(TIDE), 'tide band collapsed'


def arc_centre(p1, p2, r, sweep):
    (x1, y1), (x2, y2) = p1, p2
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1; q = math.hypot(dx, dy)
    h = math.sqrt(max(r * r - (q / 2) ** 2, 0))
    ux, uy = -dy / q, dx / q
    # SVG: small arc, sweep=1 => centre on the right of travel direction (screen coords)
    s = 1 if sweep == 1 else -1
    return mx + s * h * ux, my + s * h * uy


A_C = arc_centre((138.44, 149), (140.07, 0), 82.31, 1)    # a bowl
R_C = arc_centre((19, 42), (0, 73), 31.62, 0)            # r shoulder

# ---------- assets ----------
def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()


FONT_CSS = ''
for fam, f, style, w in [('Newsreader', 'Newsreader-normal.woff2', 'normal', '200 800'),
                         ('Newsreader', 'Newsreader-italic.woff2', 'italic', '200 800'),
                         ('Hanken Grotesk', 'HankenGrotesk-normal.woff2', 'normal', '100 900'),
                         ('Hanken Grotesk', 'HankenGrotesk-italic.woff2', 'italic', '100 900')]:
    FONT_CSS += f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(FONTS, f))}) format('woff2')}}\n"
for w, st in [('400', 'normal'), ('500', 'normal'), ('400', 'italic')]:
    FONT_CSS += f"@font-face{{font-family:'DM Mono';font-style:{st};font-weight:{w};src:url(data:font/woff2;base64,{b64(os.path.join(HERE, f'DMMono-{w}-{st}.woff2'))}) format('woff2')}}\n"
WM = {k: 'data:image/png;base64,' + b64(os.path.join(HERE, f'wm-{k}.png')) for k in ('clay', 'chalk', 'bay')}
WM_RATIO = 1400 / 328


# ---------- fragments ----------
def wm(k='clay', h=40, style=''):
    return f'<img class="wm" src="{WM[k]}" style="height:{h}px;{style}" alt="taurra">'


def mark(fill, h, kind='mk', style='', extra='', cls='mk'):
    vb = VB
    if kind == 'mk':
        inner = f'<use href="#mk" fill="{fill}"/>'
    elif kind == 'grout':
        inner = f'<path d="{GROUT}" fill="{fill}"/>'
    elif kind == 'two':
        a, b = fill
        inner = f'<path d="{HALF_L}" fill="{a}"/><path d="{HALF_R}" fill="{b}"/>'
    elif kind == 'lit':
        a, b = fill
        inner = f'<use href="#win" fill="{b}"/><use href="#mk" fill="{a}"/>'
    elif kind == 'line':
        inner = f'<use href="#mk" fill="none" stroke="{fill}" stroke-width="1.4" vector-effect="non-scaling-stroke"/>'
    elif kind == 'tide':  # the colour waves, poured into the tile as inset bands
        inner = ''.join(f'<path d="{d}" fill="{c}"/>' for d, c in zip(TIDE, fill))
    elif kind == 'fossil':  # blind deboss: ground-colour tile, lit from top left
        g, dark, light = fill
        inner = (f'<use href="#mk" fill="{dark}" fill-opacity=".55" transform="translate(-2.4 -2.4)"/>'
                 f'<use href="#mk" fill="{light}" fill-opacity=".9" transform="translate(2.4 2.4)"/><use href="#mk" fill="{g}"/>')
        vb = "-144 -153 288.14 306"
    if kind == 'swirl':
        vb, inner = SWVB, f'<use href="#sw" fill="{fill}"/>'
    hs = f'height:{h}px;' if h else ''
    return f'<svg class="{cls}" viewBox="{vb}" style="{hs}{style}" {extra}>{inner}</svg>'


def grid(w, h, s, fill, ground, gx=0, gy=0, halfdrop=False, accent=None, swirl=False, ox=0, oy=0, op=1):
    """Repeat the tile across a w x h svg. s = scale of one tile."""
    tw, th = (MW, MH) if not swirl else (SWB[2] - SWB[0], SWB[3] - SWB[1])
    px, py = tw * s + gx, th * s + gy
    seam = '' if (gx or gy) else ' stroke="{f}" stroke-width="1.2"'
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" class="grid"><rect width="{w}" height="{h}" fill="{ground}"/><g fill-opacity="{op}">']
    cols = int(w / px) + 3; rows = int(h / py) + 3
    for i in range(-1, cols):
        for j in range(-1, rows):
            cx = ox + i * px + px / 2
            cy = oy + j * py + py / 2 + (py / 2 if (halfdrop and i % 2) else 0)
            hit = accent and (i, j) in accent[0]
            f = accent[1] if hit else fill
            ref = '#sw' if swirl else '#mk'
            fo = ' fill-opacity="1"' if hit else ''
            out.append(f'<use href="{ref}" fill="{f}"{seam.format(f=f)}{fo} transform="translate({cx:.1f} {cy:.1f}) scale({s})"/>')
    out.append('</g></svg>')
    return ''.join(out)


def lullrow(fill, h):
    # the five lulls in the wordmark's order, one stem apart (from the approved candidate)
    xs = {'ta': 0, 'au': 177, 'ur': 308, 'rr': 404, 'ra': 551}
    return f'<svg viewBox="0 0 739 149" style="height:{h}px;display:block" fill="{fill}">' + ''.join(f'<use href="#l-{k}" x="{x}"/>' for k, x in xs.items()) + '</svg>'


def tape(ground, fill, h=64, step=0.2, kind='row'):
    if kind == 'row':
        pat = f'<pattern id="tp{ground[1:]}{fill[1:]}" width="{739*step+48*step:.1f}" height="{h}" patternUnits="userSpaceOnUse"><g transform="translate(0 {(h-149*step)/2:.1f}) scale({step})" fill="{fill}">' + ''.join(f'<use href="#l-{k}" x="{x}"/>' for k, x in {'ta': 0, 'au': 177, 'ur': 308, 'rr': 404, 'ra': 551}.items()) + '</g></pattern>'
    else:
        s = (h - 22) / MH
        pat = f'<pattern id="tp{ground[1:]}{fill[1:]}" width="{MW*s+26:.1f}" height="{h}" patternUnits="userSpaceOnUse"><use href="#mk" fill="{fill}" transform="translate({MW*s/2+13:.1f} {h/2}) scale({s:.4f})"/></pattern>'
    return f'<svg class="tape" height="{h}" style="background:{ground}"><defs>{pat}</defs><rect width="100%" height="100%" fill="url(#tp{ground[1:]}{fill[1:]})"/></svg>'


# ---------- colour waves ----------
WAVE = [
    ('Chalk', 'chalk', 'The white. Paper, card stock, the page behind long copy.', 'Ground', 'carbon'),
    ('Oat', 'oat', 'The everyday ground. Wrap, boxes, web sections. Latte warmth.', 'Ground', 'carbon'),
    ('Pumice', 'pumice', 'The grey that sits with Chalk. Hairlines, captions, quiet type.', 'Support', 'carbon'),
    ('Sage', 'sage', 'The cool note. A calm counterweight to Clay.', 'Accent', 'carbon'),
    ('Bay', 'bay', 'Deep green. The tile’s home colour; seals, lids, dark grounds.', 'Signature', 'chalk'),
    ('Carbon', 'carbon', 'Warm near-black. Text, and the deepest ground. Never pure black.', 'Ink', 'chalk'),
    ('Umber', 'umber', 'Depth for Clay. Tonal tiles, small labels, the darker tape.', 'Support', 'chalk'),
    ('Clay', 'clay', 'The wordmark colour, fixed. Everything else is arranged around it.', 'Wordmark', 'chalk'),
]


def waves():
    W, pitch, top = 1440, 150, 70
    chord = 180.0; r = 82.31 * chord / 149; sag = r - math.sqrt(r * r - (chord / 2) ** 2)
    H = top + pitch * len(WAVE) + 20
    out = [f'<svg class="waves" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    for i, (name, key, mean, role, ink) in enumerate(WAVE):
        y = top + i * pitch
        if i == 0:
            d = f'M0 0H{W}V{H}H0Z'
        else:
            phase = (chord / 2) * (i % 2) - chord
            d = f'M0 {H}V{y}'
            x = phase
            d = f'M{x:.1f} {H}L{x:.1f} {y}'
            while x < W + chord:
                d += f'A{r:.2f} {r:.2f} 0 0 1 {x+chord:.1f} {y}'
                x += chord
            d += f'L{x:.1f} {H}Z'
        out.append(f'<path d="{d}" fill="{C[key]}"/>')
    for i, (name, key, mean, role, ink) in enumerate(WAVE):
        y = top + i * pitch
        ty = y + 64 if i else 96
        ink_c = C[ink]
        out.append(f'<g fill="{ink_c}"><text x="72" y="{ty}" class="wv-n">{name}</text>'
                   f'<text x="330" y="{ty-4}" class="wv-h">{C[key].upper()}</text>'
                   f'<text x="520" y="{ty-4}" class="wv-r">{role.upper()}</text>'
                   f'<text x="760" y="{ty-5}" class="wv-m">{mean}</text></g>')
    out.append('</svg>')
    return ''.join(out)


# ---------- page ----------
CSS = r"""
:root{--carbon:#1E1C1A;--chalk:#F9F7F2;--pumice:#9D988F;--oat:#E8E0D4;--clay:#B98B6F;--umber:#6A5446;--sage:#A8B09D;--bay:#4E5A4B;
--serif:'Newsreader',Georgia,serif;--sans:'Hanken Grotesk',system-ui,sans-serif;--mono:'DM Mono',ui-monospace,monospace;--line:rgba(30,28,26,.14)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1440px;margin:0 auto;background:var(--chalk);color:var(--carbon);font:400 15px/1.6 var(--sans);-webkit-font-smoothing:antialiased;font-optical-sizing:auto}
.mk{display:block;flex:none;width:auto;overflow:visible}
.wm{display:block;width:auto;flex:none}
.mono{font:400 11px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase}
.sec{padding:120px 72px 96px}
.head{display:grid;grid-template-columns:240px 1fr auto;align-items:end;gap:24px;margin-bottom:56px;border-top:1px solid var(--carbon);padding-top:18px}
.head .no{font:400 11px var(--mono);letter-spacing:.1em;text-transform:uppercase;align-self:start}
.head h2{font:300 64px/1 var(--serif);letter-spacing:-.025em}
.head h2 i{font-weight:300}
.head .aside{font:400 11px/1.5 var(--mono);letter-spacing:.08em;text-transform:uppercase;text-align:right;color:var(--umber);max-width:300px}
.cap{display:flex;justify-content:space-between;gap:24px;margin-top:12px;font:400 10.5px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--umber)}
.panel{position:relative;overflow:hidden}
.lbl{position:absolute;font:400 10.5px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase}

/* cover */
.cover{display:grid;grid-template-columns:860px 580px;height:940px}
.cover .field{position:relative;overflow:hidden;background:var(--bay)}
.cover .field .grid{position:absolute;inset:0}
.cover .side{padding:56px 64px 52px;display:flex;flex-direction:column;justify-content:space-between}
.cover .side h1{font:300 italic 46px/1.12 var(--serif);letter-spacing:-.015em;margin-top:40px;max-width:420px}
.cover .toc{display:grid;grid-template-columns:auto 1fr;gap:9px 18px;font:400 11px var(--mono);letter-spacing:.1em;text-transform:uppercase}
.cover .toc span:nth-child(odd){color:var(--umber)}
.chips{display:flex;height:22px;margin-top:34px}.chips i{flex:1}

/* mark */
.derive{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.derive>div{background:var(--oat);height:380px;position:relative;display:flex;align-items:center;justify-content:center}
.derive .n{position:absolute;left:18px;top:16px;font:400 10.5px var(--mono);letter-spacing:.1em}
.derive .t{position:absolute;left:18px;bottom:16px;right:18px;font:400 10.5px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--umber)}
.big{display:grid;grid-template-columns:820px 1fr;gap:16px;margin-top:16px}
.big .stage{background:var(--chalk);border:1px solid var(--line);height:820px;position:relative}
.big .say{background:var(--bay);color:var(--chalk);padding:48px 44px;display:flex;flex-direction:column;justify-content:space-between}
.big .say q{quotes:none;font:300 48px/1.08 var(--serif);letter-spacing:-.02em}
.big .say q i{font-weight:300}
.big .say ol{list-style:none;display:grid;gap:22px}
.big .say li{display:grid;grid-template-columns:34px 1fr;font-size:14.5px;line-height:1.55;color:rgba(249,247,242,.86)}
.big .say li b{font:400 10.5px var(--mono);letter-spacing:.1em;color:var(--sage);padding-top:4px}

/* variations */
.vars{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.vars>div{height:360px;position:relative;display:flex;align-items:center;justify-content:center}
.vars .lbl{left:20px;bottom:18px}
.vars .lbl.r{left:auto;right:20px;top:18px;bottom:auto}
.sizes{margin-top:16px;display:grid;grid-template-columns:1fr 420px;gap:16px}
.sizes>div{height:240px;border:1px solid var(--line);position:relative;display:flex;align-items:flex-end;padding:0 56px 70px;gap:56px}
.sizes .lbl{bottom:18px}
.fav{display:flex!important;flex-wrap:wrap;align-items:center!important;align-content:center;justify-content:center;gap:14px 20px!important;padding:0 0 26px!important;background:var(--oat);border:none!important}
.app{width:84px;height:84px;border-radius:20px;display:flex;align-items:center;justify-content:center}
.tabbar{width:300px;height:40px;background:var(--chalk);border-radius:10px 10px 0 0;display:flex;align-items:center;gap:10px;padding:0 14px;font:500 12px var(--sans);box-shadow:0 1px 0 var(--line)}

/* logo */
.lock-main{height:520px;background:var(--chalk);border:1px solid var(--line);position:relative;display:flex;align-items:center;justify-content:center}
.locks{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:16px}
.locks>div{height:300px;position:relative;display:flex;align-items:center;justify-content:center}
.locks .lbl{left:20px;bottom:16px}
.row{display:flex;align-items:center}
.forms{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:16px;margin-top:16px}
.forms>div{height:300px;position:relative;display:flex;align-items:center;justify-content:center;flex-direction:column}
.forms .lbl{left:20px;bottom:16px}

/* colour */
.wave-wrap{margin:0;position:relative}
.waves{display:block}
.wv-n{font:300 48px var(--serif);letter-spacing:-.02em}
.wv-h{font:500 15px var(--mono);letter-spacing:.06em}
.wv-r{font:400 10.5px var(--mono);letter-spacing:.14em}
.wv-m{font:400 15px var(--sans)}
.pairs{display:grid;grid-template-columns:repeat(8,1fr);gap:12px}
.pairs>div{aspect-ratio:1/1.15;display:flex;align-items:center;justify-content:center;position:relative}
.pairs .lbl{left:10px;bottom:9px;font-size:9px;letter-spacing:.08em}
.prop{display:flex;height:76px;margin-top:40px}
.prop>div{display:flex;align-items:flex-end;padding:0 0 9px 10px;font:400 9.5px var(--mono);letter-spacing:.08em;text-transform:uppercase}

/* type */
.tp{position:relative;padding:44px 52px 48px;display:grid;grid-template-columns:400px 1fr;gap:48px;margin-bottom:16px}
.tp .aa{line-height:.8;letter-spacing:-.03em}
.tp .who{font:400 10.5px/1.6 var(--mono);letter-spacing:.1em;text-transform:uppercase;margin-top:26px}
.tp .who b{display:block;font:300 34px/1.1 var(--serif);letter-spacing:-.01em;text-transform:none;margin-bottom:8px}
.tp .set{display:flex;flex-direction:column;gap:14px;justify-content:flex-end}
.tp .set .w{display:flex;gap:30px;align-items:baseline;flex-wrap:wrap;margin-bottom:8px}
.tp .set .w span{opacity:.9}
.tp .set small{font:400 10px var(--mono);letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin-right:12px}
.hier{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.hier>div{border:1px solid var(--line);padding:44px 48px;position:relative}

/* pattern */
.pat-main{height:640px;position:relative;overflow:hidden}
.pat-row{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:16px}
.pat-row>div{height:318px;position:relative;overflow:hidden}
.pat-row .lbl,.pat-main .lbl{left:16px;bottom:14px;background:var(--chalk);padding:5px 8px;color:var(--carbon)}
.tapes{margin-top:16px;height:380px;background:var(--chalk);border:1px solid var(--line);display:flex;flex-direction:column;justify-content:center;gap:40px;overflow:hidden;position:relative}
.tape{display:block;width:112%;margin-left:-6%;box-shadow:0 1px 2px rgba(30,28,26,.14),0 8px 18px rgba(30,28,26,.07)}
.tapes .tape:nth-child(2){transform:rotate(-2deg)}
.tapes .tape:nth-child(3){transform:rotate(1.2deg)}

/* surfaces */
.s-wall{height:620px;position:relative;overflow:hidden}
.s-wall .gloss{position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.22) 0%,rgba(255,255,255,0) 38%,rgba(30,28,26,.10) 100%);pointer-events:none}
.s-wall .light{position:absolute;inset:0;background:radial-gradient(ellipse 60% 70% at 22% 18%,rgba(255,250,240,.35),transparent 70%);mix-blend-mode:soft-light}
.s2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
.s2>div{height:560px;position:relative;overflow:hidden}
.seal{position:absolute;width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 1px 2px rgba(30,28,26,.18),0 12px 26px rgba(30,28,26,.16)}
.tissue{position:absolute;box-shadow:0 2px 4px rgba(30,28,26,.10),0 30px 60px rgba(30,28,26,.12)}
.tags{display:flex;align-items:center;justify-content:center;gap:22px}
.tag{width:124px;height:318px;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:64px 0 22px;box-shadow:0 1px 2px rgba(30,28,26,.14),0 14px 28px rgba(30,28,26,.14)}
.tag:before{content:"";position:absolute;top:18px;left:50%;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:var(--sage);box-shadow:inset 0 1px 2px rgba(30,28,26,.35)}
.tag small{font:400 8.5px var(--mono);letter-spacing:.12em;text-transform:uppercase;opacity:.8;margin-top:10px;display:block;text-align:center}
.env{position:absolute;box-shadow:0 2px 4px rgba(30,28,26,.12),0 24px 50px rgba(30,28,26,.18)}
.card{position:absolute;background:var(--chalk);padding:34px 36px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 1px 2px rgba(30,28,26,.12),0 18px 36px rgba(30,28,26,.16)}
.card q{quotes:none;font:300 italic 34px/1.18 var(--serif);letter-spacing:-.01em}
.stop{display:inline-block;height:.62em;width:auto;margin-left:.16em;vertical-align:baseline}
.site{margin-top:16px;height:640px;position:relative;overflow:hidden;background:var(--chalk);border:1px solid var(--line)}
.nav{display:flex;align-items:center;justify-content:space-between;padding:26px 48px;font:500 13px var(--sans);letter-spacing:.02em;border-bottom:1px solid var(--line);position:relative;z-index:2;background:var(--chalk)}
.nav div{display:flex;gap:34px}
.site .copy{position:absolute;left:48px;top:150px;width:640px}
.site h4{font:300 88px/.98 var(--serif);letter-spacing:-.03em}
.site p{margin-top:28px;width:420px;font-size:17px;line-height:1.55;color:rgba(30,28,26,.82)}
.btn{display:inline-flex;margin-top:34px;padding:15px 26px;background:var(--bay);color:var(--chalk);font:500 13px var(--sans);letter-spacing:.06em;border-radius:999px}
.site .pane{position:absolute;right:0;top:82px;bottom:0;width:560px;overflow:hidden}
.social{margin-top:16px;display:grid;grid-template-columns:340px 1fr;gap:16px}
.social .prof{background:var(--oat);padding:40px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.social .av{width:150px;height:150px;border-radius:50%;background:var(--bay);display:flex;align-items:center;justify-content:center;margin-bottom:22px}
.posts{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.posts>div{aspect-ratio:1;position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center}
.posts q{quotes:none;font:300 32px/1.1 var(--serif);letter-spacing:-.015em;padding:0 34px;text-align:left;width:100%}

/* rules */
.rules{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.rules>div{height:300px;position:relative;display:flex;align-items:center;justify-content:center;border:1px solid var(--line)}
.rules .lbl{left:16px;bottom:14px;right:16px}
.rules .x:after{content:"";position:absolute;left:18%;right:18%;top:50%;height:1.5px;background:#A04A3A;transform:rotate(-24deg)}
.rules .ok{color:var(--bay)} .rules .no{color:#A04A3A}
.foot{padding:40px 72px 56px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid var(--line)}
"""


def head(no, title, aside):
    return f'<div class="head"><div class="no">{no}</div><h2>{title}</h2><div class="aside">{aside}</div></div>'


H = []
H.append(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Taurra brand identity guide, run A: the Lull Tile</title>
<meta name="viewport" content="width=1440"><style>{FONT_CSS}{CSS}</style></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<path id="mk" d="{OUTER}{WIN}" fill-rule="evenodd"/>
<path id="win" d="{WIN}"/>
<path id="sw" d="{SWIRL}"/>
{''.join(f'<path id="l-{k}" d="{d}"/>' for k, d in LULL.items())}
</defs></svg>''')

# ===== 00 COVER =====
cover_grid = grid(860, 940, 0.62, C['sage'], C['bay'], gx=14, gy=14, accent=({(2, 2)}, C['clay']), ox=-40, oy=-30, op=.42)
H.append(f'''<section class="cover"><div class="field">{cover_grid}
<div style="position:absolute;left:44px;bottom:40px;color:var(--oat)" class="mono">The Lull Tile / primary device</div></div>
<div class="side"><div><div class="mono" style="display:flex;justify-content:space-between;color:var(--umber)"><span>Brand identity guide</span><span>Run A / 28.11.2026</span></div>
<div style="margin-top:120px">{wm("clay", 104)}</div>
<h1>The quiet inside the name, cast as a tile.</h1></div>
<div><div class="toc"><span>01</span><span>The mark</span><span>02</span><span>Variations</span><span>03</span><span>Logo system</span><span>04</span><span>Colour</span><span>05</span><span>Typography</span><span>06</span><span>Pattern</span><span>07</span><span>Surfaces</span><span>08</span><span>Use</span></div>
<div class="chips">{''.join(f'<i style="background:{C[k]}"></i>' for _, k, *_ in WAVE)}</div></div></div></section>''')

# ===== 01 THE MARK =====
rx = 0.8030 * 280  # r·a pause position on a 280px-wide wordmark
d1 = f'''<div><span class="n">01</span><div style="position:relative">{wm("clay", 66)}
<svg width="282" height="120" style="position:absolute;left:0;top:-26px;overflow:visible"><path d="M{rx:.1f} 14V24M{rx:.1f} 100V112" stroke="{C['carbon']}" stroke-width="1"/><circle cx="{rx:.1f}" cy="8" r="3" fill="{C['bay']}"/></svg></div>
<span class="t">The last pause in the name, between r and a</span></div>'''
lull_s = 1.55
d2 = f'''<div><span class="n">02</span><svg width="260" height="260" viewBox="-30 -30 200 210" style="overflow:visible">
<path d="M0 -14V149M140 -14V0" stroke="{C['pumice']}" stroke-dasharray="2 3" fill="none"/>
<path d="{LULL['ra']}" fill="{C['bay']}"/>
<path d="M19 42A31.62 31.62 0 0 0 0 73" stroke="{C['clay']}" stroke-width="3" fill="none"/>
<path d="M138.44 149A82.31 82.31 0 0 1 140.07 0" stroke="{C['clay']}" stroke-width="3" fill="none"/>
<g font-family="DM Mono" font-size="8.5" letter-spacing=".8" fill="{C['umber']}"><text x="-28" y="34">R SHOULDER</text><text x="104" y="172">A BOWL</text><path d="M51 -10H99" stroke="{C['carbon']}" stroke-width=".8"/><text x="58" y="-15" fill="{C['carbon']}">1 STEM</text></g></svg>
<span class="t">Slid one stem apart. The space is cast solid</span></div>'''
ex = 22
d3 = f'''<div><span class="n">03</span><svg width="270" height="270" viewBox="-190 -200 380 400">
<path d="M0 -190V190M-180 0H180" stroke="{C['pumice']}" stroke-dasharray="3 4" fill="none"/>
<g fill="{C['bay']}"><path d="{LULL['ra']}" transform="translate({ex} {ex})"/><path d="{LULL['ra']}" transform="translate({-ex} {ex}) scale(-1 1)"/><path d="{LULL['ra']}" transform="translate({ex} {-ex}) scale(1 -1)" fill-opacity=".55"/><path d="{LULL['ra']}" transform="translate({-ex} {-ex}) scale(-1 -1)" fill-opacity=".55"/></g>
<circle r="5" fill="{C['clay']}"/></svg><span class="t">Mirrored four ways on the corner of the r</span></div>'''
d4 = f'''<div style="background:var(--bay)"><span class="n" style="color:var(--oat)">04</span>{mark(C['oat'], 230)}<span class="t" style="color:var(--oat)">The Lull Tile</span></div>'''

S = 2.05  # construction stage scale
ax, ay = A_C; rcx, rcy = R_C
circ = ''.join(f'<circle cx="{sx*ax:.2f}" cy="{sy*ay:.2f}" r="82.31"/>' for sx in (1, -1) for sy in (1, -1))
rcirc = ''.join(f'<circle cx="{sx*rcx:.2f}" cy="{sy*rcy:.2f}" r="31.62"/>' for sx in (1, -1) for sy in (1, -1))
stage = f'''<svg width="820" height="820" viewBox="-200 -200 400 400" style="position:absolute;inset:0">
<g fill="none" stroke="{C['pumice']}" stroke-width=".45" stroke-dasharray="1.5 2.5"><path d="M-196 0H196M0 -196V196M-196 -149H196M-196 149H196M-140.07 -196V196M140.07 -196V196"/></g>
<use href="#mk" fill="{C['bay']}"/>
<g fill="none" stroke="{C['clay']}" stroke-width=".7">{circ}{rcirc}</g>
<g fill="{C['clay']}">{''.join(f'<circle cx="{sx*ax:.2f}" cy="{sy*ay:.2f}" r="1.6"/>' for sx in (1,-1) for sy in (1,-1))}</g>
<circle r="2.2" fill="{C['clay']}"/>
<g font-family="DM Mono" font-size="5.2" letter-spacing=".5" fill="{C['umber']}">
<text x="-194" y="-152">X-HEIGHT, TWICE</text><text x="-194" y="160">BASELINE</text>
<text x="196" y="-96" text-anchor="end" fill="{C['clay']}">THE BOWL OF THE A, ×4</text><path d="M150 -92L128 -70" stroke="{C['clay']}" stroke-width=".5"/>
<text x="-194" y="-188">THE LULL TILE / CONSTRUCTION</text>
<text x="0" y="-12" text-anchor="middle" fill="{C['bay']}">CENTRE</text><text x="0" y="-5" text-anchor="middle" fill="{C['bay']}">THE CORNER OF THE R</text>
<text x="-196" y="182" fill="{C['clay']}">THE SHOULDER OF THE R, ×4</text><path d="M-150 176L-25 66" stroke="{C['clay']}" stroke-width=".5"/>
<text x="96" y="190" text-anchor="middle">280 × 298 UNITS = 1.88 : 2</text></g></svg>'''
H.append(f'''<section class="sec">{head("01 / The mark", "Every edge is a letter. <i>No letter is drawn.</i>", "Cast from the real wordmark<br>logo-real.png, unaltered")}
<div class="derive">{d1}{d2}{d3}{d4}</div>
<div class="big"><div class="stage">{stage}</div>
<div class="say"><q>A tile made of the pause between two letters, <i>held on four sides.</i></q>
<ol><li><b>01</b><span>The four outer bites are the bowl of Taurra’s a. The four inner cusps are the shoulder of its r. Nothing else is in the shape.</span></li>
<li><b>02</b><span>It tessellates. Laid edge to edge, the bites meet as round beads and the windows line up: the mark is already a bathroom tile.</span></li>
<li><b>03</b><span>Mirrored, it is still: the Lull. Rotated, the same four pieces turn: the Turn, kept for motion.</span></li></ol></div></div>
<div class="cap"><span>Construction: bowl circles (r 82.31) and shoulder circles (r 31.62) measured on the wordmark</span><span>Exact geometry, no freehand</span></div></section>''')

# ===== 02 VARIATIONS =====
H.append(f'''<section class="sec" style="padding-top:40px">{head("02 / Variations", "One tile, eight ways to <i>set it.</i>", "Solid is the default<br>everything else is a finish")}
<div class="vars">
<div style="background:var(--oat)">{mark(C['bay'], 230)}<span class="lbl">A / Solid / Bay on Oat</span><span class="lbl r">Default</span></div>
<div style="background:var(--chalk);border:1px solid var(--line)">{mark(C['clay'], 230, 'grout')}<span class="lbl">B / Inlay / four casts, grout line</span><span class="lbl r">Print, emboss</span></div>
<div style="background:var(--oat)">{mark((C['umber'], C['clay']), 230, 'two')}<span class="lbl">C / Two-tone / Umber, Clay</span><span class="lbl r">Packaging</span></div>
<div style="background:var(--chalk);border:1px solid var(--line)">{mark((C['carbon'], C['clay']), 230, 'lit')}<span class="lbl">D / Lit window / Clay shows through</span><span class="lbl r">Seals, stickers</span></div>
<div style="background:var(--sage)">{mark(C['bay'], 230, 'line')}<span class="lbl">E / Line / one hairline</span><span class="lbl r">Foil, stitch</span></div>
<div style="background:var(--chalk);border:1px solid var(--line)">{mark((C['bay'], C['sage'], C['oat'], C['clay']), 230, 'tide')}<span class="lbl">F / Tide / the colour waves, poured in</span><span class="lbl r">Campaign</span></div>
<div style="background:var(--oat)">{mark((C['oat'], C['umber'], C['chalk']), 230, 'fossil')}<span class="lbl">G / Fossil / pressed, not printed</span><span class="lbl r">Box lids, tissue</span></div>
<div style="background:var(--bay)">{mark(C['sage'], 230, 'swirl')}<span class="lbl" style="color:var(--oat)">H / The Turn / rotated, not mirrored</span><span class="lbl r" style="color:var(--oat)">Motion only</span></div>
</div>
<div class="sizes"><div>{''.join(mark(C['carbon'], h) for h in (160, 96, 64, 40, 24, 16))}<span class="lbl" style="left:20px">Holds to 16 px: the window survives as the last detail</span><span class="lbl" style="right:20px">160 / 96 / 64 / 40 / 24 / 16</span></div>
<div class="fav"><div class="app" style="background:var(--bay)">{mark(C['oat'], 50)}</div><div class="app" style="background:var(--clay)">{mark(C['chalk'], 50)}</div><div class="app" style="background:var(--carbon)">{mark((C['clay'], C['oat'], C['sage'], C['bay']), 54, 'tide')}</div>
<div class="tabbar">{mark(C['bay'], 15)}<span>Taurra</span></div><span class="lbl" style="left:20px;bottom:16px">App icon / favicon</span></div></div>
</section>''')

# ===== 03 LOGO =====
def lockup(wk, mf, h, kind='mk', gap=None):
    gap = gap if gap is not None else h * .42
    return f'<div class="row" style="gap:{gap:.0f}px">{mark(mf, h * 1.0, kind)}{wm(wk, h * .78)}</div>'


H.append(f'''<section class="sec" style="padding-top:40px">{head("03 / Logo system", "The wordmark leads. <i>The tile signs.</i>", "Wordmark unchanged: #B98B6F on light<br>light on dark")}
<div class="lock-main">{lockup("clay", C['bay'], 150)}
<svg width="1296" height="520" style="position:absolute;inset:0;pointer-events:none"><g stroke="{C['pumice']}" stroke-dasharray="2 4" fill="none"><path d="M0 185H1296M0 335H1296"/></g>
<g font-family="DM Mono" font-size="10" letter-spacing="1" fill="{C['umber']}"><text x="20" y="178">MARK HEIGHT = WORDMARK HEIGHT</text><text x="20" y="352">GAP = 0.42 × HEIGHT</text><text x="1276" y="500" text-anchor="end">PRIMARY LOCKUP</text></g></svg></div>
<div class="locks">
<div style="background:var(--oat)">{lockup("clay", C['umber'], 74)}<span class="lbl">On Oat / Clay + Umber</span></div>
<div style="background:var(--bay)">{lockup("chalk", C['clay'], 74)}<span class="lbl" style="color:var(--oat)">On Bay / light + Clay</span></div>
<div style="background:var(--carbon)">{lockup("chalk", C['clay'], 74, 'lit')  if False else lockup("chalk", C['clay'], 74)}<span class="lbl" style="color:var(--pumice)">On Carbon / light + Clay</span></div>
<div style="background:var(--clay)">{lockup("chalk", C['chalk'], 74)}<span class="lbl" style="color:var(--chalk)">On Clay / all light</span></div>
<div style="background:var(--umber)">{lockup("chalk", C['oat'], 74)}<span class="lbl" style="color:var(--oat)">On Umber / light + Oat</span></div>
<div style="background:var(--sage)">{lockup("chalk", C['bay'], 74)}<span class="lbl" style="color:var(--bay)">On Sage / light + Bay</span></div>
</div>
<div class="forms">
<div style="background:var(--chalk);border:1px solid var(--line)"><div style="display:flex;flex-direction:column;align-items:center;gap:30px">{mark(C['bay'], 120)}{wm("clay", 58)}</div><span class="lbl">Stacked lockup</span></div>
<div style="background:var(--oat)">{wm("clay", 70)}<span class="lbl">Wordmark alone</span></div>
<div style="background:var(--bay)">{mark(C['oat'], 150, 'grout')}<span class="lbl" style="color:var(--oat)">Submark alone</span></div>
</div></section>''')

# ===== 04 COLOUR =====
pairs = [('bay', 'oat'), ('oat', 'bay'), ('clay', 'chalk'), ('chalk', 'clay'), ('carbon', 'clay'), ('sage', 'bay'), ('umber', 'oat'), ('chalk', 'carbon')]
prop = [('chalk', 34), ('oat', 22), ('bay', 12), ('clay', 10), ('carbon', 9), ('sage', 6), ('umber', 4), ('pumice', 3)]
H.append(f'''<section class="sec" style="padding-bottom:0;padding-top:40px">{head("04 / Colour", "Eight colours, <i>one tide.</i>", "Earth family, warm to cool<br>Carbon and Chalk confirmed")}</section>
<div class="wave-wrap">{waves()}</div>
<section class="sec" style="padding-top:56px">
<div class="mono" style="color:var(--umber);margin-bottom:16px">Approved pairings / tile on ground</div>
<div class="pairs">{''.join(f'<div style="background:{C[g]};{"border:1px solid var(--line)" if g=="chalk" else ""}">{mark(C[f], 86)}<span class="lbl" style="color:{C["chalk"] if g in ("bay","carbon","umber","clay") else C["carbon"]}">{f.title()} on {g.title()}</span></div>' for g, f in pairs)}</div>
<div class="prop">{''.join(f'<div style="flex:{n};background:{C[k]};color:{C["chalk"] if k in ("bay","carbon","umber","clay") else C["carbon"]};{"box-shadow:inset 0 0 0 1px var(--line)" if k=="chalk" else ""}">{k} {n}%</div>' for k, n in prop)}</div>
<div class="cap"><span>Proportion across a season of surfaces</span><span>Product colours (pink, grey, black) never enter the brand palette</span></div></section>''')

# ===== 05 TYPE =====
AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; az = AZ.lower(); NUM = '0123456789'; SYM = '&amp; ? ( ) , . : ; / — “ ” £ $ % № @ *'
H.append(f'''<section class="sec" style="padding-top:40px">{head("05 / Typography", "A voice, a hand, <i>a measure.</i>", "Three families around<br>one heavy wordmark")}
<div class="tp" style="background:var(--oat)"><div><div class="aa" style="font:300 300px var(--serif)">A<i>a</i></div>
<div class="who"><b>Newsreader</b>Voice / display, headlines, sentences on packaging<br>300 Light · 400 Regular · Italics · optical sizes</div></div>
<div class="set"><div class="w" style="font:300 30px var(--serif)"><span>Light</span><span style="font-weight:400">Regular</span><span style="font-style:italic">Light Italic</span><span style="font-style:italic;font-weight:400">Italic</span></div>
<div style="font:300 39px/1.12 var(--serif);letter-spacing:0">{AZ}</div><div style="font:300 46px/1.12 var(--serif)">{az}</div>
<div style="font:300 italic 46px/1.12 var(--serif)">{az}</div><div style="font:300 46px/1.12 var(--serif)">{NUM} {SYM}</div>
<div style="font:300 italic 34px/1.2 var(--serif);margin-top:12px;color:var(--umber)">Warm water, low light, and nowhere to be{mark(C['bay'], 0, cls='mk stop')}</div></div></div>

<div class="tp" style="background:var(--bay);color:var(--chalk)"><div><div class="aa" style="font:500 280px var(--sans);letter-spacing:-.05em">Aa</div>
<div class="who"><b>Hanken Grotesk</b>Hand / body, interface, labels, prices<br>400 · 500 · 600</div></div>
<div class="set"><div class="w" style="font:400 26px var(--sans)"><span>Regular</span><span style="font-weight:500">Medium</span><span style="font-weight:600">Semibold</span><span style="font-style:italic">Italic</span></div>
<div style="font:400 40px/1.18 var(--sans)">{AZ}</div><div style="font:400 40px/1.18 var(--sans)">{az}</div>
<div style="font:500 40px/1.18 var(--sans)">{NUM} {SYM}</div>
<div style="font:400 17px/1.6 var(--sans);max-width:640px;margin-top:14px;color:rgba(249,247,242,.85)">Care notes, delivery times, ingredients and the small print people actually read. A plain, warm grotesk that never competes with the wordmark’s geometric letters and stays clear at 13 px on a phone.</div></div></div>

<div class="tp" style="background:var(--carbon);color:var(--chalk)"><div><div class="aa" style="font:400 230px var(--mono);letter-spacing:-.06em;color:var(--clay)">Aa</div>
<div class="who"><b style="font-family:var(--mono);font-size:26px;letter-spacing:0">DM Mono</b>Measure / notation, codes, batch and colour numbers<br>400 · 500 · Italic</div></div>
<div class="set"><div style="font:400 32px/1.3 var(--mono)">{AZ}</div><div style="font:400 32px/1.3 var(--mono)">{az}</div>
<div style="font:400 32px/1.3 var(--mono)">{NUM} {SYM}</div>
<div style="font:400 17px/1.8 var(--mono);margin-top:16px;color:var(--clay)">R·A / MIRRORED ×4 &nbsp; № 04 OF 05 &nbsp; #4E5A4B &nbsp; 280 × 298</div></div></div>

<div class="hier"><div><div class="mono" style="color:var(--umber)">The evening ritual / 04</div>
<div style="font:300 72px/1 var(--serif);letter-spacing:-.025em;margin:16px 0 20px">Take the long way <i>to bed</i>{mark(C['bay'],0,cls='mk stop')}</div>
<div style="font:400 16px/1.6 var(--sans);max-width:470px;color:rgba(30,28,26,.82)">Run the bath a little warmer than you need. Leave the phone in the other room. The rest takes care of itself.</div>
<div class="mono" style="margin-top:26px;color:var(--pumice)">Newsreader 300 / 72 · Hanken 400 / 16 · DM Mono 400 / 11</div></div>
<div style="background:var(--chalk)"><div class="mono" style="color:var(--umber)">Hierarchy</div>
{''.join(f'<div style="display:grid;grid-template-columns:120px 1fr;align-items:baseline;border-top:1px solid var(--line);padding:16px 0;margin-top:{"18px" if i==0 else "0"}"><span class="mono" style="color:var(--pumice)">{a}</span><span style="{b}">{c}</span></div>' for i,(a,b,c) in enumerate([("Display","font:300 52px/1 var(--serif);letter-spacing:-.02em","Unhurried"),("Heading","font:300 32px/1.1 var(--serif)","A quieter hour"),("Lead","font:300 italic 22px/1.3 var(--serif)","made for the pause in the day"),("Body","font:400 16px/1.5 var(--sans)","Rinse warm, rest flat, keep dry between uses."),("Label","font:500 12px var(--sans);letter-spacing:.08em;text-transform:uppercase","Free returns within 30 days"),("Notation","font:400 11px var(--mono);letter-spacing:.1em","BAY / #4E5A4B")]))}</div></div></section>''')

# ===== 06 PATTERN =====
H.append(f'''<section class="sec" style="padding-top:40px">{head("06 / Pattern", "Laid edge to edge, <i>it becomes a wall.</i>", "Repeat, half-drop, the Turn<br>and the name row")}
<div class="pat-main">{grid(1296, 640, 0.56, C['clay'], C['oat'], ox=-30, oy=-60)}<span class="lbl">The Lull repeat / Clay on Oat / bites meet as beads</span></div>
<div class="pat-row">
<div>{grid(306, 318, 0.3, C['sage'], C['bay'], gx=10, gy=10)}<span class="lbl">Gridded / Sage on Bay</span></div>
<div>{grid(306, 318, 0.3, C['chalk'], C['clay'], gx=18, gy=0, halfdrop=True)}<span class="lbl">Half-drop / Chalk on Clay</span></div>
<div>{grid(306, 318, 0.36, C['umber'], C['oat'], gx=8, gy=8, swirl=True)}<span class="lbl">The Turn / Umber on Oat</span></div>
<div>{grid(306, 318, 0.22, C['clay'], C['carbon'], gx=12, gy=12, accent=({(1, 1), (3, 2), (0, 4)}, C['bay']))}<span class="lbl">Scatter of Bay / on Carbon</span></div>
</div>
<div class="tapes">{tape(C['bay'], C['oat'], 66)}{tape(C['clay'], C['chalk'], 66, kind='tile')}{tape(C['oat'], C['umber'], 66)}
<span class="lbl" style="left:16px;bottom:14px">Tape / the name row (five lulls, from the approved candidate) and the tile</span></div></section>''')

# ===== 07 SURFACES =====
wall = grid(1296, 620, 0.44, C['bay'], C['oat'], gx=5, gy=5, ox=-60, oy=-40, accent=({(4, 1)}, C['clay']))
wall = wall.replace(f'<rect width="1296" height="620" fill="{C["oat"]}"/>', f'<rect width="1296" height="620" fill="#D7CDBF"/>')
# tile bodies under the motif (grout shows between): draw oat rectangles first
tw, th = MW * .44, MH * .44
bodies = ''.join(f'<rect x="{-60+i*(tw+5):.1f}" y="{-40+j*(th+5):.1f}" width="{tw:.1f}" height="{th:.1f}" fill="{C["oat"]}"/>' for i in range(-1, 14) for j in range(-1, 7))
wall = wall.replace('<g fill-opacity="1">', bodies + '<g fill-opacity="1">', 1)
tissue = grid(560, 470, 0.2, C['umber'], C['oat'], gx=10, gy=10, halfdrop=True, op=.16)
env_liner = grid(380, 140, 0.16, C['sage'], C['bay'], gx=8, gy=8)
H.append(f'''<section class="sec" style="padding-top:40px">{head("07 / Surfaces", "No product. <i>Just the places it lives.</i>", "Wall, wrap, tags, card,<br>web, social")}
<div class="s-wall">{wall}<div class="gloss"></div><div class="light"></div><span class="lbl" style="left:16px;bottom:14px;background:var(--chalk);padding:5px 8px">01 / A bathroom wall / glazed cement tile, Bay on Oat, one Clay</span></div>
<div class="s2">
<div style="background:var(--clay)"><div class="tissue" style="left:60px;top:46px;width:560px;height:470px;transform:rotate(-3deg)">{tissue}</div>
<div class="seal" style="left:268px;top:196px;background:var(--bay)">{mark((C['oat'], C['clay']), 70, 'lit')}</div>
<div style="position:absolute;left:-40px;right:-40px;bottom:58px;transform:rotate(4deg)">{tape(C['bay'], C['oat'], 54)}</div>
<span class="lbl" style="left:16px;bottom:14px;color:var(--chalk)">02 / Tissue, seal, tape</span></div>
<div style="background:var(--sage)" class="tags">
<div class="tag" style="background:var(--chalk);color:var(--bay)"><div>{mark(C['bay'], 92)}</div><div>{wm("clay", 15)}<small>Ritual / no. 01</small></div></div>
<div class="tag" style="background:var(--oat);color:var(--umber)"><div>{mark((C['umber'], C['clay']), 92, 'two')}</div><div>{wm("clay", 15)}<small>Ritual / no. 02</small></div></div>
<div class="tag" style="background:var(--clay);color:var(--chalk)"><div>{mark(C['chalk'], 92, 'grout')}</div><div>{wm("chalk", 15)}<small>Ritual / no. 03</small></div></div>
<div class="tag" style="background:var(--bay);color:var(--oat)"><div>{mark(C['oat'], 92, 'line')}</div><div>{wm("chalk", 15)}<small>Ritual / no. 04</small></div></div>
<div class="tag" style="background:var(--carbon);color:var(--clay)"><div>{mark((C['clay'], C['bay']), 92, 'lit')}</div><div>{wm("chalk", 15)}<small>Ritual / no. 05</small></div></div>
<span class="lbl" style="left:16px;bottom:14px;color:var(--bay)">03 / Hang tags, one finish per ritual</span></div>
</div>
<div class="s2">
<div style="background:var(--oat)">
<div class="env" style="left:90px;top:70px;width:400px;height:270px;background:var(--bay);transform:rotate(-5deg);overflow:hidden"><div style="position:absolute;left:10px;right:10px;top:0;height:140px;clip-path:polygon(0 0,100% 0,50% 100%)">{env_liner}</div></div>
<div class="card" style="left:220px;top:210px;width:400px;height:256px;transform:rotate(2deg)"><q>Thank you. Take your time{mark(C['bay'],0,cls='mk stop')}</q>
<div style="display:flex;justify-content:space-between;align-items:flex-end">{wm("clay", 19)}<span class="mono" style="font-size:9px;color:var(--umber)">Made for the pause in the day</span></div></div>
<span class="lbl" style="left:16px;bottom:14px">04 / Note card, envelope with Lull liner</span></div>
<div style="background:var(--carbon);display:flex;align-items:center;justify-content:center">
<div style="width:420px;height:420px;background:var(--bay);position:relative;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.35)">
<div style="position:absolute;inset:0">{grid(420, 420, 0.34, C['sage'], C['bay'], gx=0, gy=0, ox=-60, oy=-70, op=.35)}</div>
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{mark((C['chalk'], C['clay']), 150, 'lit')}</div>
<div style="position:absolute;left:24px;right:24px;bottom:20px;display:flex;justify-content:space-between;align-items:flex-end">{wm("chalk", 20)}<span class="mono" style="font-size:9px;color:var(--oat)">Gift box lid, 210 × 210</span></div></div>
<span class="lbl" style="left:16px;bottom:14px;color:var(--pumice)">05 / Box lid, no product shown</span></div>
</div>
<div class="site"><div class="nav">{wm("clay", 24)}<div><span>Shop</span><span>Rituals</span><span>Journal</span><span>About</span></div><div><span>Search</span><span>Bag (0)</span></div></div>
<div class="copy"><div class="mono" style="color:var(--umber)">The evening collection</div><h4 style="margin-top:20px">Warm water, and <i>nothing to do</i>{mark(C['bay'],0,cls='mk stop')}</h4>
<p>Objects for the bath and the body, made for the unhurried part of the day.</p><span class="btn">Explore the rituals</span></div>
<div class="pane">{grid(560, 560, 0.5, C['oat'], C['chalk'], gx=0, gy=0, ox=-20, oy=-50, accent=({(1, 1)}, C['clay']))}</div>
<span class="lbl" style="left:16px;bottom:14px">06 / Website header, no photography: the tile does the work</span></div>
<div class="social"><div class="prof"><div class="av">{mark(C['oat'], 82)}</div>{wm("clay", 30)}<div class="mono" style="margin-top:14px;color:var(--umber)">@taurra</div>
<div style="font:300 italic 20px/1.3 var(--serif);margin-top:16px">Objects for the pause in the day.</div></div>
<div class="posts">
<div style="background:var(--bay)">{mark(C['oat'], 170)}</div>
<div style="background:var(--oat)"><q>Run it a little warmer than you need{mark(C['bay'],0,cls='mk stop')}</q></div>
<div>{grid(330, 330, 0.3, C['chalk'], C['clay'], gx=0, gy=0, ox=-20, oy=-30)}</div>
<div style="background:var(--carbon);color:var(--chalk)"><q style="color:var(--chalk)">Five minutes, <i style="color:var(--clay)">nobody needs you</i></q></div>
<div style="background:var(--sage)">{mark(C['bay'], 170, 'swirl')}</div>
<div style="background:var(--chalk);border:1px solid var(--line);flex-direction:column;gap:18px">{mark(C['clay'], 90, 'grout')}<span class="mono" style="color:var(--umber)">The Lull, in clay</span></div>
</div></div>
<div class="cap"><span>07 / Social: avatar and a first grid</span><span>Copy in the house voice: quiet, no exclamation marks</span></div></section>''')

# ===== 08 USE =====
H.append(f'''<section class="sec" style="padding-top:40px">{head("08 / Use", "Four rules, <i>four mistakes.</i>", "Kept short<br>on purpose")}
<div class="rules">
<div>{mark(C['bay'], 130)}<span class="lbl ok">Do / one colour, or an approved finish from 02</span></div>
<div><div class="row" style="gap:20px">{mark(C['umber'], 60)}{wm("clay", 46)}</div><span class="lbl ok">Do / tile in a colour the wordmark is not</span></div>
<div>{mark(C['sage'], 130)}<span class="lbl ok">Do / sit it on a ground from the pairings</span></div>
<div>{wm("clay", 50)}<span class="lbl ok">Do / wordmark as supplied, #B98B6F or light</span></div>
<div class="x">{wm("bay", 50)}<span class="lbl no">Don’t / recolour the wordmark</span></div>
<div class="x"><svg class="mk" viewBox="{VB}" style="height:130px;width:200px" preserveAspectRatio="none"><use href="#mk" fill="{C['bay']}"/></svg><span class="lbl no">Don’t / stretch or redraw the tile</span></div>
<div class="x"><div class="row" style="gap:20px">{mark(C['clay'], 60)}{wm("clay", 46)}</div><span class="lbl no">Don’t / Clay tile beside the Clay wordmark</span></div>
<div class="x">{mark(C['bay'], 130, style='transform:rotate(45deg)')}<span class="lbl no">Don’t / rotate the still tile (only the Turn moves)</span></div>
</div></section>
<div class="foot">{wm("clay", 30)}<span class="mono" style="color:var(--umber)">Taurra brand identity guide / Run A / The Lull Tile / 2026</span>{mark(C['bay'], 40)}</div>
</body></html>''')

html = ''.join(H)
open(OUT, 'w').write(html)
print('wrote', OUT, len(html), 'bytes; A_C', A_C, 'R_C', R_C)
