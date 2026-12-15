"""Exact finite checks for Notes 755-758. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def derivative_check(x, u, y, J):
    # Taylor coefficients of the density divided by its central value.
    # Each formal variable is truncated after its quadratic term.
    m = len(J)
    zero = (0,)*m
    one = {zero: F(1)}

    def add(a, b, c=1):
        v = a.copy()
        for h, b0 in b.items():
            v[h] = v.get(h, 0)+c*b0
        return {h: w for h, w in v.items() if w}

    def mul(a, b):
        v = Counter()
        for h, a0 in a.items():
            for j, b0 in b.items():
                l = tuple(c+d for c, d in zip(h, j))
                if max(l) <= 2:
                    v[l] += a0*b0
        return {h: w for h, w in v.items() if w}

    d = 1-sum(q*q for q in u)
    v = y-sum(a*b for a, b in zip(x, u))
    motion, offset = {}, {zero: v}
    for k, i in enumerate(J):
        h = tuple(int(k == j) for j in range(m))
        motion[h] = -2*u[i]/d
        motion[tuple(2*a for a in h)] = -1/d
        offset[h] = -x[i]
    power = inv = one
    log = {}
    for j in range(1, 2*m+1):
        power = mul(power, motion)
        inv = add(inv, power, (-1)**j)
        log = add(log, power, F((-1)**j, 2*j))
    log = add(log, mul(mul(offset, offset), inv), -1/(2*d))
    log = add(log, one, v*v/(2*d))
    assert zero not in log
    exp = term = one
    for j in range(1, 2*m+1):
        term = {h: w/j for h, w in mul(term, log).items()}
        exp = add(exp, term)
    lhs = 2**m*exp.get((2,)*m, F(0))

    # Independently apply the spatial differential operator in Note 755.
    normal = [F(1), -v/d]
    for j in range(1, 4*m):
        normal.append((-v*normal[-1]-j*normal[-2])/d)
    rhs = 0
    for c in product(range(3), repeat=m):
        rhs += normal[2*m+sum(c)]*prod(
            comb(2, a)*u[i]**a*(x[i]**2-1, x[i], 1)[a]
            for a, i in zip(c, J))
    assert lhs == rhs and isinstance(lhs, F)
    return int(lhs != 0)


def derivatives():
    tests = nonzero = 0
    for k in (2, 3, 4):
        for n in range(3):
            x = [F(3*i-1-n, 3) for i in range(k)]
            u = [F((i+n) % 5-2, 11) for i in range(k)]
            for omitted in (None, 0, k-1):
                J = [i for i in range(k) if i != omitted]
                nonzero += derivative_check(x, u, F(n-1, 4), J)
                tests += 1
    print("Exact density derivatives, tests and nonzero values", tests, nonzero)


def subsets(mass):
    return [(mask, tuple(i for i in range(len(mass)) if mask >> i & 1),
             sum(t for i, t in enumerate(mass) if mask >> i & 1))
            for mask in range(1, 2**len(mass))]


def pivotal():
    tests = support = checks = 0
    for mass in ((1, 2, 3), (4, 1, 1), (1, 1, 2, 2), (3, 2, 1, 1),
                 (1, 1, 1, 1, 1), (1, 2, 1, 1, 2)):
        n = len(mass)
        b, h = sum(mass), min(mass)
        fam = subsets(mass)
        signs = [(-1)**(n-len(I)) for _, I, _ in fam]
        for p in product(range(1, b+2), repeat=n):
            tests += 1
            success = [mask for mask, I, v in fam if all(p[i] <= v for i in I)]
            value = sum(sign for sign, (mask, I, v) in zip(signs, fam)
                        if any(mask & s == s for s in success))
            if not value:
                continue
            support += 1
            assert max(p) <= b
            for a in range(n):
                if mass[a] != h:
                    continue
                assert p[a] <= h or any(
                    a in I and v >= 2*h and p[a] <= v and
                    any(i != a and v-h < p[i] <= v for i in I)
                    for mask, I, v in fam if mask in success)
                checks += 1
    print("Exact pivotal grids, nonzero differences, minimum labels",
          tests, support, checks)


def accepted(fam, p):
    return not any(all(p[i] <= v for i in I) for _, I, v in fam)


def eliminate():
    maps = cells = 0
    for m, core, other in ((9, (1, 2, 1), (1, 1, 1)),
                            (10, (2, 1, 1), (1, 2)),
                            (9, (1, 2, 1, 1), (1, 1))):
        # Independently enumerate the uniform p-value grid and the random map.
        s = core+other
        empty = m-sum(s)
        r = len(core)
        weights = s+(empty,)
        hist = Counter()
        for arrow in product(range(len(weights)), repeat=len(other)):
            w = list(core)
            for i, a in enumerate(other, r):
                used = set()
                while r <= i < len(s) and i not in used:
                    used.add(i)
                    i = arrow[i-r]
                if i < r:
                    w[i] += a
            hist[tuple(w)] += prod(weights[i] for i in arrow)
            maps += 1
        assert sum(hist.values()) == m**len(other)
        full = subsets(s)
        law = [(subsets(w), F(empty*count, m-sum(w))) for w, count in hist.items()]
        grid = range(1, m+1)
        for p in product(grid, repeat=r):
            left = sum(accepted(full, p+q) for q in product(grid, repeat=len(other)))
            right = sum(weight for fam, weight in law if accepted(fam, p))
            assert left == right
            cells += 1
    print("Exact deletion, maps and fixed core grids", maps, cells)


def exponents():
    xi = F(1, 128)
    for k in range(2, 1001):
        assert F(3*k, 4)-xi-1 >= F(k-1, 16)
        assert k-2+F(1, 8)-k*xi >= F(k-1, 16)
        assert k-2+F(1, 8) >= F(k-1, 16)
    print("Exact exponent checks for k from 2 through 1000")


if __name__ == "__main__":
    derivatives()
    pivotal()
    eliminate()
    exponents()
