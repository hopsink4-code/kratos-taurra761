"""Run B brand guide: The Draft.  python3 build.py -> ../taurra-brand-guide-b.html (self-contained)."""
import base64, math, os
import weave as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'taurra-brand-guide-b.html')
LOGO = os.path.join(HERE, '..', '..', '..', 'redesign-assets', 'logo-real.png')

C = dict(raw='#F3F0EA', ash='#A7A49E', woad='#93A6B8', weld='#CFAE5E', clay='#B98B6F',
         madder='#9A4535', indigo='#26324A', carbon='#1F1D1B')
# tonal cloth (gap, warp, weft) per ground: the default, quiet volume of the pattern
TONAL = {'indigo': ('#222D43', '#34425F', '#2C3852'), 'raw': ('#F3F0EA', '#E3DDD2', '#EAE5DC'),
         'carbon': ('#1F1D1B', '#302D2A', '#272523'), 'madder': ('#8F4032', '#A75444', '#9A4535')}


def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()


FONT_CSS = ''
for fam, f, w in [('Bodoni Moda', 'BodoniModa', '400 900'), ('Instrument Sans', 'InstrumentSans', '400 700'), ('Fragment Mono', 'FragmentMono', '400')]:
    for st in ('normal', 'italic'):
        stretch = ';font-stretch:75% 100%' if fam == 'Instrument Sans' else ''
        FONT_CSS += f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w}{stretch};src:url(data:font/woff2;base64,{b64(os.path.join(HERE, 'fonts', f + '-' + st + '.woff2'))}) format('woff2')}}\n"
WM = {'clay': b64(LOGO), 'raw': b64(os.path.join(HERE, 'wm-raw.png')), 'carbon': b64(os.path.join(HERE, 'wm-carbon.png'))}


def wm(k='clay', h=40, style=''):
    return f'<img class="wm" src="data:image/png;base64,{WM[k]}" style="height:{h}px;{style}" alt="taurra">'


# ---------- the mark ----------
def draft(h, ink, cw, cf, gap, n=8, grid=None, cloth_only=False, style='', inner=False):
    """The Draft: n warp ends of the Taurra warp, woven to the Morning treadling, with its notation."""
    u = 10
    warp, tread = W.WARP[:n], W.WEFTS['Morning'][:n]
    cl = W.drawdown(warp, W.TIEUP, tread)
    if cloth_only:
        return f'<svg class="mk" viewBox="0 0 {n*u} {n*u}" style="height:{h}px;{style}">{W.cloth_svg(cl, u, cw, cf, gap)}</svg>'
    S = n + 5
    o = [f'<svg class="mk" viewBox="0 0 {S*u} {S*u}" style="height:{h}px;{style}">']
    if grid:
        cells = [(j, r) for j in range(n) for r in range(4)] + [(n + 1 + t, r) for t in range(4) for r in range(4)] + [(n + 1 + t, 5 + i) for t in range(4) for i in range(n)]
        o += [f'<circle cx="{x*u+u/2}" cy="{y*u+u/2}" r="{u*.07}" fill="{grid}"/>' for x, y in cells]
    o.append(W.cloth_svg(cl, u, cw, cf, gap, y0=5 * u))
    dots = [(j, 4 - warp[j]) for j in range(n)] + [(n + t, 4 - s) for t in range(1, 5) for s in W.TIEUP[t]] + [(n + tread[i], 5 + i) for i in range(n)]
    o += [f'<circle cx="{x*u+u/2}" cy="{y*u+u/2}" r="{u*.36}" fill="{ink}"/>' for x, y in dots]
    o.append('</svg>')
    return ''.join(o[1:-1]) if inner else ''.join(o)


FIN = {  # finishes: (ink, warp, weft, gap=ground)
    'raw': (C['carbon'], C['indigo'], C['clay'], C['raw']), 'indigo': (C['raw'], C['raw'], C['clay'], C['indigo']),
    'carbon': (C['raw'], C['ash'], C['madder'], C['carbon']), 'madder': (C['raw'], C['raw'], C['weld'], C['madder']),
    'woad': (C['indigo'], C['indigo'], C['raw'], C['woad']), 'ash': (C['carbon'], C['raw'], C['carbon'], C['ash']),
    'weld': (C['carbon'], C['indigo'], C['raw'], C['weld']), 'clay': (C['raw'], C['raw'], C['indigo'], C['clay']),
}


def mk(ground, h, **kw):
    return draft(h, *FIN[ground], **kw)


_pid = [0]


def field(w, h, tread, c, cw, cf, gap, style='', cls='fld'):
    """A w x h svg filled with the Taurra warp woven to `tread`, seamless."""
    cl = W.drawdown(W.WARP, W.TIEUP, tread)
    _pid[0] += 1
    pid = f'p{_pid[0]}'
    ws = '100%' if w == '100%' else w
    return (f'<svg class="{cls}" width="{ws}" height="{h}" style="{style}"><defs><pattern id="{pid}" width="{len(cl[0])*c}" height="{len(cl)*c}" patternUnits="userSpaceOnUse">'
            f'{W.cloth_svg(cl, c, cw, cf, gap, tile=True)}</pattern></defs><rect width="100%" height="100%" fill="url(#{pid})"/></svg>')


def tonal(w, h, ground, tread='Morning', c=14, style='', cls='fld'):
    g, a, b = TONAL[ground]
    return field(w, h, W.WEFTS[tread], c, a, b, g, style, cls)


