"""Independent groups with unrestricted internal rank and size.

Python 3.10+, python-flint 0.9.0. See Notes 1082-1084.
Rows are (level cap, absolute correlation, group count cap, inverse
minimum group weight, U, B). No restriction on minimum individual weight.
"""
from check_first_level import A, ctx, phi, tail, hazard, normal, root, short

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec = 160
starts = {".05": "1.9599", ".10": "1.6448", ".50": "0.6744"}
rows = [
    (".05", ".82", 2, 2, "2.84", "3.21"),
    (".05", ".83", 4, 4, "3.07", "3.43"),
    (".05", ".84", 7, 7, "3.24", "3.60"),
    (".05", ".85", 12, 12, "3.40", "3.75"),
    (".05", ".86", 24, 24, "3.60", "3.94"),
    (".05", ".87", 45, 45, "3.76", "4.08"),
    (".05", ".88", 100, 100, "3.95", "4.26"),
    (".05", ".89", 200, 200, "4.12", "4.42"),
    (".05", ".90", 550, 550, "4.34", "4.64"),
    (".05", ".91", 1800, 1800, "4.60", "4.89"),
    (".05", ".92", 7200, 7200, "4.88", "5.16"),
    (".05", ".93", 45000, 45000, "5.23", "5.49"),
    (".05", ".94", 500000, 500000, "5.66", "5.91"),
    (".05", ".95", 10**7, 10**7, "6.19", "6.43"),
    (".05", ".96", 10**9, 10**9, "6.93", "7.15"),
    (".05", ".97", 10**12, 10**12, "8.00", "8.20"),
    (".05", ".98", 10**19, 10**19, "9.80", "9.97"),
    (".05", ".99", 10**40, 10**40, "13.85", "13.98"),
    (".05", ".84", 2, 100, "4.03", "4.36"),
    (".05", ".85", 2, 10000, "5.09", "5.39"),
    (".05", ".88", 2, 10**16, "9.17", "9.39"),
    (".05", ".90", 2, 10**32, "12.68", "12.86"),
    (".05", ".90", 10, 10**24, "11.03", "11.22"),
    (".05", ".90", 100, 10**12, "7.97", "8.20"),
    (".05", ".95", 2, 10**200, "30.82", "30.91"),
    (".10", ".87", 2, 2, "2.50", "2.86"),
    (".10", ".90", 20, 20, "3.27", "3.58"),
    (".10", ".95", 50000, 50000, "5.21", "5.46"),
    (".10", ".99", 10**27, 10**27, "11.26", "11.40"),
    (".50", ".98", 2, 2, "1.61", "1.83"),
    (".50", ".99", 90, 90, "3.06", "3.21"),
]


def tall(a, lo, B, eta, K, M, count):
    total = A(0)
    step = (B-lo)/count
    base = tail(a)
    for j in range(count):
        left = lo+j*step
        lower = tail(eta*(left+step))-M*tail(left)/base
        if lower > 0:
            assert lower < A(1)/2
            total += phi(root*(1-2*lower).erfinv())
    return total*step*K/(2*normal)


def check(row, n=512, k=384):
    level, c, count, M, lo, B = map(A, row)
    a = A(starts[row[0]])
    assert 2*tail(a) > level and a < lo and lo < B
    assert 2*c > 1 and c < 1 and count <= M and count >= 1
    sigma = (1-c*c).sqrt()
    eta = (1-c)/sigma
    k0 = sigma*hazard(a)
    K = 2*normal*c/sigma*k0/hazard(k0)
    assert lo*lo*(1-eta*eta) > a*hazard(a)
    P = (a*c/sigma)**2
    assert P > 2+(eta*B)**2
    loss = (hazard(a)+2*normal*count/c)*sigma/(a*c*c)*(-P/2).exp()
    J = short(a, c, B, eta, sigma, K, n, k)
    T = tall(a, lo, B, eta, K, M, 2*n)
    q = (1-level)*J.min(T)/loss
    assert q > A(201)/200, (row, q)
    print(*row, int((q*1000).lower().floor().unique_fmpz()), flush=True)


def bridge():
    # Extra finite comparisons for Notes 1085-1086.
    a = A(starts[".05"])
    assert A("2.33") < hazard(a) and hazard(a) < A("2.34")
    assert 2*normal > A(".79") and 2*normal < A(".80")
    for key, cap, t, r, minimum in [
        (".87", 45, A(1)/4, A(5)/2, 18),
        (".90", 550, A(1)/5, A(3), 200),
    ]:
        (row,) = [x for x in rows if x[:4] == (".05", key, cap, cap)]
        c, u, b = A(key), A(row[4]), A(row[5])
        eta2 = (1-c)/(1+c)
        assert a*c**2/(1-c*c) > r*hazard(a)
        assert (2+eta2*b*b)/(u*u*(1-eta2)) < t
        assert c*hazard(a) > 2
        assert 1+2*normal*cap/(c*hazard(a)) > minimum
    assert A("1.5").exp() < A("4.5")
    assert 100*(-A("1.25")).exp() < 30
    assert 2*A(".125").exp()*(1+A(".25")) < 4
    # The three explicit weight ranges in Note 1086.
    assert 20*13**3 < 45*10**3
    assert 550*20**5 > 4200*13**5
    assert A(1)+A(".4")*300 < 130
    assert 180*14**2 < 130*300
    assert 180 < 200
    print("Shift, moment and scaling constants verified.")


if __name__ == "__main__":
    print("level  c  groups  M  U  B  lower ratio in thousandths")
    for item in rows:
        check(item)
    print(f"Verified {len(rows)} sufficient conditions.")
    bridge()
