"""Rational enclosures and constant checks for Notes 911-916."""
from fractions import Fraction as F
from math import factorial, isqrt
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions.")


def root(x):
    q = 10**24
    n = isqrt(int(x*q*q))
    lo, hi = F(n, q), F(n+1, q)
    assert lo*lo <= x < hi*hi
    return lo, hi


def atan(x):
    # The last retained powers have opposite signs in the two bounds.
    s = sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(20))
    return s, s+x**41/41


a, b = atan(F(1, 5))
c, d = atan(F(1, 239))
pil, pih = 16*a-4*d, 16*b-4*c
gl, gh = root(2/pih)[0], root(2/pil)[1]
rl, rh = root(F(2))
ll, lh = 1+rl, 1+rh


def coefficients(x, n):
    assert 0 < x*x/2 < F(1, 30)
    return [(-x*x/2)**i/factorial(i) for i in range(n+1)]


def area(x):
    def poly(n):
        return x*sum(t/(2*i+1) for i, t in enumerate(coefficients(x, n)))
    return gl*poly(11), gh*poly(12)


def double(z, L, n):
    out = F(0)
    for i, u in enumerate(coefficients(z, n)):
        for j, v in enumerate(coefficients(z*L, n)):
            out += u*v/((2*j+1)*(2*i+2*j+2))
    return out


def bound(z):
    lo, hi = area(z)
    left, right = area(ll*z)[0], area(lh*z)[1]
    tl = 1-3*hi+lo*lo/2+2*gl**2*ll*z*z*double(z, lh, 11)
    th = 1-3*lo+hi*hi/2+2*gh**2*lh*z*z*double(z, ll, 12)
    assert 0 < tl <= th < 1
    return 3*tl-(1-lo)*(3-lo-2*left), 3*th-(1-hi)*(3-hi-2*right)


def critical():
    z1, z2 = F('0.08595258047'), F('0.08595258049')
    h1, h2 = F('0.93150411293'), F('0.93150411297')
    low, high = bound(z1), bound(z2)
    assert low[0] <= low[1] < -F(1, 10**13)
    assert high[1] >= high[0] > F(1, 10**13)
    assert h1 < 1-area(z2)[1] < 1-area(z1)[0] < h2
    print('Positive root in (0.08595258047,0.08595258049)')
    print('Level in (0.93150411293,0.93150411297)')
    print('Endpoint signs for 3T-Gh: below -1e-13 and above 1e-13')


def constants():
    f = lambda val: F(str(val))
    z = f('.086')
    assert f('.79') < gl < gh < f('.8')
    assert f('1.414') < rl < rh < f('1.415')
    assert 0 < 5-2*lh < 5-2*ll < f('.172')
    assert 2*lh**2*z < f('1.01')
    assert 1-(lh*z)**2/2 > f('.978')
    assert f('1.414')*f('.79')*f('.978') > f('1.09')
    assert 1-z*z/2 > f('.99')
    assert 4*f('1.09')-f('1.01') == f('3.35')
    a, b = f('.185'), f('1.75')
    assert f('.172')/f('.93') < a
    assert f('.99')*f('3.35')/2/f('.93') > b
    assert 0 < z < a/b
    assert f('1.2') < rl and f('1.2')*z < f('.104')
    assert 1-((f('1.2')+rh)*z)**2/2 > f('.97')
    assert 1-f('.104')**2/2 > f('.99')
    assert a < f('.99')*f('1.94')/10
    assert 1-f('.8')*f('.104') > f('.91')
    assert f('1.3') < rl and f('1.3')*z < f('.112')
    assert rl-f('1.1') > f('.314') and (rh-1)*f('1.2') < 1
    assert f('.99')*(1+2*f('.314')) > f('1.61')
    assert 1+2*(rh-1) < f('1.83')
    assert f('1.83')*f('.8')*rh*f('.104')/f('.91') < f('.24')
    assert f('1.61')-f('.24') > f('1.35')
    assert 1-f('.112')**2/2 > f('.98')
    C = 2*f('1.94')*f('.91')*f('1.35')
    assert a*a/C < f('.098')
    need = f('.8')*4*a**3/(27*b*C)
    assert need < f('.00009') < f('.93')/10000
    print('Upper bound on required gap:', need, '< 9/100000')


def scaling():
    checked = changed = jumps = 0
    for a, masses in [(1, (1, 1, 1)), (2, (4, 2, 1)), (1, (1, 2, 3, 1))]:
        n = 3*a+sum(masses)+1
        subsets = []
        for mask in range(1 << len(masses)):
            idx = tuple(j for j in range(len(masses)) if mask & (1 << j))
            subsets.append((sum(masses[j] for j in idx), idx))
        subsets.sort(reverse=True)

        def Q(p, h, den):
            # The empty set is included. Denominators are common to the vector.
            for mass, rows in subsets:
                if all(p[j] <= den*(mass+h) for j in rows):
                    return mass+h, rows

        targets = set()
        for p in product(range(n+1), repeat=len(masses)):
            d, S = Q(p, 3*a, 1)
            v = Q(p, 2*a, 1)[0]
            scaled = tuple(t*(d-a if i in S else d) for i, t in enumerate(p))
            assert Q(scaled, 3*a, d) == (d, S)
            assert Q(scaled, 2*a, d) == (d-a, S)
            assert Q(scaled, a, d)[0] <= v
            assert (d, scaled) not in targets
            targets.add((d, scaled))
            checked += 1
            changed += (v != d-a)
            jumps += d-v > 2*a
    print('Scaling checks:', checked, 'changed middle threshold:', changed,
          'gaps over twice the mass:', jumps)
    assert changed > jumps > 0
    slope = F(204, 1000)
    assert F(185, 910) < slope
    assert F(185, 1000)**2 < slope*F(98, 1000)*2*F(194, 100)*F(91, 100)
    assert F(31, 20)/(F(931, 1000)-F(9, 10**5)) < F(5, 3)
    x = F(5, 3)
    p = sum(x**j/factorial(j) for j in range(9))
    assert p+x**9/factorial(9)/(1-x/10) < F(11, 2)
    assert slope*(1+F(11, 2)) < F(135, 100)
    print('Averaged comparison factor:', slope*(1+F(11, 2))/F(135, 100), '< 1')


if __name__ == '__main__':
    critical()
    constants()
    scaling()
