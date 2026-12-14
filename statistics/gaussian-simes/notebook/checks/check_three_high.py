"""Finite inequalities in the upper-level three-test argument."""

from flint import arb, ctx
from itertools import permutations, product
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")
ctx.prec = 110
O = arb(1)
rt = arb(2).sqrt()
pi = arb.pi()


def z(v):
    return rt * v.erfcinv()


def B(v):
    return (v / rt).erfc() / 2


def Phi(v):
    return 1 - B(v)


def coeff():
    for i, j, k in product(range(4), repeat=3):
        # 0,1,2,3 encode A,B,C,E in order.
        u = (i, j, k)
        E = u.count(3)
        accepted = int(all(x > l for l, x in enumerate(sorted(u))))
        ce = Fraction(u.count(2) * E, 2)
        reac = 0
        alt = 0
        for a, b, c in permutations(u):
            reac += Fraction((a == 3) * ((b == 1) - (b == 0)) * (c >= 2), 2)
            alt += Fraction((a == 3) * ((b == 3) * (c == 0) + (b == 2)), 2)
        ha = ce + int(E == 2 and u.count(0) == 1) + int(E == 3)
        assert alt + int(E == 3) == ha
        assert accepted == ha + reac
        # Expand L, replacing P(E_1) or P(E_2), and average.
        Q = 0
        for a, b in [(i, j), (j, i)]:
            Q += Fraction((b == 3) * (k == 2) - (a == 3) * (k == 1), 2)
            Q += Fraction(
                (a == 3) * ((b != 3) * (1 <= k <= 2) - (b < 2) + (b == 0) * (k == 3))
                + (b == 3) * (k == 3) * (a == 0),
                2,
            )
        # Orient both cross pairs towards the third coordinate using exchangeability.
        asym = Fraction(
            (i == 3) * (k == 2)
            + (j == 3) * (k == 2)
            - (k == 3) * ((i == 2) + (j == 2)),
            2,
        )
        assert Q == ha + asym - Fraction((i == 3) + (j == 3), 2)
    print("All 64 acceptance cells passed.")


def main():
    q = arb
    a, b, c = [z(q(i) / 10) for i in (9, 6, 3)]
    assert a < q(".126") and b < q(".525") and b - a > q(".398")
    assert z(2 * O / 3) > q(".430")
    assert z(O / 3) > q(".967") and c < q("1.037")
    assert (b * b + a * b + 2 * a * a) / 6 < q(".063")
    assert 2 / (2 * pi * O.exp()).sqrt() < q(".485")
    print("Quantile and normal density bounds passed.")
    u = q(".93")
    assert (-q(".063") * u / (1 - u)).exp() / (1 - u).sqrt() > 1 + q(".43") * u + q(
        ".23"
    ) * u * u
    assert 1 - q(".265") ** 2 < q(".93")
    for i in range(175, 265):
        s = q(i) / 1000
        S = q(i + 1) / 1000
        assert 2 * B(q(".126") / s) - B(q(".398") / S) - B(q(".430") / S) > q(".44")
    print("Middle-band lower bounds passed on 90 intervals.")

    def w(v):
        return (1 - v / 3) / (1 - v - 2 * (v / 3) ** q("1.5"))

    assert (w(O / 4) - 1) * 4 < q("1.25")
    assert q(".30") * q(".485") * q("1.25") / 2 < q(".129")
    for i in range(25, 70):
        l = q(i) / 100
        v = q(i + 1) / 100
        for alpha, h in [(q(".93"), q(".1")), (O, q(".07"))]:
            assert q(".129") * l + q(".023") * l * l > h * (
                alpha - 6 * B(q("1.037") * w(v).sqrt())
            )
    print("Both level ranges passed on 45 intervals of squared correlation sum.")
    h = q(".175")
    assert 1 - q(".75") ** 2 < q(".662") ** 2
    assert B(q(".398") / h) + B(q(".430") / h) < q(".019")
    assert h * q(".126") / (1 + (1 - h * h).sqrt()) < q(".02")
    assert (-(q(".126") ** 2) / 2).exp() > q(".99")
    cost = q(".99") * q(".38") * h / q(".126") * (Phi(q(".85")) - Phi(q(".4")))
    assert cost > q(".075")
    assert q(".126") * q("1.75") / q(".4") < q(".552")
    assert 1 - q(".75") ** 2 - q(".552") ** 2 > q(".36") ** 2
    assert q(".75") * q(".126") + q(".85") < q(".967")
    assert Phi(q(".84")) - q(".5") > q(".29")
    assert Phi(q(".841")) + Phi(q(".967")) - 1 - 2 * q(".126") / (
        q(".36") * (2 * pi).sqrt()
    ) > q(".29")
    assert cost * q(".29") > q(".021")
    print("Nearly identical tests, residual and small-band bounds passed.")
    # Condition on test 1 in E and integrate the interval a..b versus b..c.
    for j in range(90, 100):
        lo = q(j) / 100
        hi = q(j + 1) / 100
        a = z(lo)
        b = z(2 * hi / 3)
        c = z(lo / 3)
        for i in range(175, 662):
            s = q(i) / 1000
            S = q(i + 1) / 1000
            f = 2 * (Phi((b - a) / S) + Phi((b + a) / S) - Phi(a / s) - Phi(c / s))
            assert f > q(".03"), (i, j, f)
    print("The C versus B comparison passed on 4,870 boxes.")


if __name__ == "__main__":
    coeff()
    main()
