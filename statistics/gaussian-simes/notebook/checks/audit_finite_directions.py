"""Exact algebra and finite quadrature checks for Notes 711-716."""
from fractions import Fraction as F
from itertools import product
from math import cos, erf, exp, fsum, pi, sqrt
from statistics import NormalDist


def reward_check():
    tests = 0
    for epsilon in (F(1, 10), F(1, 3), F(2, 3)):
        for d in (2, 7):
            def bonus(t):
                return epsilon*t*t + d*(t*t - max(t-epsilon, 0)**2)

            for i, j in product(range(21), repeat=2):
                t, h = F(i, 20), F(j, 20)
                grad = 2*epsilon*t + 2*d*min(t, epsilon)
                change = bonus(t+h)-bonus(t)
                assert change >= bonus(h) + 2*epsilon*t*h
                assert change >= grad*h + epsilon*h*h
                if t+h <= epsilon:
                    assert change == grad*h + (d+epsilon)*h*h
                assert 0 <= bonus(t) <= epsilon*(t+2*d)*t
                tests += 1
    print("Exact reward comparisons", tests)


def prefix_check():
    tests = 0
    for n in range(1, 6):
        for raw in product((1, 2, 4), repeat=n+1):
            v = [F(x, sum(raw)) for x in raw]
            for shift in (0, 1, 3):
                a = [F(1+(i+shift) % 5, 3+shift) for i in range(n+1)]
                H, c, y = sum(a), a[0], v[0]
                q = [H+(i > 0)/x-x/u for i, (x, u) in enumerate(zip(a, v))]
                h = [q[i]**2+1-(i > 0)/(x*x)-1/u
                     for i, (x, u) in enumerate(zip(a, v))]
                left = -2*n*H
                for i in range(1, n+1):
                    di = -3/v[i]+(a[i]/v[i])**2+3/y-(c/y)**2
                    left += (a[i]-H*v[i])*di
                    assert di == h[i]-h[0]-2*H*q[i]+2*(H-1/c)*q[0]+2*H/c
                right = sum(x*(hh-H*qq) for x, hh, qq in zip(a, h, q))+2*q[0]
                assert left == right
                tests += 1
    print("Exact prefix identities", tests)


def nodes(n):
    """Gauss-Legendre quadrature on the unit interval."""
    out = []
    for k in range(1, n+1):
        z = cos(pi*(k-0.25)/(n+0.5))
        for _ in range(15):
            a, b = 1.0, z
            for j in range(2, n+1):
                a, b = b, ((2*j-1)*z*b-(j-1)*a)/j
            dp = n*(a-z*b)/(1-z*z)
            step = b/dp
            z -= step
            if abs(step) < 2e-16:
                break
        out.append(((1+z)/2, 1/((1-z*z)*dp*dp)))
    assert abs(fsum(w for _, w in out)-1) < 1e-13
    return out


def cell_check():
    # One direct grid enumeration of the two-item acceptance test.
    tests = 0
    for i in range(1, 11):
        for j in range(1, 12-i):
            for x, y in product(range(13), repeat=2):
                direct = x > i and y > j and max(x, y) > i+j
                boxes = ((x > i and y > i+j)+(x > i+j and y > j)
                         -(x > i+j and y > i+j))
                assert direct == boxes
                tests += 1
    print("Exact two-item acceptances", tests)


def derivative(a, b, c, rho, n, order=20):
    quad, normal = nodes(n), NormalDist()
    inner = nodes(order)
    z = lambda p: -normal.inv_cdf(p/2)
    H = a+b+c

    def density(x, y, t):
        return (a*b/(2*pi)*(x*y*t)**(-1.5)
                * exp((H*H-a*a/x-b*b/y-c*c/t)/2))

    def boundary(x, y):
        d = 1-rho*rho
        return (exp(-((x-y)**2+2*(1-rho)*x*y)/(2*d))
                - exp(-((x+y)**2-2*(1-rho)*x*y)/(2*d)))/(pi*sqrt(d))

    def box(x, y, r):
        # Condition on the Gaussian in the narrower interval.
        x, y = min(x, y), max(x, y)
        sd = sqrt(2*(1-r*r))
        return x/sqrt(2*pi)*fsum(
            w*exp(-(x*u)**2/2)*(erf((y-r*x*u)/sd)+erf((y+r*x*u)/sd))
            for u, w in inner)

    main, tie, diff, omitted = [], [], [], []
    step = 0.000002
    for s, ws in quad:
        zz = z(s)
        # The common threshold uses the merged height a+b.
        joint = ((a+b)/sqrt(2*pi)*(s*(1-s))**(-1.5)
                 * exp((H*H-(a+b)**2/s-c*c/(1-s))/2))
        tie.append(ws*joint*boundary(zz, zz))
        for f, wf in quad:
            x, y = f*s, (1-f)*s
            weight = ws*wf*s*density(x, y, 1-s)
            if weight < 1e-22:
                omitted.append(weight)
                continue
            zx, zy = z(x), z(y)
            main.append(weight*(boundary(zx, zz)+boundary(zz, zy)))

            def accept(r):
                return box(zx, zz, r)+box(zz, zy, r)-box(zz, zz, r)

            diff.append(weight*(accept(rho+step)-accept(rho-step))/(2*step))
    assert fsum(omitted) < 1e-16
    return fsum(main), fsum(tie), fsum(diff)


def integral_check():
    tests = 0
    cases = ((0.86, 1.12, 0.91), (1.36, 0.97, 0.75))
    for params, rho in product(cases, (-0.72, -0.27, 0.13, 0.58, 0.87, 0.95, 0.98)):
        m, t, fd = derivative(*params, rho, 64, 24)
        mm, tt, ff = derivative(*params, rho, 92, 32)
        assert max(abs(m-mm), abs(t-tt), abs(fd-ff)) < 2e-7
        assert abs(mm-tt-ff) < 2e-8
        assert abs(mm-ff) > 1e-3
        if rho > 0.9:
            assert ff < 0 < mm
        tests += 1
        print("rho %+.2f  regular %+.6f  tie %+.6f  difference %+.6f" %
              (rho, mm, -tt, ff))
    print("Floating comparisons", tests, "absolute discrepancy below 2e-8")


if __name__ == "__main__":
    reward_check()
    prefix_check()
    cell_check()
    integral_check()