def notation(tread, ink, u=7, n=None):
    """Treadling written as a strip of dots: a weft's own signature line."""
    n = n or len(tread)
    t = (tread * 8)[:n]
    o = [f'<svg viewBox="0 0 {n*u} {4*u}" style="height:{4*u}px;display:block">']
    o += [f'<circle cx="{i*u+u/2}" cy="{(4-t[i])*u+u/2}" r="{u*.32}" fill="{ink}"/>' for i in range(n)]  # shaft 4 on top, as in the mark
    o.append('</svg>')
    return ''.join(o)


# ---------- colour waves ----------
WAVE = [
    ('Raw', 'raw', 'Ground', 'Undyed thread. The white of paper, card, tissue and long copy.', 'carbon', 34),
    ('Ash', 'ash', 'Support', 'Wool grey, the partner to Raw. Hairlines, captions, quiet type.', 'carbon', 12),
    ('Woad', 'woad', 'Accent', 'The first, palest dip of the indigo vat. Soft, cool grounds.', 'carbon', 8),
    ('Weld', 'weld', 'Light', 'Weld yellow, used like lamplight: small, warm and rare.', 'carbon', 4),
    ('Clay', 'clay', 'Wordmark', 'The wordmark colour, fixed. The other seven are dyed around it.', 'carbon', 9),
    ('Madder', 'madder', 'Warm accent', 'Madder-root red. The confident warm note, never pink, never loud.', 'raw', 7),
    ('Indigo', 'indigo', 'Signature', 'The deep vat, twelve dips. Taurra’s own dark ground.', 'raw', 16),
    ('Carbon', 'carbon', 'Ink', 'Iron black. Text and the deepest ground; never pure black.', 'raw', 10),
]


def waves():
    Wd, pitch, top, amp, lam = 1440, 128, 40, 13, 288
    H = top + pitch * len(WAVE) + 10
    o = [f'<svg class="waves" viewBox="0 0 {Wd} {H}" width="{Wd}" height="{H}">']
    for i, (name, key, role, mean, ink, _) in enumerate(WAVE):
        y = top + i * pitch
        if i == 0:
            o.append(f'<rect width="{Wd}" height="{H}" fill="{C[key]}"/>')
            continue
        ph = (i % 2) * lam / 2 + i * 37
        pts = ' '.join(f'{x},{y + amp*math.sin(2*math.pi*(x+ph)/lam):.1f}' for x in range(0, Wd + 9, 8))
        o.append(f'<polygon points="0,{H} {pts} {Wd},{H}" fill="{C[key]}"/>')
    for i, (name, key, role, mean, ink, _) in enumerate(WAVE):
        ty = top + i * pitch + (70 if i else 52)
        o.append(f'<g fill="{C[ink]}"><text x="72" y="{ty}" class="wv-n">{name}</text><text x="330" y="{ty-6}" class="wv-h">{C[key].upper()}</text>'
                 f'<text x="480" y="{ty-6}" class="wv-r">{role.upper()}</text><text x="660" y="{ty-6}" class="wv-m">{mean}</text></g>')
    o.append('</svg>')
    return ''.join(o)


def anatomy():
    """The mark at full size with its four parts named."""
    u, n = 44, 8
    S = n + 5
    ox, oy = 150, 120
    warp, tread = W.WARP[:n], W.WEFTS['Morning'][:n]
    o = [f'<svg viewBox="0 0 {S*u+ox+170} {S*u+oy+120}" width="{S*u+ox+170}" height="{S*u+oy+120}" class="anat">',
         f'<g transform="translate({ox} {oy}) scale({u/10})">{mk("raw", 0, grid=C["ash"], inner=True)}</g>']
    ln = 'stroke="#1F1D1B" stroke-width="1" fill="none"'
    tx = lambda x, y, s, a='start', cl='an': f'<text x="{x}" y="{y}" text-anchor="{a}" class="{cl}">{s}</text>'
    for j in range(n):
        o.append(tx(ox + j * u + u / 2, oy - 16, j + 1, 'middle', 'an-n'))
    for i in range(n):
        o.append(tx(ox + S * u + 18, oy + (5 + i) * u + u / 2 + 4, i + 1, 'start', 'an-n'))
    for s in range(4):
        o.append(tx(ox - 18, oy + s * u + u / 2 + 4, 4 - s, 'end', 'an-n'))
    o.append(f'<path d="M{ox} {oy-46}H{ox+n*u}" {ln}/><path d="M{ox} {oy-52}V{oy-40}M{ox+n*u} {oy-52}V{oy-40}" {ln}/>')
    o.append(tx(ox, oy - 64, 'A  Threading: which shaft each warp end is on. Fixed forever.'))
    o.append(f'<path d="M{ox+(n+1)*u} {oy+4*u+14}H{ox+S*u}" {ln}/>')
    o.append(tx(ox + (n + 1) * u, oy + 4 * u + 34, 'B  Tie-up'))
    o.append(f'<path d="M{ox+S*u+54} {oy+5*u}V{oy+S*u}" {ln}/>')
    o.append(f'<text class="an" transform="translate({ox+S*u+78} {oy+5*u}) rotate(90)">C  Treadling: the weft. One per collection.</text>')
    o.append(f'<path d="M{ox} {oy+S*u+30}H{ox+n*u}" {ln}/>')
    o.append(tx(ox, oy + S * u + 54, 'D  Drawdown: the cloth that A, B and C make'))
    o.append('</svg>')
    return ''.join(o)


