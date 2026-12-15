"""Finite rational tests of Notes 869-872. Assertions must be enabled."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod


def path_integrals():
    count = 0
    for t in ((1, 1, 1), (1, 2, 3, 5), (8, 4, 2, 1, 1, 1), (1, 2, 1, 3, 1)):
        den = sum(t)+1
        d2 = F(1+sum(v*v for v in t), den**2)
        for mask in range(1 << len(t)):
            masses = tuple(F(v, den) for i, v in enumerate(t) if mask >> i & 1)
            poly = [F(1)]
            for x in masses:
                nxt = poly+[F(0)]
                for i, a in enumerate(poly):
                    nxt[i+1] += x*a
                poly = nxt
            integral = sum(factorial(i)*a for i, a in enumerate(poly))
            direct = sum(prod(seq) for k in range(len(masses)+1)
                         for seq in permutations(masses, k))
            assert direct == integral
            assert direct**2*d2 <= 9**2
            count += 1
    return count


def Q(t, data, b):
    q = b+sum(t)
    while True:
        keep = b+sum(w for w, x in zip(t, data) if x <= q)
        if keep == q:
            return q
        assert keep < q
        q = keep


def recursion():
    # Rational tilted distributions whose CDF dominates the identity.
    tables = cells = nontrivial = 0
    for den, t, p, a in ((8, (1, 1, 2), 2, 1), (9, (2, 1, 1), 2, 2),
                         (10, (1, 1, 1, 2), 3, 1), (12, (1, 3, 4), 2, 1)):
        D = den*(den+1)
        for mode in (0, 1, 2):
            law = [[den+1 if mode == 0 or (mode == 2 and j % 2) else 2*(den-i)
                    for i in range(den)] for j in range(len(t))]
            assert all(sum(row) == D for row in law)
            for b in range(p, den-sum(t)+1):
                left = constant = right = upper = 0
                for x in product(range(1, den+1), repeat=len(t)):
                    cells += 1
                    weight = prod(law[j][u-1] for j, u in enumerate(x))
                    gap = Q(t, x, p)-Q(t, x, p-a)
                    left += weight*gap*(den-Q(t, x, b))
                    constant += weight*gap*(den-b-sum(t))
                for j, w in enumerate(t):
                    nt = t[:j]+t[j+1:]
                    ntab = law[:j]+law[j+1:]
                    for y in product(range(1, den+1), repeat=len(nt)):
                        wt = prod(row[v-1] for row, v in zip(ntab, y))
                        gap = Q(nt, y, p)-Q(nt, y, p-a)
                        level = Q(nt, y, b+w)
                        right += w*wt*gap*sum(law[j][level:])
                        upper += w*wt*gap*(den-level)*(D//den)
                assert left == constant+right <= constant+upper
                if mode == 0:
                    assert right == upper
                nontrivial += right < upper
                tables += 1
    assert nontrivial > 0
    return tables, cells, nontrivial


def change(s, u, cap):
    p = [cap]
    factors = []
    for j in range(len(s)-1, -1, -1):
        x = sum(s[:j+1])
        factors.append(p[-1]-x)
        p.append(x+u[j]*factors[-1])
    return p[:0:-1], factors[::-1]


def normalized_domains():
    checks = 0
    for slack in (F(1, 8), F(1, 10**40)):
        for k in range(1, 5):
            t = tuple((1-slack)*F(2*i, k*(k+1)) for i in range(1, k+1))
            for s in permutations(t):
                for u in product((F(1, 3), F(2, 3)), repeat=k):
                    p, base = change(s, u, 1)
                    assert base[-1] == slack
                    rad = [x/(64*k) for x in p]
                    star, major = change([x+y for x, y in zip(s, rad)], u, 2)
                    assert all(x <= v <= 3*x for x, v in zip(p, star))
                    assert major[-1] >= F(1, 2)
                    for signs in product((-1, 1), repeat=k):
                        inp = [x+e*y for x, y, e in zip(s, rad, signs)]
                        q, perturbed = change(inp, u, 1)
                        assert all(abs(v-x) <= x/64 for x, v in zip(p, q))
                        assert abs(prod(perturbed[:-1])) <= 2*prod(major)
                        checks += 1
    return checks


def constants():
    assert 16*16+3 <= 512
    assert F(2*512, 4096) == F(1, 4)
    assert 2*256*4*2**15*16*3 <= 2**32
    assert 64*36*6 <= 2**15
    assert F(1, 2**24)*8 < F(1, 2**16)
    assert 2**20*factorial(4)*2**40*16 <= 2**132
    assert 211-227 == -16
    assert F(1, 2**15)-F(1, 2**16) == F(1, 2**16)
    count = 0
    for m in range(1, 6):
        for weights in product(range(1, 4), repeat=m):
            v = F(sum(x*x for x in weights), sum(weights)**2)
            for a in (F(1, 2), F(1, 1)/(1+v), 1-F(1, 10**40)):
                d2 = (1-a)**2+a*a*v
                assert d2 == (1+v)*(a-1/(1+v))**2+v/(1+v)
                assert d2 >= v/(1+v) >= F(1, m+1)
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Path integrals", path_integrals())
    print("Complement recursions, cells, strict cases", *recursion())
    print("Normalized Jacobian corner comparisons", normalized_domains())
    print("Weight and level combinations", constants())
    print("Finite checks passed. The analytic proof requires separate review.")
