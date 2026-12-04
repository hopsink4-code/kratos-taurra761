"""Phase 1 sketches: five device candidates from five unrelated domains.
python3 candidates.py  ->  ../candidates/<name>.html (fonts linked relatively)."""
import math, os
import weave as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'candidates')
RB = '../src/fonts/'                       # Run B fonts
RA = '../../../redesign-assets/fonts/'     # shared local fonts
WM = '../../../redesign-assets/logo-real.png'

FACES = {
    'Bodoni Moda': (RB + 'BodoniModa', '400 900'), 'Instrument Sans': (RB + 'InstrumentSans', '400 700'),
    'Fragment Mono': (RB + 'FragmentMono', '400'), 'Fraunces': (RA + 'Fraunces', '100 900'),
    'Geist Mono': (RA + 'GeistMono', '100 900'), 'Archivo': (RA + 'Archivo', '100 900'),
    'Figtree': (RA + 'Figtree', '300 900'), 'Hanken Grotesk': (RA + 'HankenGrotesk', '100 900'),
}


def faces(names):
    css = ''
    for n in names:
        base, w = FACES[n]
        for st in ('normal', 'italic'):
            if n in ('Geist Mono',) and st == 'italic':
                continue
            css += f"@font-face{{font-family:'{n}';font-style:{st};font-weight:{w};src:url({base}-{st}.woff2) format('woff2')}}\n"
    return css


