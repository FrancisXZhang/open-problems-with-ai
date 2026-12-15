"""Finite exact checks for Notes 853-860. Requires Python 3.9 or later."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import factorial, prod


def vectors(size, total):
    if size == 1:
        yield (total,)
    else:
        for x in range(total+1):
            for rest in vectors(size-1, total-x):
                yield (x,)+rest


def lower(d, i, j):
    v = list(d)
    v[i] -= 1
    v[j] -= 1
    return tuple(v)


def moments(M):
    # The unnormalized Hermite moment pairs one distinguished slot,
    # independently of the two edge derivatives being tested.
    @lru_cache(None)
    def value(d):
        if not any(d):
            return 1
        i = next(j for j, x in enumerate(d) if x)
        return sum(d[j]*M[i][j]*value(lower(d, i, j))
                   for j in range(len(d)) if j != i and d[j] and M[i][j])
    return value


def signed_terms():
    m = 5
    M = tuple(tuple(0 if i == j else (-1)**(i*j)*(1+i+j) for j in range(m))
              for i in range(m))
    row = moments(M)
    stars = [moments([[u if max(i, j) == h else 0 for j, u in enumerate(line)]
                      for i, line in enumerate(M)]) for h in range(m)]
    derivative = star = triangle = restored = 0
    for n in range(2, 9):
        for b in vectors(m, n):
            d = tuple(2*x for x in b)
            S = tuple(i for i in range(m) if d[i])
            h = max(S)
            q = n-d[h]
            assert sum(g(d) for g in stars) == (row(d) if q == 0 else 0)
            leaves = S[:-1]
            if q < 0:
                assert row(d) == 0
            elif q == 0:
                assert row(d) == factorial(n)*prod(M[h][j]**d[j] for j in leaves)
                star += 1
            elif q == 1:
                count = 0
                for i, j in combinations(leaves, 2):
                    count += d[i]*d[j]*M[i][j]*prod(
                        M[h][a]**(d[a]-int(a in (i, j))) for a in leaves)
                assert row(d) == factorial(n-1)*count
                triangle += 1
            else:
                count = 0
                for i, j in combinations(leaves, 2):
                    a = lower(d, i, j)
                    for u, v in combinations(leaves, 2):
                        z = lower(a, u, v)
                        count += M[i][j]*M[u][v]*d[i]*d[j]*a[u]*a[v]*row(z)
                        restored += 1
                assert count == q*(q-1)*row(d)
                derivative += 1
            if len(S) >= 3:
                for i, j in combinations(S, 2):
                    for u, v in combinations(S, 2):
                        z = lower(lower(d, i, j), u, v)
                        assert set(S) == {i, j} | {a for a, x in enumerate(z) if x}
    return derivative, star, triangle, restored


def submatrices():
    # The determinant bound is for the full series. Here use the exact
    # squared moments of total order at most ten in the squared series.
    M = tuple(tuple(0 if i == j else F((-1)**(i*j)*(1+i+j), 128)
                    for i in range(4)) for j in range(4))
    assert max(sum(map(abs, row)) for row in M) <= F(1, 4)
    moment = moments(M)
    patterns = {}
    for n in range(6):
        for d in vectors(4, 2*n):
            S = frozenset(i for i, a in enumerate(d) if a)
            f = F(moment(d)**2, prod(factorial(a) for a in d))
            patterns[S] = patterns.get(S, F(0))+f
    # Force rational arithmetic even for the constant term.
    assert all(isinstance(a, F) for a in patterns.values())
    count = 0
    for p in product((F(0), F(1, 3), F(1)), repeat=4):
        value = sum(b*prod(p[i] for i in S) for S, b in patterns.items())
        expected = F(0)
        for x in product((0, 1), repeat=4):
            T = {i for i in range(4) if x[i]}
            pr = prod(v if t else 1-v for v, t in zip(p, x))
            expected += pr*sum(b for S, b in patterns.items() if S <= T)
        assert value == expected
        # A still smaller upper bound on this finite truncation.
        assert value <= 1+sum(a*a for a in p)
        count += 1
    return count


def threshold():
    # Two unequal or equal masses and three independent outside grid points.
    denom = 20
    total = passes = 0
    for t in ((1, 1, 1, 4, 3), (1, 1, 2, 3, 2), (1, 2, 2, 3, 5),
              (1, 1, 1, 1, 7), (2, 3, 1, 1, 3), (1, 1, 5, 1, 1)):
        if t[0] > t[1] or sum(t) >= denom:
            continue
        deficit = denom-sum(t)
        c = t[0]+t[1]
        good = 0
        for p in product(range(1, denom+1), repeat=3):
            W = c
            U = t[0]
            for mask in range(1, 8):
                J = [i for i in range(3) if mask >> i & 1]
                b = sum(t[2+i] for i in J)
                limit = max(p[i] for i in J)
                if limit <= c+b:
                    W = max(W, c+b)
                if limit <= t[0]+b:
                    U = max(U, t[0]+b)
            assert U <= W-t[1]
            if W*deficit <= 2*c*denom:
                good += 1
                for a in (F(1, 4), F(3, 8), F(1, 2)):
                    assert min(1, a*W/U)-a >= F(deficit, 16*denom)
            total += 1
        assert 2*good*denom >= deficit*denom**3
        passes += good
    assert 0 < passes < total
    return total, passes


def constants():
    assert 64*4*2**14*2*3 <= 2**26
    assert F(31, 32)*3 > 2+F(1, 16)
    assert F(31, 32)-F(3, 4) >= 2*(1+F(1, 16)-F(31, 32))
    assert F(5, 6)+F(2, 3*16) == F(7, 8)
    assert F(21, 32)-F(1, 2) > F(1, 8)
    assert (F(1, 128)+F(1, 2**15))/(1-F(1, 2**14)) < F(1, 32)
    assert F(1, 2**13)+F(1, 2**55)/(1-F(1, 2**88)) < F(1, 2**10)
    assert F(2**181, 2**196) == F(1, 2**15)
    assert 4*F(1, 2**204) == F(1, 2**196)*F(1, 2)**6


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Two derivatives, stars, triangles and ordered edge pairs", *signed_terms())
    print("Bernoulli inclusion profiles", submatrices())
    print("Outside grid comparisons and retained cases", *threshold())
    constants()
    print("Finite checks passed. Analytic estimates require separate review.")
