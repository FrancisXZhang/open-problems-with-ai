"""Exact checks accompanying Notes 788-796. Standard library, no random inputs."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial


def constants():
    # Only positive rational operations and one-sided exponential series.
    assert F(19, 48) < (F(8, 9)-F(1, 4))**2
    assert F(1, 4) + F(12, 11) < (2*(F(5, 6)-F(1, 4)))**2
    assert F(9, 8)*F(8, 9) == 1
    assert sum(F(11, 8)**k/factorial(k) for k in range(4)) > F(7, 2)
    assert 3*F(3, 7)*F(5, 6)*F(2, 7) == F(15, 49) < 1-F(3, 11)-F(5, 12)
    assert sum(F(3, 8)**k/factorial(k) for k in range(3)) > F(10, 7)
    assert sum(F(1, factorial(k)) for k in range(3)) > F(22, 9)
    assert 1+1+F(1, 2)*F(3, 2) < 3  # e: geometric bound from degree 2
    assert F(5, 28)*F(7, 10)*(F(3, 2)-F(1, 3)) < F(1, 6)
    assert F(3, 11)*F(11, 12) == F(1, 4)
    assert 2-F(2, 11)-4*F(1, 4) > 0  # after factoring out the edge weight
    d, t = F(2, 11), F(19, 100)
    assert d*(1+t*t) <= t and 2*t/(1-t) < 1
    assert t/(1-3*t) == F(19, 43) < F(1, 2)
    assert 1-d*t-d == F(431, 550) > F(11, 3)*(t/(1-3*t))**2


@lru_cache(None)
def gauss(x):
    # Enclose exp(-x^2/2), omitting the common normalizing factor.
    small = x*x/2/64
    assert 0 <= small <= 1
    series = sum((-small)**k/factorial(k) for k in range(18))
    upper = series + small**18/factorial(18)
    assert series > 0
    return series**64, upper**64


def kernels():
    small = large = neg = 0
    for u, v, y in product((F(i, 4) for i in range(1, 13)),
                            (F(i, 4) for i in range(1, 13)),
                            (F(i, 4) for i in range(17))):
        if v > u:
            continue
        lo = (gauss(u-v-y)[0]+gauss(u-v+y)[0]
              -gauss(u+v-y)[1]-gauss(u+v+y)[1])/2
        hi = (gauss(u-v-y)[1]+gauss(u-v+y)[1]
              -gauss(u+v-y)[0]-gauss(u+v+y)[0])/2
        d0 = (gauss(u-v)[0]-gauss(u+v)[1],
              gauss(u-v)[1]-gauss(u+v)[0])
        assert d0[0] > 0
        if hi < 0:
            neg += 1
        if u <= 1:
            rhs = (1-y*y)*gauss(F(1))[int(y <= 1)]*d0[int(y <= 1)]
            assert lo >= rhs
            small += 1
        if u >= 1:
            rhs = ((1-y/u)*gauss(u)[1]*d0[1] if y <= u
                   else -(y/u-1)*d0[0]/(2*gauss(u)[1]))
            assert lo >= rhs
            large += 1
    assert neg
    return small, large, neg


def memberships():
    # Integers are multiples of 1/10. The last test has a fixed, arbitrary p-value.
    masses = (1, 2, 1, 1)
    n = len(masses)
    fam = [(tuple(i for i in range(n) if (mask >> i) & 1),
            sum(a for i, a in enumerate(masses) if (mask >> i) & 1))
           for mask in range(1 << n)]

    def forced(p, add):
        return max((w+add, s) for s, w in fam if all(p[i] <= w+add for i in s))

    grids = cases = changes = 0
    for start in (1, 2):
        end = 3-start
        for p in product(range(1, 11), repeat=n):
            grids += 1
            w, selected = forced(p, start+end)
            u, _ = forced(p, start)
            assert w >= u+end
            assert all((i in selected) == (x <= w) for i, x in enumerate(p))
            assert not any(s and set(s).isdisjoint(selected)
                           and all(p[i] <= w+a for i in s) for s, a in fam)
            for i in selected:
                if i == n-1 or p[i] == 1:
                    continue
                moved = p[:i]+(p[i]-1,)+p[i+1:]
                assert forced(moved, start+end) == (w, selected)
                new, _ = forced(moved, start)
                assert u <= new < w
                changes += int(new != u)
                cases += 1
    assert changes
    return grids, cases, changes


def tree(n, code):
    deg = [1+code.count(i) for i in range(n)]
    remaining = deg.copy()
    edges = []
    for j in code:
        i = remaining.index(1)
        edges.append((i, j))
        remaining[i] -= 1
        remaining[j] -= 1
    edges.append(tuple(i for i in range(n) if remaining[i] == 1))
    r = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    for i, j in edges:
        r[i][j] = r[j][i] = F((-1)**(i+j), 4*max(deg[i], deg[j]))
    assert max(sum(map(abs, row))-1 for row in r) <= F(1, 4)
    return r, edges


@lru_cache(None)
def inverse(matrix):
    n = len(matrix)
    aug = [list(row)+[F(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for i in range(n):
        pivot = aug[i][i]
        assert pivot > 0
        aug[i] = [v/pivot for v in aug[i]]
        for j in range(n):
            if j != i and aug[j][i]:
                aug[j] = [a-aug[j][i]*b for a, b in zip(aug[j], aug[i])]
    return tuple(tuple(row[n:]) for row in aug)


def side(r, i, j):
    n = len(r)
    left = {i}
    for _ in range(n):
        left |= {v for k in left for v in range(n) if v != j and r[k][v]}
    a = tuple(sorted(left-{i}))
    b = tuple(sorted(set(range(n))-left-{j}))
    assert all(not r[k][v] for k in a for v in b+(j,))
    assert all(not r[i][v] for v in b)
    mat = tuple(tuple(r[k][v] for v in a) for k in a)
    prec = inverse(mat)
    for k, row in enumerate(prec):
        assert sum(map(abs, row))/row[k]-1 <= F(1, 3)
    p = tuple(r[i][k] for k in a)
    reg = [sum(x*y for x, y in zip(row, p)) for row in prec]
    assert all(sum(reg[k]*row[k] for k in range(len(a))) == p[l]
               for l, row in enumerate(mat))
    L = F(3, 2)*sum(map(abs, reg))
    tau2 = 1-abs(r[i][j])-sum(x*y for x, y in zip(reg, p))
    assert tau2 > 0 and L <= F(1, 2) and L**2 <= F(3, 11)*tau2
    return a, b


def bridges():
    trees = checks = 0
    for n in range(2, 7):
        seen = set()
        for code in product(range(n), repeat=n-2):
            r, edges = tree(n, code)
            seen.add(tuple(map(tuple, r)))
            for i, j in edges:
                assert side(r, i, j) == side(r, j, i)[::-1]
                checks += 2
        assert len(seen) == n**(n-2)
        trees += len(seen)
    return trees, checks


if __name__ == "__main__":
    assert __debug__
    constants()
    print("Scalar comparisons passed.")
    print("Kernel samples (small, large, strictly negative):", kernels())
    print("Boundary grids, internal moves, changed lower thresholds:", memberships())
    print("Labelled trees, directed checks:", bridges())
    print("Finite checks only. The proof for all inputs requires separate review.")