CSS = r"""
:root{--raw:#F3F0EA;--ash:#A7A49E;--woad:#93A6B8;--weld:#CFAE5E;--clay:#B98B6F;--madder:#9A4535;--indigo:#26324A;--carbon:#1F1D1B;
--serif:'Bodoni Moda',Didot,serif;--sans:'Instrument Sans',system-ui,sans-serif;--mono:'Fragment Mono',ui-monospace,monospace;--line:rgba(31,29,27,.14)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1440px;margin:0 auto;background:var(--raw);color:var(--carbon);font:400 15px/1.6 var(--sans);-webkit-font-smoothing:antialiased;font-optical-sizing:auto}
.mk{display:block;flex:none;width:auto;overflow:visible}.wm{display:block;width:auto;flex:none}.fld{display:block}
.mono{font:400 11px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase}
.sec{padding:120px 72px 96px}
.head{display:grid;grid-template-columns:240px 1fr auto;align-items:end;gap:24px;margin-bottom:56px;border-top:1px solid var(--carbon);padding-top:18px}
.head .no{font:400 11px var(--mono);letter-spacing:.08em;text-transform:uppercase;align-self:start}
.head h2{font:400 68px/1 var(--serif);letter-spacing:-.01em}
.head .aside{font:400 11px/1.5 var(--mono);letter-spacing:.06em;text-transform:uppercase;text-align:right;color:#6d6a65;max-width:320px}
.lbl{position:absolute;z-index:3;font:400 10.5px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase}
.cell{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center}
.lede{font:italic 400 26px/1.4 var(--serif);max-width:900px;margin:-24px 0 48px}

.cover{display:grid;grid-template-columns:840px 600px;height:940px}
.cover .fieldbox{position:relative;overflow:hidden;background:var(--indigo)}
.cover .fieldbox .fld{position:absolute;inset:0}
.cover .side{padding:56px 64px 52px;display:flex;flex-direction:column;justify-content:space-between}
.cover h1{font:400 56px/1.06 var(--serif);letter-spacing:-.015em;margin-top:44px;max-width:470px}.cover h1 i{font-weight:400}
.toc{display:grid;grid-template-columns:auto 1fr auto;gap:9px 18px;font:400 11px var(--mono);letter-spacing:.08em;text-transform:uppercase}
.toc span:nth-child(3n+1){color:#8a857d}.toc span:nth-child(3n){color:#8a857d}
.chips{display:flex;height:24px;margin-top:34px}.chips i{display:block}

.big{display:grid;grid-template-columns:860px 1fr;gap:16px}
.big .stage{border:1px solid var(--line);height:860px;display:flex;align-items:center;justify-content:center}
.an{font:400 11px var(--mono);letter-spacing:.08em;text-transform:uppercase;fill:var(--carbon)}.an-n{font:400 10px var(--mono);fill:#8a857d}
.big .say{background:var(--indigo);color:var(--raw);padding:48px 44px;display:flex;flex-direction:column;justify-content:space-between}
.big .say q{quotes:none;font:400 46px/1.08 var(--serif);letter-spacing:-.01em}
.big .say ol{list-style:none;display:grid;gap:20px}
.big .say li{display:grid;grid-template-columns:34px 1fr;font-size:14.5px;line-height:1.55;color:rgba(243,240,234,.86)}
.big .say li b{font:400 10.5px var(--mono);letter-spacing:.08em;color:var(--woad);padding-top:4px}
.why{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:16px}
.why>div{height:300px;position:relative;display:flex;align-items:center;justify-content:center}
.why .lbl{left:18px;bottom:16px;right:18px}.why .n{position:absolute;left:18px;top:16px;font:400 10.5px var(--mono)}

.vars{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.vars>div{height:360px}.vars .lbl{left:20px;bottom:18px}
.sizes{margin-top:16px;display:grid;grid-template-columns:1fr 460px;gap:16px}
.sizes>div{height:260px;border:1px solid var(--line);position:relative;display:flex;align-items:flex-end;padding:0 48px 70px;gap:44px}
.sizes .lbl{bottom:18px}.sizes .s{display:flex;flex-direction:column;align-items:center;gap:12px}.sizes .s small{font:400 9.5px var(--mono);letter-spacing:.08em;color:#8a857d}
.fav{align-items:center!important;justify-content:center;gap:20px!important;padding:0 0 26px!important;background:#E9E5DD;border:none!important;flex-wrap:wrap;align-content:center}
.app{width:84px;height:84px;border-radius:20px;display:flex;align-items:center;justify-content:center}
.tab{width:290px;height:40px;background:var(--raw);border-radius:10px 10px 0 0;display:flex;align-items:center;gap:10px;padding:0 14px;font:500 12px var(--sans)}

.lock-main{height:520px;border:1px solid var(--line)}
.locks{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:16px}
.locks>div{height:300px}.locks .lbl{left:20px;bottom:16px}
.row{display:flex;align-items:center}

.waves{display:block}
.wv-n{font:400 46px var(--serif);letter-spacing:-.01em}.wv-h{font:400 15px var(--mono);letter-spacing:.04em}
.wv-r{font:400 10.5px var(--mono);letter-spacing:.12em}.wv-m{font:400 15px var(--sans)}
.pairs{display:grid;grid-template-columns:repeat(8,1fr);gap:12px}
.pairs>div{aspect-ratio:1/1.2}.pairs .lbl{left:10px;bottom:9px;font-size:9px;letter-spacing:.06em}
.prop{display:flex;height:80px;margin-top:40px;outline:1px solid rgba(31,29,27,.14);outline-offset:-1px}
.prop>div{display:flex;align-items:flex-end;padding:0 0 9px 10px;font:400 9.5px var(--mono);letter-spacing:.06em;text-transform:uppercase}

.tp{position:relative;padding:44px 52px 48px;display:grid;grid-template-columns:380px 1fr;gap:48px;margin-bottom:16px}
.tp .aa{line-height:.8}
.tp .who{font:400 10.5px/1.6 var(--mono);letter-spacing:.08em;text-transform:uppercase;margin-top:26px}
.tp .who b{display:block;font:400 34px/1.1 var(--serif);text-transform:none;letter-spacing:0;margin-bottom:8px}
.tp .set{display:flex;flex-direction:column;gap:12px;justify-content:flex-end}
.tp .w{display:flex;gap:28px;align-items:baseline;flex-wrap:wrap;margin-bottom:10px}
.tp small{font:400 10px var(--mono);letter-spacing:.08em;text-transform:uppercase;opacity:.6;margin-right:12px}
.hier{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.hier>div{padding:48px 52px;position:relative}

.pat-main{height:620px;position:relative;overflow:hidden}
.pat-row{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:16px}
.pat-row>div{position:relative}
.pat-row .sw{height:300px;position:relative;overflow:hidden}
.pat-row .meta{display:flex;justify-content:space-between;align-items:center;margin-top:12px}
.pat-main .lbl,.pat-row .lbl{left:16px;bottom:14px;background:var(--raw);padding:5px 8px;color:var(--carbon)}
.vol{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}.vol>div{height:300px;position:relative;overflow:hidden}

.surf{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.surf>div{height:560px;position:relative;overflow:hidden}
.shadow{box-shadow:0 1px 2px rgba(31,29,27,.16),0 18px 40px rgba(31,29,27,.18)}
.site{margin-top:16px;height:620px;position:relative;overflow:hidden;background:var(--raw);border:1px solid var(--line)}
.nav{display:flex;align-items:center;justify-content:space-between;padding:26px 48px;font:500 13px var(--sans);letter-spacing:.02em;border-bottom:1px solid var(--line);background:var(--raw);position:relative;z-index:2}
.nav div{display:flex;gap:34px}
.site h4{font:400 84px/.98 var(--serif);letter-spacing:-.02em}
.btn{display:inline-flex;margin-top:34px;padding:15px 26px;background:var(--indigo);color:var(--raw);font:500 13px var(--sans);letter-spacing:.06em;border-radius:2px}
.social{margin-top:16px;display:grid;grid-template-columns:340px 1fr;gap:16px}
.social .prof{position:relative;background:#E9E5DD;padding:40px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.posts{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.posts>div{aspect-ratio:1;position:relative;overflow:hidden}

.rules{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.rules>div{height:300px;border:1px solid var(--line)}
.rules .lbl{left:16px;bottom:14px;right:16px}
.rules .x:after{content:"";position:absolute;left:16%;right:16%;top:46%;height:1.5px;background:var(--madder);transform:rotate(-24deg)}
.ok{color:var(--indigo)}.no{color:var(--madder)}
.foot{padding:40px 72px 56px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid var(--line)}
"""


