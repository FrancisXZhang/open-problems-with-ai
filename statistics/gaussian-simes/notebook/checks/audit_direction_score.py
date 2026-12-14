"""Finite checks for 637, 639, 642 and 644-646 and 648. No Brownian simulation."""
from itertools import combinations, product
from math import comb, erfc, exp, factorial, fsum, pi, sqrt


def hermite():
    # Monic probabilists' Hermites in ascending powers of z.
    poly = [[1], [0, 1]]
    for n in range(1, 48):
        p = [0] + poly[n]
        for j, v in enumerate(poly[n-1]):
            p[j] -= n*v
        poly.append(p)
    for k in range(25):
        left, right = [0]*(2*k+1), [0]*(2*k+1)
        for i, a in enumerate(poly[k]):
            for j, b in enumerate(poly[k]):
                left[i+j] += a*b
        norm4 = 0
        for j in range(k+1):
            coeff = comb(k, j)**2*factorial(k-j)
            for i, a in enumerate(poly[2*j]):
                right[i] += coeff*a
            norm4 += coeff**2*factorial(2*j)
        assert left == right
        assert norm4 == factorial(k)**2 * sum(
            comb(k, j)**2*comb(2*j, j) for j in range(k+1))
        assert norm4 <= 9**k * factorial(k)**2
    print("Hermite products and fourth moments, exact degrees 0 through 24")


def subset_summaries(ps, vs):
    return [(set(I), max((ps[i] for i in I), default=0),
             sum(vs[i] for i in I))
            for j in range(len(ps)+1)
            for I in combinations(range(len(ps)), j)]


def check_shares():
    hits = parts = 0
    for ps in product((1, 3, 5, 7, 9), repeat=3):
        for vs in product((1, 2, 3), repeat=3):
            rows = subset_summaries(ps, vs)
            for b, mark in [(0, 0), (1, 3), (2, 5), (3, 7)]:
                trials = [(I, max(mark, p)-b, v) for I, p, v in rows if I or mark]
                if any(t <= v for _, t, v in trials):
                    continue
                for delta in (1, 2):
                    for S, target, q in trials:
                        if not S or target > q+delta:
                            continue
                        u = 1 << (q-1).bit_length()
                        if delta > u:
                            continue
                        hits += 1
                        B = {i for i in range(3) if ps[i] <= b+2*u}
                        assert S <= B and sum(vs[i] for i in B) < 2*u
                        assert not mark or b < mark <= b+2*u
                        assert sum(vs[i]*vs[j] for i in S for j in S) == q*q
                        for size in (1, 2):
                            for pair in combinations(S, size):
                                I = set(pair)
                                w = sum(vs[i] for i in I)
                                cut = min(t-sum(vs[j] for j in J-I)
                                          for J, t, _ in trials if I <= J)
                                assert cut-delta <= w < cut
                                parts += 1
    assert parts > hits > 0
    print("Share intervals, exact witnesses", hits, "singletons and pairs", parts)


def decisions():
    comparisons = negative = contacts = 0
    for ps in product((2, 5, 8, 11, 14), repeat=3):
        for vs in product((1, 2, 4), repeat=3):
            rows = subset_summaries(ps, vs)
            ordinary = any(I and p <= v for I, p, v in rows)
            gap = [t-sum(v for v, p in zip(vs, ps) if p <= t)
                   for t in range(17)]
            m = [min(gap[t:]) for t in range(17)]
            assert ordinary == (m[1] <= 0)
            if not ordinary:
                assert m[0] == 0 and m[-1] == 16-sum(vs)
                for t in range(16):
                    assert m[t+1]-m[t] in (0, 1)
                    # On (t,t+1), the remaining gap has slope 1
                    # exactly when no future prefix erases this margin.
                    past = sum(v for p, v in zip(ps, vs) if p <= t)
                    right = all(sum(v for p, v in zip(ps, vs) if t < p <= k)
                                < k-t for k in range(t+1, 17))
                    assert (m[t+1]-m[t] == 1) == right
                    assert m[t] == min(t-past, m[t+1])
                    contacts += int(right)
            for s in (1, 2, 3, 5):
                def reject(p):
                    return ordinary or any(max(p, q) <= s+v for I, q, v in rows)
                same = reject(ps[0])
                for mark in range(1, 17):
                    trial = reject(mark)
                    assert trial == (ordinary or s >= m[mark])
                    comparisons += 1
                    if trial and not same:
                        assert not ordinary and vs[0] < ps[0]-mark
                        assert all(0 not in I for I, q, v in rows if max(mark, q) <= s+v)
                        negative += 1
    assert negative and contacts
    print("Insertion comparisons", comparisons, "reverse events", negative,
          "unit-slope intervals", contacts)


