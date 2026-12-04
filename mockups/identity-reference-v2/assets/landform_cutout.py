"""Single-colour transparent cutouts of the approved landform art (sibling of tape_recolor.py).
Same luminance t as the tape fix (0 = darkest ink, 1 = paper), but paper -> alpha 0 instead of a bg colour:
out = white RGB, alpha = 1 - t. Used as <mask mask-type="alpha"> so the page's own fill/currentColor paints it.
Inputs: the two SVG sources rasterized in Chrome at native 2688x1536 (no c2pa metadata), and the cone PNG as-is.
Remaining-landforms pass adds 4 ideogram_vector sources (caprock, staircase, treeline, iceberg), each the original
black-and-white SVG rasterized in Chrome at 2x (4096x2304), levelled on their own ink/paper hex.
Dune pass adds the Oat dune (oat-dune-raw.svg, same Chrome 2x method): full-height crop, bottom-anchored on the ground line.
Usage: python3 landform_cutout.py <scarp_2688.png> <downs_2688.png> <cone.png> <caprock_4096.png> <staircase_4096.png>
       <treeline_4096.png> <iceberg_4096.png> <dune_4096.png> <outdir>   ('-' for a source skips its shapes)"""
import sys
from pathlib import Path
from PIL import Image
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from tape_recolor import LO, HI, HEX, lum  # SVG ink/paper luminance levels

# shape: (source index, crop box in source px, old <path> aspect W/100, output heights in px)
# Crops are bottom-anchored on the art's ground line and match each old shape's aspect, so viewBoxes stay valid.
# Heights: 3x the largest on-page use, plus small variants so tiny marks are Lanczos-downsampled here, not by the browser.
SHAPES = {
    'scarp': (0, (628, 505, 1948, 985), 2.75, (150,)),
    'downs': (1, (325, 543, 2363, 1193), 3.1355, (184, 80, 24)),
    'cone': (2, (227, 180, 1137, 615), 2.0909, (330,)),
    'caprock': (3, (1430, 880, 3258, 1520), 2.8571, (330, 150, 96)),  # central mesa + talus, ground at the talus foot
    'staircase': (4, (320, 680, 2150, 1584), 2.0233, (330, 174)),     # ascending steps to the peak block
    'treeline': (5, (0, 696, 4096, 1812), 3.6686, (150, 96)),          # full width to the ground line; 3 tallest tips clip
    'iceberg': (6, (580, 492, 1808, 1652), 1.06, (204,)),              # main berg, tip to submerged keel
    'dune': (7, (300, 736, 3771, 1556), 4.2326, (330, 150, 96)),       # 3.5 crests, tallest tip to ground; crest-band crop floated
}
# per-source (ink, paper) luminance; None = percentile levelling (raster cone)
LEVELS = [(LO, HI), (LO, HI), None] + [(lum(HEX(i)), lum(HEX(p))) for i, p in
          (('#000000', '#feffff'), ('#000000', '#ffffff'), ('#010102', '#feffff'), ('#000000', '#ffffff'), ('#040407', '#feffff'))]

def alpha(img, levels):
    y = np.asarray(img.convert('RGB'), dtype=np.float64) @ [0.2126, 0.7152, 0.0722]
    lo, hi = levels or (np.percentile(y, 1), np.percentile(y, 99))
    return 1 - np.clip((y - lo) / (hi - lo), 0, 1)

def cutout(src, box, ratio, h, levels):
    a = alpha(Image.open(src), levels)
    # downsample in linear coverage space (alpha), Lanczos, from the full-res crop straight to target size
    m = Image.fromarray((a * 255).round().astype(np.uint8))
    m = m.resize((round(h * ratio), h), Image.LANCZOS, box=box)
    out = Image.new('RGBA', m.size, (255, 255, 255, 0)); out.putalpha(m)
    return out

if __name__ == '__main__':
    srcs, outdir = sys.argv[1:9], Path(sys.argv[9])
    for name, (i, box, ratio, hs) in SHAPES.items():
        if srcs[i] == '-': continue
        assert abs((box[2] - box[0]) / (box[3] - box[1]) - ratio) < 0.01, name  # crop keeps old aspect
        for h in hs:
            im = cutout(srcs[i], box, ratio, h, LEVELS[i])
            a = np.asarray(im)[..., 3]
            assert a.max() == 255 and a.min() == 0, name  # full ink and full paper both present
            im.save(outdir / f'lull-{name}-alpha-{h}.png', optimize=True)
            print(name, h, im.size)