def page(slug, title, domain, rule, body, verdict, verdict_cls, fonts, display, text, mono, swatches, ground='#F3F0EA', ink='#1F1D1B'):
    sw = ''.join(f'<div class="sw"><i style="background:{h}"></i><b>{n}</b><span>{h}</span></div>' for n, h in swatches)
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Run B candidate / {title}</title>
<style>{faces(fonts)}
*{{box-sizing:border-box;margin:0}}body{{background:{ground};color:{ink};font:15px/1.55 '{text}',sans-serif;width:1280px;margin:0 auto;padding:64px}}
.k{{font:11px/1.4 '{mono}',monospace;letter-spacing:.08em;text-transform:uppercase;opacity:.7}}
h1{{font:400 76px/1 '{display}',serif;letter-spacing:-.01em;margin:14px 0 8px}}h1 i{{font-style:italic}}
.rule{{font:italic 400 24px/1.35 '{display}',serif;max-width:860px;margin:18px 0 40px}}
.grid{{display:grid;grid-template-columns:repeat(12,1fr);gap:20px}}.cell{{border-radius:2px;position:relative;overflow:hidden;min-height:300px;display:flex;align-items:center;justify-content:center}}
.cap{{position:absolute;left:16px;bottom:12px;font:10px/1 '{mono}',monospace;letter-spacing:.08em;text-transform:uppercase}}
.sws{{display:flex;gap:10px;margin:36px 0 0}}.sw{{flex:1;font:11px/1.3 '{mono}',monospace}}.sw i{{display:block;height:64px;border-radius:2px;margin-bottom:6px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}}.sw b{{display:block;font:600 13px '{text}',sans-serif}}
.cols{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px;margin-top:40px;border-top:1px solid currentColor;padding-top:20px}}.cols h3{{font:11px '{mono}',monospace;letter-spacing:.08em;text-transform:uppercase;margin-bottom:8px}}
.verdict{{margin-top:40px;padding:24px 28px;border-radius:2px}}.verdict.win{{background:#26324A;color:#F3F0EA}}.verdict.no{{background:rgba(0,0,0,.06)}}
.verdict b{{font:11px '{mono}',monospace;letter-spacing:.1em;text-transform:uppercase;display:block;margin-bottom:6px}}
</style></head><body>
<div class="k">Taurra / Run B / candidate / {domain}</div><h1>{title}</h1><p class="rule">{rule}</p>
{body}<div class="sws">{sw}</div>
<div class="verdict {verdict_cls}"><b>Judgment</b>{verdict}</div></body></html>'''
    open(os.path.join(OUT, slug + '.html'), 'w').write(html)


# ---------------------------------------------------------------- 1 the draft
def draft_mark(n, u, warp, tread, ink, cw, cf, gap, ground='none'):
    cl = W.drawdown(warp[:n], W.TIEUP, tread)
    S = n + 5
    o = [f'<svg viewBox="0 0 {S*u} {S*u}" width="{S*u}" height="{S*u}"><rect width="100%" height="100%" fill="{ground}"/>',
         W.cloth_svg(cl, u, cw, cf, gap, x0=0, y0=5 * u)]
    dot = lambda x, y: o.append(f'<circle cx="{x*u+u/2}" cy="{y*u+u/2}" r="{u*.36}" fill="{ink}"/>')
    for j in range(n): dot(j, 4 - warp[j])
    for t in range(1, 5):
        for s in W.TIEUP[t]: dot(n + t, 4 - s)
    for i in range(n): dot(n + tread[i], 5 + i)
    o.append('</svg>')
    return ''.join(o)


def cloth_box(name, tread, w, h, c, cw, cf, gap):
    cl = W.drawdown(W.WARP, W.TIEUP, tread)
    rows, cols = int(h / c) + 1, int(w / c) + 1
    big = [[cl[i % len(cl)][j % len(W.WARP)] for j in range(cols)] for i in range(rows)]
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{W.cloth_svg(big, c, cw, cf, gap)}</svg>'


six = [1, 2, 3, 4, 3, 2]
draft_body = f'''<div class="grid">
<div class="cell" style="grid-column:span 5;background:#F3F0EA;box-shadow:inset 0 0 0 1px rgba(0,0,0,.1);padding:24px 24px 48px">{draft_mark(6, 22, six, six, '#1F1D1B', '#26324A', '#B98B6F', '#F3F0EA')}<span class="cap">The mark: cloth + its recipe</span></div>
<div class="cell" style="grid-column:span 7;background:#26324A;color:#F3F0EA;flex-direction:column;gap:22px">
<div style="display:flex;gap:14px">{''.join(f'<div style="text-align:center">{cloth_box(k, v, 140, 180, 9, "#F3F0EA", c, "#1c2436")}<div class="k" style="margin-top:8px">{k}</div></div>' for (k, v), c in zip(W.WEFTS.items(), ['#B98B6F', '#93A6B8', '#A7A49E', '#9A4535']))}</div>
<span class="cap">One warp, four wefts: every collection its own cloth</span></div>
<div class="cell" style="grid-column:span 4;background:#9A4535"><div style="background:#F3F0EA;width:180px;height:250px;border-radius:2px;padding:18px;display:flex;flex-direction:column;justify-content:space-between"><img src="{WM}" style="width:110px"><div>{draft_mark(6, 9, six, six, '#1F1D1B', '#26324A', '#9A4535', '#F3F0EA')}</div><div class="k" style="font-size:9px">Weft 03 / Evening</div></div><span class="cap" style="color:#F3F0EA">Swing tag</span></div>
<div class="cell" style="grid-column:span 8;background:#CFAE5E;padding:0">{cloth_box('m', W.WEFTS['Morning'], 760, 300, 12, '#F3F0EA', '#26324A', '#1F1D1B')}<span class="cap" style="background:#F3F0EA;padding:6px 8px">Tissue / Morning weft, full repeat</span></div>
</div>
<div class="cols"><div><h3>Domain</h3>Hand-weaving notation. A draft is the four-part diagram a weaver writes before weaving: threading, tie-up, treadling, and the cloth they make.</div>
<div><h3>The law</h3>Taurra owns one warp (16 ends, fixed forever). Every collection is a new treadling on that warp, so every product gets its own cloth, and all of them are visibly kin.</div>
<div><h3>Type / palette idea</h3>Bodoni Moda for the voice, Instrument Sans for the hand, Fragment Mono for the notation. Natural-dye palette: Indigo, Madder, Weld, Woad around Carbon, Ash and Raw.</div></div>'''
page('the-draft', 'The <i>Draft</i>', 'textile notation',
     'One warp, every object its own weft. The mark is a square of cloth shown with the recipe that wove it.',
     draft_body,
     '<b>Winner</b> Searched: weaving drafts appear only in weaving instruction, not as any brand\'s identity system. The four-part layout (cloth with notation along two edges) is a silhouette no logo family has. It is a real system, not a picture: one fixed warp, a new weft per collection, so towels, candles or shelving each get their own cloth from the same loom. It is not derived from the name or the products. Risks: at favicon size it needs a reduced form, and too much notation can feel technical. Both are handled in the build (a four-end small draft for 24 to 48px, a cloth-only swatch below that, and notation always in one colour).',
     'win', ['Bodoni Moda', 'Instrument Sans', 'Fragment Mono'], 'Bodoni Moda', 'Instrument Sans', 'Fragment Mono',
     [('Raw', '#F3F0EA'), ('Ash', '#A7A49E'), ('Carbon', '#1F1D1B'), ('Indigo', '#26324A'), ('Woad', '#93A6B8'), ('Madder', '#9A4535'), ('Weld', '#CFAE5E')])


# ---------------------------------------------------------------- 2 analemma
def analemma_pts(n=24):
    pts = []
    for k in range(n):
        N = 1 + k * 365 / n
        B = math.radians(360 / 365 * (N - 81))
        eot = 9.87 * math.sin(2 * B) - 7.53 * math.cos(B) - 1.5 * math.sin(B)
        dec = 23.44 * math.sin(B)
        pts.append((eot, dec, N))
    return pts


def analemma_svg(size, ink, now_col, n=24, now_day=332):
    p = analemma_pts(n)
    s = size / 52
    o = [f'<svg width="{size*.6:.0f}" height="{size}" viewBox="{-size*.3:.0f} {-size/2:.0f} {size*.6:.0f} {size}">']
    for eot, dec, N in p:
        o.append(f'<circle cx="{eot*.25*s*1.8:.1f}" cy="{-dec*s:.1f}" r="{size*.012:.1f}" fill="{ink}"/>')
    B = math.radians(360 / 365 * (now_day - 81))
    e = 9.87 * math.sin(2 * B) - 7.53 * math.cos(B) - 1.5 * math.sin(B)
    o.append(f'<circle cx="{e*.25*s*1.8:.1f}" cy="{-23.44*math.sin(B)*s:.1f}" r="{size*.035:.1f}" fill="{now_col}"/></svg>')
    return ''.join(o)


ana_body = f'''<div class="grid">
<div class="cell" style="grid-column:span 5;background:#16233A">{analemma_svg(270, '#E9E4DA', '#D9A25E')}<span class="cap" style="color:#E9E4DA">The sun at 08:00, every 15 days; large dot = 28 Nov</span></div>
<div class="cell" style="grid-column:span 7;background:#E9E4DA;gap:40px">{''.join(f'<div style="text-align:center">{analemma_svg(170, "#16233A", "#B5573A", now_day=d)}<div class="k">{m}</div></div>' for m, d in [('Mar', 75), ('Jun', 172), ('Sep', 264), ('Dec', 355)])}<span class="cap">Living mark: the dot moves with the print date</span></div>
</div>
<div class="cols"><div><h3>Domain</h3>Astronomy. The analemma is the lopsided figure-eight the sun traces if you photograph it at the same clock hour every day for a year.</div>
<div><h3>The law</h3>Ritual as a shape: the same hour, kept every day. The large dot sits at the month an object was made, so each batch carries its own date.</div>
<div><h3>Type / palette idea</h3>Fraunces and Geist Mono. Night navy, dawn ochre, a terracotta sun.</div></div>'''
page('analemma', 'The <i>Same Hour</i>', 'astronomy', 'The figure-eight the sun draws at one fixed hour across a year, with a dot that moves with the month.', ana_body,
     '<b>Rejected: done before</b> Search found the analemma already in use as a mark: Analemma Wines (figure-eight logo), Analemma8 (a jewellery brand, which is close to our audience) and Analemma Design. The moving month dot is new, but the shape is not ours to own. The living-date idea is kept for the Draft as a weft number printed on every surface.',
     'no', ['Fraunces', 'Geist Mono'], 'Fraunces', 'Fraunces', 'Geist Mono',
     [('Night', '#16233A'), ('Paper', '#E9E4DA'), ('Dawn', '#D9A25E'), ('Sun', '#B5573A'), ('Carbon', '#1C1B1A')], ground='#E9E4DA', ink='#16233A')


# ---------------------------------------------------------------- 3 two lights
def two_lights(w, h, ground, obj, cool, warm, deep, scale=1, blend='multiply'):
    bx, by = w / 2, h * .72
    ow, oh = 44 * scale, 120 * scale
    return f'''<svg width="{w}" height="{h}"><rect width="100%" height="100%" fill="{ground}"/>
<g style="mix-blend-mode:{blend}"><path d="M{bx-ow/2} {by} L{bx-ow/2-260*scale} {by+46*scale} L{bx-ow/2-250*scale} {by+70*scale} L{bx+ow/2} {by}Z" fill="{cool}"/>
<path d="M{bx-ow/2} {by} L{bx+ow/2+150*scale} {by+90*scale} L{bx+ow/2+168*scale} {by+64*scale} L{bx+ow/2} {by}Z" fill="{warm}"/></g>
<rect x="{bx-ow/2}" y="{by-oh}" width="{ow}" height="{oh}" rx="{ow/2}" fill="{obj}"/></svg>'''


tl_body = f'''<div class="grid">
<div class="cell" style="grid-column:span 7;padding:0">{two_lights(700, 340, '#EDE7DD', '#2A2826', '#8FA0B3', '#D59A62', '#2A2826')}<span class="cap">Any object, two shadows: window (cool) and lamp (warm)</span></div>
<div class="cell" style="grid-column:span 5;padding:0">{two_lights(500, 340, '#2A3140', '#EDE7DD', '#5F7391', '#B9824F', '#000', .8, 'normal')}<span class="cap" style="color:#EDE7DD">Dusk ground</span></div>
</div>
<div class="cols"><div><h3>Domain</h3>Painting and domestic light. Impressionist coloured shadows: at dusk a lamp and a window light the same object, so it casts one warm shadow and one cool shadow.</div>
<div><h3>The law</h3>Nothing in Taurra has one shadow. Every form is shown in the lamp hour, the moment the first lamp goes on while there is still daylight.</div>
<div><h3>Type / palette idea</h3>Archivo and Fraunces italic. Palette in day and lamp pairs: Mist with Amber, Slate with Ochre.</div></div>'''
page('two-lights', 'Two <i>Lights</i>', 'painting / domestic light', 'Every form casts two shadows, one cool from the window and one warm from the lamp. This is the lamp hour.', tl_body,
     '<b>Rejected: not ownable enough</b> The story is lovely, but shadow logos are a stock template category, and offset-colour doubles are TikTok\'s territory. As flat graphics, the two shadows read as a drop-shadow effect rather than an idea, and premium execution would rely on photography and 3D renders, which this sheet excludes. The day-and-lamp warm/cool balance is kept in the Draft palette (Indigo and Woad against Madder and Weld).',
     'no', ['Archivo', 'Fraunces'], 'Fraunces', 'Archivo', 'Archivo',
     [('Linen', '#EDE7DD'), ('Window', '#8FA0B3'), ('Lamp', '#D59A62'), ('Dusk', '#2A3140'), ('Carbon', '#2A2826')], ground='#EDE7DD', ink='#2A2826')


# ---------------------------------------------------------------- 4 held word
def ferm(w, col):
    return f'<svg width="{w}" height="{w*.62:.0f}" viewBox="0 0 100 62" style="display:block;margin:0 auto -6px"><path d="M6 52 C14 10, 86 10, 94 52 C84 24, 16 24, 6 52Z" fill="{col}"/><circle cx="50" cy="50" r="7" fill="{col}"/></svg>'


hw_body = f'''<div class="grid">
<div class="cell" style="grid-column:span 7;background:#EFEAE2;font:400 64px/1.2 'Bodoni Moda',serif;padding:40px;flex-direction:column;align-items:flex-start">
<div>Keep the evening</div><div>a little <span style="display:inline-block;text-align:center">{ferm(90, '#7A3B2E')}<i>longer.</i></span></div><span class="cap">The held word: one per line, never more</span></div>
<div class="cell" style="grid-column:span 5;background:#24262B;color:#EFEAE2">{ferm(220, '#EFEAE2')}<span class="cap">The hold, alone</span></div>
</div>
<div class="cols"><div><h3>Domain</h3>Music notation. The fermata (arc over dot) tells a player to hold a note longer than written.</div>
<div><h3>The law</h3>Every headline holds exactly one word. The arc marks the word to linger on, and the held word is always set in italic.</div>
<div><h3>Type / palette idea</h3>Bodoni Moda and Figtree. Oxblood, Linen, Graphite.</div></div>'''
page('held-word', 'The <i>Held</i> Word', 'music notation', 'One word in every line is held: marked with the arc a musician reads as "linger here".', hw_body,
     '<b>Rejected: too close to Run A, weak alone</b> As a typographic law it is ownable; no brand marks held words. But "a pause" is the same idea as Run A\'s lull, so the two runs would not be truly different. On its own, the glyph reads as an eye or a dome, the "basic" verdict again. The fermata is also public music notation, so it could not be protected as a mark.',
     'no', ['Bodoni Moda', 'Figtree'], 'Bodoni Moda', 'Figtree', 'Figtree',
     [('Linen', '#EFEAE2'), ('Oxblood', '#7A3B2E'), ('Graphite', '#24262B'), ('Stone', '#B7B1A8'), ('Moss', '#6B6E55')], ground='#EFEAE2', ink='#24262B')


# ---------------------------------------------------------------- 5 the dip
def dipped(w, h, raw, glaze, line=.38):
    y = h * line
    return f'''<svg width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{raw}"/>
<path d="M0 0H{w}V{y}C{w*.8} {y} {w*.7} {y} {w*.66} {y+2}C{w*.64} {y+3} {w*.635} {y+h*.08} {w*.62} {y+h*.08}C{w*.605} {y+h*.08} {w*.6} {y+3} {w*.58} {y+2}C{w*.5} {y} {w*.2} {y} 0 {y}Z" fill="{glaze}"/></svg>'''


dip_body = f'''<div class="grid">
<div class="cell" style="grid-column:span 4;background:#EAE3D8">{dipped(220, 280, '#D8CBB8', '#3F4B45')}<span class="cap">Card, dipped</span></div>
<div class="cell" style="grid-column:span 4;background:#EAE3D8">{dipped(160, 280, '#D8CBB8', '#A8643F', .5)}<span class="cap">Box, dipped</span></div>
<div class="cell" style="grid-column:span 4;background:#3F4B45">{dipped(240, 160, '#EAE3D8', '#C9A27E', .44)}<span class="cap" style="color:#EAE3D8">Tag</span></div>
</div>
<div class="cols"><div><h3>Domain</h3>Studio ceramics. Pots are dipped in glaze to a line above the foot, leaving the raw clay below.</div>
<div><h3>The law</h3>Every surface is dipped to the same line (3/8 from the top), with exactly one bead where the glaze ran.</div>
<div><h3>Type / palette idea</h3>Fraunces and Hanken Grotesk. Raw clay against celadon, iron and rust glazes.</div></div>'''
page('the-dip', 'The <i>Dip</i>', 'studio ceramics', 'Every surface is half-dipped: glaze above, raw below, with one bead where it ran.', dip_body,
     '<b>Rejected: a trend, not an idea</b> Dip-dye and two-tone dipped objects (candles, chair legs, mugs) are a widespread craft aesthetic, so a stranger would read "dipped", not "Taurra". The single bead reads as a drip, which brings messiness and paint-brand associations. It is general-brand-safe and warm, but it fails the done-before test.',
     'no', ['Fraunces', 'Hanken Grotesk'], 'Fraunces', 'Hanken Grotesk', 'Hanken Grotesk',
     [('Raw clay', '#D8CBB8'), ('Celadon', '#3F4B45'), ('Rust', '#A8643F'), ('Slip', '#EAE3D8'), ('Iron', '#26221F')], ground='#EAE3D8', ink='#26221F')

print('wrote', sorted(os.listdir(OUT)))