def head(no, title, aside):
    return f'<div class="head"><div class="no">{no}</div><h2>{title}</h2><div class="aside">{aside}</div></div>'


H = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Taurra brand identity guide, run B: the Draft</title><meta name="viewport" content="width=1440"><style>{FONT_CSS}{CSS}</style></head><body>']

# ===== COVER =====
g, a, b = TONAL['indigo']
H.append(f'''<section class="cover"><div class="fieldbox">{field(840, 940, W.WEFTS['Morning'], 20, a, b, g)}
<div class="cell" style="position:absolute;inset:0">{mk('indigo', 390)}</div>
<div class="mono" style="position:absolute;left:44px;bottom:40px;color:var(--woad)">The Draft / primary device</div>
<div class="mono" style="position:absolute;right:44px;bottom:40px;color:var(--woad)">Warp T-16 / weft 01, Morning</div></div>
<div class="side"><div><div class="mono" style="display:flex;justify-content:space-between;color:#8a857d"><span>Brand identity guide</span><span>Run B / 28.11.2026</span></div>
<div style="margin-top:120px">{wm("clay", 96)}</div>
<h1>One warp. Every object its <i>own weft.</i></h1></div>
<div><div class="toc">{''.join(f'<span>{n:02d}</span><span>{t}</span><span>{p}</span>' for n, (t, p) in enumerate([('The Draft', 'Mark'), ('Variations', 'Finishes, sizes'), ('Logo system', 'Lockups'), ('Colour', 'Eight dyes'), ('Typography', 'Three voices'), ('Pattern', 'The wefts'), ('Surfaces', 'In use'), ('Use', 'Rules')], 1))}</div>
<div class="chips">{''.join(f'<i style="background:{C[k]};flex:{pct}"></i>' for _, k, *_, pct in WAVE)}</div></div></div></section>''')

