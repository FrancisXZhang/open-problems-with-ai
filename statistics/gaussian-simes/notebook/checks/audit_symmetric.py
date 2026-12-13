"""Exact finite checks for notes 103--107. All arithmetic is integer or rational."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod


def verify_circular():
    cases = 0
    for r in range(8):
        for pts in combinations_with_replacement(range(6), r):
            # Circumference 30, distances are measured clockwise from x.
            for t in (1, 3, 5, 7, 10, 15, 30):
                cuts = sorted({0, 30} | {(5*p - j*t) % 30 for p in pts for j in range(r+1)})
                length = 0
                for a, b in zip(cuts, cuts[1:]):
                    distances2 = sorted((10*p - (a+b)) % 60 for p in pts)
                    if all(d > 2*(j+1)*t for j, d in enumerate(distances2)):
                        length += b-a
                assert length == max(30-r*t, 0)
                cases += 1
    print("circular starting intervals checked", cases)


def verify_thresholds():
    total = 0
    levels = [Q(1, 20), Q(1, 2), Q(9, 10), 1-Q(1, 10**12)]
    for m in range(2, 11):
        # Category m+1 is the residual interval (alpha,1].
        grouped = Counter()
        for cells in combinations_with_replacement(range(1, m+2), m-2):
            ways = factorial(m-2) // prod(factorial(z) for z in Counter(cells).values())
            def forced(h):
                return h + max([0]+[j for j, p in enumerate(cells, 1) if p <= j+h])
            a, l = forced(1), forced(2)
            accept = all(p > j for j, p in enumerate(cells, 1))
            grouped[a, l, cells.count(m+1), accept] += ways
            total += 1
        assert sum(grouped.values()) == (m+1)**(m-2)
        for alpha in levels:
            t = alpha/m
            delta = 1-alpha
            masses, accept_masses = Counter(), Counter()
            for (a, l, tail, ok), ways in grouped.items():
                mass = ways * t**(m-2-tail)*delta**tail
                masses[a, l] += mass
                if ok:
                    accept_masses[a, l] += mass
            assert sum(masses.values()) == 1
            assert sum(accept_masses.values()) == 1-(m-2)*t
            for l in range(2, m+1):
                w = l*t
                pw = comb(m-2, l-2)*w**(l-2)*(1-w)**(m-l)*delta/(1-w)
                for a in range(1, l):
                    cond = comb(l-2, a-1)*Q(a,l)**(a-1)*Q(l-a,l)**(l-1-a)/(l-a)
                    assert pw*cond == masses[a, l]
                    assert accept_masses[a, l] == masses[a, l]/a
                    assert accept_masses[a, l] == accept_masses[l-a, l]
                assert sum(accept_masses[a,l] for a in range(1,l)) == pw*Q(2,l)
    print("external sorted grid configurations checked", total, "at", len(levels), "levels")


def lower(vec, *args):
    out = list(vec)
    for i in args:
        out[i] -= 1
    return tuple(out)


def verify_ibp():
    # Integer off-diagonal entries here stand for formal Gaussian Wick contractions.
    # Dividing them by a large positive constant gives ordinary correlations.
    checked = 0
    signed = 0
    for n in range(3, 7):
        D = [[((i+j+3)*(i*j+2)) % 9 - 4 if i != j else 0 for i in range(n)] for j in range(n)]
        @lru_cache(None)
        def wick(nu):
            if not any(nu):
                return 1
            i = next(l for l in range(n) if nu[l])
            return sum(D[i][j]*nu[j]*wick(lower(nu, i, j)) for j in range(n) if j != i and nu[j])
        by_type = Counter()
        for nu in product((0, 2, 4, 6, 8), repeat=n):
            d = sum(nu)//2
            if d == 0 or d > 9:
                continue
            direct = wick(nu)
            repeated, distinct = 0, 0
            for i, j in product(range(n), repeat=2):
                if i == j or not (nu[i] and nu[j]):
                    continue
                factor = D[i][j]*nu[i]*nu[j]
                repeated += factor*D[i][j]*(nu[j]-1)*wick(lower(nu,i,i,j,j))
                for k in range(n):
                    if k not in (i,j) and nu[k]:
                        distinct += factor*D[i][k]*nu[k]*wick(lower(nu,i,i,j,k))
            assert 2*d*direct == repeated+distinct
            checked += 1
            signed += int(distinct < 0)
            by_type[tuple(sorted(nu))] += 1
        for kind, num in by_type.items():
            assert num == factorial(n)//prod(factorial(q) for q in Counter(kind).values())
    print("even Gaussian Wick identities checked", checked, "negative distinct-index terms", signed)


if __name__ == '__main__':
    verify_circular()
    verify_thresholds()
    verify_ibp()
