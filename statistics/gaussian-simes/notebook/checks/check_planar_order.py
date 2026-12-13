"""Finite floating-point cross-check of the arc inequality in 180 and 181.
Intersect the literal boundary lines with the circle. No use of the angular
upper bounds in those notes. This is a diagnostic, not a proof.
"""
from math import asin, atan, cos, fsum, pi, sin, sqrt
from fractions import Fraction as F
from collections import Counter


def slopes(values):
    assert sum(abs(F(v)) for v in values) <= 1
    return [sqrt(1 - float(s)**2) / float(s) for s in values]


def intersections(h, level, beta):
    # Solve sin(theta)-h*cos(theta) = level.
    shift = atan(h)
    p = level / sqrt(1+h*h)
    if abs(p) > 1:
        return []
    t = asin(p)
    return [x for x in (shift+t, shift+pi-t, shift-pi-t) if -beta < x < beta]


def circle(hs, beta):
    v, b = cos(beta), sin(beta)
    centers = [v*h for h in hs]
    cuts = sorted(set([f*b for f in (-2., -1.1, -1., -.99, -.75, -.5, -.3, -.1,
                                       0., .1, .3, .5, .75, .99, 1., 1.1, 2.)]
                      + [a for a in centers if abs(a) < b]))
    points = [-beta, beta]
    for cut in cuts:
        if abs(cut) < b:
            points.append(asin(cut))
        for h, a in zip(hs, centers):
            for sign in (-1, 1):
                points.extend(intersections(h, sign*(cut-a), beta))
    points = sorted(set(points))
    cells = []
    for start, stop in zip(points, points[1:]):
        theta = (start+stop)/2
        x, y = cos(theta), sin(theta)
        radii = [abs(y-h*x) for h in hs]
        lo = max(a-d for a, d in zip(centers, radii))
        hi = min(a+d for a, d in zip(centers, radii))
        if lo > hi + 1e-12:
            raise ArithmeticError("empty preimage")
        cells.append((stop-start, y, lo, hi))
    for k, l in enumerate(cuts):
        for r in cuts[k+1:]:
            if r<=-b or l>=b:
                continue
            observed = fsum(w for w,y,lo,hi in cells if lo>l and hi<r)
            target = fsum(w for w,y,lo,hi in cells if l<y<r)
            excess = observed-target
            if excess > 1e-11:
                raise ArithmeticError((hs, beta, l, r, excess))
            n = sum(l<a<r for a in centers)
            yield ('clipped' if l < -b or r > b else 'inside', min(n, 2)), excess


def main():
    models = []
    for p in range(1, 20):
        q = 20-p
        for sign in (-1, 1):
            models.append((F(p,20), sign*F(q,20)))
            models.append((F(p,20), sign*F(q,80), -sign*F(q,40)))
    models += [(F(1,3), -F(1,4), F(1,5), -F(13,60)),
               (F(99,100), -F(1,100)), (F(9999,10000), F(1,10000))]
    counts = Counter()
    worst = 0.
    for m in models:
        h = slopes(m)
        for f in list(range(1,32)) + [.01,31.99]:
            for code, excess in circle(h, f*pi/64):
                counts[code] += 1
                worst = max(worst, excess)
    print("Floating-point diagnostic only. Models", len(models))
    print("Circle sections", len(models)*33)
    print("Intervals", sum(counts.values()))
    for (clip,n), k in sorted(counts.items()):
        print(clip, str(n)+("+" if n==2 else ""), "internal centers", k)
    print("All angular excesses <= 1e-11:", worst <= 1e-11)


if __name__ == "__main__":
    main()
