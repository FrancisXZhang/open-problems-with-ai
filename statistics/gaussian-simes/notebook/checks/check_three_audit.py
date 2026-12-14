"""Local checks for the trivariate theorem. Run in the same folder as both interval scripts."""

from fractions import Fraction as Q
from itertools import product
from math import comb
import check_three_inner as inner
import check_three_outer as outer
from flint import arb, acb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 120
pi = arb.pi()
rt = arb(2).sqrt()
one = arb(1)


def G(x):
    return (x / rt).erfc()


def z(t):
    return rt * t.erfcinv()


def constants():
    a, b, c = [z(arb(i) / 60) for i in (3, 2, 1)]
    assert a > arb("1.95") and c > arb("2.39") and 1 / b**2 < arb("0.222")
    assert c - a < arb("0.44") and b - a < arb("0.17")
    assert 1 + arb("0.44") / arb("1.95") < arb("1.23")
    assert 1 + 2 * arb(25).log() / arb("2.39") ** 2 < arb("1.47") ** 2
    assert G(arb("2.39")) / 2 < arb("0.009") and G(arb("1.95")) / 2 < arb("0.026")
    g = (1 + (-(arb("1.95") ** 2) / 2).exp()) / (2 * pi).sqrt()
    assert arb(".44") * g < arb(".204") and arb(".17") * g < arb(".079")
    e = arb(2) / 5
    T = (
        (2 * one / 3) ** (1 + e)
        * ((2 * one / 3) ** e - (one / 3) ** e)
        / (1 - (one / 3) ** e)
    )
    assert T > arb("0.328") and T > (1 - T) * 3 / 7
    a = arb("1.95")
    p = arb(".27")
    assert 2 * arb(".13") / (1 - arb(".222") * arb(".13") ** 2) < p
    cost = (1 + 1 / a**2) * (p * p / 2 + rt * p) / (1 - rt * p / a**2)
    assert cost < arb(".60")
    print("Quantiles, tails, weak correlations and angular merger constants passed.")


def cells():
    G1 = [[1, 1, 1, 2], [1, 3, 1, 0], [1, 1, 1, 0], [2, 0, 0, 0]]
    G2 = [[1, 1, 1, 2], [1, 1, 1, 1], [1, 1, 1, 0], [2, 1, 0, 0]]

    def reject(*p):
        return int(any(a <= i for i, a in enumerate(sorted(p))))

    for p in product(range(4), repeat=3):
        x, y, z = p
        pairs = ((x, y), (y, z), (z, x))
        a, b, c = p.count(0), p.count(1), p.count(2)
        v = reject(*p)
        k = v - a + comb(a, 2) - comb(b, 2)
        assert (k > 0) == (a == 3 or (a == 0 and c >= 2 and b + c == 3))
        assert k <= int((y == z == 0) or (y, z) in [(2, 2), (2, 1), (1, 2)])
        # Average of merging x,y into x and merging them into y.
        m = 2 * v - reject(x, x, z) - reject(y, y, z)
        assert m <= int(tuple(sorted((x, y))) in [(0, 2), (0, 3), (1, 3)])
        for M in (G1, G2):
            assert 3 * v <= sum(M[i][j] for i, j in pairs)
    # Verify the six affine expressions on the space of exchangeable pair
    # cell masses with first three row sums 1. One point per basis vector.
    for k in range(7):
        a, b, c, d, e, f = [int(k == i) for i in range(6)]
        P = [[a, d, e], [d, b, f], [e, f, c]]
        P = [v + [1 - sum(v)] for v in P]
        P.append([P[i][3] for i in range(3)] + [0])

        def E(i, j):
            return sum(sum(row[j:]) for row in P[:i])

        aa, bb, cc, ab, ac, bc = (
            E(i, j) for i, j in [(1, 1), (2, 2), (3, 3), (1, 2), (1, 3), (2, 3)]
        )
        assert bb - 2 * ab == a - b
        assert 2 - aa - cc + 2 * ac == b + c + 2 * f
        assert cc - ac - bc == a + d - f - c
        assert ab + bc - ac == P[0][2] + P[0][3] + P[1][3]
        for M, rhs in (
            (G1, 2 - cc - 2 * aa - 2 * bb + 4 * ab + 4 * ac),
            (G2, -cc + 2 * ac + 2 * bc),
        ):
            assert (
                sum(M[i][j] * P[i][j] for i, j in product(range(4), repeat=2)) - 3
                == rhs
            )
    print("All 64 cells and the pair-probability coefficients passed.")


def audit():
    # Independent conditional-normal integral. Truncate at 12 and add the
    # entire possible omitted tail to the enclosure.
    count = 0
    for t in [one / 60, one / 3000, one / (3 * 10**10)]:
        b = z(2 * t)
        h = 1 / b**2
        for label in (180, 450, 790, 1120, 1400):
            u = arb(label) / 1000
            r = (1 - h * u * u) / (1 + h * u * u)
            s = (1 - r * r).sqrt()
            key = int((h * 10000).floor().unique_fmpz())
            p = []
            for (i, j), cf in zip(
                ((1, 1), (2, 2), (3, 3), (1, 2), (1, 3), (2, 3)),
                inner.coeff(key, key + 1),
            ):
                a, d = z(i * t), z(j * t)

                def fun(x, analytic):
                    y = r * x
                    return ((d - y) / (s * rt)).erf() * (-x * x / 2).exp() + (
                        (d + y) / (s * rt)
                    ).erf() * (-x * x / 2).exp()

                val = acb.integral(fun, a, 12) / ((2 * pi).sqrt() * t)
                assert val.imag.contains(0)
                e = val.real + arb(0).union(G(arb(12)) / t)
                assert e.rad() < arb("1e-15")
                lo, hi = inner.integrate(cf, 1000, 2, label)
                assert arb(lo[-1]) / inner.den < e < arb(hi[-1]) / inner.den
                p.append(e)
                count += 1
            if label >= 800:
                i = int((h * 100000).floor().unique_fmpz())
                D, W, *_ = outer.values(r, r, i, i + 1, 1 / u**2)
                scale = (r / (h * (1 + r))).exp() * t / (2 * s)
                assert p[1] - 2 * p[3] > D * scale
                assert 2 - p[0] - p[2] + 2 * p[4] < W * scale
    print(count, "conditional-normal integrals enclosed by angular bounds.")
    print("The two outer pair bounds also passed at six of these parameter points.")


if __name__ == "__main__":
    constants()
    cells()
    audit()
