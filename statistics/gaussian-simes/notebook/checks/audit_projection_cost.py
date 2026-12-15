"""Finite checks for the dimension comparison in Notes 720-724."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, erfc, exp, fsum, pi, sqrt
from statistics import NormalDist

from audit_finite_directions import nodes


def powers():
    delta, b, eta, width = -F(1, 5), -F(1, 80), -F(1, 12), -F(29, 30)
    exps = (
        1-3*delta+2*width,
        1-3*delta/2+2*width+(1-eta)/2-b,
        b/2, -F(1, 30), delta/48, eta-b/2, -1-b/2,
    )
    assert exps[:2] == (-F(1, 3), -F(19, 240))
    assert max(exps) == -F(1, 240)
    assert delta/12 - 2*b/3 == -F(1, 120)
    print("Exact exponents after multiplication by k", *exps)


def band_check():
    # Original and shifted p-values and v use the same integral units.
    width = 5
    all_sets = [s for k in range(1, 5) for s in combinations(range(4), k)]
    tested = 0
    disordered = 0
    for p in ((7, 10, 12, 19), (8, 9, 13, 16), (6, 11, 15, 17)):
        for w in product((1, 2, 3, 5), repeat=4):
            for i in range(4):
                star = p[i]-sum(w[:i])
                if star <= width:
                    continue
                face = list(w)
                face[i] = star
                if any(sum(face[:j+1]) >= p[j] for j in range(4) if j != i):
                    continue
                near = [j for j in range(i) if p[j] > p[i]-width]
                removed = sum(w[j] for j in near)
                for h in range(1, width-removed):
                    v = face[:]
                    v[i] -= h
                    assert all(sum(v[:j+1]) < p[j] for j in range(4))
                    for d in product((0, 2, 5), repeat=4):
                        if h+removed >= d[i]:
                            continue
                        moved = [a-x for a, x in zip(p, d)]
                        keep = [j for j in range(i+1) if j not in near]
                        assert sum(v[j] for j in keep) > max(moved[j] for j in keep)
                        assert any(sum(v[j] for j in s) >= max(moved[j] for j in s)
                                   for s in all_sets)
                        tested += 1
                        disordered += moved != sorted(moved)
    assert disordered
    print("Exact crossing comparisons", tested, "with changed order", disordered)


def split_check():
    # h=2, l=10 in grid units. Test the two nested intervals for each start.
    tested = 0
    cases = [0, 0, 0]
    h, l = 2, 10
    for p in ((6, 7, 22, 29, 31), (5, 17, 21, 25, 29), (8, 18, 31, 33, 35)):
        for v in product((1, 2, 4, 11, 18), repeat=5):
            gap = [z-sum(v[:j+1]) for j, z in enumerate(p)]
            for i in range(4):
                j = min(range(i, 5), key=lambda u: (gap[u], -u))
                if j == i or v[j] != h:
                    continue
                def mass(rad):
                    return sum(w for z, w in zip(p, v) if p[j]-2*rad < z < p[j])
                if p[j]-p[i] < 2*h:
                    cases[0] += 1
                elif p[j]-p[i] < 2*l:
                    assert mass(h) >= h
                    cases[1] += 1
                else:
                    assert mass(h) >= h and mass(l) >= l
                    assert mass(h)*2 >= l or (mass(l)-mass(h))*2 >= l
                    cases[2] += 1
                tested += 1
    assert min(cases) > 0
    print("Exact minimum locations", tested, "distance classes", *cases)


def f(a, v):
    return a*exp(-a*a/(2*v))/(sqrt(2*pi)*v**1.5)


def face(a, b, p, q, delta, n):
    # Common factor k_c(1-q) is the same on both sides.
    grid = nodes(n)
    lo = max(0.0, q-delta)
    if lo >= p:
        return 0., 0., 0.
    left = q*(p-lo)*fsum(
        w*f(a, lo+(p-lo)*s)*f(b, q-lo-(p-lo)*s) for s, w in grid)
    # The inserted time has square root equal to z*sqrt(limit).
    def insert(u, limit):
        return sqrt(2*limit/pi)*fsum(
            w*f(u, limit*(1-z*z)) for z, w in grid)
    anchor1 = a*(p-lo)*fsum(
        w*f(b, v2)*insert(a, q-v2)
        for s, w in grid for v2 in [q-p+(p-lo)*s])
    anchor2 = b*(p-lo)*fsum(
        w*f(a, v1)*insert(b, q-v1)
        for s, w in grid for v1 in [lo+(p-lo)*s])
    return left, anchor1, anchor2


def faces():
    tests = 0
    for params in product(((0.83, 0.66), (1.1, 1.27)),
                          ((0.41, 0.70), (0.46, 0.62)), (0.21, 0.37, 0.51, 0.75)):
        (a, b), (p, q), cut = params
        first = face(a, b, p, q, cut, 72)
        second = face(a, b, p, q, cut, 104)
        assert max(abs(x-y) for x, y in zip(first, second)) < 2e-8
        direct, early, late = second
        assert abs(direct-early-late) < 2e-9
        if cut > q-p:
            assert min(early, late) > 0
        tests += 1
    print("Floating truncated surfaces", tests, "absolute discrepancy below 2e-9")


def one_line(k, n):
    # Condition on squared omitted component, written as sin(theta)^2.
    a, c = 0.99, 0.86
    N = NormalDist()
    grid = nodes(n)
    quad = [(cos(pi*u/2), w*cos(pi*u/2)**(k-1)) for u, w in grid]
    total = fsum(w for _, w in quad)
    entries = []
    for v, w in grid:
        z = -N.inv_cdf(v/2)
        d = w*f(a, v)*(1-v)**(-1.5)*exp(((a+c)**2-c*c/(1-v))/2)
        for s, wt in quad:
            ratio = z/s
            entries.append((ratio, 1-s*s, d*wt/total))
    def value(t):
        return fsum(w*(1-erfc(x*sqrt((1-t*b)/2))) for x, b, w in entries)
    grad = -fsum(w*x*b*exp(-x*x/2)/sqrt(2*pi) for x, b, w in entries)
    step = 1e-5
    fd = (value(step)-value(-step))/(2*step)
    return value(0), grad, fd, value(1)


def radial():
    for k in (3, 8, 23, 80):
        coarse = one_line(k, 72)
        fine = one_line(k, 106)
        assert max(abs(x-y) for x, y in zip(coarse, fine)) < 1e-7
        raw, grad, fd, std = fine
        assert abs(grad-fd) < 2e-9 and abs(std-1) < 2e-9
        assert raw > std and grad < 0
        print("k %2d  raw %.6f  derivative %.6f  normalized %.6f" %
              (k, raw, grad, std))


if __name__ == "__main__":
    powers()
    band_check()
    split_check()
    faces()
    radial()
