# Builds ../the-lull-earth-rebuild.html (self-contained) from template.html. Run: python3 build.py
import base64, hashlib, math, os
import numpy as np
from svgpathtools import parse_path
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'the-lull-earth-rebuild.html')
ASSETS = os.path.join(HERE, '..', '..', 'redesign-assets')
DMMONO = os.path.join(HERE, '..', 'run-a', 'src')

# ---------- landforms, drawn in rough units, then normalised to height 100, baseline y=100 ----------
def bez(p0, c, p1, n=24):  # quadratic, for the tree-line hill only
    t = np.linspace(0, 1, n)[:, None]
    return list(map(tuple, (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(c) + t ** 2 * np.array(p1)))

def treeline():
    slope = lambda x: 100 - 0.36 * x
    hill = [(0, 100)] + [(x, slope(x)) for x in (0.001, 140)] + bez((140, slope(140)), (160, 42), (176, 41))[1:] \
        + bez((176, 41), (196, 42), (222, 100))[1:]
    trees = []
    # (x, height, lean): heights fall uphill, spacing opens, the last two lean downwind
    for x, h, lean in [(8, 30, 0), (17, 37, 0), (27, 28, 0), (35, 33, 0), (47, 25, 0), (56, 27, 0),
                       (69, 19, 0), (81, 15, 0), (91, 12, 0), (104, 8, 2), (116, 5, 2.5)]:
        hw = 3 + h * 0.17
        trees.append(Polygon([(x - hw, slope(x - hw) + 1.5), (x + lean, slope(x) - h), (x + hw, slope(x + hw) + 1.5)]))
    g = unary_union([Polygon(hill)] + trees)
    assert g.geom_type == 'Polygon'
    return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in g.exterior.coords[:-1]) + 'Z'

RAW = {
    # Carbon: tilted fault block. Long back slope, the summit sits on the lip of the break, scarp ~72 deg.
    'scarp': ['M0 100L64 76L74 79L132 52L141 56L196 20L207 50L220 100Z'],
    # Chalk: soft swells (chalk weathers round) cut dead by the sea on the left.
    'downs': ['M0 100V48C14 40 32 36 48 38C64 40 72 56 86 58C100 60 112 44 130 44C150 44 172 72 196 100Z'],
    # Pumice: stratovolcano, concave flanks, summit open on one side where the flank blew out.
    'cone': ['M0 100C44 98 66 74 78 18L84 12L96 28L110 34C124 68 152 96 184 100Z'],
    # Oat: dune. One curve (windward), one line (slip face at the 34 deg angle of repose).
    # Windward chord ~19.5 deg (nature 10-15) so it holds small; convex at the brink, as real dunes are.
    'dune': ['M0 100C150 100 225 8 275 0L423.26 100Z'],
    # Clay: mesa, butte, spire; one caprock, so one height. Cliff above, talus flare below.
    'caprock': ['M0 100C8 96 12 84 14 68V30H84V68C86 84 90 96 98 100Z',
                'M112 100C118 96 122 86 124 70V30H152V70C154 86 158 96 164 100Z',
                'M178 100C182 96 185 86 186 72V30H192V72C193 86 196 96 200 100Z'],
    # Umber: the Grand Staircase. Cliffs face one way, every tread dips back toward the next cliff.
    'staircase': ['M0 100L8 70L54 76L62 42L108 48L116 14L160 20L174 100Z'],
    # Sage: tree line. Trees shrink uphill and stop; the summit stays bare.
    'treeline': [treeline()],
    # Bay: iceberg. One ninth above the water, set off-centre (a melting berg rolls); the waterline is a gap.
    'iceberg': ['M20 26L30 6L44 0L58 9L66 26Z', 'M2 31H94L106 54L97 81L70 100L27 98L5 75L0 50Z'],
}

def poly(d, n=48):
    pts = []
    for seg in parse_path(d):
        k = n if seg.__class__.__name__ == 'CubicBezier' else 2
        for t in np.linspace(0, 1, k, endpoint=False):
            z = seg.point(t); pts.append((z.real, z.imag))
    return Polygon(pts).buffer(0)

LF, W = {}, {}
for k, ds in RAW.items():
    paths = [parse_path(d) for d in ds]
    x0 = min(p.bbox()[0] for p in paths); x1 = max(p.bbox()[1] for p in paths)
    y0 = min(p.bbox()[2] for p in paths); y1 = max(p.bbox()[3] for p in paths)
    s = 100 / (y1 - y0)
    LF[k] = [p.translated(complex(-x0, -y0)).scaled(s).d() for p in paths]
    W[k] = round((x1 - x0) * s, 2)

