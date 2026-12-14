"""Finite checks for Notes 628-629. Uses integers and rational arithmetic.

The small tables here only check algebra and counting. No high-dimensional
integration or claim about the sign of the general Simes inequality.
"""
from fractions import Fraction as Q
from itertools import product
from math import ceil, comb, isqrt, prod

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def resample(weights, denominator, bump, n):
    """Compare ordered samples with a one-set binomial lower bound."""
    m = len(weights)
    total = sum(weights)
    level = min(denominator, total + bump)
    assert 0 < total < denominator and bump > 0
    subsets = []
    for mask in range(1, 1 << m):
        ids = [i for i in range(m) if mask & (1 << i)]
        s = sum(weights[i] for i in ids)
        subsets.append((s, ids))
    draws = [(draw, prod(weights[i] for i in draw))
             for draw in product(range(m), repeat=n)]
    assert sum(w for _, w in draws) == total**n
    hits = tests = 0
    for p in product(range(1, denominator+1), repeat=m):
        success = [(s, ids) for s, ids in subsets if max(p[i] for i in ids) <= s]
        if not success:
            continue
        hits += 1
        lost = 0
        for draw, count in draws:
            ordered = sorted(p[i] for i in draw)
            lost += count * all(n*u > j*level for j, u in enumerate(ordered, 1))
        if level == denominator:
            assert lost == 0
        for s, ids in success:
            failures = sum(comb(n, j)*s**j*(total-s)**(n-j)
                           for j in range(n+1) if level*j < n*s)
            assert lost <= failures
            # These comparisons imply the share bound for any decreasing
            # positive function in place of the exponential in (2).
            for i in ids:
                assert max(weights[i], p[i]) <= s and p[i] <= s
            tests += 1
    return hits, hits*len(draws), tests


def grid():
    checked = 0
    for u in [(Q(1),), (Q(3, 5), Q(-4, 5)), (Q(0), Q(1), Q(0)),
              (Q(2, 3), Q(1, 3), Q(-2, 3)), (Q(1, 2),)*4]:
        assert sum(x*x for x in u) == 1
        for q in range(1, 100):
            B = Q(2*q+1, 2)
            h = [round(B*x) for x in u]
            h2 = sum(x*x for x in h)
            v = [2*B*x/(B*B+h2) for x in h]
            z = (B*B-h2)/(B*B+h2)
            assert z and z*z+sum(x*x for x in v) == 1
            sq = z*z+sum((a-b)**2 for a, b in zip(u, v))
            assert sq == 2*sum((B*a-b)**2 for a, b in zip(u, h))/(B*B+h2)
            assert sq <= len(u)/(2*B*B)
            checked += 1
    return checked


def bounds(A, d):
    gap = d*d/(4*A*A+2*d)
    n = ceil((80*(1+A)/gap**2)**2)
    eps = gap/4
    # Square the remaining positive error budget to avoid square roots.
    left = gap/2 - eps - 2/(n*eps**2)
    assert left > 0 and 16*A*A <= left**2 * eps**2 * n
    q = isqrt(int(4096*n**4/gap**3))+1
    B = Q(2*q+1, 2)
    lam = gap/16
    assert B*B*gap**3 >= 4096*n**4
    assert n**4/(2*B*B*lam**2) <= gap/32
    assert gap/2-gap/32-2*lam == 11*gap/32 > gap/16
    xi = gap/(2048*n*n)
    assert gap/64 + 4*n*n*xi + gap/64 < gap/16
    return gap, n


if __name__ == "__main__":
    results = [resample(w, sum(w)+2, bump, n)
               for w in [(1,), (1, 1), (1, 2), (1, 1, 1), (1, 2, 1), (2, 2, 1)]
               for n in range(1, 6) for bump in (1, 2)]
    hits, draws, sets = map(sum, zip(*results))
    print(f"Rejecting inputs: {hits}. Ordered samples: {draws}. Successful sets: {sets}.")
    print(f"Rational direction checks: {grid()}.")
    constants = [bounds(Q(a, 4), Q(d, 20)) for a in range(1, 41) for d in range(1, 20)]
    print(f"Parameter checks: {len(constants)}.")
    gap, n = bounds(Q(1), Q(1, 10))
    print(f"Example A=1, d=1/10: gamma={gap}, n={n}. Bound only, no such table tested.")
