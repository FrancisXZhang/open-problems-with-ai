"""Independent block increments and the two gaps for Gaussian triples."""
from fractions import Fraction as F
from itertools import product

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 128
root2 = A(2).sqrt()


def G(x):
    return (x/root2).erfc()


def phi(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()


def constants():
    a = A(41)/25
    assert a > root2
    assert G(a) > A(1)/10
    assert (G(a/A(3).sqrt())+G(a))/2 < A(1)/4
    assert G(a*root2)/G(a) < A(205)/1000
    ell = A(5).log()
    X = (a*a+2*ell).sqrt()
    assert X-a < A(4)/5
    assert X+1/X < 7*a/4
    assert ell > A(8)/5
    scale = (A(3)/2).sqrt()
    C = 1-(G((a-A(4)/5)*scale)+G(a*scale)+(-3*a*a/4).exp())/2
    assert C > A(3)/4
    gain = (A(3)/4)/root2*(A(4)/5)/(A(7)/4)*phi(a/root2)/(a*G(a))
    assert gain > A(29)/100
    assert 1+2*F(2,4)+F(3,4) == F(11,4)
    assert 1/(1-F(11,40)) == F(40,29)
    assert (F(29,100)-F(205,1000)*F(40,29))/2 == F(21,5800)
    print("At 41/25: G > 1/10, pair tail < 1/4, loss coefficient < 0.205.")
    print("Window < 0.8, hazard factor < 7/4, boundary factor > 3/4, gain > 0.29.")
    print("Outside multiplier 40/29, share margin coefficient 21/5800.")


def elementary():
    # Independent certificate using exact rational arithmetic only.
    def atan_end(q, n):
        return sum((-1)**k*q**(2*k+1)/(2*k+1) for k in range(n+1))

    p1 = 16*atan_end(F(1,5),9)-4*atan_end(F(1,239),10)
    p2 = 16*atan_end(F(1,5),10)-4*atan_end(F(1,239),9)
    lo, hi = F(79788,100000), F(79789,100000)
    assert lo*lo*p2 < 2 < hi*hi*p1

    def series(x,n,integrate=False):
        f = F(1)
        out = x if integrate else f
        for k in range(1,n+1):
            f *= -(x*x/2 if integrate else x)/k
            out += f*x/(2*k+1) if integrate else f
        return out

    def lower(x):
        return 1-hi*series(x,24,True)

    def upper(x):
        return 1-lo*series(x,25,True)

    z, root = F(41,25), F(1415,1000)
    assert root**2 > 2 and z*z > 2
    assert lower(z) > F(1009,10000) and upper(z) < F(102,1000)
    rows = [(z*z/3,946,3450), (2*z*z,2319,205),
            ((z-F(4,5))**2*3/2,1028,3050), (z*z*3/2,2008,450)]
    for arg2,x,b in rows:
        assert arg2 > F(x,1000)**2
        assert upper(F(x,1000)) < F(b,10000)
    assert (F(345,1000)+F(102,1000))/2 < F(1,4)
    assert F(205,10000)/F(1009,10000) < F(205,1000)
    assert series(3*z*z/4,24) < F(134,1000)
    assert 1-F(305+45+134,2000) > F(3,4)
    assert series(F(8,5),25) > F(1,5) > series(F(161,100),24)
    X = F(2432,1000)
    assert z*z+F(322,100) < X*X and X-z < F(4,5)
    assert X+1/X < 7*z/4
    assert lo/2*series(z*z/4,25) > F(203,1000)
    assert F(3,4)/root*F(4,5)/F(7,4)*F(203,1000)/(z*F(102,1000)) > F(29,100)
    print("Rational checks of all endpoint constants passed.")


def submasks(S):
    B = S
    while B:
        yield B
        B = (B-1) & S


def check_step(t, groups, grid, s, h):
    # For finite data, exhaust every subset directly. Masses and p-values
    # are integer numerators with any fixed denominator above the largest.
    n = len(t)
    whole = (1 << n)-1
    assert sum(groups) == whole and sum(g.bit_count() for g in groups) == n
    index = [tuple(i for i in range(n) if (A >> i) & 1) for A in range(whole+1)]
    mass = [sum(t[i] for i in B) for B in index]
    trials = added = touched = tight = 0
    for p in product(grid, repeat=n):
        top = [max((p[i] for i in B), default=0) for B in index]

        def maximal(I,x):
            union = 0
            for B in submasks(I):
                if top[B] <= x+mass[B]:
                    union |= B
            assert top[union] <= x+mass[union]
            return union

        low, high = maximal(whole,s), maximal(whole,s+h)
        assert low & high == low
        cap = 0
        for D in groups:
            extra = D & (high ^ low)
            A = high & D
            I = whole ^ D
            for B in submasks(D):
                x = s+mass[B]
                lower = x+mass[maximal(I,x)]
                upper = x+h+mass[maximal(I,x+h)]
                assert upper-lower >= h
                if extra and B == A:
                    assert lower < top[B] <= upper
                    touched += 1
                    if top[B] == upper:
                        tight += 1
                if lower < top[B] <= upper:
                    cap += mass[B]
        assert mass[high]-mass[low] <= cap
        trials += 1
        added += int(low != high)
    return trials, added, touched, tight


def deletion():
    totals = [0]*4
    for t,groups,grid,s,h in [
        ((1,2,3,2), (7,8), range(12), 0, 1),
        ((3,1,2,2,1), (7,24), (0,3,6,8,10,11,13), 1, 2),
        ((1,1,2,3,1,1), (7,56), (0,4,7,10,12), 1, 1),
        ((1,2,1,2), (3,4,8), range(9), 1, 0)
    ]:
        totals = [a+b for a,b in zip(totals,check_step(t,groups,grid,s,h))]
    assert all(totals)
    print("Finite inputs, enlarged sets, enlarged blocks, upper-end ties:",*totals)


if __name__ == "__main__":
    constants()
    elementary()
    deletion()