# ---------- self-checks: the measured facts the notes claim ----------
P = {k: [poly(d) for d in v] for k, v in LF.items()}
assert all(1 <= len(v) <= 4 for v in P.values()), 'each landform is 1 to 4 shapes'
assert len({tuple(v) for v in LF.values()}) == 8, 'eight different landforms'
dz = parse_path(LF['dune'][0]); crest, toe = dz[1].start, dz[1].end
slip = math.degrees(math.atan2(toe.imag - crest.imag, toe.real - crest.real))
assert abs(slip - 34) < 0.2, slip
tip, mass = P['iceberg']; ratio = mass.area / tip.area
assert 7.5 < ratio < 9.5, ratio  # ice 917 kg/m3 in sea water 1025 kg/m3: about 1/9 above
tops = [round(p.bounds[1], 3) for p in P['caprock']]
assert len(set(tops)) == 1, tops
sc = parse_path(LF['scarp'][0]); summit = min(sc, key=lambda s: s.start.imag).start
assert summit.real > 0.85 * W['scarp'], 'scarp summit sits on the lip'
print(f'dune slip {slip:.2f} deg; iceberg below:above {ratio:.2f}; caprock top {tops[0]}; widths {W}')

INK = dict(carbon='clay', chalk='carbon', pumice='chalk', oat='umber', clay='carbon', umber='clay', sage='bay', bay='oat')
FORM = dict(carbon='scarp', chalk='downs', pumice='cone', oat='dune', clay='caprock', umber='staircase', sage='treeline', bay='iceberg')
NAME = dict(scarp='Scarp', downs='Downs', cone='Blown cone', dune='Dune', caprock='Caprock', staircase='Staircase', treeline='Tree line', iceberg='Iceberg')
ORDER = list(FORM)
HEX = dict(carbon='#1E1C1A', chalk='#F9F7F2', pumice='#9D988F', oat='#E8E0D4', clay='#B98B6F', umber='#6A5446', sage='#A8B09D', bay='#4E5A4B')

defs = []
for k in LF:
    defs.append(f'<g id="{k}">' + ''.join(f'<path d="{d}"/>' for d in LF[k]) + '</g>')
# tissue wrap: a dune field; every slip face faces the same way, as a real field does
defs.append('<pattern id="wrap" width="900" height="300" patternUnits="userSpaceOnUse" patternTransform="scale(.3)" fill="#D9CCBA">'
            '<use href="#dune" y="30"/><use href="#dune" x="450" y="180"/><use href="#dune" x="-450" y="180"/></pattern>')
TAPE_S, TAPE_H = .26, 46
for c in ORDER:
    f = FORM[c]; tw = W[f] + 46; th = TAPE_H / TAPE_S
    defs.append(f'<pattern id="tape-{c}" width="{tw:.2f}" height="{th:.2f}" patternUnits="userSpaceOnUse" '
                f'patternTransform="scale({TAPE_S})" fill="{HEX[INK[c]]}"><use href="#{f}" y="{(th - 100) / 2:.2f}"/></pattern>')
DEFS = '\n    '.join(defs)

# ---------- hero figure: two rows of four, palette order, on dashed x-height/baseline pairs ----------
H, GAP = 50, 18
s = H / 100
hero = []
for row, (top, cols) in enumerate([(222, ORDER[:4]), (332, ORDER[4:])]):
    base = top + H
    hero.append(f'<path d="M0 {top}H660M0 {base}H660" stroke="#9D988F" stroke-dasharray="2 4"/>')
    widths = [W[FORM[c]] * s for c in cols]
    gap = (660 - sum(widths)) / 3 if row == 0 else GAP
    x = 0
    for c, w in zip(cols, widths):
        f = FORM[c]
        hero.append(f'<g fill="#B98B6F" stroke="none" transform="translate({x:.2f} {top}) scale({s})"><use href="#{f}"/></g>')
        cx = x + w / 2
        hero.append(f'<text x="{cx:.2f}" y="{base + 18}" fill="#6A5446">{c.upper()}</text>'
                    f'<text x="{cx:.2f}" y="{base + 31}" fill="#1E1C1A">{NAME[f].upper()}{" / THE BRAND MARK" if f == "dune" else ""}</text>')
        if f == 'dune':
            tx, ty = x + toe.real * s, top + toe.imag * s
            r = 22
            hero.append(f'<path d="M{tx - r:.2f} {ty}A{r} {r} 0 0 1 {tx + r * math.cos(math.radians(146)):.2f} {ty - r * math.sin(math.radians(146)):.2f}" stroke="#1E1C1A"/>')
            hero.append(f'<text x="{tx - r - 6:.2f}" y="{ty - 5}" text-anchor="end" fill="#1E1C1A">34°</text>')
        x += w + gap
    if row == 1:
        hero.append(f'<text x="660" y="{top - 6}" text-anchor="end" fill="#6A5446">X-HEIGHT</text>'
                    f'<text x="660" y="{base + 18}" text-anchor="end" fill="#6A5446">BASELINE</text>')
HERO = '\n        '.join(hero)

