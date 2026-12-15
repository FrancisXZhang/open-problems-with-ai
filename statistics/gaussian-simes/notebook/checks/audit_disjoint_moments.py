"""Exact finite checks for Notes 874-880. Run without -O."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod


def integral(t, r):
    # Expand the polynomial in 878 (1) in a monomial basis.
    a = [F(1)]
    for x in t:
        b = a+[F(0)]
        for j, c in enumerate(a):
            b[j+1] += x*c
        a = b
    return sum(c*factorial(j+r-1) for j, c in enumerate(a))/factorial(r-1)


def threshold(t, b, values):
    # Brute force all subsets, including the empty subset.
    q = b
    for mask in range(1, 1 << len(t)):
        ids = [i for i in range(len(t)) if mask >> i & 1]
        value = b+sum(t[i] for i in ids)
        if value > q and all(values[i] <= value for i in ids):
            q = value
    return q


def two_paths():
    tables = cells = 0
    for t, p, den in (((), 4, 5), ((2,), 3, 8), ((1, 3), 4, 10),
                      ((1, 2, 3), 3, 10), ((1, 1, 1, 2), 3, 9)):
        base = integral([F(x, den) for x in t], 2)
        # Every cut is an integer in units of 1/den. Right endpoints
        # describe all half-open cells exactly.
        totals = [0]*p
        for v in product(range(1, den+1), repeat=len(t)):
            w = threshold(t, p, v)
            for a in range(1, p+1):
                totals[a-1] += (w-threshold(t, p-a, v))*(den-w)
            cells += 1
        for a, total in enumerate(totals, 1):
            assert F(total, den**len(t)) == a*(den-sum(t)-p)*base
            d2 = F((den-sum(t)-p)**2+(p-a)**2+a*a+sum(x*x for x in t), den**2)
            assert F(1, 1024) <= base*d2 <= 256
            tables += 1
    return tables, cells


def maps():
    tables = assignments = moments = 0
    for t, slack in (((1, 1, 1), 1), ((1, 2, 3, 5, 8), 1),
                     ((3, 2, 2, 1, 1), 5), ((1, 3, 4, 5, 7, 9), 10**30)):
        den = sum(t)+slack
        ids = range(len(t))
        masses = t+(slack,)
        for k in range(1, len(t)+1):
            for J in combinations(ids, k):
                outside = [i for i in ids if i not in J]
                if len(outside) > 4:
                    continue
                Hs = [H for r in range(1, k+1) for H in combinations(J, r)]
                sums = Counter()
                total = 0
                for values in product(range(len(masses)), repeat=len(outside)):
                    weight = prod(masses[j] for j in values)
                    total += weight
                    edges = dict(zip(outside, values))
                    T = list(t)
                    for i in outside:
                        j, seen = i, set()
                        while j in edges and j not in seen:
                            seen.add(j)
                            j = edges[j]
                        if j in J:
                            T[j] += t[i]
                    for H in Hs:
                        sums[H] += weight*prod(T[j] for j in H)
                    assignments += 1
                assert total == den**len(outside)
                ext = [F(t[i], den) for i in outside]
                for H in Hs:
                    assert F(sums[H], total*prod(t[j] for j in H)) == integral(ext, len(H))
                    moments += 1
                tables += 1
    return tables, assignments, moments


def components(edges):
    left = set(i for e in edges for i in e)
    out = []
    while left:
        current = {min(left)}
        while True:
            tmp = current.union(*(set(e) for e in edges if not current.isdisjoint(e)))
            if tmp == current:
                break
            current = tmp
        out.append(current)
        left -= current
    return out


def marks():
    # Every multigraph on up to five numbered vertices, with 3 to 8 edges.
    # y is nonincreasing by vertex index. Check the power inequalities on
    # all suffixes, which tests all choices of 0 < y_i <= 1 in this order.
    types = Counter()
    patterns = 0
    for n in range(3, 9):
        for E in combinations_with_replacement(list(combinations(range(5), 2)), n):
            deg = Counter(i for e in E for i in e)
            if len(deg) < 3 or any(v % 2 for v in deg.values()):
                continue
            h = max(deg)
            if deg[h] == n:
                continue
            comps = components(E)
            if len(comps) > 1:
                mode = 'multiple'
                choices = [part for part in comps if h not in part]
            elif deg[h] == n-1:
                mode = 'triangle'
                choices = comps
            else:
                mode = 'other'
                choices = comps
            types[mode] += 1
            for part in choices:
                used = 0
                for e, f in combinations(E, 2):
                    if e[0] not in part or f[0] not in part:
                        continue
                    if mode == 'triangle':
                        if sum(h in a for a in (e, f)) != 1 or not set(e).intersection(f):
                            continue
                    elif h in e or h in f:
                        continue
                    used += 1
                    m = Counter(e+f)
                    assert m[h] <= 1 and sum(m.values()) == 4
                    # Twice exponents, scaled by 32. Test 877 and the
                    # endpoints theta=0,1/32 in 879 (affine in theta).
                    for single, extra, edge in ((62, 50, 34), (64, 64, 32), (62, 54, 33)):
                        balance = 0
                        for i in sorted(deg, reverse=True):
                            balance += single-edge*m[i]-(extra if i not in part else 0)
                            assert balance >= 0
                    patterns += 1
                assert used
    assert min(types.values()) > 0
    return types['multiple'], types['triangle'], types['other'], patterns


def traces():
    B = ((0, 2, 1), (2, 0, 3), (1, 3, 0))
    C = ((0, 1, 3), (1, 0, 2), (3, 2, 0))
    y = (7, 4, 2)
    ids = range(3)
    L2 = sum(y[i]*B[i][j]**2 for i in ids for j in ids)
    Q = sum(x*x for row in C for x in row)
    b = max(map(sum, B))
    checks = 0
    for length in range(2, 8):
        walks = []
        for v in product(ids, repeat=length):
            edges = list(zip(v, v[1:]+v[:1]))
            if all(i != j for i, j in edges):
                walks.append(edges)
        S = sum(y[E[0][0]]*prod(B[i][j] for i, j in E) for E in walks)
        assert S <= L2*b**(length-2)
        for positions in combinations(range(length), 2):
            value = sum(prod((C if k in positions else B)[i][j]
                             for k, (i, j) in enumerate(E)) for E in walks)
            assert value <= Q*b**(length-2)
            checks += 1
    return checks


def constants():
    assert 32*2*16 == 1024
    assert 10+1024+F(1, 2) <= 2**11
    assert F(2**12*2**72, 2**96) == F(1, 2**12)
    assert 53+90+19 < 2**68
    assert F(1, 2**25)-F(1, 2**26) == F(1, 2**26)
    assert 211-237 == 271-297 == -26
    for n in range(4, 201):
        assert 2*n <= 4*(n-2)
        # e < 11/4. Bound exp(4 e n) by (11/4)^(11 n).
        assert 11**(11*n) <= 2**(17*n)*4**(11*n)
        assert 2**(42*n)*(4*n)**5*4**n*2**n*n**2*2**(17*n) <= 2**(90*n)
        assert (2*n)**2*n*4**(n-2)*2**(59*n)*(4*n)**3+2**(62*n) <= 2**(90*n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Double path identities and grid cells", *two_paths())
    print("Support sets, maps, mixed moments", *maps())
    print("Multiple components, triangles with stars, other graphs, markings", *marks())
    print("Two marked edge trace comparisons", traces())
    constants()
    print("Finite checks passed. The analytic proof requires separate review.")
