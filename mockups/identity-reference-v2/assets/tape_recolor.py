"""Recolor approved tape art to each strip's brand pair. Luminance t (0=darkest ink, 1=paper) -> lerp(label, bg, t)."""
import re, sys
from PIL import Image
import numpy as np

HEX = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
CARBON, CHALK, PUMICE, CLAY, OAT, UMBER, SAGE, BAY = map(HEX, ('#1E1C1A', '#F9F7F2', '#9D988F', '#B98B6F', '#E8E0D4', '#6A5446', '#A8B09D', '#4E5A4B'))
PAIRS = {'carbon': (CLAY, CARBON), 'chalk': (CARBON, CHALK), 'pumice': (CHALK, PUMICE), 'oat': (UMBER, OAT),
         'clay': (CARBON, CLAY), 'umber': (CLAY, UMBER), 'sage': (BAY, SAGE), 'bay': (OAT, BAY)}  # (label/ink, strip bg)
lum = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
LO, HI = lum((30, 28, 26)), lum((249, 247, 242))  # darkest ink / paper tone in the SVG sources
lerp = lambda a, b, t: tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

def svg(name, src, dst, lo=LO, hi=HI):
    """lo/hi = luminance of the source's darkest ink and its paper (Oat's ideogram source uses hex fills, ink #040407, paper #feffff)."""
    ink, bg = PAIRS[name]; seen = {}
    def sub(m):
        c = HEX(m.group(3)) if m.group(3) else tuple(map(int, m.group(2).split(',')))
        t = min(1, max(0, (lum(c) - lo) / (hi - lo)))
        seen[c] = lerp(ink, bg, t)
        return '%s="rgb(%d,%d,%d)"' % ((m.group(1),) + seen[c])
    # stop-color too: the Clay/Umber/Sage/Bay ideogram sources carry a few gradients (Oat/Carbon/Chalk had none)
    out = re.sub(r'(fill|stop-color)="(?:rgb\((\d+,\d+,\d+)\)|(#[0-9a-fA-F]{6}))"', sub, open(src).read())
    out = re.sub(r'<metadata>.*?</metadata>', '', out, flags=re.S)  # drop 100KB+ c2pa blob from the derived file
    open(dst, 'w').write(out)
    return seen

def png(name, src, dst, box, size):
    ink, bg = PAIRS[name]
    g = np.asarray(Image.open(src).convert('RGB').resize(size, Image.LANCZOS, box=box), dtype=np.float64)
    y = g @ [0.2126, 0.7152, 0.0722]
    lo, hi = np.percentile(y, 1), np.percentile(y, 99)  # robust ink/paper levels for the raster
    t = np.clip((y - lo) / (hi - lo), 0, 1)[..., None]
    out = np.array(ink) + (np.array(bg) - np.array(ink)) * t
    Image.fromarray(out.round().astype(np.uint8)).save(dst, optimize=True)
    return lo, hi

def band(src_w, src_h, out_w, out_h, ratio):
    """Crop box matching preserveAspectRatio='xMidYMid slice' for a strip of aspect `ratio` (w/h)."""
    h = src_w / ratio
    return (0, (src_h - h) / 2, src_w, (src_h + h) / 2)

if __name__ == '__main__':
    # self-check: endpoints map exactly onto the brand pair
    assert lerp(CLAY, CARBON, 0) == CLAY and lerp(CLAY, CARBON, 1) == CARBON
    assert abs((lum((249, 247, 242)) - LO) / (HI - LO) - 1) < 1e-9
    assert lerp(UMBER, OAT, 0) == UMBER and lerp(UMBER, OAT, 1) == OAT
    for k in ('clay', 'umber', 'sage', 'bay'):
        ink, bg = PAIRS[k]; assert lerp(ink, bg, 0) == ink and lerp(ink, bg, 1) == bg, k
    assert re.sub(r'(fill|stop-color)="(?:rgb\((\d+,\d+,\d+)\)|(#[0-9a-fA-F]{6}))"', lambda m: m.group(1), 'stop-color="#ffffff"') == 'stop-color'
    print('ok')
