"""Finite independent-group sizes for Note 1079, python-flint 0.9.0.

The lower sum in check_first_level.short uses mu=0.34 and L=0.8.
"""
from check_first_level import A, hazard, tail, phi, short, normal, mu

if not __debug__:
    raise RuntimeError("Enable assertions.")

rows = [
    (".48", 4, "2.54"),
    (".50", 7, "2.73"),
    (".52", 10, "2.85"),
    (".55", 24, "3.11"),
    (".57", 40, "3.26"),
    (".60", 100, "3.51"),
    (".625", 225, "3.72"),
    (".65", 600, "3.96"),
    (".675", 1500, "4.18"),
    (".70", 5500, "4.46"),
    (".725", 20000, "4.73"),
    (".75", 100000, "5.05"),
    (".775", 800000, "5.43"),
    (".80", 10000000, "5.87"),
    (".825", 160000000, "6.31"),
    (".85", 10**10, "6.93"),
    (".875", 2*10**12, "7.64"),
    (".90", 5*10**15, "8.59"),
    (".925", 4*10**21, "10.04"),
    (".95", 10**33, "12.36"),
    (".975", 5*10**66, "17.53"),
    (".99", 10**167, "27.72"),
]


def check(row, n=256, k=192):
    c, d, B = row
    c, B = A(c), A(B)
    a = A("1.9599")
    level = A(1)/20
    N = d/(1-level)**2
    assert 2*tail(a) > level and a < B and N*tail(B) < tail(a)
    sigma = (1-c*c).sqrt()
    eta = (1-c)/sigma
    k0 = hazard(a)*sigma
    K = 2*normal*c/sigma*k0/hazard(k0)
    assert eta**2 + 2/B**2 < 1
    assert a/eta**2 > hazard(a)
    A0 = a/eta
    assert A0**2 > 1+(eta*B)**2
    E = hazard(a)*sigma*phi(A0)/(c*A0**2)*(1+(1-c)/(c*a*a))
    assert mu > A(".3399999") and mu < A(".3400001")
    J = short(a, c, B, eta, sigma, K, n, k)
    ratio = J/(N*E)
    assert ratio > A(201)/200, (row, ratio)
    print(row[0], d, row[2], int((1000*ratio).lower().floor().unique_fmpz()),
          flush=True)


if __name__ == "__main__":
    print("c  size  B  certified lower ratio in thousandths")
    for item in rows:
        check(item)
    print(f"Total: {len(rows)} strict comparisons.")
