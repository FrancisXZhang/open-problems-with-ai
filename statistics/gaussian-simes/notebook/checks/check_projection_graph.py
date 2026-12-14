"""Small interval checks for projection equality in a triangle-free graph."""
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Run with assertions enabled.")
ctx.prec = 120


def z(t):
    return arb(2).sqrt()*t.erfcinv()


def ratio(m, k):
    return (k-1)*(z(arb(k)/m)/z(arb(1)/m))**2


def endpoints():
    b = z(arb(1)/19)
    assert b*b > 2
    assert ratio(19, 3) > arb('1.062')
    assert ratio(19, arb(19)/2) > arb('1.029')
    print("At m=19 the two endpoint ratios exceed 1.062 and 1.029.")
    assert all(ratio(17, k) > 1 for k in range(3, 9))
    print("At m=17 all integer ranks from 3 to 8 pass.")


def three_neighbours():
    # L=3 is impossible from m=16 onward by monotonicity.
    assert ratio(16, 3) > arb("1.0013")
    for m in range(6, 16):
        def c(k):
            return z(arb(k)/m)/z(arb(1)/m)

        p, q, t = c(2), c(3), c(4)
        # r <= t by the unscaled singleton test, 3r^2 <= 1 by orthogonality.
        R = t.min(arb(1)/arb(3).sqrt())
        # Upper bound on the sum of squares of the two projected neighbours.
        E = arb(1).min(2*q*q/(1-R*R))
        if m == 9:
            assert q*(1-t*t).sqrt() > t
            E = E.min(2*q*q*(1+t*t))
        assert E < p*p+q*q
        assert E > 2*q*q
        A = (E/2).sqrt()-q
        D = arb(2).sqrt()*A
        assert (1-R*R).sqrt() > q and R*p+D < q
        # For two endpoints with three neighbours each at least m-6
        # initially zero directions have to enter for the full residual set.
        if 9 <= m <= 12:
            assert D < c(m-2)
            assert A*p < c(m-1)
            assert (m-6)*c(m-1)**2 > D*D
        else:
            assert D < c(m-1)
    print("Both endpoints of degree three: m=6 through 15 passed, L=3 excluded from m=16 on.")


def larger_degree():
    # c[k] is the k-th normal threshold divided by the first.
    steps = possible = pairs = 0
    for m in range(8, 19):
        c = [None]+[z(arb(k)/m)/z(arb(1)/m) for k in range(1, m)]
        for D in range(4, m//2+1):
            R = c[D+1].min(1/arb(D).sqrt())
            S = (1-R*R).sqrt()
            for a in range(2, D):
                t = c[a+1]
                steps += 1
                if a*t*t > 1:
                    continue
                assert a*t*t < 1
                possible += 1
                # No second index below a can give another violation.
                for h in range(2, a):
                    pairs += 1
                    if h*c[h+1]**2+(a-h)*t*t > 1:
                        continue
                    assert h == a-1 and S*c[h+1] > t, (m, D, h, a)
                b = D-1-a
                U = (t/S).min(t*((b+1)/(b+a*t*t)).sqrt())
                step = U-t
                dist = arb(2).sqrt()*step
                assert U > t
                assert t/S+step < c[a], (m, D, a)
                assert dist < c[m-1], (m, D, a)
                assert R*c[2]+dist < c[D], (m, D, a)
                assert c[2]**2+2*t*t/(1+S)**2 < 1, (m, D, a)
    print(f"Degrees >=4: {steps} rank checks, {possible} possible ranks, {pairs} pairs.")


if __name__ == "__main__":
    endpoints()
    three_neighbours()
    larger_degree()
