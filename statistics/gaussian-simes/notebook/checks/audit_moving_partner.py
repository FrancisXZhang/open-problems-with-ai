"""Exact finite checks of the deterministic reductions in Notes 292-295."""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache


@lru_cache(None)
def subsets(weights):
    n = len(weights)
    return [(s, sum(weights[j] for j in s))
            for k in range(1, n+1) for s in combinations(range(n), k)]


def maximum(weights, values, offset=0, cap=10**6):
    return max([offset]+[v+offset for s,v in subsets(weights)
                         if all(values[j] <= min(v+offset, cap) for j in s)])


def merging():
    tested = loss = gain = witnesses = joined = 0
    for core, other in [((2,2), (2,2)), ((2,2,2), (2,4)),
                        ((2,2), (6,4,2)), ((2,2,2), (2,6))]:
        w = sum(core)
        points = (1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 18)
        for p in product(points[::2], repeat=len(other)):
            alone = maximum(other, p)
            W = maximum(other, p, w)
            for q in product(points, repeat=len(core)):
                tested += 1
                v = maximum(core+other, q+p)
                after = maximum((w,)+other, (q[0],)+p)
                assert after == (W if q[0] <= W else alone)
                assert v <= W
                if v and not after:
                    loss += 1
                    assert min(q) <= v and q[0] > v+2 and v+2 <= W
                if after and not v:
                    gain += 1
                if not alone and q[0] < W < max(q) and min(q) > W-2:
                    witnesses += 1
                    joined += W>w
                    assert not v and after == W
    assert min(loss, gain, witnesses, joined) > 0
    print("merges, original only, merged only, strict witnesses, with outsiders",
          tested, loss, gain, witnesses, joined)


def moving():
    # Decreasing affine thresholds 20-min(cap,mass), positive slopes >= 1/2.
    # An independent enumeration of all centre-containing sets gives entry.
    count = steps = ties = changed = saturated = 0
    for w in ((1,2,1,1), (2,2,1,4), (1,3,2,2)):
        for cap, outside, slope, residual, base in product(
                (4,7,10), (1,4,5,7,10), (F(1,2), F(4,5), F(1)),
                (F(-4,5), F(0), F(1,2)), (0,3,8)):
            prev = None
            for v in range(-10, 11):
                candidates = []
                for which, mass in subsets(w):
                    limit = min(mass, cap)
                    if 0 not in which or (3 in which and outside>limit):
                        continue
                    z = 20-limit
                    x = F(z)
                    if 1 in which:
                        x = max(x, F(25*z-7*v,24))
                    if 2 in which:
                        x = max(x, (z-base-residual*v)/slope)
                    candidates.append((x,mass))
                entry = min(x for x, mass in candidates)
                Q = max(mass for x, mass in candidates if x == entry)
                assert 20-cap <= entry <= 20-w[0]
                assert Q >= 20-entry
                # Evaluate success sets directly at and strictly before entry.
                def full(x):
                    vals = (20-x, 20-F(24,25)*x-F(7,25)*v,
                            20-slope*x-base-residual*v, outside)
                    return max([0]+[mass for subset,mass in subsets(w)
                                if 0 in subset and all(vals[i] <= min(cap,mass)
                                                       for i in subset)])
                assert full(entry) == Q and full(entry-F(1,1000)) == 0
                f = F(7*v,25)-entry/25
                ties += sum(x == entry for x,mass in candidates)>1
                saturated += Q>cap
                if prev is not None:
                    steps += 1
                    assert abs(entry-prev[0]) <= 2
                    assert F(7,50) <= f-prev[1] <= F(14,25)
                    changed += Q != prev[2]
                prev = entry, f, Q
                count += 1
    assert min(steps,ties,changed,saturated) > 0
    print("entry positions, adjacent steps, ties, mass changes, above cap",
          count, steps, ties, changed, saturated)


def budgets():
    e = F(1,10**6)
    u = 24*e
    d = 9*e
    eta = F(1,1000)
    q0, q1, q2 = F(1,25), F(1,20), F(1,5)
    gap = q1*q1/12
    assert (u-2*d)/2-e == 2*e
    assert eta > d+u
    assert q0*q0/4-2*u-d > e
    assert 1-F(95,100)-2*u > e
    assert min(F(4,3)*(1-u)-d,2*(1-u)-F(952,1000),
               2-3*u-F(95,100)-eta)>F(104,100)
    assert F(7,10000)+eta < F(2,1000)
    assert F(11,1000)+25*e < F(4,100)
    assert q2*q2/4-4*u-d>F(2,1000)
    assert F(5,100)-5*u>F(2,1000)
    weak = min(F(5,100)-8*u,q1*q1/4-11*u-d)
    assert min(gap-5*u-d-8*e,F(5,100)-5*u-8*e,
               F(5,100)-6*u-4*e,weak)>65*e
    assert 65-35>25
    print("three-edge and weak error exponents in units of e",
          (gap-5*u-d-8*e)/e, weak/e)


if __name__ == "__main__":
    budgets()
    merging()
    moving()
