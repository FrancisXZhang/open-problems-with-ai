"""Finite and floating-point checks for Notes 726-735. Standard library."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, cos, erfc, exp, expm1, fsum, gamma, log, pi, sin, sqrt
from statistics import NormalDist

from audit_finite_directions import nodes


def angles():
    tests = [0, 0]
    for d in range(3, 7):
        pairs = list(combinations(range(d), 2))
        for x in combinations_with_replacement(range(-3, 4), d):
            n = sum(a*a for a in x)
            if max(a*a for a in x) == n:
                continue
            if any((x[i]+x[j])**2 == 2*n for i, j in pairs):
                continue
            first = F(0)
            second = F(0)
            near = False
            for i, j in pairs:
                num = (x[i]*x[j])**2
                den = (n-x[i]**2)*(n-x[j]**2)
                assert 0 <= num <= den and den > 0
                if num*2500 <= 2401*den:
                    first += F(num, den)
                else:
                    near = True
                for k in range(d):
                    if k in (i, j):
                        continue
                    num = (x[k]*(x[i]+x[j]))**2
                    den = (n-x[k]**2)*(2*n-(x[i]+x[j])**2)
                    assert 0 <= num <= den and den > 0
                    if num*2500 <= den*2401:
                        second += F(num, den)
            assert first+second/(d-2) >= F(1, 25)
            tests[int(near)] += 1
    assert min(tests) > 0
    print("Exact projection grids, ordinary and near parallel", *tests)


def two_largest():
    # All thresholds and data lie on the same integer grid.
    cases = changed = 0
    for v in combinations_with_replacement((1, 2, 3, 5), 4):
        a, b, c, d = v
        tail = a+b
        sets = [(s, sum(v[i] for i in s)) for k in range(1, 5)
                for s in combinations(range(4), k)]
        for p in product(range(1, 19, 2), repeat=4):
            full = any(max(p[i] for i in s) <= t for s, t in sets)
            pair = p[2] <= c or p[3] <= d or max(p[2:]) <= c+d
            assert not pair or full
            if full and not pair:
                changed += 1
                small = p[0] <= a or p[1] <= b or max(p[:2]) <= tail
                band = (c < p[2] <= c+tail or d < p[3] <= d+tail or
                        any(c+d < q <= c+d+tail for q in p[2:]))
                assert small or band
            cases += 1
    print("Exact two-largest comparisons, total and changed", cases, changed)


def G(z):
    return erfc(z/sqrt(2))


def g(z):
    return sqrt(2/pi)*exp(-z*z/2)


def quant(p):
    return -NormalDist().inv_cdf(p/2)


def H(y, z, r):
    sig = sqrt(1-r*r)
    return (G((z-r*y)/sig)+G((z+r*y)/sig))/2


def slice_and_derivative(n):
    q = nodes(n)
    for z in (0.15, 0.75, 1.8, 3.0):
        lhs = (pi/2)*z*fsum(w*g(z*sin(pi*x/2))*G(z*cos(pi*x/2))*cos(pi*x/2)
                            for x, w in q)
        assert abs(lhs-(exp(-z*z/2)-G(z))) < 3e-14

    def rectangle(v, t, r):
        x, z = quant(v), quant(t)
        return 11*fsum(w*g(x+11*s)*H(x+11*s, z, r) for s, w in q)

    def D(v):
        return quant(v)*g(quant(v))

    for a, b in ((0.05, 0.13), (0.25, 0.4), (0.1, 0.81)):
        t = a+b

        def delta(r):
            return rectangle(a, t, r)+rectangle(b, t, r)-rectangle(t, t, r)

        def estimate(h):
            return 2*(delta(h)-delta(0))/(h*h)

        target = D(t)*(D(a)+D(b)-D(t))
        assert target > 0
        assert abs((4*estimate(0.005)-estimate(0.01))/3-target) < 2e-9


def two_integrals(n):
    q = nodes(n)
    values = []
    for z, r in ((0.3, 0.35), (1.4, 0.8), (2.6, 0.96), (3.0, 0.995)):
        t, sig = G(z), sqrt(1-r*r)

        def first(u):
            # Delta/t = integral from 0 to x of H(z_tv)-H(z_t(1-v)).
            x = u**6/2

            def diff(v):
                return H(quant(t*v), z, r)-H(quant(t*(1-v)), z, r)

            mean = fsum(4*w*y**3*diff(x*y**4) for y, w in q)
            return 6*u**5*mean/(sqrt(x)*(1-x)**1.5)

        def second(u):
            y = z+14*u*u
            b = G(y)/t
            der = r*(g((z-r*y)/sig)-g((z+r*y)/sig))/(2*sig)
            return 8*sqrt(b*(1-b))*der*28*u

        v1 = fsum(w*first(u) for u, w in q)
        v2 = fsum(w*second(u) for u, w in q)
        assert abs(v1-v2) < 2e-8, (n, z, r, v1, v2)
        values.append(v1)
    return values


def scaled_B(u, sig, q):
    # z >= 50 here. Use Mills expansion for the ratio of small tails.
    z, r = u/sig, sqrt(1-sig*sig)

    def mills(y):
        b = 1/(y*y)
        return (1-b+3*b*b-15*b**3+105*b**4-945*b**5)/y

    def value(s):
        y = z+sig*s
        logratio = -sig*s*(z+y)/2+log(mills(y)/mills(z))
        diff = g(u/(1+r)-r*s)-g((z+r*y)/sig)
        return 4*r*sqrt(exp(logratio)*(-expm1(logratio)))*diff

    return fsum(w*28*x*value(14*x*x) for x, w in q)


def limit_B(u, q):
    return 4*g(u/2)*fsum(w*28*x*exp(-(14*x*x)**2/2)*sqrt(-expm1(-14*x*x*u))
                          for x, w in q)


def scaling(n):
    q = nodes(n)
    for u in (0.5, 1.0, 2.0, 4.0):
        exact_limit = limit_B(u, q)
        coarse = abs(scaled_B(u, 0.01, q)-exact_limit)
        fine = abs(scaled_B(u, 0.005, q)-exact_limit)
        assert fine < 0.27*coarse and fine < 0.0002
    bs = [(20*x*x, 40*x*w*limit_B(20*x*x, q)) for x, w in q]
    return [2*gamma(d/2)/(sqrt(pi)*gamma((d-1)/2))/(4*pi) *
            fsum(u**(d-2)*w for u, w in bs) for d in (2, 3, 4)]


def order_stats():
    # Negative fourth moment of order j-3 among k-3 uniform draws.
    count = 0
    for k in range(8, 39):
        n = k-3
        for j in range(8, k+1):
            h = j-3
            exact = h*comb(n, h)*sum(F((-1)**i*comb(n-h, i), h-4+i)
                                     for i in range(n-h+1))
            assert exact == F(comb(n, 4), comb(h-1, 4))
            count += 1
    print("Exact inverse fourth moments", count)


def disjoint_scales():
    # Work in mass units. Enlarge the cap on the remainder to half a band.
    tested = selected = 0
    for v in combinations_with_replacement(range(1, 25), 5):
        found = []
        for w in (1, 2, 4, 8, 16):
            band = [i for i in range(5) if w <= v[i] < 2*w]
            for i, j in combinations(band, 2):
                if 2*(sum(v)-v[i]-v[j]) <= w:
                    found.append((i, j, w))
                    assert (i, j) == (3, 4)
                    for l in (i, j):
                        assert sum(v) <= 5*v[l] <= 4*sum(v)
        assert len(found) <= 1
        tested += 1
        selected += len(found)
    assert selected
    print("Exact disjoint scales, tuples and selected", tested, selected)


def groups():
    vertices = range(5)
    w = (1, 2, 4, 3, 5)
    pairs = list(combinations(vertices, 2))
    tests = involved = 0
    for graph in range(1 << len(pairs)):
        edges = {ij for e, ij in enumerate(pairs) if graph & (1 << e)}
        cut = charge = triangles = 0
        for center in vertices:
            group = {center}
            for i, j in edges:
                if center in (i, j):
                    group.update((i, j))
            for i, j in pairs:
                cost = w[center]*w[i]*w[j]
                if (i, j) in edges:
                    if (i in group) != (j in group):
                        cut += cost
                elif i in group and j in group:
                    charge += cost
        for i, j, k in combinations(vertices, 3):
            if len({(i, j), (j, k), (i, k)} & edges) == 2:
                triangles += w[i]*w[j]*w[k]
        assert cut == 2*triangles and charge == triangles
        involved += triangles > 0
        tests += 1
    print("Exact weighted pivot identities, graphs and nonzero cases", tests, involved)


def main():
    angles()
    two_largest()
    order_stats()
    disjoint_scales()
    groups()
    out = []
    for n in (80, 120):
        slice_and_derivative(n)
        out.append(two_integrals(n)+scaling(n))
    assert max(abs(a-b) for a, b in zip(*out)) < 2e-8
    assert abs(out[-1][-2]-1) < 1e-10
    print("Slice, second derivative, two B integrals and scaling checks passed")
    print("B samples", *("%.7f" % y for y in out[-1][:4]))
    print("K2 K3 K4 estimates", *("%.7f" % y for y in out[-1][4:]))


if __name__ == "__main__":
    main()
