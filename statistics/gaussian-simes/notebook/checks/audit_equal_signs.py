"""Exact arithmetic for selected constants and sign sums in Notes 805-815.

The sign examples fix the excesses. They check algebra and kernel comparisons,
not the continuous distributions of the excesses or a full Simes inequality.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb


def constants():
    C = 2**38
    theta = F(1, 4096)
    assert F(1, 4)/theta == 1024
    assert C*theta**2 == 2**14
    assert 2**33 == C//32 and C//1024**2 == 2**18
    assert 32 < C*theta**2*2**33
    assert 128*(1/(4*C*theta**2*2**33)+F(1, 2**66)) < F(1, 2)
    assert 15*theta < 1
    assert ((1-theta)**2-(1-3*theta/2)**2)/4 >= theta/5
    assert 512*theta**2 < theta/5 < F(1, 2)
    assert F(1, 1+9*18) > F(1, 200)
    assert F(2*1024+2, C) < F(1, 2)
    assert theta**2/800 > F(6, C)
    assert F(3, 128+3) >= F(1, 64)
    assert 512*theta**2+(1-theta/2)**2/2 < (1-theta/8)**2/2
    # Comparing the quadratic and linear criteria.
    assert 274877*10**6 < C < 274878*10**6
    assert 4*68 == 272 and 2*272 < 10**6
    assert 240*(16+2) == 4320 < 10**6


def layers():
    groups = sign_rows = pairs = 0
    for N in range(2, 14):
        d = (0,)+tuple(1+(5*i+N) % 9 for i in range(1, N))
        H, H2 = sum(d), sum(x*x for x in d)
        count = Counter()
        for eps in product((-1, 1), repeat=N):
            m = sum(eps)
            B = sum(a*b for a, b in zip(eps, d))
            for key, value in enumerate((1, eps[0], B, eps[0]*B, B*B)):
                count[m, key] += value
            sign_rows += 1
        for m in range(-N, N+1, 2):
            c, e, b, eb, b2 = (count[m, j] for j in range(5))
            assert c == comb(N, (m+N)//2)
            assert e*N == c*m and b*N == c*m*H
            assert eb*N*(N-1) == c*(m*m-N)*H
            assert b2*N*(N-1) == c*(N*(N-1)*H2+(m*m-N)*(H*H-H2))
            assert (b2*N*N-c*m*m*H*H)*(N-1) == c*(N*N-m*m)*(N*H2-H*H)
            groups += 1
            if 0 <= m < N:
                assert count[m+2, 0]*(N+m+2) == count[m, 0]*(N-m)
                pairs += 1
        first = 1 if N % 2 else 2
        assert 2*count[first, 0] >= count[N % 2, 0]
        if N % 2:
            assert 3*count[3, 0] >= count[1, 0]
    return groups, sign_rows, pairs


def layer_counts():
    checks = 0
    # Check exact endpoints a=j/4 and an interior point of each cell.
    # For each parity the allowed m are spaced by 2.
    for j in range(4, 4097):
        for a in (F(j, 4), F(2*j+1, 8)):
            for parity in (0, 1):
                lower = -(-(2*a-parity)//2)
                upper = (4*a-parity)//2
                assert upper-lower+1 >= a/2
                checks += 1
    return checks


SCALE = 10**75


@lru_cache(None)
def gaussian(a, denom):
    # Enclose exp(-a^2/(2 denom^2)) by the alternating series, then square.
    x = F(a*a, 2*denom*denom)
    squarings = 0
    while x > 1:
        x /= 2
        squarings += 1
    term = F(1)
    lower = 0
    for k in range(60):
        lower += term.numerator*SCALE//term.denominator
        term *= -x/(k+1)
    upper = lower+60+(-(-term.numerator*SCALE//term.denominator))
    assert 0 <= lower <= upper
    for _ in range(squarings):
        lower = lower*lower//SCALE
        upper = -(-upper*upper//SCALE)
    return lower, upper


def sign_samples():
    rows = positive = negative = swaps = 0
    T = 2**21
    for N in range(2, 12):
        assert T*T >= (N+1)*2**38
        d = (0,)+tuple(1+((3*i+N) % 4) for i in range(1, N))
        for z in (T//8, T, 4*T):
            # y is x/z. All coordinate values use units 1/z.
            for y in sorted({1, 2, N}):
                x = y*z
                P = I = 0
                difference = [0]*N
                for eps in product((-1, 1), repeat=N):
                    total = sum(e*(z*z+j) for e, j in zip(eps, d))
                    lo, hi = gaussian(abs(x*z-total), z*T)
                    P += lo
                    I += lo if eps[0] > 0 else -hi
                    for index in range(1, N):
                        coeff = eps[index]-eps[0]
                        difference[index] += coeff*(hi if coeff > 0 else lo)
                    if eps[0] > 0 and total-z*z > x*z:
                        negative += 1
                    rows += 1
                assert I > 0 and P > 0
                for index in range(1, N):
                    # Upper enclosure on the left, lower on the right of Note 810.
                    assert difference[index]*T*T*z <= 2*x*d[index]*P
                    swaps += 1
                positive += 1
    assert negative and positive
    return rows, positive, negative, swaps


if __name__ == "__main__":
    assert __debug__
    constants()
    print("Rational constant comparisons passed.")
    print("Layers, sign vectors, adjacent ratios:", layers())
    print("Parity interval checks:", layer_counts())
    print("Kernel rows, positive sums, negative sign pairs, exchange checks:", sign_samples())
    print("Finite checks only. Continuous estimates require independent review.")
