"""Exact grid checks and Gaussian integration for Notes 744-754 and 759."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import erfc, exp, fsum, sqrt

from audit_finite_directions import nodes
from audit_sphere import g, quant


def families(mass):
    return [(I, sum(mass[i] for i in I)) for k in range(1, len(mass)+1)
            for I in combinations(range(len(mass)), k)]


def reach(fam, p, h):
    good = [(h+a, I) for I, a in fam if all(p[i] <= a+h for i in I)]
    return max(good, default=(h, ()))


def circle():
    cases = 0
    for m, mass in ((9, (1, 2, 1)), (11, (1, 2, 3, 2))):
        fam = families(mass)
        for rest in product(range(m), repeat=len(mass)-1):
            # Use the integer start immediately following coincident marks.
            starts = [tuple((x-u-1) % m+1 for x in (0,)+rest) for u in range(m)]
            free = [not reach(fam, p, 0)[0] for p in starts]
            assert sum(free) == m-sum(mass)
            for u, p in enumerate(starts):
                if not free[u]:
                    continue
                slack = [v-sum(a for a, x in zip(mass, p) if x <= v)
                         for v in range(1, m+1)]
                length = [sum(free[(u+j) % m] for j in range(v))
                          for v in range(1, m+1)]
                assert length == [min(slack[j:]) for j in range(m)]
                for h in range(1, sum(free)):
                    q = reach(fam, p, h)[0]
                    assert q == sum(l <= h for l in length)
                    cases += m
    print("Exact circle comparisons", cases)
    signs = [F(sum(abs(sum(row)) >= 3 for row in product((-1, 1), repeat=k)),
               2**k) for k in range(1, 8)]
    assert sum(signs) == F(91, 64)
    print("Exact seven-arc contributions", *signs, "sum", sum(signs))


def histogram(m, mass, h, cut=None):
    fam = families(mass)
    hist, cond = Counter(), Counter()
    for p in product(range(1, m+1), repeat=len(mass)):
        if not reach(fam, p, 0)[0]:
            w, S = reach(fam, p, h)
            hist[w, S] += 1
            if cut is not None:
                cond[w, S] += reach(fam, p, cut)[0]
    return hist, cond


def membership():
    samples = parts = merged = 0
    for m, mass, h in ((9, (1, 1, 2), 3), (11, (1, 2, 1, 3), 2),
                        (12, (1, 3, 1, 2), 4), (9, (1, 1, 1, 1, 1), 3)):
        n, free = len(mass), m-sum(mass)-h
        fam = families(mass)
        total = m**n
        for t in range(1, h):
            hist, cond = histogram(m, mass, h, t)
            samples += total
            assert sum(hist.values())*m == total*(free+h)
            assert sum(w*c for (w, S), c in hist.items()) == total*h
            for (w, S), c in hist.items():
                assert c*w*(m-w) == w**len(S)*h*(m-w)**(n-len(S))*free
                assert h*cond[w, S] == t*w*c
                parts += 1
        for J, a in fam:
            left, right = Counter(), Counter()
            reduced = tuple(x for i, x in enumerate(mass) if i not in J)
            red, _ = histogram(m, reduced, h+a)
            for (w, S), count in hist.items():
                if set(J).issubset(S):
                    left[w] += count*(h+a)
            for (w, S), count in red.items():
                right[w] += h*count*w**len(J)
            assert left == right
            if len(J) == 1:
                assert sum(left.values())*m == h*(h+a)*total
            merged += 1
    print("Exact labelled grids, conditional cells, forced mergers",
          samples, parts, merged)


def tail(x):
    return erfc(x/sqrt(2))/2


def interval(a, b):
    if a >= b:
        return 0.0
    if b <= 0:
        return tail(-b)-tail(-a)
    return tail(a)-tail(b)


def cross(lo, hi, shift, sd, z):
    """Mass on lo <= |X| <= hi with |shift+sd*X| >= z."""
    a, b = (-z-shift)/sd, (z-shift)/sd
    return fsum(interval(l, min(a, u))+interval(max(b, l), u)
                for l, u in ((lo, hi), (-hi, -lo)))


def rectangles(t, h, r, rule):
    # Direct rejection integration. Enumerate subsets of all three tests.
    fam = families(t+(h,))
    thresholds = sorted({0., 1.} | {a for I, a in fam})
    edges = list(zip(thresholds, thresholds[1:]))
    cells = []
    for (l, p), (k, q) in product(edges, repeat=2):
        if any(2 not in I and all((p, q)[i] <= a for i in I) for I, a in fam):
            continue
        cut = max(a for I, a in fam if 2 in I and
                  all(i == 2 or (p, q)[i] <= a for i in I))
        # Old acceptance keeps the lower p-value endpoints strictly positive.
        x, y, lo, hi, z = map(quant, (p, l, q, k, cut))
        points = [x, y]
        for c, d in product((-z, z), (lo, -lo, hi, -hi)):
            u = (c-r[1]*d)/r[0]
            if x < u < y:
                points.append(u)
        points.sort()
        for a, b in zip(points, points[1:]):
            cells.append((b-a)*fsum(weight*g(u)*cross(lo, hi, r[0]*u, r[1], z)
                                     for node, weight in rule
                                     for u in [a+(b-a)*node]))
    return fsum(cells)


def derivative(t, r):
    total = sum(t)
    return fsum(cross(quant(p), quant(l), r[i]*quant(q), r[1-i], quant(q))
                for i in (0, 1)
                for l, p, q in ((t[1-i], total, total), (total, 1., t[i])))


def gaussian_checks():
    moved = 0
    for b, frac, rho, eps in product((1e-3, 1e-8, 1e-30, 1e-80),
                                      (.01, .2, .8, .99999),
                                      (0., .3, .95, 1-1e-6, 1-1e-10),
                                      (.001, .01, .2)):
        w, a = b*(1+eps), b*frac
        sig = sqrt((1-rho)*(1+rho))
        assert quant(w-a)-quant(w) <= quant(b-a)-quant(b)+2e-13
        assert (quant(w)-rho*quant(w-a) >=
                quant(b)-rho*quant(b-a)-sig*eps-2e-13)
        moved += 1
    rule = nodes(32)
    cases = 0
    for t, x in product(((.04, .013), (.02, .18), (.001, .008)),
                         (.2, .6, .8, .96, .999)):
        r = (x, sqrt(1-x*x))
        d = derivative(t, r)
        for h in (2e-8, 1e-8):
            a = rectangles(t, h, r, rule)
            assert abs(a/h-d) < 3e-5, (t, x, h, d, a/h)
            cases += 1
    print("Floating cutoff comparisons, finite increments vs derivatives",
          moved, cases)


def narrow_band():
    # Compare integration over X with integration over the two signs of Y.
    rule = nodes(48)
    cases = 0
    for w, frac, r, residual in product((.2, .01, 1e-5, 1e-10),
                                         (.1, .75, .9999),
                                         (.8, .96, .999, 1-1e-9),
                                         (-3., -.4, .1, 1., 3.5)):
        sig = sqrt(1-r*r)
        l, h = quant(w), quant(w*frac)
        shift = sig*residual
        lhs = (cross(l, float("inf"), shift, r, l)
               -cross(l, float("inf"), shift, r, h))
        terms = []
        for z in (residual, -residual):
            points = sorted({l, h} | {c for sign in (-1, 1)
                                       for c in [sig*z+sign*r*l] if l < c < h})
            for a, b in zip(points, points[1:]):
                if abs((a+b)/2-sig*z) < r*l:
                    continue
                terms.append((b-a)*fsum(
                    weight*g(y)*exp((z*z-((z-sig*y)/r)**2)/2)/(2*r)
                    for node, weight in rule for y in [a+(b-a)*node]))
        assert abs(lhs-fsum(terms)) < 2e-12*w
        cases += 1
    print("Floating two-sign narrow-band integrals", cases)


if __name__ == "__main__":
    circle()
    membership()
    gaussian_checks()
    narrow_band()