# ---------- primary mark: the dune with its construction ----------
MS = 480 / W['dune']; MX, MB = 40, 410; MT = MB - 100 * MS
mtx, mty = MX + toe.real * MS, MB
mcx, mcy = MX + crest.real * MS, MT
R = 54
a1 = (mtx + R * math.cos(math.radians(146)), mty - R * math.sin(math.radians(146)))
la = (mtx + (R + 16) * math.cos(math.radians(163)), mty - (R + 16) * math.sin(math.radians(163)))
wp = dz[0].point(.42); wx, wy = MX + wp.real * MS, MT + wp.imag * MS
MARK = f'''<path d="M20 {MT:.2f}H540M20 {MB}H540" stroke="#9D988F" stroke-dasharray="2 4"/>
        <g fill="currentColor" transform="translate({MX} {MT:.2f}) scale({MS:.4f})"><use href="#dune"/></g>
        <path d="M{mtx - R:.2f} {mty}A{R} {R} 0 0 1 {a1[0]:.2f} {a1[1]:.2f}" stroke="#1E1C1A"/>
        <path d="M{mcx:.2f} {MT - 8:.2f}V{MT - 26:.2f}" stroke="#1E1C1A"/>
        <path d="M40 {MT - 42:.2f}H118M110 {MT - 47:.2f}L118 {MT - 42:.2f}L110 {MT - 37:.2f}" stroke="#1E1C1A"/>
        <g fill="#6A5446" font-family="DM Mono, monospace" font-size="10" letter-spacing=".8">
          <text x="40" y="{MT - 56:.2f}" fill="#1E1C1A">WIND</text>
          <text x="{mcx:.2f}" y="{MT - 34:.2f}" text-anchor="middle" fill="#1E1C1A">CREST</text>
          <text x="{la[0]:.2f}" y="{la[1] + 4:.2f}" text-anchor="end" fill="#1E1C1A">34°</text>
          <text x="20" y="{MT - 9:.2f}">X-HEIGHT</text><text x="20" y="{MB + 18}">BASELINE</text>
          <text x="540" y="{MB + 18}" text-anchor="end">OAT · THE DUNE, THE BRAND MARK</text>
          <text x="{wx - 8:.2f}" y="{wy - 30:.2f}" text-anchor="end">WINDWARD,</text><text x="{wx - 8:.2f}" y="{wy - 16:.2f}" text-anchor="end">ONE CURVE</text>
          <g text-anchor="end"><text x="540" y="{MT + 30:.2f}">SLIP FACE, ONE LINE,</text><text x="540" y="{MT + 44:.2f}">AT THE ANGLE SAND</text><text x="540" y="{MT + 58:.2f}">STOPS SLIDING</text></g>
        </g>'''

# ---------- assemble ----------
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
logo_path = os.path.join(ASSETS, 'logo-real.png')
LOGO = 'data:image/png;base64,' + b64(logo_path)
RANGE = 'unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;'
def ff(fam, style, wt, path): return f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{wt};font-display:block;src:url(data:font/woff2;base64,{b64(path)}) format('woff2');{RANGE}}}"
FONTS = '\n'.join([
    ff('Newsreader', 'normal', '200 800', os.path.join(ASSETS, 'fonts', 'Newsreader-normal.woff2')),
    ff('Newsreader', 'italic', '200 800', os.path.join(ASSETS, 'fonts', 'Newsreader-italic.woff2')),
    ff('Hanken Grotesk', 'normal', '100 900', os.path.join(ASSETS, 'fonts', 'HankenGrotesk-normal.woff2')),
    ff('DM Mono', 'normal', '400', os.path.join(DMMONO, 'DMMono-400-normal.woff2')),
    ff('DM Mono', 'normal', '500', os.path.join(DMMONO, 'DMMono-500-normal.woff2')),
])

html = open(os.path.join(HERE, 'template.html')).read()
for k in LF:
    html = html.replace('{vb:' + k + '}', f'0 0 {W[k]} 100').replace('{w:' + k + '}', str(W[k]))
for a, b in [('{fonts}', FONTS), ('{defs}', DEFS), ('{hero}', HERO), ('{mark}', MARK), ('{logo}', LOGO)]:
    assert a in html, a
    html = html.replace(a, b)
assert '{vb:' not in html and '{w:' not in html and 'http' not in html.replace('http://www.w3.org', ''), 'unresolved token or external request'
open(OUT, 'w').write(html)

# the wordmark must be byte-for-byte the supplied file
import re
src = hashlib.sha256(open(logo_path, 'rb').read()).hexdigest()
emb = {hashlib.sha256(base64.b64decode(m)).hexdigest() for m in re.findall(r'data:image/png;base64,([A-Za-z0-9+/=]+)', html)}
assert emb == {src}, 'embedded wordmark differs'
print('wrote', os.path.relpath(OUT), f'{len(html) // 1024} KB; wordmark sha256 {src[:16]} matches')
