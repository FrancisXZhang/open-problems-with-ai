"""Exact small-grid audit of random mappings, forests and Gaussian Simes reductions.

All grid weights are integer multiples of 1/M. The original p-values are fixed
at grid endpoints. Every independent uniform p-value can be integrated exactly
by recording which half-open grid cell contains it. No Gaussian simulation.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def accepts(vals, weights):
    total = 0
    for p, w in sorted(zip(vals, weights)):
        total += w
        if p <= total:
            return False
    return True


def destinations(arrows, n):
    """Resolve every added vertex. Root 0 is the unused mass."""
    answer = []
    acyclic = True
    vertices_in_basins_of_cycles = []
    for a in range(n):
        seen = set()
        v = a
        while v < n and v not in seen:
            seen.add(v)
            v = arrows[v]
        if v < n:
            answer.append(0)
            acyclic = False
            vertices_in_basins_of_cycles.append(a)
        else:
            answer.append(v - n)
    return answer, acyclic, vertices_in_basins_of_cycles


def check_case(M, t, s):
    k, n = len(t), len(s)
    D = M - sum(s)
    gap = D - sum(t)
    assert gap > 0 and min(t + s) > 0
    masses = s + (gap,) + t
    all_maps, forests = Counter(), Counter()
    cycle_total = 0
    for arrows in product(range(n + k + 1), repeat=n):
        weight = prod(masses[v] for v in arrows)
        dest, ok, cycle = destinations(arrows, n)
        T = list(t)
        for a, r in enumerate(dest):
            if r:
                T[r - 1] += s[a]
        T = tuple(T)
        all_maps[T] += weight
        if ok:
            forests[T] += weight
        cycle_total += weight * sum(s[a] for a in cycle)
    count = M**n
    fcount = D * M**(n - 1)
    assert sum(all_maps.values()) == count
    assert sum(forests.values()) == fcount
    for T, w in all_maps.items():
        assert forests[T] * (M - sum(T)) == w * gap
    beta = Q(sum(t), D)
    x = [Q(value, D) for value in t]
    V = Q(sum(a*a for a in s), D*D)
    L = Q(cycle_total, count*M)
    assert L <= V
    mse = sum(Q(w, count) * sum((Q(a, M) - b)**2 for a, b in zip(T, x))
              for T, w in all_maps.items())
    assert mse <= beta * V
    for i in range(k):
        assert sum(Q(w*T[i], fcount*M) for T, w in forests.items()) == x[i]
        for j in range(k):
            cov = sum(Q(w, fcount)*(Q(T[i], M)-x[i])*(Q(T[j], M)-x[j])
                      for T, w in forests.items())
            assert cov == L * (int(i == j)*x[i] - x[i]*x[j])
    grid = range(1, M + 1)
    # Direct integration on the full table uses sorted prefixes.
    # The reduced table below instead scans all subsets, including ties.
    subsets = [tuple(i for i in range(k) if mask & (1 << i))
               for mask in range(1, 1 << k)]
    for p in product(grid, repeat=k):
        direct = sum(accepts(p + u, t + s) for u in product(grid, repeat=n))
        def survives(T):
            return all(max(p[i] for i in J) > sum(T[i] for i in J)
                       for J in subsets)
        assert direct == sum(w for T, w in forests.items() if survives(T))
        assert Q(direct, gap) == sum(Q(w, M - sum(T))
                                      for T, w in all_maps.items() if survives(T))
    return (M**k, M**(k+n), (n + k + 1)**n)


if __name__ == "__main__":
    cases = [(M, t, s) for M in (5, 6, 7)
             for k in (1, 2, 3) for n in (1, 2, 3)
             for t in product(range(1, M), repeat=k) if sum(t) + n < M
             for s in product(range(1, M - sum(t)), repeat=n)
             if sum(t) + sum(s) < M]
    cases.extend([(8, (1, 1), (1, 1, 1, 1)), (9, (1, 2), (2, 1, 1, 1)),
                  (10, (2, 1, 1), (1, 2, 1)), (11, (1, 2), (1, 2, 1, 2))])
    results = [check_case(*case) for case in cases]
    p, full, maps = map(sum, zip(*results))
    print(f"Weight tables: {len(cases)}. Directed maps: {maps}.")
    print(f"Fixed inputs: {p}. Full grid cells: {full}.")
    print("Exact identities, conditional probabilities, covariance and bounds passed.")
