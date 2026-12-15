"""Exact polynomial checks for Notes 882-884. Run without -O."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod


# Polynomials use integer exponents written as sorted tuples of labels.
# Multiplication discards terms of degree above N.
N = 7
ONE = {(): 1}


def add(a, b, factor=1):
    t = dict(a)
    for r, v in b.items():
        t[r] = t.get(r, 0)+factor*v
        if not t[r]:
            del t[r]
    return t


def mul(a, b):
    t = Counter()
    for r, u in a.items():
        for s, v in b.items():
            if len(r)+len(s) <= N:
                t[tuple(sorted(r+s))] += u*v
    return {r: v for r, v in t.items() if v}


def principal(M, ids):
    total = 0
    for p in permutations(ids):
        inv = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        total += (-1)**inv*prod(M[x][y] for x, y in zip(ids, p))
    return total


def determinant_series(M):
    # Compute 1 - det(I - MZ) by principal minors. Then use the
    # binomial expansion, independently of the closed-walk expansion.
    t = {}
    for k in range(2, len(M)+1):
        for r in combinations(range(len(M)), k):
            u = (-1)**(k+1)*principal(M, r)
            if u:
                t[r] = u
    a = G = ONE
    for k in range(1, N//2+1):
        a = mul(a, t)
        G = add(G, a, F(comb(2*k, k), 4**k))
    return G


def kernels(M):
    ids = range(len(M))
    H = {(i, j): {} for i in ids for j in ids}
    K = {(i, j): {} for i in ids for j in ids}
    for l in range(1, N+1):
        for walk in product(ids, repeat=l):
            wt = prod(M[i][j] for i, j in zip(walk, walk[1:]))
            if not wt:
                continue
            ij = walk[0], walk[-1]
            key = tuple(sorted(walk))
            H[ij] = add(H[ij], {key: wt})
            if l >= 2:
                K[ij] = add(K[ij], {key: F(wt, 2*l)})
    return H, K


def expansion(M, K, G):
    # Directly partition all ordered pairs for each current set D.
    # Distinguish recorded positions and retain endpoint information.
    m = len(M)
    ids = range(m)
    pairs = {(i, j): add({}, K[j, i], M[i][j]) for i in ids for j in ids if i != j}
    @lru_cache(None)
    def parts(D):
        old = {}
        fresh = []
        for (i, j), a in pairs.items():
            if i in D or j in D:
                old = add(old, a)
            else:
                fresh.append((i, j, a))
        return old, fresh

    leaves = 0
    for size in range(m+1):
        for marked in combinations(ids, size):
            init = frozenset(marked)
            path = {}
            def expand(p, D, poly):
                nonlocal leaves, path
                if not poly:
                    return
                assert all((D-init).issubset(key) for key in poly)
                path = add(path, poly, F(1, factorial(p)))
                leaves += 1
                if p == N//2:
                    return
                old, fresh = parts(D)
                expand(p+1, D, mul(poly, old))
                for i, j, term in fresh:
                    expand(p+1, D | {i, j}, mul(poly, term))
            expand(0, init, ONE)
            assert path == G
    return leaves


def identity(M):
    G = determinant_series(M)
    H, K = kernels(M)
    leaves = expansion(M, K, G)
    m = len(M)
    ids = range(m)
    edges = list(combinations(ids, 2))
    # The polynomial identities are homogeneous in M, so we may
    # test the integer matrix before any operator-norm rescaling.
    @lru_cache(None)
    def wick(slots):
        if not slots:
            return 1
        i, tail = slots[0], slots[1:]
        return sum(M[i][j]*wick(tail[:s]+tail[s+1:]) for s, j in enumerate(tail)
                   if i != j and M[i][j])

    deriv = {}
    for (i, j), (k, l) in product(edges, repeat=2):
        P = add(mul(H[i, j], H[k, l]), mul(H[i, k], H[j, l]))
        P = add(P, mul(H[i, l], H[j, k]))
        deriv[(i, j), (k, l)] = mul(G, P)
    checks = Counter()
    for n in range(N+1):
        for key in combinations_with_replacement(ids, n):
            slots = tuple(sorted(key*2))
            r = Counter(key)
            den = 2**n*prod(factorial(v) for v in r.values())
            assert G.get(key, 0) == F(wick(slots), den)
            checks['moment'] += 1
            if n < 2:
                continue
            h = max(key)
            total = 0
            for e, f in product(edges, repeat=2):
                rest = list(slots)
                mult = 1
                for i in e+f:
                    mult *= rest.count(i)
                    if not mult:
                        break
                    rest.remove(i)
                expected = F(mult*wick(tuple(rest)), den) if mult else F(0)
                actual = deriv[e, f].get(key, 0)
                assert actual == expected
                if actual:
                    checks[len(set(e+f))] += 1
                if h not in e:
                    total += actual*M[e[0]][e[1]]*M[f[0]][f[1]]
            assert total == (n-2*r[h])*(n-1)*G.get(key, 0)
            checks['euler'] += 1
    return leaves, checks


def powers():
    # Test monomial dominance on every suffix of the weight order.
    count = 0
    for m in (3, 4, 5, 6):
        edges = list(combinations(range(m), 2))
        for e, f in product(edges, repeat=2):
            if m-1 in e:
                continue
            hits = Counter(e+f)
            for theta in (F(0), F(1, 32)):
                balance = 0
                for i in reversed(range(m)):
                    a = hits[i]
                    extra = (1-5*theta, F(1, 2)-6*theta, 0)[a]
                    balance += 1-theta-extra-a*(1+theta)/2
                    assert balance >= 0
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    matrices = [
        ((0, 1, 2, -3), (1, 0, -2, 1), (2, -2, 0, 1), (-3, 1, 1, 0)),
        ((0, 0, 1, 1), (0, 0, 1, -1), (1, 1, 0, 0), (1, -1, 0, 0)),
    ]
    found = Counter()
    total = 0
    for M in matrices:
        steps, counts = identity(M)
        found.update(counts)
        total += steps
    print("Determinant coefficients through degree", N, found['moment'])
    print("Recorded and unrecorded nonzero branches", total)
    print("Nonzero second derivatives with 2, 3, 4 endpoints", *(found[i] for i in (2, 3, 4)))
    print("Euler identities", found['euler'])
    print("Endpoint power checks", powers())
    for n in range(3, 257):
        assert 108*n+3 <= 2**(4*n)
        assert (4*n)**5 <= 2**(6*n)
        assert 2*n <= 6*(n-2)
    assert 3*100+1-327 == -26
    print("Finite checks passed. The analytic proof requires separate review.")
