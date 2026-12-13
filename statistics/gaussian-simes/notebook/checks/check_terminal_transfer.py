"""Exact local checks for Notes 355-361. No assertion of a dimension cutoff."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import lcm

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def powers():
    # The integer l counts positions appearing exactly once in a p-tuple.
    # Feasible multiplicities satisfy 2*d-l <= p. The SMT check is symbolic.
    checked = 0
    for p in range(4, 257, 2):
        for d in range(1, p + 1):
            for l in range(max(2*d-p, 0), d + 1):
                if d == l and d != p:
                    continue
                assert 2*(p-d) + l >= p
                checked += 1
    p = 10**6
    kappa = F(1, 16000)
    beta = F(1, 1000)
    alpha_exponent = F(1, 2000)
    v_exponent = F(1, 1000)
    assert 3-F(p, 8000) < -10
    assert p*kappa/2 > 20
    assert 2*kappa > 3*kappa/2
    assert F(1, 4) + 3*kappa/2 < F(99, 100)
    assert 1 + v_exponent + 1 - (40000-2)*alpha_exponent < 0
    assert 2*beta + v_exponent - F(1, 100) < 0
    assert 6*F(1, 100) < F(1, 8)
    assert F(498, 100) > 1
    print("355-360:", checked, "multiplicity profiles and the cutoff powers")


def stopping():
    # Doubled score lattice. M>=B. The stopping algebra is verified before
    # averaging, without requiring any independence between successive times.
    choices = [(b, m) for m in range(5) for b in range(m + 1)]
    count = 0
    for seq in product(choices, repeat=4):
        for level in (1, 2, 3, 4):
            gain = overshoot = err = 0
            hit = False
            for j, (b, m) in enumerate(seq):
                if hit:
                    gain += b - seq[j-1][0]
                elif m >= level:
                    overshoot = m - level
                    err = m - b
                    hit = True
                cost = sum(v-u for u,v in seq[:j+1])
                assert hit*b == hit*level + gain + overshoot - err
                assert hit*b >= hit*level + gain - cost
                count += 1
    print("357:", count, "prefix comparisons on finite score paths")


def regression():
    # For unit vectors normalized by a common scale, check the regression
    # on i,j along a line in i. Include cases with a singular full triple.
    tests = singular = 0
    for n in range(2, 8):
        vectors = [(1,)+u for u in product((-1,1),repeat=n-1)]
        # Fix the first row to all ones by coordinate sign symmetry.
        for v,w in product(vectors, repeat=2):
            x, y, z = sum(v), sum(w), sum(a*b for a,b in zip(v,w))
            det = n*n - x*x
            if det == 0:
                continue
            r1, r2 = n*y - x*z, n*z - x*y
            assert n*r1 + x*r2 == y*det
            assert x*r1 + n*r2 == z*det
            gramdet = n**3 + 2*x*y*z - n*(x*x + y*y + z*z)
            assert gramdet >= 0
            tests += 1
            singular += gramdet == 0
    print("358-359:", tests, "exact regressions,", singular, "singular triples")


def cap():
    # On each p interval, compare two possible outside configurations
    # (at the reference and current projection). The pair of capped shares
    # can change its difference only if a threshold was touched and some
    # rank above K succeeds after forcing the distinguished coordinate.
    count = changed = 0
    for n in range(3, 7):
        den = lcm(*range(1,n+1))
        cells = list(combinations_with_replacement(range(1,n+2), n-1))
        for k in range(1, n):
            upper = min(n, 2*k)
            rows = []
            for ext in cells:
                def success(j):
                    return sum(v <= j for v in ext) >= j-1
                lo = max(j for j in range(1,k+1) if success(j))
                hi = max(j for j in range(1,upper+1) if success(j))
                def weights(q):
                    return [(den//q)*int(p <= q) for p in range(1,upper+1)]
                small, large = weights(lo), weights(hi)
                assert sum(small) == sum(large) == den
                rows.append((ext, hi, tuple(u-v for u, v in zip(large, small))))
            for i, (x, hi, dx) in enumerate(rows):
                for y, hj, dy in rows[:i+1]:
                    count += 1
                    if dx == dy:
                        continue
                    changed += 1
                    assert max(hi,hj) > k
                    j = max(hi,hj)
                    ext = x if hi == j else y
                    assert any(min(u,v) <= upper and u != v for u,v in zip(x,y))
                    # Removing any one additional coordinate loses at most one hit.
                    assert sum(u <= j for u in ext) - 1 >= j - 2
    print("359:", count, "pairs of configurations,", changed, "nonzero differences")


if __name__ == "__main__":
    powers()
    stopping()
    regression()
    cap()
