"""Fails if a built font kerns two letters so close that they nearly touch.

    python3 families/hypher-display/proof/check_kerning.py [font.ttf ...]

Without arguments, checks Hypher Display's Light, Regular and Bold. It reads
the built files, not the build's own numbers: for every kerned pair, the
shortest distance between the two outlines must be about a quarter of a stem,
as in Ko at Bold, the tightest pair set on purpose.
"""

import sys
from pathlib import Path

import numpy as np
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
STATIC = HERE.parent / "fonts" / "static"
SPACING = 12  # font units between sampled points along an outline
MIN_GAP = 0.23  # of a stem: a quarter, less rounding


def points(font, name):
    glyphs = font.getGlyphSet()
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    out, cur = [], None
    for op, args in pen.value:
        if op == "moveTo":
            cur = first = np.array(args[0], float)
        elif op == "qCurveTo":
            pts = [np.array(q, float) for q in args]
            for i, ctrl in enumerate(pts[:-1]):
                end = pts[-1] if i == len(pts) - 2 else (ctrl + pts[i + 1]) / 2
                t = np.linspace(0, 1, max(2, int(np.linalg.norm(end - cur) / SPACING) + 2))[:, None]
                out.append((1 - t) ** 2 * cur + 2 * (1 - t) * t * ctrl + t * t * end)
                cur = end
        else:
            end = first if op == "closePath" else np.array(args[0], float)
            t = np.linspace(0, 1, max(2, int(np.linalg.norm(end - cur) / SPACING) + 1))[:, None]
            out.append(cur * (1 - t) + end * t)
            cur = end
    return np.concatenate(out)


def kerning(font):
    gpos = font["GPOS"].table
    wanted = {i for f in gpos.FeatureList.FeatureRecord if f.FeatureTag == "kern" for i in f.Feature.LookupListIndex}
    pairs = {}
    for i in wanted:
        for sub in gpos.LookupList.Lookup[i].SubTable:
            sub = getattr(sub, "ExtSubTable", sub)
            assert sub.Format == 1, "class kerning: teach this check to read it"
            for left, records in zip(sub.Coverage.glyphs, sub.PairSet):
                for r in records.PairValueRecord:
                    pairs.setdefault((left, r.SecondGlyph), r.Value1.XAdvance)
    return pairs


def check(path):
    font = TTFont(path)
    ink, tight = {}, []
    stem = np.ptp(points(font, "l")[:, 0])
    pairs = kerning(font)
    for (l, r), k in pairs.items():
        for name in (l, r):
            if name not in ink:
                ink[name] = points(font, name)
        a, b = ink[l], ink[r] + [font["hmtx"][l][0] + k, 0]
        if b[:, 0].min() - a[:, 0].max() > stem:
            continue
        gap = np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1).min())
        if gap < MIN_GAP * stem:
            tight.append((gap, l, r, k))
    for gap, l, r, k in sorted(tight):
        print(f"{Path(path).name}: {l} {r} ({k}): {gap:.0f} units apart, under {MIN_GAP * stem:.0f}")
    print(f"{Path(path).name}: {len(tight)} tight pairs of {len(pairs)}")
    return len(tight)


if __name__ == "__main__":
    fonts = sys.argv[1:] or [STATIC / f"HypherDisplay-{w}.ttf" for w in ("Light", "Regular", "Bold")]
    sys.exit(1 if sum([check(f) for f in fonts]) else 0)
