"""Finite integer and rational checks for Notes 837-845.

No Gaussian probabilities are approximated. The analytic estimates require
their own proofs. Use Python 3 with assertions enabled.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod


def force(t, p, offset):
    # Repeatedly remove ineligible observations until no more disappear.
    q = sum(t)+offset
    while True:
        nxt = offset+sum(w for w, x in zip(t, p) if x <= q)
        if nxt == q:
            return q
        assert nxt < q
        q = nxt


def reject(t, p, offset=0):
    # Direct enumeration, including ties.
    for n in range(1, len(t)+1):
        for S in combinations(range(len(t)), n):
            if max(p[i] for i in S) <= offset+sum(t[i] for i in S):
                return True
    return False


def compare():
    counter = losses = 0
    for m in (2, 3, 4):
        for t in product(range(1, 6), repeat=m):
            if sum(t) > 6:
                continue
            a, b, *tail = t
            for p in product(range(1, 8), repeat=m):
                x, y, *rest = p
                A = not reject(tail, rest)
                L, R, W = [force(tail, rest, h) for h in (a, b, a+b)]
                assert L <= W-b and R <= W-a
                f = reject(t, p)
                g = reject([a+b]+tail, [x]+rest)
                h = reject([a+b]+tail, [y]+rest)
                assert f == (not A or x <= L or y <= R or max(x, y) <= W)
                assert g == (not A or x <= W) and h == (not A or y <= W)
                D = a*g+b*h-(a+b)*f
                if D:
                    assert A and ((x <= W) != (y <= W))
                if D < 0:
                    assert abs(x-y) > min(a, b) and max(p) > sum(t)
                    losses += 1
                if D > 0:
                    assert D >= min(a, b)
                counter += 1
    return counter, losses


def mapping():
    # Three terminals, a sink, and up to four external items.
    maps = 0
    for m in range(1, 5):
        for t in ((1, 1, 1), (1, 3, 2)):
            ext = tuple(range(1, m+1))
            weights = t+(3,)+ext
            total = sum(weights)
            values = [0]*8
            for dest in product(range(m+4), repeat=m):
                prob = prod(weights[v] for v in dest)
                z = list(t)
                for j, mass in enumerate(ext):
                    v = 4+j
                    seen = set()
                    while v >= 4 and v not in seen:
                        seen.add(v)
                        v = dest[v-4]
                    if v < 3:
                        z[v] += mass
                for S in range(8):
                    values[S] += prob*prod(z[i] for i in range(3) if S >> i & 1)
                maps += 1
            assert values[0] == total**m
            M = [F(x, values[0]) for x in values]
            for S in range(1, 8):
                subset = [i for i in range(3) if S >> i & 1]
                assert M[S] <= prod(M[1 << i] for i in subset)
                assert M[S] <= prod(F(t[i]*total, sum(t)+3) for i in subset)
    return maps


def partitions(indices):
    if not indices:
        yield ()
    for size in range(1, len(indices)+1):
        for first in combinations(indices, size):
            rem = tuple(i for i in indices if i not in first)
            for tail in partitions(rem):
                yield (first,)+tail


def signed_chains():
    # Signed weights sum to zero on each position. Raw grid sums are exact.
    checks = terms = 0
    for t in ((1, 2, 1), (1, 1, 1, 2), (1, 1, 1, 1, 1)):
        k = len(t)
        for shift in (0, 1):
            q = shift+sum(t)+1
            a = [[(i+1)*x + x*x for x in range(1, q)] for i in range(k)]
            for row in a:
                row.append(-sum(row))
            integral = sum(prod(a[i][v-1] for i, v in enumerate(p))
                           for p in product(range(1, q+1), repeat=k)
                           if reject(t, p, shift))
            expansion = 0
            for blocks in partitions(tuple(range(k))):
                prefix = shift
                b = [0]*k
                for block in blocks:
                    prefix += sum(t[i] for i in block)
                    for i in block:
                        b[i] = prefix
                expansion += (-1)**(len(blocks)-1)*prod(
                    sum(a[i][:b[i]]) for i in range(k))
                for f in product(range(k), repeat=3):
                    if all(b[f[j]] >= b[j] for j in range(3)):
                        assert prod(b[:3]) <= prod(b[i] for i in f)
                        terms += 1
            assert expansion == integral
            checks += 1
    return checks, terms


def graphs():
    # Expand all multigraphs with up to seven edges on four labelled vertices.
    # Independently obtain their summed Wick moments using the determinant.
    pairs = list(combinations(range(4), 2))
    K = {(i, j): i+j+1 for i, j in pairs}
    K.update({(j, i): v for (i, j), v in list(K.items())})
    matrix = [[K.get((i, j), 0) for j in range(4)] for i in range(4)]
    traces = [0]
    power = [[int(i == j) for j in range(4)] for i in range(4)]
    coeff = [F(1)]
    count = tested = 0
    for n in range(1, 8):
        power = [[sum(power[i][l]*matrix[l][j] for l in range(4))
                  for j in range(4)] for i in range(4)]
        traces.append(sum(power[i][i] for i in range(4)))
        coeff.append(sum(traces[j]*coeff[n-j] for j in range(1, n+1))/(2*n))
        direct = F(0)
        for edges in combinations_with_replacement(pairs, n):
            d = [sum(i in e for e in edges) for i in range(4)]
            if any(v % 2 for v in d):
                continue
            count += 1
            norms = prod(prod(range(1, v, 2)) for v in d)
            assert prod(factorial(v) for v in d) <= (2**n*norms)**2
            direct += F(norms*prod(K[e] for e in edges),
                        prod(factorial(edges.count(e)) for e in pairs))
            if sum(v > 0 for v in d) >= 3:
                for i, j in edges:
                    assert max(0, d[i]-n+2)+max(0, d[j]-n+2) <= 2
                tested += 1
        assert direct == coeff[n]
    return count, tested


def constants():
    assert F(102, 512)+F(1, 256)+F(1, 4) < 1
    assert 128*(2050+1024*20) < 2**23
    assert F(99, 100*224) > F(1, 256)
    assert 192*3**6*224**3 <= 2**42
    assert F(4, 3)**6*224 < 2**14
    assert 13*27*125*F(3, 2)**3*F(100, 99)**2 < 2**18
    eps = F(1, 2**40)
    assert (1-eps)**2 >= 26*eps
    rem = 2**18*eps+3*2**64*eps**2/(1-2**16*eps)
    assert rem < F(1, 1024)
    assert F(1, 2**41)+F(1, 2**46) < eps
    return rem


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Pair decisions and negative cases", *compare())
    print("Random maps for mixed moments", mapping())
    print("Signed chain integrals and derivative assignments", *signed_chains())
    print("Even multigraphs and those on at least three vertices", *graphs())
    print("Remainder coefficient bound", constants())
    print("Finite checks passed. Analytic claims require separate review.")
