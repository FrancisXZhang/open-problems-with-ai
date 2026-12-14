"""Finite audits for 653-669. No stochastic simulation or external libraries."""
from itertools import product
from math import atan, cos, exp, fsum, pi, sin, sqrt


def jump_intervals():
    """Exact membership in the jump-removal formula, including ties."""
    checks = positive = rejected_prefix = 0
    for x, y in product((1, 3, 5, 7, 9), repeat=2):
        for vx, vy in product((1, 2, 3), repeat=2):
            b = [t-vx*(x <= t)-vy*(y <= t) for t in range(11)]
            def last(vals, p):
                return min(range(p, len(vals)), key=lambda j: (vals[j], -j))
            tau = [last(b, p) for p in range(11)]
            m = [b[j] for j in tau]
            for r, v in product((1, 3, 5, 8, 10), (1, 2, 4)):
                c = [w-v*(r <= t) for t, w in enumerate(b)]
                good = min(c[1:]) > 0
                for p in range(2, 11):
                    q, j = max(p, r), last(c, p)
                    for s in (1, p//2):
                        direct = good and c[j] <= s and j >= r
                        formula = (min(b[1:]) > 0 and m[q]-s <= v
                                   and m[q]-m[p] <= v < m[r])
                        assert direct == formula
                        if direct:
                            positive += 1
                            assert j == tau[q] and c[j] == m[q]-v
                            assert j-c[j] == tau[q]-m[q]+v
                        if good and c[j] <= s and j < r:
                            rejected_prefix += 1
                        checks += 1
    assert positive and rejected_prefix
    print("Exact jump-interval comparisons", checks, "included", positive,
          "earlier contacts excluded", rejected_prefix)


def last_prefix():
    """Arbitrary discrete margins, repeated marks and simultaneous failures."""
    count = multiple = changes = 0
    for marks in product((1, 3, 5, 7), repeat=4):
        order = sorted(range(4), key=marks.__getitem__)
        for vs in product((0, 1, 2, 4), repeat=4):
            failures = []
            for size in range(1, 5):
                I = order[:size]
                if sum(vs[i] for i in I) >= marks[I[-1]]:
                    failures.append(size)
            eligible = []
            for size in range(1, 5):
                I = order[:size]
                s = sum(vs[i] for i in I)
                if set(I) != {i for i, a in enumerate(marks) if a <= s}:
                    continue
                if all(s+sum(vs[j] for j in order[size:k+1]) < marks[order[k]]
                       for k in range(size, 4)):
                    eligible.append(size)
            assert eligible == failures[-1:]
            count += 1
            multiple += len(failures) > 1
            changes += bool(failures) and not eligible == [4]
    assert multiple and changes
    print("Exact last-prefix decisions", count, "multiple failures", multiple,
          "last failure before end", changes)


def quadrature(n):
    """Gauss-Legendre nodes and weights on (0,1), n even."""
    out = []
    for j in range(n//2):
        x = cos(pi*(j+0.75)/(n+0.5))
        for _ in range(12):
            f, g = 1., x
            for k in range(2, n+1):
                f, g = g, ((2*k-1)*x*g-(k-1)*f)/k
            dg = n*(x*g-f)/(x*x-1)
            if abs(g/dg) < 2e-16:
                break
            x -= g/dg
        w = 1/((1-x*x)*dg*dg)
        out.extend([((1-x)/2, w), ((1+x)/2, w)])
    assert abs(fsum(w for _, w in out)-1) < 1e-13
    return out


def step_comparison(A, c, p, grid):
    """Compare 2 A(F,F) against S(F^2/T)-energy with F(t)=t 1_{t<p}."""
    H = A+c
    root = sqrt(2*pi)
    def k(z):
        return z**(-1.5)*exp((H*H-c*c/z)/2)
    direct, diff = [], []
    for x, wx in grid:
        v = p*sin(pi*x/2)**2
        a = p*cos(pi*x/2)**2
        y = 1-v
        weight = wx*p*pi*sin(pi*x)/2*A*exp(-A*A/(2*v))/(root*v**1.5)
        one, two = [], []
        for t, wt in grid:
            s = a*t*t
            z = y-s
            val = 2*a*t*wt*k(z)
            w = 1/c-c/z
            one.append(val*(1+2*w*sqrt(s)/root))
            two.append(val*(H+w)/(root*sqrt(s)))
            # u=a+(1-p)t^2. Integrals in s over (0,a) are explicit.
            u = a+(1-p)*t*t
            val = (1-p)*2*t*wt*k((1-p)*(1-t*t))
            r = sqrt(a/(1-p))/t
            one.append(-2*val*(r-atan(r))/pi)
            two.append(-val*r*(u+v)/(pi*u))
        direct.append(weight*fsum(one))
        diff.append(weight*fsum(two))
    return fsum(direct), fsum(diff)


def floating():
    cases = 0
    for n in (80, 128):
        grid = quadrature(n)
        for A, c, p in product((0.4, 1.2), (0.6, 1.4), (0.2, 0.5, 0.85)):
            a, b = step_comparison(A, c, p, grid)
            assert abs(a-b) < 1e-7, (n, A, c, p, a, b, a-b)
            cases += 1
    print("One-jump quadratic form vs square differences, floating-point checks",
          cases, "absolute tolerance 1e-7")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to keep assertions active")
    jump_intervals()
    last_prefix()
    floating()
