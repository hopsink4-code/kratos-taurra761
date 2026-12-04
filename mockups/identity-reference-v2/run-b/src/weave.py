"""Weaving-draft engine for Run B ("The Draft").

A draft has four parts: threading (which shaft each warp end is on), tie-up
(which shafts each treadle lifts), treadling (which treadle each pick uses),
and the drawdown (the cloth they produce). drawdown() computes the cloth
exactly; cloth_svg() renders it as thread floats, not pixels.
"""

# The Taurra warp: 16 ends on 4 shafts. Fixed forever; only the weft changes.
# A rosepath-like point with one broken turn (ends 9-12), so it is not a stock draft.
WARP = [1, 2, 3, 4, 3, 2, 1, 4, 1, 4, 3, 2, 3, 4, 1, 2]

# Standard 2/2 twill tie-up on four treadles, plus two tabby treadles.
TIEUP = {1: {1, 2}, 2: {2, 3}, 3: {3, 4}, 4: {4, 1}, 5: {1, 3}, 6: {2, 4}}

# Each collection is a treadling on the one warp ("one warp, every object its own weft").
WEFTS = {
    'Morning': [1, 2, 3, 4, 3, 2, 1, 4, 1, 4, 3, 2, 3, 4, 1, 2],   # treadled as drawn in: the signature cloth
    'Sunday':  [1, 2, 3, 4, 1, 2, 3, 4],                            # straight: diagonal rhythm
    'Linen':   [5, 5, 6, 6],                                        # doubled tabby: a quiet rep rib, the plainest
    'Evening': [1, 2, 3, 4, 3, 2],                                  # point: chevrons
}


def drawdown(warp, tieup, treadling):
    """cloth[i][j] is True when warp end j is lifted on pick i (warp shows)."""
    return [[warp[j] in tieup[t] for j in range(len(warp))] for t in treadling]


def _runs(cells):
    """(start, length) for each run of True values in a list."""
    out, i, n = [], 0, len(cells)
    while i < n:
        if cells[i]:
            k = i
            while k < n and cells[k]:
                k += 1
            out.append((i, k - i))
            i = k
        else:
            i += 1
    return out


def cloth_svg(cloth, c, warp_col, weft_col, gap_col, gap=0.16, tile=False, x0=0, y0=0):
    """SVG fragment for the cloth. c = cell px. tile=True wraps floats across the
    edges so the fragment can sit inside a seamless <pattern>."""
    rows, cols = len(cloth), len(cloth[0])
    g = c * gap
    if tile:  # 3x3 extended grid, keep floats touching the centre tile
        big = [[cloth[i % rows][j % cols] for j in range(cols * 3)] for i in range(rows * 3)]
        ox, oy = -cols * c, -rows * c
    else:
        big, ox, oy = cloth, 0, 0
    R, C = len(big), len(big[0])
    W, H = cols * c, rows * c
    parts = [f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="{gap_col}"/>']
    r = (c - g) / 2
    for j in range(C):  # warp floats, vertical
        for s, n in _runs([big[i][j] for i in range(R)]):
            x, y, h = ox + j * c + g / 2, oy + s * c + g / 2, n * c - g
            if x + c < 0 or x > W or y + h < 0 or y > H:
                continue
            parts.append(f'<rect x="{x0 + x:.2f}" y="{y0 + y:.2f}" width="{c - g:.2f}" height="{h:.2f}" rx="{r:.2f}" fill="{warp_col}"/>')
    for i in range(R):  # weft floats, horizontal
        for s, n in _runs([not v for v in big[i]]):
            x, y, w = ox + s * c + g / 2, oy + i * c + g / 2, n * c - g
            if y + c < 0 or y > H or x + w < 0 or x > W:
                continue
            parts.append(f'<rect x="{x0 + x:.2f}" y="{y0 + y:.2f}" width="{w:.2f}" height="{c - g:.2f}" rx="{r:.2f}" fill="{weft_col}"/>')
    return ''.join(parts)


if __name__ == '__main__':  # self-check
    plain = drawdown([1, 2, 3, 4], TIEUP, [5, 6])
    assert plain == [[True, False, True, False], [False, True, False, True]], plain
    tw = drawdown([1, 2, 3, 4], TIEUP, [1, 2, 3, 4])
    assert [sum(r) for r in tw] == [2, 2, 2, 2]  # 2/2 twill: half up every pick
    assert tw[0] == [True, True, False, False] and tw[1] == [False, True, True, False]
    assert _runs([True, True, False, True]) == [(0, 2), (3, 1)]
    print('weave ok')
