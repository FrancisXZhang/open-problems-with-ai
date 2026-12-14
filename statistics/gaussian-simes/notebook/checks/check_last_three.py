"""Finite checks for the last three Gaussian Simes ranks. Notes 570 to 572."""

from fractions import Fraction as Q
from itertools import product
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

ctx.prec = 110
o = arb(1)
rt = arb(2).sqrt()
den = (2 * arb.pi()).sqrt()


def G(x):
    return (x / rt).erfc()


def Phi(x):
    return 1 - G(x) / 2


def phi(x):
    return (-x * x / 2).exp() / den


def z(v):
    return rt * v.erfcinv()


def constants():
    a = arb(".001")
    assert phi(a) * 2 > arb(".5") and G(arb(".7")) < arb(".49")
    assert 1 - (a * a + arb(".7") ** 2) * 2 / 3 > arb(".6")
    assert arb(".15") > o / 8 and (a * a).exp() < 2
    assert ((-a * a) / 2).exp() > arb(".99")
    assert arb(".99") * (Phi(arb(".85")) - Phi(arb(".4"))) > arb(".075")
    assert 4**3 * arb(-32).exp() < o / 10**6
    assert (o / 200).sqrt() + o / 400 < arb(".074")
    tv = (
        (a / 20) ** 2 / arb(".92") + arb(".074") ** 2 / (2 * arb(".92") ** 2)
    ).sqrt() / 2
    assert tv < arb(".03")
    assert phi((arb(".7") + a) / (1 - o / 400).sqrt()) > arb(".25")
    assert G(arb(".7") / arb(".9")) > arb(".4")
    S = Q(1, 400)
    assert S / 4 > Q(1, 10**6) + (1 + 16 * S) / 4096 and Q(1, 4) > Q(16, 4096)
    assert Q(4, 10) > Q(1, 10**6) + (1 + 16 * S) / 4096
    assert 1 - Q(27, 64) - Q(101, 400) > Q(32, 100)
    assert 4 * Q(29, 100) > 1 + (1 + 16 * S) / 4096
    print("Tail, overlap, covariance and conditional density constants passed.")
    h = o / 128
    assert o / 20 + rt * h < arb(".07")
    assert z(o / 2) > arb(".67")
    assert 4 * G(arb(".24") / (rt * h)) < arb(".012")
    assert arb(".99") * (Phi(arb(".50")) - Phi(arb(".30"))) > arb(".06")
    assert a < h / 4
    assert arb("1.07") * a / arb(".30") < arb(".004")
    assert 1 - arb(".07") ** 2 - arb(".004") ** 2 > arb(".99") ** 2
    p = Phi(arb(".669")) - o / 2
    assert p > arb(".2") and 2 * p - 2 * a / (den * arb(".99")) > arb(".2")
    print("Two-pair bounds passed.")


def counting():
    # Labels 0,1,2,3 indicate <=gamma, (gamma,beta], (beta,alpha], >alpha.
    count = 0
    for m in range(4, 41):
        for n3 in range(m + 1):
            for n2 in range(m + 1 - n3):
                for n1 in range(m + 1 - n3 - n2):
                    n0 = m - n1 - n2 - n3
                    V = n3 >= 1 and n3 + n2 >= 2 and n3 + n2 + n1 >= 3
                    assert V == (n0 < m - 2 and n0 + n1 < m - 1 and n0 + n1 + n2 < m)
                    if n3:
                        b = n2 + n3 - 1
                        assert V == (b >= 1 and b + n1 >= 2)
                        if b == 1:
                            assert V == (n0 != m - 2)
                    count += 1
    print(count, "rank count vectors checked for m from 4 to 40.")

    def V(u):
        p = sorted(u)
        return all(v > i for i, v in enumerate(p) if i >= 1)

    for u in product(range(5), repeat=4):
        # 0,1,2,3,4 encode the four intervals up to kt and the rest.
        i, j, k, l = u
        w = i, i, k, k
        assert V(w) == (i >= 2 and k >= 2 and max(i, k) == 4)
        if abs(i - j) <= 1 and abs(k - l) <= 1 and not V(u):
            assert not V(w)
        if i == 3 and j == 4 and k in (2, 3):
            assert V(u) and not V(w)
    print("All 625 four-test bin assignments passed.")


if __name__ == "__main__":
    constants()
    counting()
