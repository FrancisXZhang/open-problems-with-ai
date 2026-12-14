"""Exact finite checks for Notes 650-652. No asymptotic claims."""
from fractions import Fraction as F
from itertools import combinations, product


def density_derivatives():
    # Divide the differentiated integrand by the original integrand.
    # H is a common endpoint, v and z are the atom time and slack.
    params = (F(1, 7), F(1, 3), F(1, 2), F(5, 6), F(3, 2))
    count = 0
    for a, c, other in product(params, params, (F(0), F(2, 3))):
        H = a+c+other
        for i, j in product(range(1, 13), repeat=2):
            if i+j > 13:
                continue
            v, z = F(i, 13), F(j, 13)
            dh = H+1/a-a/v
            dc = H-c/z
            dhh = dh**2+1-1/a**2-1/v
            dcc = dc**2+1-1/z
            n = dc+1/c-dh
            boundary = (dhh-dcc)/2-dc/c+H*n
            flux = (a*a/v**2-3/v-c*c/z**2+3/z)/2
            assert boundary == flux
            count += 1
    print("Exact second-derivative and boundary-flux comparisons", count)


def atom_interval():
    # Ordered positions lie on a grid of denominator 18. The selected
    # atom is at index 0, with varying mass v. Other tests can be tied.
    count = strict_later = tied = 0
    for p, q, r in product((3, 6, 9, 12, 15), repeat=3):
        for x, y in product((1, 2, 4), repeat=2):
            ps = p, q, r
            base = [t-x*(q <= t)-y*(r <= t) for t in range(19)]
            if min(base[1:p], default=1) <= 0:
                continue
            cut = min(base[p:])
            if cut <= 0:
                continue
            strict_later += (cut < base[p])
            tied += (p == q or p == r)
            for v in range(1, 19):
                masses = v, x, y
                # Independent subset criterion. A fourth, specified
                # test, if inserted, takes the same p-value as index 0.
                rows = [(max(ps[i] for i in I), sum(masses[i] for i in I))
                        for size in (1, 2, 3)
                        for I in combinations(range(3), size)]
                accepted = all(a > b for a, b in rows)
                assert accepted == (v < cut)
                for s in (1, 2, 4, 7):
                    trigger = (p <= s or any(max(a, p) <= s+b for a, b in rows))
                    assert (accepted and trigger) == (cut-s <= v < cut)
                    count += 1
    assert strict_later and tied
    print("Exact insertion interval decisions", count,
          "tables with a strictly later minimum", strict_later,
          "tables with ties at the atom", tied)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to keep assertions active")
    density_derivatives()
    atom_interval()
