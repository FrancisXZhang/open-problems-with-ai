"""Finite checks for Notes 818-822. Uses only integers and fractions.

The discrete p-values below test the algebra of forced masses, not the
Gaussian sign inequalities. Polynomial identities have degree at most two
in each of the six inputs. The analytic integral arguments need review.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial


def minus_half_twice(a, b, c, x, q, t):
    # Twice log density times determinant, up to the shared constant.
    return ((c*c-1)*x*x+(b*b-1)*q*q+(a*a-1)*t*t
            + 2*((a-b*c)*x*q+(b-a*c)*x*t+(c-a*b)*q*t))


def swaps():
    total = 0
    for a, b, c, x, q, t in product((-1, 0, 1), repeat=6):
        u = minus_half_twice(a, b, c, x, q, t)
        assert u-minus_half_twice(b, a, c, x, q, t) == (
            (q-t)*(a-b)*(2*x*(1+c)-(q+t)*(a+b)))
        assert u-minus_half_twice(c, b, a, x, q, t) == (
            (x-t)*(a-c)*(2*q*(1+b)-(x+t)*(a+c)))
        total += 1
    return total


def maximal(weights, values, offset):
    n = len(values)
    winners = set()
    for m in range(1, n+1):
        for s in combinations(range(n), m):
            level = offset + sum(weights[i] for i in s)
            if all(values[i] <= level for i in s):
                winners.update(s)
    mass = offset + sum(weights[i] for i in winners)
    assert all(values[i] <= mass for i in winners)
    return mass, winners


def pooling():
    # Integers are in units of 1/N. Each column of each law is a permutation.
    N = 11
    laws = ((1, 0, 1, 0), (3, 4, 7, 9), (10, 10, 2, 1), (5, 8, 8, 3))
    cases = rows = boundaries = 0
    for a, outer in ((1, (2, 4)), (2, (1, 3)), (3, (1,))):
        weights = (a, a, a)+outer
        assert sum(weights) < N
        for fixed in product(range(1, N+1), repeat=len(outer)):
            u, v, d = [maximal(outer, fixed, j*a)[0] for j in (1, 2, 3)]
            assert 0 < u < v < d < N
            for r, b, s, c in laws:
                direct = F(0)
                predicted = F(0)
                sample = [(x+1, (r*x+b) % N+1, (s*x+c) % N+1)
                          for x in range(N)]
                for col in zip(*sample):
                    assert sorted(col) == list(range(1, N+1))
                for p in sample:
                    mass, win = maximal(weights, p+fixed, 0)
                    if mass:
                        direct += F(len(win.intersection(range(3))), mass)
                    for i in range(3):
                        p1, p2 = sorted(p[j] for j in range(3) if j != i)
                        H = p2 <= d
                        L = p1 <= v and p2 > d
                        K = L or H
                        forced = list(p)
                        forced[i] = 0
                        actual = maximal(weights, tuple(forced)+fixed, 0)[0]
                        assert actual == (d if H else v if L else u)
                        if p1 == v or p2 == d:
                            boundaries += 1
                        predicted += (F(int(K and p[i] <= u), u)
                                      - F(int(L and p[i] <= v), v)
                                      - F(int(H and p[i] <= d), d))
                    rows += 1
                assert 3-direct == predicted
                cases += 1
    return cases, rows, boundaries


def exp_upper(x, k):
    assert 0 <= x < k+2
    return (sum(x**j/factorial(j) for j in range(k+1))
            + x**(k+1)/factorial(k+1)/(1-x/(k+2)))


def constants():
    M, eta, s = F(1, 1000), F('0.024'), 990
    mu = F('0.99')
    assert s*M == mu and eta/M >= 24
    # Center threshold and matrix bounds.
    for m in (M, F(1, 10), F(1, 5), F(1, 4), F(3, 10)):
        inv = 1-2*m*m/(1-m)
        assert inv*(1+1/(1+1/m-3)) == 1+m
        if m == M:
            assert inv*(1-3*m) > mu
        if m == F(1, 10):
            assert inv*(1/m-3) == F(308, 45)
    assert 1/(1-2*M*M/(1-M)) <= 1+3*M*M
    d = 3*M*M+2*M**3
    assert (M*M+d*M)/(1-d) <= 2*M*M
    assert 1-M-2*eta > 0 and F(3, 2)*(eta+2*M) == F('0.039')
    assert 3*(1+2*M) <= F('3.01') and mu*F('3.01') < 3
    assert (1-2*M)**2/3 > F('0.33')
    for factor, p, q, target in ((1, '0.071', '0.069', '0.007'),
                                 (2, '0.143', '0.134', '0.029')):
        assert mu**2*F('0.33')*factor*2/9 > F(p)
        assert (F(p)-F(p)**2/2)/mu > F(q)
        assert F(q)-F('0.039')-6*M > 3*F(target)
    # Excess and derivative comparisons.
    beta = (1+2*M)*(eta+M)
    assert beta == F('0.02505')
    assert beta/(1-beta)+3*M*M*(1+F(1, s)) < F('0.026')
    eig = 1-M-2*M*M
    assert (1+2*M)**2/eig < F('1.01')
    assert exp_upper(1+F(1, 2*s), 5) < 4
    assert (F('0.029')-F('0.026'))/28 > F(1, 10**6)
    # Tail comparisons.
    assert (1-3*M)**2/(1+M) >= 1-F('0.007')
    assert 6*M <= F('0.007')
    h = F(1, s)
    assert ((1-eta+h)**2+(1+h)**2)/(2*eig) < 1-F('0.0205')
    assert eta-h-2*M*M > 0
    assert F(1, 2)-(1-eta+h)**2/(2*(1-M*M)) > F('0.0205')
    assert F('0.0135')*s > 13 and F(8, 3)**13 > 189*s
    assert 2*(1-2*M)**2 > F('1.9')
    assert (F('0.49')*s)**6/720 > 360_000_000*s
    # Example at level 0.05, with five hundred groups.
    m = F(1, 20)
    assert (1-2*m*m/(1-m))*(1/m-3) > 16
    assert F(8, 3)**8 > 2100
    assert F(1, 5*2100) < F(1, 10000)


if __name__ == '__main__':
    constants()
    print('Center, permutation, excess and tail constants passed')
    print('Swap identity grid points:', swaps())
    cases, rows, boundaries = pooling()
    print('Discrete laws with fixed outside data:', cases)
    print('Sample rows:', rows)
    print('Pair or full threshold ties counted by origin:', boundaries)
    print('No continuous Gaussian integral is evaluated by this audit.')
