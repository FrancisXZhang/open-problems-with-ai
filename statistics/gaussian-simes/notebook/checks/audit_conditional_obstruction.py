"""Exact finite checks for Notes 833-834. Includes explicit bounds in Note 835."""
from fractions import Fraction as F
from math import factorial
from itertools import product


def exp_upper(x, n):
    assert 0 < x < n+2
    return (sum(x**j/factorial(j) for j in range(n+1))
            + x**(n+1)/factorial(n+1)/(1-x/(n+2)))


def constants():
    z, x = F(1, 64), F(53, 25)
    assert F(79, 100)**2 < 2/F(22, 7)
    assert F(4, 5)**2 == 2/F(25, 8)
    assert 1/(1-z*z/2)-1 == F(1, 8191)
    assert exp_upper(x*x/2, 12) < F(19, 2)
    assert F(79, 100)*2/19*x/(1+x*x) > F(1, 32)
    for t in range(7):
        # Polynomial identity after clearing the squared denominator.
        a, b = t*t+2, t**3+3*t
        assert 2*t*b-a*(3*t*t+3)-t*a*b+b*b == -6
    U = (x*x+2)/(x**3+3*x)
    bound = 3*F(4, 5)/(1-F(4, 5)*z)-(1-F(2, 8191))/U
    assert bound < 0
    return bound


def force(m, s, base):
    # Two bins of uniform p-values strictly between adjacent grid points.
    # Grid unit alpha/(2*m). Enumerate counts from both bins.
    best = base
    for i, j in product(range(s+1), range(m-3-s+1)):
        mass = base+i+j
        if (not i or 2*mass >= m-1) and (not j or 2*mass >= 2*m-1):
            best = max(mass, best)
    return best


def levels():
    for m in range(6, 130, 2):
        q = tuple(force(m, m//2-2, k) for k in (1, 2, 3))
        assert q == (1, m//2, m)
    assert tuple(force(32, 0, k) for k in (1, 2, 3)) == (1, 2, 32)


def explicit_bounds():
    eps, xi, delta = F(1, 10**16), F(1, 10**120), F(1, 10**35)
    a0 = F(3, 100)
    assert (1-F(4, 5)/64)/32 > a0
    assert F(4, 5)/(3*(F(5, 2)**4)) < a0
    assert 2*F(1, 100) < a0 and F(1, 100) < F(1, 64)
    assert 8+72*eps**2 < 26 and 8+26//2 <= 32
    assert (90000+6*32)/a0 < 4*10**6
    assert constants() < -F(1, 100)
    assert F(79, 100)*(1-F(1, 8192)) > F(3, 4)
    error = 4*10**6*eps**2
    assert F(3, 400)*eps-error > F(5, 10**19)
    assert 3*(2*xi/delta**2+64*delta) < F(1, 10**32)
    assert a0*(F(5, 10**19)-F(1, 10**30)) > F(1, 10**20)
    assert 3*a0*eps/128-(error+F(1, 10**32))/(3*a0) > F(7, 10**20)
    assert F(7, 10**20)*3*a0 > F(6, 10**21)
    for P, S, r in product((-1, 0, 1), repeat=3):
        # Polynomial of degree at most two in each variable.
        assert (1-S)*P+P*(P+r)+(S-r-P)*P == P
    # Exact leading principal minors of the perturbed triple.
    p, q = eps*(1-xi), (1-2*eps**2)*(1-xi)
    det = 1-2*p*p-q*q-2*p*p*q
    assert 1-p*p > 0 and det == (1+q)*(1-q-2*p*p) > 0


def near_pairs():
    # Folded observations on a positive integer grid. Nonuniform masses.
    # Check the three classes of nonempty outcomes against all seven subsets.
    total = 0
    for masses in product(range(1, 4), repeat=3):
        a, b, c = masses
        level = lambda mass: 50-5*mass
        z, y, t = level(a+b+c), level(b+c), level(a)
        for x, u, shift in product(range(0, 51, 2), range(51), (-2, 0, 2)):
            v = abs(u+shift)
            row = (x, u, v)
            selected = 0
            for mask in range(1, 8):
                idx = [i for i in range(3) if mask >> i & 1]
                if min(row[i] for i in idx) >= level(sum(masses[i] for i in idx)):
                    selected |= mask
            if x >= z and min(u, v) >= z:
                predicted = 7
            elif x < z and min(u, v) >= y:
                predicted = 6
            elif x >= t:
                predicted = 1
            else:
                predicted = 0
            assert predicted == selected
            total += 1
    return total


if __name__ == '__main__':
    print('Upper bound for the limiting conditional coefficient:', constants())
    explicit_bounds()
    print("Matrix minors, rational error bounds and deletion identity passed")
    levels()
    print('Forced masses passed for 62 two-bin cases and the 32-test example')
    print('Near-pair selection examples:', near_pairs())
    print('The analytic probability argument still needs independent review.')
