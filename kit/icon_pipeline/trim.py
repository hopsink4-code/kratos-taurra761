"""Icon cutout + QC (taurra-icons-matte crop procedure, v2).
usage: trim.py <raw.png> <out.png>   -> RGBA trimmed icon, <out>.preview.png on the sand band, QC JSON on stdout
       trim.py --qc <rgba.png>        -> QC JSON only, for an already-cut icon
       trim.py --selftest
Exit 2 = hard fail (cut at the edge / empty). Everything else is advisory for the vision pass.
"""
import sys, json
sys.path.append("/Users/nadilperera/Library/Python/3.9/lib/python/site-packages")  # python3 -I drops user site; PIL/scipy live there
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

T0, T1 = 12, 28          # per-channel distance from background: <=T0 transparent, >=T1 opaque (skill tolerance ~28)
PALETTE = {"ink": (0x1F, 0x14, 0x10), "sandstone": (0xEA, 0xD9, 0xC4), "rose": (0xD9, 0x7B, 0x5A),
           "terracotta": (0xC8, 0x68, 0x48), "clay": (0x9E, 0x7B, 0x6E), "blush": (0xF2, 0xBF, 0xA6),
           "cream": (0xFB, 0xF1, 0xE5)}
SAND_BAND = (0xF5, 0xE6, 0xD8)  # the PDP band these icons sit on


def cut(rgb):
    """rgb HxWx3 -> (rgba trimmed, facts). Global background mask, not flood fill (skill step 3)."""
    im = rgb.astype(float)
    H, W, _ = im.shape
    border = np.concatenate([im[:6].reshape(-1, 3), im[-6:].reshape(-1, 3), im[:, :6].reshape(-1, 3), im[:, -6:].reshape(-1, 3)])
    bg = np.median(border, axis=0)  # measured: the model never lands exactly on #FBF1E5
    d = np.abs(im - bg).max(axis=2)
    alpha = np.clip((d - T0) / (T1 - T0), 0, 1)
    # Enclosed background-coloured areas: ringed by ink outline = a real hole (stays see-through);
    # ringed by fill = a cream highlight drawn inside a shape (must stay opaque).
    holes, hn = ndi.label(alpha < 0.5)
    outside = set(np.unique(np.concatenate([holes[0], holes[-1], holes[:, 0], holes[:, -1]])))
    dark = im.mean(axis=2) < 90
    for i, sl in enumerate(ndi.find_objects(holes), 1):
        if i in outside:
            continue
        sl = tuple(slice(max(s.start - 6, 0), s.stop + 6) for s in sl)
        m = holes[sl] == i
        if m.sum() < 20:
            continue
        grown = ndi.binary_dilation(m, iterations=2)
        ring = ndi.binary_dilation(m, iterations=5) & ~grown
        if dark[sl][ring].mean() < 0.5:
            alpha[sl][grown] = 1
    lab, n = ndi.label(alpha > 0.5)
    if n == 0:
        return None, {"fail": "empty image"}
    areas = ndi.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = np.isin(lab, 1 + np.flatnonzero(areas >= 0.0003 * H * W))  # drop specks
    alpha *= ndi.binary_dilation(keep, iterations=3)
    ys, xs = np.nonzero(alpha > 0)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    facts = {"bg_measured": "#%02X%02X%02X" % tuple(int(v) for v in bg),
             "parts": int((areas >= 0.0003 * H * W).sum()),
             "canvas_fill": round(max(y1 - y0, x1 - x0) / max(H, W), 3),
             "cut_at_edge": bool(min(y0, x0) <= 3 or y1 >= H - 4 or x1 >= W - 4)}
    a = alpha[..., None]
    col = np.where(a > 0, (im - (1 - a) * bg) / np.maximum(a, 1e-6), 0).clip(0, 255)  # remove cream fringe from soft edges
    rgba = np.dstack([col, alpha * 255]).round().astype(np.uint8)[y0:y1 + 1, x0:x1 + 1]
    return rgba, facts


