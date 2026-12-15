"""Exact finite checks for Notes 889-895. Run with Python assertions."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, prod


@lru_cache(None)
def Z(q, t):
    # No vertex maps here. Build the coefficients of prod(1+t_i x).
    a = [F(1)]
    for x in t:
        b = a+[F(0)]
        for i, c in enumerate(a):
            b[i+1] += x*c
        a = b
    return sum(comb(l+q-2, q-2)*factorial(l)*u for l, u in enumerate(a))


def parts(roots, ext):
    # Weight as an integer times den**(-len(ext)).
    for seq in product(range(len(roots)), repeat=len(ext)):
        totals = list(roots)
        for j, v in zip(seq, ext):
            totals[j] += v
        weight = prod(totals[j] for j in seq)
        yield seq, weight, tuple(totals)


def maximal(ext, b, values):
    # Peel off failures until the remaining set passes.
    ids = set(range(len(ext)))
    while True:
        level = b+sum(ext[j] for j in ids)
        left = {j for j in ids if values[j] <= level}
        if left == ids:
            return ids
        ids = left


def grids():
    cells = groups = 0
    for roots, ext in [((1, 2, 1), ()), ((1, 2, 1), (1, 3)),
                       ((2, 1, 2), (1, 2, 1)), ((1, 1, 1), (1, 1, 2, 1)),
                       ((2, 1, 1), (1, 1, 2, 1, 1))]:
        u0, v0, slack = roots
        den = sum(roots)+sum(ext)
        got = Counter()
        for vals in product(range(1, den+1), repeat=len(ext)):
            U = maximal(ext, u0, vals)
            W = maximal(ext, u0+v0, vals)
            assert U <= W
            got[tuple(0 if j in U else 1 if j in W else 2 for j in range(len(ext)))] += 1
            cells += 1
        for seq, wt, (_, v, c) in parts(roots, ext):
            assert got[seq]*v*c == wt*v0*slack
            groups += 1
    return cells, groups


def moments():
    count = comparisons = 0
    for roots in [(2, 1), (1, 5), (2, 3, 4), (1, 2, 1), (1, 1, 10**30)]:
        q = len(roots)
        for ext in [(), (1,), (1, 2, 3), (4, 1, 1, 2), (3, 1, 2, 1, 4)]:
            den = sum(roots)+sum(ext)
            t = tuple(F(x, den) for x in ext)
            first = [0]*q
            second = [0]*q
            total = 0
            for seq, wt, totals in parts(roots, ext):
                total += wt
                for i, x in enumerate(totals):
                    first[i] += x*wt
                    second[i] += x*x*wt
            assert F(total, den**len(t)) == Z(q, t)
            for i, b in enumerate(roots):
                expected = F(b, den)*Z(q+1, t)
                expected += sum(x*x*Z(q+2, t[:j]+t[j+1:]) for j, x in enumerate(t))
                assert F(first[i], den**(len(t)+1)) == expected
                xr = b*first[i]
                for j, v in enumerate(ext):
                    new = list(roots)
                    new[i] += v
                    rest = ext[:j]+ext[j+1:]
                    xr += v*sum(wt*totals[i]**2 for _, wt, totals in parts(new, rest))
                assert xr == second[i]
                count += 1
                # Converse denominator factors under deletion, 889 (6).
                for j, v in enumerate(ext):
                    new = list(roots)
                    new[i] += v
                    rest = ext[:j]+ext[j+1:]
                    val = sum(wt*totals[i]**2 for _, wt, totals in parts(new, rest))
                    assert val <= 2**71*first[i]
                    comparisons += 1
    return count, comparisons


def cycle_nodes(arrows, start):
    visited = []
    i = start
    while i < len(arrows) and i not in visited:
        visited.append(i)
        i = arrows[i]
    if i >= len(arrows):
        return None, i-len(arrows)
    return frozenset(visited[visited.index(i):]), -1


def cycles():
    maps = colored = conditional = marked = 0
    for roots, ext in [((1, 1, 1), ()), ((1, 2, 1), (2, 3)),
                       ((1, 2, 7), (1, 3, 4)), ((2, 1, 1), (1, 1, 3, 1)),
                       ((3, 2, 10**30), (2, 3, 1, 1))]:
        m = len(ext)
        masses = ext+roots
        den = sum(masses)
        t = tuple(F(x, den) for x in ext)
        dist = Counter()
        mass = Counter()
        inverse = Counter()
        for dest in product(range(m+3), repeat=m):
            wt = prod(masses[j] for j in dest)
            final = [cycle_nodes(dest, i) for i in range(m)]
            loops = {loop for loop, _ in final if loop is not None}
            maps += 1
            for color in product(range(3), repeat=len(loops)):
                table = dict(zip(loops, color))
                labels = tuple(table[c] if c is not None else root for c, root in final)
                K = frozenset().union(*(c for c in loops if table[c] == 0))
                w = roots[0]+roots[1]+sum(v for j, v in zip(labels, ext) if j != 2)
                dist[labels] += wt
                mass[K] += wt
                inverse[K] += F(wt*den, w)
                colored += 1
        for seq, wt, _ in parts(roots, ext):
            assert dist[seq] == wt
        for K, value in mass.items():
            residual = tuple(x for i, x in enumerate(t) if i not in K)
            expected = factorial(len(K))*prod(t[i] for i in K)*Z(2, residual)
            assert F(value, den**m) == expected
            x = F(roots[0]+roots[1], den)+sum(t[i] for i in K)
            assert inverse[K]*x*Z(2, residual) == value
            conditional += 1
        for r in (1, 2):
            for H in combinations(range(m), r):
                got = sum(u for K, u in mass.items() if set(H) <= K)
                residual = tuple(x for i, x in enumerate(t) if i not in H)
                expected = factorial(r)*prod(t[i] for i in H)*Z(3+r, residual)
                assert F(got, den**m) == expected
                marked += 1
    return maps, colored, conditional, marked


def scales():
    # Ordered normalized masses with exact rational entries.
    checks = roots = 0
    for m in range(1, 9):
        for power in (0, 2, 7, 24):
            for factor in (1, 4, 20, 2**20):
                y = [F(1, factor*(i+1)**power) for i in range(m)]
                if sum(v**2 for v in y) > 1:
                    continue
                if sum(y) <= F(1, 4):
                    a = F(0)
                elif sum(v**2 for v in y) >= F(1, 4):
                    a = F(1)
                else:
                    for k in range(m):
                        gap = F(1, 4)-sum(y[:k])
                        if gap <= 0:
                            continue
                        a = sum(v**2 for v in y[k:])/gap
                        if y[k] <= a <= (y[k-1] if k else 1):
                            break
                    assert sum(v*min(1, v/a) for v in y) == F(1, 4)
                    roots += 1
                levels = [max(a, v) for v in y]
                for z in set(levels):
                    assert sum(v*v for v, u in zip(y, levels) if u <= z) <= z
                    checks += 1
    assert roots > 0
    return roots, checks


def many_marked():
    # Equal external masses allow an exact sum over counts, even for
    # negative powers 4-k/2. Use psi(u)=2-u <= 1+log(1/u).
    tests = negative = 0
    for m in (10, 14, 20):
        for roots in ((1, 1, 1), (10**20, 1, 5), (1, 2, 10**20), (2, 7, 1)):
            den = sum(roots)+m
            rhs = F(0)
            for i in range(m+1):
                for j in range(m+1-i):
                    u, v = roots[0]+i, roots[1]+j
                    w = u+v
                    wt = comb(m, i)*comb(m-i, j)*u**i*v**j*(den-w)**(m-i-j)
                    rhs += wt*F(w, den)*(2-F(u, den))
            for k in range(2, m+1, 2):
                lhs = F(0)
                # First split k marked labels between the two inside
                # groups, then place the remaining m-k labels.
                for h in range(k+1):
                    for i in range(m-k+1):
                        for j in range(m-k-i+1):
                            u = roots[0]+h+i
                            v = roots[1]+k-h+j
                            w = u+v
                            ways = comb(k, h)*comb(m-k, i)*comb(m-k-i, j)
                            wt = ways*u**(h+i)*v**(k-h+j)*(den-w)**(m-k-i-j)
                            lhs += wt*F(w, den)**(4-k//2)*(2-F(u, den))
                assert 0 < lhs <= rhs*2**(74+2*k)
                tests += 1
                negative += k > 8
    return tests, negative


def constants():
    assert 2*16**4*factorial(4) < 2**24
    assert 4*16**3+12*16**4 <= 2**21
    assert 2**(26+40+1) <= 2**70
    assert 2**15-3*F(2**44, 2**96)-1 >= 2**12
    assert 48+2-96 == -46
    assert F(1, 2**44)**2/2**47 == F(1, 2**135)
    assert 16+26+150 == 192
    assert 421-615 == -194
    assert F(1, 2**193)-F(1, 2**194) == F(1, 2**194)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Threshold cells and exact partition weights", *grids())
    print("First and second moment identities, deletion comparisons", *moments())
    print("Arrow maps, colored maps, conditional inverse moments, cycle inclusion checks", *cycles())
    print("Interior scale roots and squared mass comparisons", *scales())
    print("Marked-set comparisons, negative power cases", *many_marked())
    constants()
    print("Finite checks passed. The Gaussian inequalities need independent review.")
