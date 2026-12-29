"""Keeps kerned letters from touching.

Kerning is one value for every weight, and accented letters take their base
letter's, so a pair can touch where the plain one does not (the T's bar and the
õ's tilde, at Bold). loosen() opens such a pair just enough, and never past no
kerning at all. Plain pairs are the design and stay as they are.
"""

import numpy as np

SPACING = 12  # font units between sampled points along an outline
MIN_GAP = 0.5  # of a stem


def outline_points(contours):
    out = []
    for c in contours:
        cur = np.array(c[0], float)
        for seg in [*c[1:], ("l", tuple(c[0]))]:
            pts = [cur, *(np.array(q, float) for q in seg[1:])]
            reach = sum(np.linalg.norm(b - a) for a, b in zip(pts, pts[1:]))
            t = np.linspace(0, 1, max(2, int(reach / SPACING) + 1))[:, None]
            if len(pts) == 2:
                out.append(pts[0] * (1 - t) + pts[1] * t)
            else:
                a, b, d, e = pts
                out.append((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * d + t ** 3 * e)
            cur = pts[-1]
    return np.concatenate(out)


def gap(a, b, near):
    """Shortest distance between two sets of points, or `near` if none are that close."""
    a = a[a[:, 0] > b[:, 0].min() - near]
    b = b[b[:, 0] < a[:, 0].max() + near] if len(a) else b
    if not len(a) or not len(b):
        return near
    return min(near, float(np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1).min())))


def loosen(pairs, like, glyphs, masters):
    """The pairs, each opened until its letters are MIN_GAP stems apart at every master,
    or as far apart as the letters it kerns like, if those sit closer by design.

    pairs: (left, right) -> kerning; like: (left, right) -> the plain pair it follows;
    glyphs: name -> (char, fn(params)); masters: list of params.
    """
    out = dict(pairs)
    for p in masters:
        near = MIN_GAP * p.V
        drawn, plain = {}, {}

        def apart(l, r, k):
            for name in (l, r):
                if name not in drawn:
                    contours, ink, sides = glyphs[name][1](p)
                    drawn[name] = (outline_points(contours), ink, sides)
            (a, ink, (_, rsb)), (b, _, (lsb, _)) = drawn[l], drawn[r]
            return gap(a, b + [ink + rsb + k + lsb, 0], near)

        for (l, r), k in out.items():
            base = like[(l, r)]
            if base == (l, r):
                continue
            if base not in plain:
                plain[base] = apart(*base, pairs[base])
            while k < 0 and (short := plain[base] - apart(l, r, k)) > 0.5:
                k = min(0, k + max(1, int(short)))  # moving by the shortfall never overshoots
            out[(l, r)] = k
    return {pair: k for pair, k in out.items() if k}