def qc(rgba):
    """Numbers the director compares across a set: outline weight, colour shares, off-family hues."""
    a = rgba[..., 3] > 128
    c = rgba[..., :3].astype(float)
    h, w = a.shape
    names = list(PALETTE)
    dist = np.stack([np.sqrt(((c - np.array(PALETTE[k])) ** 2).sum(-1)) for k in names], -1)
    near = dist.argmin(-1)
    ink = a & (near == 0) & (dist[..., 0] < 70)
    edge = ink & ~ndi.binary_erosion(ink)
    stroke = 2 * ink.sum() / max(edge.sum(), 1)  # long thin stroke: area = w*L, boundary = 2L
    mx, mn = c.max(-1), c.min(-1)
    sat = (mx - mn) / np.maximum(mx, 1)
    hue = np.degrees(np.arctan2(np.sqrt(3) * (c[..., 1] - c[..., 2]), 2 * c[..., 0] - c[..., 1] - c[..., 2])) % 360
    off_hue = a & ~ink & (sat > 0.25) & (hue > 50) & (hue < 345)  # anything not red-orange is off-family
    inside = ndi.binary_fill_holes(a)
    n = max(a.sum(), 1)
    return {"size": [int(w), int(h)],
            "stroke_px": round(float(stroke), 1),
            "stroke_rel": round(float(stroke) / max(w, h), 4),
            "shares": {k: round(float((a & (near == i)).sum()) / n, 3) for i, k in enumerate(names)},
            "off_palette": round(float((a & (dist.min(-1) > 55)).sum()) / n, 3),
            "off_hue": round(float(off_hue.sum()) / n, 4),
            "see_through_inside": round(float((inside & ~a).sum()) / max(inside.sum(), 1), 3)}


def selftest():
    from PIL import ImageDraw
    def img(box):
        im = Image.new("RGB", (400, 400), PALETTE["cream"])
        ImageDraw.Draw(im).ellipse(box, fill=PALETTE["sandstone"], outline=PALETTE["ink"], width=12)
        return np.asarray(im)
    rgba, f = cut(img((100, 100, 300, 300)))
    q = qc(rgba)
    assert not f["cut_at_edge"] and f["parts"] == 1 and abs(rgba.shape[0] - 201) <= 2, f
    assert 9 <= q["stroke_px"] <= 15 and q["off_hue"] == 0 and q["shares"]["sandstone"] > 0.6, q
    assert cut(img((-40, 100, 160, 300)))[1]["cut_at_edge"]
    im = Image.fromarray(img((100, 100, 300, 300))); dr = ImageDraw.Draw(im)
    dr.ellipse((150, 150, 190, 180), fill=PALETTE["cream"])                                  # highlight: no outline
    assert qc(cut(np.asarray(im))[0])["see_through_inside"] == 0
    dr.ellipse((200, 200, 260, 260), fill=PALETTE["cream"], outline=PALETTE["ink"], width=10)  # hole: outlined
    assert qc(cut(np.asarray(im))[0])["see_through_inside"] > 0.01
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        selftest()
    elif sys.argv[1] == "--qc":
        print(json.dumps(qc(np.asarray(Image.open(sys.argv[2]).convert("RGBA")))))
    else:
        rgba, facts = cut(np.asarray(Image.open(sys.argv[1]).convert("RGB")))
        if rgba is None or facts["cut_at_edge"]:
            print(json.dumps(facts)); sys.exit(2)
        Image.fromarray(rgba).save(sys.argv[2])
        icon = Image.fromarray(rgba); icon.thumbnail((400, 400), Image.LANCZOS)
        prev = Image.new("RGB", (512, 512), SAND_BAND)
        prev.paste(icon, ((512 - icon.width) // 2, (512 - icon.height) // 2), icon)
        prev.save(sys.argv[2] + ".preview.png")
        print(json.dumps({**facts, **qc(rgba)}))