# ===== 01 THE DRAFT =====
H.append(f'''<section class="sec">{head('01 / The mark', 'The <i>Draft</i>', 'Source: hand-weaving notation.<br>Not the name, not a product.')}
<p class="lede">Before a single thread is thrown, a weaver writes a draft: which shaft each thread rides, which shafts each pedal lifts, which pedal comes next, and the cloth that results. Taurra’s mark is that page, kept.</p>
<div class="big"><div class="stage">{anatomy()}</div>
<div class="say"><q>A square of cloth, shown with the recipe that wove it.</q>
<ol><li><b>01</b>Taurra owns one warp: sixteen ends, threaded once and never changed. It is the brand’s constant.</li>
<li><b>02</b>Every collection is a new treadling on that warp, so every object gets its own cloth, and all of them are visibly kin.</li>
<li><b>03</b>The mark shows the first eight ends woven to weft 01, Morning. It is the only cloth that carries all four parts.</li>
<li><b>04</b>It is a working draft, not a picture of one: run it on a loom and it weaves.</li></ol>
<div class="mono" style="color:var(--woad)">Notation in dots, cloth in floats. Nothing else.</div></div></div>
<div class="why">
<div style="background:#E9E5DD"><span class="n">i</span>{draft(150, C['ash'], C['ash'], C['ash'], '#E9E5DD')}<span class="lbl">Silhouette: a square held in an L of dots. No logo family has this shape.</span></div>
<div style="background:var(--indigo);color:var(--raw)"><span class="n">ii</span><div style="display:flex;gap:18px;align-items:flex-end">{''.join(f'<div>{field(64, 64, W.WEFTS[k], 8, C["raw"], col, C["indigo"])}</div>' for k, col in [('Morning', C['clay']), ('Sunday', C['woad']), ('Linen', C['ash']), ('Evening', C['madder'])])}</div><span class="lbl">One warp, four cloths. The family resemblance is structural, not stylistic.</span></div>
<div style="background:var(--madder);color:var(--raw)"><span class="n">iii</span><div class="mono" style="font-size:13px;line-height:2;text-align:left">Towels / weft 04<br>Candles / weft 07<br>Shelving / weft 09<br>Bath / weft 01</div><span class="lbl">Any category is just another weft. Nothing to redraw.</span></div>
<div style="background:var(--raw);border:1px solid var(--line)"><span class="n">iv</span><div style="font:italic 400 46px/1 var(--serif);text-align:center">made by<br>hand, <span style="font-style:normal">in rows</span></div><span class="lbl">Weaving: a craft long kept and handed down by women. Signalled without one literal cue.</span></div>
</div></section>''')

# ===== 02 VARIATIONS =====
fins = [('raw', 'Raw / primary'), ('indigo', 'Indigo / signature'), ('carbon', 'Carbon'), ('madder', 'Madder')]
H.append(f'''<section class="sec" style="padding-top:40px">{head('02 / Variations', 'Finishes and <i>sizes</i>', 'Notation is always one colour.<br>Warp and weft may differ.')}
<div class="vars">{''.join(f'<div class="cell" style="background:{C[k]};{"border:1px solid var(--line)" if k=="raw" else ""}">{mk(k, 200)}<span class="lbl" style="color:{FIN[k][0]}">{t}</span></div>' for k, t in fins)}</div>
<div class="vars" style="margin-top:16px">
<div class="cell" style="background:var(--raw);border:1px solid var(--line)">{draft(200, C['carbon'], C['carbon'], C['carbon'], C['raw'])}<span class="lbl">One colour / Carbon, for print and emboss</span></div>
<div class="cell" style="background:var(--woad)">{mk('woad', 200)}<span class="lbl">Woad</span></div>
<div class="cell" style="background:var(--weld)">{mk('weld', 200)}<span class="lbl">Weld</span></div>
<div class="cell" style="background:var(--indigo)">{draft(200, C['woad'], C['woad'], C['woad'], C['indigo'])}<span class="lbl" style="color:var(--woad)">Tonal / one colour on Indigo</span></div></div>
<div class="sizes"><div><span class="lbl" style="left:48px">Full draft above 48px / small draft 24–48px / swatch below 24px</span>
{''.join(f'<div class="s">{mk("raw", s)}<small>{s}px</small></div>' for s in (128, 88, 56))}
{''.join(f'<div class="s">{mk("raw", s, n=4)}<small>{s}px / small</small></div>' for s in (40, 28))}
{''.join(f'<div class="s">{mk("raw", s, n=4, cloth_only=True)}<small>{s}px / swatch</small></div>' for s in (20, 14))}</div>
<div class="fav"><div class="app" style="background:var(--indigo)">{mk('indigo', 56, n=4)}</div><div class="app" style="background:var(--raw);box-shadow:inset 0 0 0 1px var(--line)">{mk('raw', 56, n=4)}</div><div class="app" style="background:var(--madder)">{mk('madder', 56, n=4)}</div>
<div class="tab">{mk('indigo', 16, n=4, cloth_only=True, style='border-radius:2px')}<span>Taurra, weft 01</span></div><span class="lbl" style="left:20px">App icon / favicon</span></div></div></section>''')

# ===== 03 LOGO SYSTEM =====
def lockup(wk, ground, h, stacked=False):
    m = mk(ground, h * 1.55 if not stacked else h * 1.9)
    if stacked:
        return f'<div style="display:flex;flex-direction:column;align-items:center;gap:{h*.7:.0f}px">{m}{wm(wk, h)}</div>'
    return f'<div class="row" style="gap:{h*.9:.0f}px">{m}<div style="width:1px;align-self:stretch;background:{FIN[ground][0]};opacity:.25"></div>{wm(wk, h)}</div>'


H.append(f'''<section class="sec" style="padding-top:40px">{head('03 / Logo system', 'The wordmark <i>and</i> the Draft', 'Wordmark unchanged: Clay on light,<br>Raw on dark. The mark never touches it.')}
<div class="lock-main cell">{lockup('clay', 'raw', 72)}<span class="lbl" style="left:24px;bottom:20px">Primary lockup / mark, hairline, wordmark. Clear space = one mark-unit on every side</span><span class="lbl" style="right:24px;bottom:20px">Raw ground</span></div>
<div class="locks">
<div class="cell" style="background:var(--indigo)">{lockup('raw', 'indigo', 40)}<span class="lbl" style="color:var(--woad)">Indigo / Raw wordmark</span></div>
<div class="cell" style="background:var(--carbon)">{lockup('raw', 'carbon', 40)}<span class="lbl" style="color:var(--ash)">Carbon / Raw wordmark</span></div>
<div class="cell" style="background:var(--madder)">{lockup('raw', 'madder', 40)}<span class="lbl" style="color:var(--raw)">Madder / Raw wordmark</span></div>
<div class="cell" style="background:var(--raw);border:1px solid var(--line)">{lockup('clay', 'raw', 34, True)}<span class="lbl">Stacked / Raw</span></div>
<div class="cell" style="background:#E9E5DD">{wm('clay', 62)}<span class="lbl">Wordmark alone / most common use</span></div>
<div class="cell" style="background:var(--indigo)"><div style="display:flex;flex-direction:column;align-items:center;gap:26px">{wm('raw', 44)}{notation(W.WEFTS['Morning'], C['woad'], 7, 24)}</div><span class="lbl" style="color:var(--woad)">Wordmark + weft line / packaging edge</span></div>
</div></section>''')

