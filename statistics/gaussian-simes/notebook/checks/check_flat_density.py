"""Finite integer checks of Note 340, all support sizes by permutation symmetry."""
import itertools
from math import prod

count = tests = 0
for m in range(2, 7):
    for a,b in [(1,20), (1,4), (2,3)]:
        # Each subinterval width is a/(b*m), integer weights scale by b*m.
        # The outside atom has weight -a*m for the signed contrast.
        totals = [[0]*(m+1) for _ in range(m+1)]
        for cell in itertools.product(range(m+1), repeat=m):
            count += 1
            k = next((k for k, j in enumerate(sorted(cell),1) if j < k), 0)
            if k == 0:
                continue
            num = prod(a if j < m else (b-a)*m for j in cell)
            for d,j in enumerate(cell):
                if j==m:
                    num = (num//((b-a)*m))*(-a*m)
                totals[d+1][k] += num
        assert sum(totals[1]) == a*(b*m)**(m-1)
        for d in range(2,m+1):
            assert sum(totals[d])==0
            tests += 1
print("340: checked",count,"ordered grid cells,",tests,"zero coefficients")


def accept(bins):
    """Bins are numbered 1 to m, with m+1 denoting the outside atom."""
    return int(all(b > j for j, b in enumerate(sorted(bins), 1)))


def mass(bins, reserve):
    return max([reserve] + [j for j, b in enumerate(sorted(bins), 1 + reserve)
                            if b <= j])


# Check the exact single-pair identity of Notes 107 and 347, coefficient
# by coefficient on symmetrized contrasts (delta_i-delta_out)(delta_j-delta_out).
# Left hand side enumerates the acceptance rule without conditioning on U,W.
from math import factorial, lcm, comb
from collections import Counter

coeffs = cells = 0
for m in range(2, 8):
    out = m + 1
    den = lcm(*range(1, m + 1))
    for a, b in ((1, 20), (1, 4), (2, 3)):
        left, right = Counter(), Counter()
        w2 = 0
        for ext in itertools.combinations_with_replacement(range(1, m + 2), m - 2):
            mult = factorial(m - 2) // prod(factorial(v) for v in Counter(ext).values())
            weight = mult * prod(a if i <= m else (b - a) * m for i in ext)
            cells += mult
            u, w = mass(ext, 1), mass(ext, 2)
            assert 1 <= u < w <= m
            if w == 2:
                w2 += weight
            for i in range(1, m + 1):
                for j in range(i, m + 1):
                    def f(x, y):
                        return accept(ext + (x, y))
                    left[i, j] += weight * den * (f(i, j) - f(i, out)
                                                   - f(out, j) + f(out, out))
                    right[i, j] += weight * ((den // u) *
                        (int(i <= u and j <= w) + int(j <= u and i <= w))
                        - 2 * (den // w) * int(max(i, j) <= w))
        assert left == right
        assert w2 * (m * b - 2 * a) == m * (b - a) * (m * b - 2 * a)**(m-2)
        coeffs += comb(m + 1, 2)
print("347: checked", cells, "ordered external cells and", coeffs,
      "symmetric pair contrasts")


# For every graph on up to six labelled vertices, count the selected
# edges over all perfect or near-perfect matchings, and count ordered
# pairs of disjoint edges by two different methods.
graphs = 0
for k in range(2, 7):
    edges = list(itertools.combinations(range(k), 2))
    single = [1 << i for i in range(len(edges))]
    disjoint = [sum(bit for bit, (i, j) in zip(single, edges)
                    if i not in pair and j not in pair) for pair in edges]
    matching = set()
    for order in itertools.permutations(range(k)):
        mask = sum(single[edges.index(tuple(sorted(pair)))]
                   for pair in zip(order[::2], order[1::2]))
        matching.add(mask)
    for g in range(1 << len(edges)):
        graphs += 1
        e = g.bit_count()
        counts = sum((g & p).bit_count() for p in matching)
        assert counts * (k - int(k % 2 == 0)) == e * len(matching)
        assert counts * k >= e * len(matching)
        pairs = sum((g & line).bit_count() for bit, line in zip(single, disjoint)
                    if g & bit)
        deg = Counter(x for bit, edge in zip(single, edges) if g & bit for x in edge)
        assert pairs == e*(e-1) - sum(d*(d-1) for d in deg.values())
        assert pairs >= e*(e - 2*k + 3)
print("342, 345: checked", graphs, "labelled simple graphs")


# Compare the weighted degree estimates in Note 346 on all symmetric
# matrices of order 4 with zero diagonal and entries in {0,...,4}.
matrices = 0
for values in itertools.product(range(5), repeat=6):
    r = [[0]*4 for _ in range(4)]
    for (i,j), x in zip(itertools.combinations(range(4),2), values):
        r[i][j] = r[j][i] = x
    M, S = max(map(sum, r)), 2*sum(x*x for x in values)
    cubic = quadratic = 0
    for i,j,k in itertools.permutations(range(4),3):
        x,y,z = r[i][j], r[i][k], r[j][k]
        quadratic += x*(y+z)
        cubic += x*(y+z)*(x+y+z)
    assert cubic <= 6*M*S and quadratic <= 8*S
    matrices += 1
print("346: checked", matrices, "nonnegative weighted arrays")
