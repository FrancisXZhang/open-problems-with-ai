"""Exact local checks for Notes 370-376. No certification of integrals or limits."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product, accumulate
from math import factorial, prod, lcm

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def palm():
    profiles = shifts = strict = 0
    for J in range(2, 7):
        base = lcm(*range(1, J+1))
        means = [F((2*i+J) % 5, 3) for i in range(J)]
        # Unnormalized joint Poisson weights, with possible empty bins.
        weights = [[x**n/factorial(n) for n in range(5)] for x in means]
        for counts in product(range(5), repeat=J):
            N = list(accumulate(counts))
            r = max([0]+[k for k, n in enumerate(N, 1) if n >= k])
            ell = max(k for k, n in enumerate(N, 1) if n >= k-1)
            profiles += 1
            mass = prod(w[n] for w, n in zip(weights, counts))
            total = 0
            for b in range(J):
                n = counts[b]
                if n == 0:
                    continue
                prev = max(k for k, c in enumerate(N, 1) if c-(k > b) >= k-1)
                assert (r > b) == (prev > b)
                if r > b:
                    assert r == prev
                    total += n*(base//r)
                smaller = [c-(b == i) for i, c in enumerate(counts)]
                assert n*mass == means[b]*prod(w[c] for w, c in zip(weights, smaller))
                shifts += 1
            assert total >= base*int(r > 0)
            assert (total > base) == (r == J and N[-1] > J)
            strict += total > base
            # Telescoping in the decreasing ranks, tested on a basis.
            for i in range(1, J+1):
                value = (i == J) + sum((ell < k)*(int(i == k-1)-int(i == k))
                                       for k in range(2, J+1))
                assert value == (i == ell)
    print(profiles, "Poisson count profiles,", shifts, "point removals,", strict, "cap excesses")


def exact_shares():
    count = pairs = 0
    for m in range(2, 10):
        base = lcm(*range(1, m+1))
        for marks in combinations_with_replacement(range(1, m+2), m):
            totals = [sum(x <= k for x in marks) for k in range(m+1)]
            rank = max(k for k in range(m+1) if totals[k] >= k)
            amounts = [max(k for k in range(1, m+1)
                           if totals[k]-(x <= k) >= k-1) for x in marks]
            assert sum(base//k for k, x in zip(amounts, marks)
                       if x <= k) == base*(rank > 0)
            # Inclusion-exclusion through cardinality two, with all inactive labels set to 1.
            active = [x for x in marks if x <= m]
            single = sum(x == 1 for x in active)
            low = single+sum(int(min(x, y) == 1 or max(x, y) <= 2)
                             -int(x == 1)-int(y == 1) for x, y in combinations(active, 2))
            assert len(active) >= 3 or low == int(rank > 0)
            count += 1
            if m <= 7:
                for i, j in combinations(range(m), 2):
                    ext = [c-(marks[i] <= k)-(marks[j] <= k) for k, c in enumerate(totals)]
                    u = max(k for k in range(1, m+1) if ext[k] >= k-1)
                    w = max(k for k in range(1, m+1) if ext[k] >= k-2)
                    assert u < w
                    assert amounts[i] == (w if marks[j] <= w else u)
                    assert amounts[j] == (w if marks[i] <= w else u)
                    pairs += 1
    print(count, "ordered profiles for the finite-rank identity,", pairs, "two-label comparisons")


def convex_steps():
    checked = 0
    for T in (10, 100, 1000, 10000):
        for kappa in (F(1, 4), F(1, 7), F(1, 32), F(1, 80)):
            theta = 1-F(16, T)/kappa
            if theta <= 0:
                continue
            score = theta*(1+F(1, T))+(1-theta)*(1-kappa/2)
            assert score <= 1-F(7, T)
            # For x=2/T, exp(x) <= 1/(1-x).
            assert score/(1-F(2, T)) < 1-F(1, T)
            checked += 1
    print(checked, "rational convex shifts")


def powers():
    for gamma in (F(1, 4), F(1, 5), F(1, 40), F(1, 10**6)):
        p, q = gamma/300, gamma/100
        assert p+q < gamma/40
        assert 2*gamma*(1-gamma/8) > gamma
        assert gamma-2*gamma/8 > gamma/2
        assert p+6*q/100 < q*(1-6*q/100)
        assert 2*p < gamma
    assert F(3, 1)/F("1.1") > 2
    assert 2*F(1, 8) + F(1, 4) < 1
    print("Exponent checks passed for the four indicated parameter choices")


def signed_cycles():
    checks = 0
    for m in range(2, 14):
        for e, f in combinations(combinations(range(m), 2), 2):
            assert any((e+f).count(i) % 2 for i in range(m))
            checks += 1
    print(checks, "mixed second-order terms with an odd coordinate")


def graphs():
    polynomials = 0
    pairs = 0
    for n, degree_count in product((5, 7, 11, 13), (3, 4)):
        m = n**degree_count
        # For each fixed label, its differences with all labels exhaust the field polynomials.
        squares = 0
        for coeff in product(range(n), repeat=degree_count):
            roots = 0
            for x in range(n):
                val = 0
                for digit in coeff:
                    val = (val*x + digit) % n
                roots += val == 0
            if any(coeff):
                assert roots < degree_count
            else:
                assert roots == n
            squares += roots**2
        assert n*squares == m*(2*n-1)
        assert F(squares, m*n*n) <= F(1, m)+F((degree_count-1)**2, n*n)
        polynomials += m
        pairs += m*m
    print(polynomials, "polynomial differences representing", pairs, "ordered pairs")


if __name__ == "__main__":
    palm()
    exact_shares()
    convex_steps()
    powers()
    signed_cycles()
    graphs()