# ===== 04 COLOUR =====
pairs = ['raw', 'indigo', 'carbon', 'madder', 'woad', 'ash', 'weld', 'clay']
H.append(f'''<section class="sec" style="padding-top:40px;padding-bottom:56px">{head('04 / Colour', 'Eight <i>dyes</i>', 'Undyed white, wool grey, iron black<br>and five natural dyes. No pink.')}</section>
<div class="wave-wrap">{waves()}</div>
<section class="sec" style="padding-top:56px"><div class="pairs">{''.join(f'<div class="cell" style="background:{C[k]};{"box-shadow:inset 0 0 0 1px var(--line)" if k=="raw" else ""}">{mk(k, 92)}<span class="lbl" style="color:{FIN[k][0]}">{k.title()}</span></div>' for k in pairs)}</div>
<div class="prop">{''.join(f'<div style="flex:{p};background:{C[k]};color:{C[ink]}">{name} {p}%</div>' for name, k, _, _, ink, p in WAVE)}</div>
<div class="mono" style="margin-top:14px;color:#8a857d;display:flex;justify-content:space-between"><span>Proportion across a season: grounds first, accents last</span><span>Grey/white pair = Ash + Raw / near-black = Carbon</span></div></section>''')

# ===== 05 TYPE =====
AZ, az, nums, sym = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz', '0123456789', '&amp; % ( ) , . : ; ’ “ ” — / £ $ @ # * →'
faces = [
    ('Bodoni Moda', 'var(--serif)', 'The voice', 'Owen Earl / open licence', 'Headlines, covers, pull quotes, the held italic. A high-contrast Didone with optical sizes, so it stays fine at 96px and sturdy at 14px. The fashion-editorial register is the brand’s women’s signal; it carries no literal cue.', [('Regular', '400', 'normal'), ('Italic', '400', 'italic'), ('Bold', '700', 'normal'), ('Black italic', '900', 'italic')], C['raw'], C['carbon']),
    ('Instrument Sans', 'var(--sans)', 'The hand', 'Instrument / open licence', 'Body copy, UI, navigation, buttons. A clear grotesque with a condensed width axis: wide for reading, 75% for tight labels. Calm and contemporary, never techy.', [('Regular', '400', 'normal'), ('Medium', '500', 'normal'), ('Semibold', '600', 'normal'), ('Condensed 75', '600', 'normal; font-stretch:75%')], '#E9E5DD', C['carbon']),
    ('Fragment Mono', 'var(--mono)', 'The notation', 'Wei Huang / open licence', 'Weft numbers, hex codes, batch lines, captions. The draft’s handwriting: everything Taurra measures is set in it, in capitals, tracked +8%.', [('Regular', '400', 'normal'), ('Italic', '400', 'italic')], C['indigo'], C['raw']),
]
tp = ''
for name, var, role, cred, use, weights, bg, ink in faces:
    tp += f'''<div class="tp" style="background:{bg};color:{ink}"><div><div class="aa" style="font:400 210px/.8 {var}">Aa</div><div class="who"><b>{name}</b>{role} / {cred}</div><p style="margin-top:18px;font:400 14.5px/1.6 var(--sans);max-width:330px;opacity:.86">{use}</p></div>
<div class="set"><div class="w">{''.join(f'<span style="font:{st.split(";")[0]} {w} 34px/1.1 {var};{st.split(";",1)[1] if ";" in st else ""}"><small>{lbl}</small>Rosepath</span>' for lbl, w, st in weights)}</div>
<div style="font:400 40px/1.15 {var};letter-spacing:.01em;word-break:break-all">{AZ}</div><div style="font:400 40px/1.15 {var};word-break:break-all">{az}</div>
<div style="font:400 40px/1.15 {var}">{nums} &nbsp;{sym}</div></div></div>'''
H.append(f'''<section class="sec" style="padding-top:40px">{head('05 / Typography', 'Three <i>voices</i>', 'The voice, the hand, the notation.<br>One job each, no overlaps.')}{tp}
<div class="hier"><div style="background:var(--raw);border:1px solid var(--line)"><div class="mono" style="color:#8a857d">Weft 01 / Morning / Fragment Mono 11</div>
<div style="font:400 76px/1 var(--serif);letter-spacing:-.015em;margin:24px 0 22px">The first hour, <i>kept.</i></div>
<p style="font:400 17px/1.6 var(--sans);max-width:460px">Bodoni Moda 76 over Instrument Sans 17. The headline carries one italic phrase, the held part of the sentence. Body text stays at 60 to 70 characters a line.</p>
<div class="mono" style="margin-top:30px;display:flex;gap:28px"><span>T-16</span><span>1 2 3 4 3 2 1 4</span><span>Batch 11.26</span></div></div>
<div style="background:var(--carbon);color:var(--raw)"><div class="mono" style="color:var(--ash)">Weft 03 / Evening</div>
<div style="font:400 76px/1 var(--serif);letter-spacing:-.015em;margin:24px 0 22px">Made in <i>rows,</i> like everything good.</div>
<p style="font:400 17px/1.6 var(--sans);max-width:460px;color:rgba(243,240,234,.8)">On dark grounds the voice keeps its weight; body text drops to 80% Raw. Never set Bodoni below 14px or Fragment Mono above 15px.</p>
<div class="mono" style="margin-top:30px;color:var(--madder)">1 2 3 4 3 2</div></div></div></section>''')