ROOT = sqrt(2*pi)


def normal(x):
    return erfc(-x/sqrt(2))/2


def truncated(a, c, b, u):
    # Integral of f_a(v) (b-v)^(-3/2) exp(-c^2/(2(b-v))) over 0<v<u.
    # Substitute x=sqrt(v/(b-v)). The two normal CDF terms use
    # arguments (+/- c*x - a/x)/sqrt(b). At c=0 use the continuous limit.
    x = sqrt(u/(b-u))
    if c == 0:
        z = a/sqrt(b)
        return 2*a*exp(-z*z/2)/(ROOT*b*b) * (
            x*exp(-(z/x)**2/2) + (1-z*z)*ROOT*normal(-z/x)/z)
    return fsum((1+a/d)*exp(-(a+d)**2/(2*b))
                * normal((d*x-a/x)/sqrt(b)) for d in (c, -c)) / b**1.5


def midpoint(fn, n):
    return fsum(fn((j+0.5)/n) for j in range(n))/n


def one_atom():
    # Two independently evaluated integrals. The first differentiates the
    # unsplit integral analytically at fixed position p. The second uses
    # the split density on 0<t<p and p<t<1, with square-root substitutions.
    cases = 0
    for a, c, p in product((0.45, 1.25), (0.55, 1.35), (0.16, 0.5, 0.83)):
        H = a+c
        const = exp(H*H/2)/ROOT
        def reference(v):
            factor = const*a*exp(-a*a/(2*v)-c*c/(2*(1-v)))
            return factor*(H+1/c-c/(1-v))/(v*(1-v))**1.5
        def first(x):
            t = p*x*x
            return 2*sqrt(p)*const*truncated(a, c, 1-t, p-t)
        def second(x):
            t = p+(1-p)*x*x
            return (2*(1-p)*x*const*t*exp(-c*c/(2*(1-t)))
                    * truncated(a, 0, t, p)/(1-t)**1.5)
        # Single jump at p. The density coefficient at p+ is half
        # the coefficient of sqrt(delta) in its integrated value.
        jump = a*exp(-a*a/(2*p))/(ROOT*p**1.5)
        leading = 2*const*jump*exp(-c*c/(2*(1-p)))/(1-p)**1.5
        t = p+2**(-30)
        scaled = (sqrt(t-p)*const*exp(-c*c/(2*(1-t)))
                  * truncated(a, 0, t, p)/(1-t)**1.5)
        assert abs(scaled/leading-1) < 0.002, (a, c, p, scaled, leading)
        for n in (2048, 4096):
            direct = p*midpoint(lambda x: reference(p*x), n)
            split = midpoint(first, n)+midpoint(second, n)
            assert abs(split-direct) < 3e-6, (a, c, p, n, direct, split)
            cases += 1
    print("Scaled density above one jump, floating-point checks", cases//2,
          "relative tolerance 0.002")
    print("One-atom split vs differentiated integral, floating-point checks",
          cases, "absolute tolerance 3e-6")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep assertions active")
    hermite()
    check_shares()
    decisions()
    one_atom()