# ===== 06 PATTERN =====
wefts = [('Morning', '01', 'Signature. Treadled as drawn in: diamonds.', C['raw'], C['clay'], C['indigo']),
         ('Sunday', '02', 'Straight twill: the steady diagonal.', C['raw'], C['woad'], C['indigo']),
         ('Linen', '03', 'Doubled tabby: a quiet rib. The plainest.', C['raw'], C['ash'], C['carbon']),
         ('Evening', '04', 'Point twill: chevrons.', C['raw'], C['madder'], C['carbon'])]
H.append(f'''<section class="sec" style="padding-top:40px">{head('06 / Pattern', 'One warp, <i>four wefts</i>', 'Every pattern is a real cloth.<br>Same sixteen ends; only the weft changes.')}
<div class="pat-main">{field('100%', 620, W.WEFTS['Morning'], 26, C['raw'], C['clay'], C['indigo'])}<span class="lbl">Weft 01 / Morning at full volume / one surface per pack, never more</span></div>
<div class="pat-row">{''.join(f'<div><div class="sw">{field("100%", 300, W.WEFTS[k], 12, cw, cf, gp)}<span class="lbl">Weft {no} / {k}</span></div><div class="meta"><span style="font:400 13.5px/1.4 var(--sans);max-width:200px">{d}</span>{notation(W.WEFTS[k], C["carbon"], 6, 16)}</div></div>' for k, no, d, cw, cf, gp in wefts)}</div>
<div class="vol"><div>{tonal('100%', 300, 'indigo', 'Sunday', 14)}<span class="lbl" style="left:16px;bottom:14px;background:var(--raw);padding:5px 8px">Tonal volume / the default: Indigo on Indigo</span></div>
<div>{tonal('100%', 300, 'raw', 'Evening', 14)}<span class="lbl" style="left:16px;bottom:14px;background:var(--carbon);color:var(--raw);padding:5px 8px">Tonal volume / Raw on Raw, for tissue and long pages</span></div></div></section>''')

# ===== 07 SURFACES =====
label = f'''<div class="shadow" style="position:absolute;left:50%;top:50%;width:380px;height:118px;margin:-59px 0 0 -190px;transform:rotate(-4deg);background:var(--indigo);overflow:hidden">
{tonal(380, 118, 'indigo', 'Linen', 4, 'position:absolute;inset:0')}
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:space-between;padding:0 30px">{mk('indigo', 66, n=4)}{wm('raw', 34)}<div class="mono" style="color:var(--woad);font-size:9px;text-align:right">Weft 04<br>Towels</div></div>
<div style="position:absolute;left:10px;right:10px;top:7px;border-top:1px dashed rgba(243,240,234,.35)"></div><div style="position:absolute;left:10px;right:10px;bottom:7px;border-top:1px dashed rgba(243,240,234,.35)"></div></div>'''
tissue = f'''<div class="shadow" style="position:absolute;left:-60px;top:60px;width:560px;height:620px;transform:rotate(-8deg)">{field(560, 620, W.WEFTS['Morning'], 16, '#E6E0D6', C['woad'], C['raw'])}</div>
<div class="shadow" style="position:absolute;right:90px;top:180px;width:190px;height:190px;border-radius:50%;background:var(--madder);display:flex;align-items:center;justify-content:center">{mk('madder', 96, n=4)}</div>'''
box = f'''<div class="shadow" style="position:absolute;left:90px;top:70px;width:480px;height:420px;background:var(--indigo)">
<div style="position:absolute;left:0;right:0;top:250px;height:84px">{field('100%', 84, W.WEFTS['Evening'], 12, C['raw'], C['clay'], C['indigo'])}</div>
<div style="position:absolute;left:44px;top:56px">{wm('raw', 46)}</div><div class="mono" style="position:absolute;left:44px;top:130px;color:var(--woad)">Weft 03 / Evening</div>
<div style="position:absolute;right:40px;top:44px">{mk('indigo', 72)}</div><div class="mono" style="position:absolute;left:44px;bottom:30px;color:var(--woad);font-size:9.5px">Box lid / 1 2 3 4 3 2 / batch 11.26</div></div>'''
card = f'''<div class="shadow" style="position:absolute;left:120px;top:70px;width:400px;height:420px;background:var(--raw);padding:40px 40px 34px;display:flex;flex-direction:column;justify-content:space-between">
<div style="display:flex;justify-content:space-between;align-items:flex-start">{mk('raw', 70)}<div class="mono" style="color:#8a857d;text-align:right">No. 0418<br>Weft 01</div></div>
<div style="font:400 36px/1.12 var(--serif)">Thank you for choosing something made to be <i>kept.</i></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end">{wm('clay', 26)}{notation(W.WEFTS['Morning'], C['ash'], 5, 16)}</div></div>'''
H.append(f'''<section class="sec" style="padding-top:40px">{head('07 / Surfaces', 'The Draft <i>in use</i>', 'Six non-product surfaces.<br>No photography required.')}
<div class="surf"><div style="background:#E2DCD1">{tonal('100%', 560, 'raw', 'Linen', 7, 'position:absolute;inset:0')}{label}<span class="lbl" style="left:20px;bottom:18px">01 / Woven label, sewn in</span></div>
<div style="background:var(--clay)">{tissue}<span class="lbl" style="left:20px;bottom:18px;color:var(--raw);background:var(--clay);padding:4px 7px">02 / Tissue wrap + seal</span></div>
<div style="background:#D8D3CA">{box}<span class="lbl" style="left:20px;bottom:18px">03 / Box lid, top down</span></div>
<div style="background:var(--woad)">{card}<span class="lbl" style="left:20px;bottom:18px;color:var(--indigo)">04 / Note card</span></div></div>
<div class="site"><div class="nav">{wm('clay', 26)}<div><span>Collections</span><span>The wefts</span><span>Journal</span><span>About</span></div><span>Bag (0)</span></div>
<div style="position:absolute;left:48px;top:150px;width:620px"><div class="mono" style="color:#8a857d">Weft 03 / Evening collection</div><h4 style="margin-top:22px">Evenings, <i>woven in.</i></h4>
<p style="margin-top:26px;width:420px;font-size:17px;line-height:1.55;color:rgba(31,29,27,.82)">The same warp as everything we make, treadled for the end of the day. Quiet pieces for the last hour.</p><span class="btn">Explore the collection</span></div>
<div style="position:absolute;right:0;top:79px;bottom:0;width:560px">{field(560, 541, W.WEFTS['Evening'], 22, C['raw'], C['madder'], C['carbon'])}</div>
<span class="lbl" style="left:20px;bottom:18px">05 / Web header</span></div>
<div class="social"><div class="prof"><div style="width:150px;height:150px;border-radius:50%;background:var(--indigo);display:flex;align-items:center;justify-content:center;margin-bottom:22px">{mk('indigo', 84, n=4)}</div>
<div style="font:600 15px var(--sans)">taurra</div><div class="mono" style="margin-top:8px;color:#8a857d">One warp, every object its own weft</div><span class="lbl" style="left:20px;top:18px">06 / Social</span></div>
<div class="posts"><div>{field('100%', '100%', W.WEFTS['Sunday'], 18, C['raw'], C['woad'], C['indigo'], 'position:absolute;inset:0')}<span class="lbl" style="left:14px;bottom:12px;background:var(--raw);padding:4px 7px">Weft 02 / Sunday</span></div>
<div style="background:var(--madder);color:var(--raw);display:flex;flex-direction:column;justify-content:space-between;padding:30px"><div class="mono" style="color:var(--weld)">Field note</div><div style="font:400 34px/1.1 var(--serif)">Every cloth starts as a <i>page of dots.</i></div></div>
<div style="background:var(--raw);display:flex;flex-direction:column">{''.join(f'<i style="flex:1;background:{C[k]}"></i>' for k in ('indigo', 'woad', 'clay', 'weld', 'madder'))}<span class="lbl" style="left:14px;bottom:12px;background:var(--raw);padding:4px 7px">This season’s dyes</span></div></div></div></section>''')

# ===== 08 USE =====
bad_rot = mk('raw', 120).replace('style="height:120px;"', 'style="height:120px;transform:rotate(90deg)"')
rules = [
    ('ok', f'{mk("raw", 130)}', 'Do / keep the threading. Only the weft ever changes'),
    ('ok', f'<div class="row" style="gap:16px">{"".join(field(60, 60, W.WEFTS[k], 7.5, C["raw"], c, C["indigo"]) for k, c in [("Morning", C["clay"]), ("Evening", C["madder"])])}</div>', 'Do / give each new collection its own treadling'),
    ('ok', f'<div style="display:flex;flex-direction:column;gap:14px;align-items:center">{wm("clay", 34)}<div style="background:var(--indigo);padding:12px 18px">{wm("raw", 34)}</div></div>', 'Do / Clay wordmark on light, Raw on dark'),
    ('ok', f'{draft(130, C["indigo"], C["indigo"], C["indigo"], C["raw"])}', 'Do / one colour for the notation, always dots'),
    ('x', bad_rot, 'Don’t / rotate or mirror. A draft reads one way'),
    ('x', f'{wm("carbon", 40)}', 'Don’t / recolour the wordmark'),
    ('x', f'<div style="width:220px;height:130px;position:relative">{field(220, 130, W.WEFTS["Morning"], 10, C["raw"], C["clay"], C["indigo"])}<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:400 14px/1.3 var(--sans);color:var(--carbon);padding:20px">Body copy set straight on a full-volume weave</div></div>', 'Don’t / set text on full-volume cloth'),
    ('x', '<div class="row" style="gap:6px">' + ''.join(f'<i style="display:block;width:40px;height:110px;background:{c}"></i>' for c in ('#E8B4C0', '#D98FA4', '#B98B6F')) + '</div>','Don’t / add pink, or any literal cue'),
]
H.append(f'''<section class="sec" style="padding-top:40px">{head('08 / Use', 'Four <i>do’s,</i> four don’ts', 'The system holds if the warp holds.')}
<div class="rules">{''.join(f'<div class="cell {"x" if k=="x" else ""}">{body}<span class="lbl {"no" if k=="x" else "ok"}">{t}</span></div>' for k, body, t in rules)}</div></section>
<div class="foot">{wm('clay', 30)}<div class="mono" style="color:#8a857d;text-align:right">Taurra brand identity / run B, the Draft / 28.11.2026<br>Warp T-16: 1 2 3 4 3 2 1 4 1 4 3 2 3 4 1 2</div></div></body></html>''')

html = ''.join(H)
import re
assert '!' not in re.sub(r'<!doctype[^>]*>|<style>.*?</style>|base64,[A-Za-z0-9+/=]+', '', html, flags=re.S), 'exclamation mark in copy'
assert not any(k in html for k in ('src="http', 'href="http', 'url(http', '@import')), 'external reference'
open(OUT, 'w').write(html)
print('wrote', OUT, f'{len(html)/1e6:.2f} MB')
