"""Finite rational checks for Notes 862-867. Run with assertions enabled."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, permutations
from math import factorial, prod


def maximum(masses, data, start):
    # Full subset enumeration in integral grid units.
    q = start
    for mask in range(1, 1 << len(data)):
        size = start
        high = 0
        for i, x in enumerate(data):
            if mask >> i & 1:
                size += masses[i]
                high = max(high, x)
        if high <= size:
            q = max(q, size)
    return q


def drop(t, i):
    return t[:i]+t[i+1:]


def moments():
    # Uniform upper endpoints of grid cells give the same decision as
    # uniform points within the cells since all cutoffs are grid points.
    cells = checks = tilted = 0
    for den, t, start in ((7, (1, 1, 2), 1), (9, (1, 2, 1, 1), 2),
                          (10, (1, 1, 2, 2), 1), (8, (1, 2), 2)):
        m = len(t)
        probs = [[F(2*(den+1-j), den*(den+1)) if i % 2 else F(1, den)
                  for j in range(1, den+1)] for i in range(m)]
        cdfs = [[sum(row[:j]) for j in range(den+1)] for row in probs]
        shifted = F(0)
        direct = [0]*8
        for x in product(range(1, den+1), repeat=m):
            q = maximum(t, x, start)
            weight = prod(probs[i][v-1] for i, v in enumerate(x))
            value = 0
            for i in range(m):
                u = maximum(drop(t, i), drop(x, i), start+t[i])
                if x[i] <= u:
                    assert q == u
                value += t[i]*int(x[i] <= u)
                checks += 1
            assert q == start+value
            for l in range(8):
                direct[l] += q**l
            shifted += weight*q
            cells += 1

        @lru_cache(None)
        def power(J, b, l):
            if l == 0:
                return F(1)
            return (b*power(J, b, l-1)+sum(
                F(t[i], den)*power(tuple(j for j in J if j != i), b+t[i], l)
                for i in J))

        for l in range(8):
            assert F(direct[l], den**m) == power(tuple(range(m)), start, l)
        mean = F(start)
        for i in range(m):
            J = tuple(j for j in range(m) if j != i)
            for x in product(range(1, den+1), repeat=len(J)):
                u = maximum(drop(t, i), x, start+t[i])
                weight = prod(probs[j][v-1] for j, v in zip(J, x))
                mean += weight*t[i]*cdfs[i][u]
                tilted += 1
        assert shifted == mean
    return cells, checks, tilted


def all_paths():
    # The sum of t_i/sqrt(P_i) is bounded by telescoping differences.
    # Check the squared identity after clearing radicals.
    t = (1, 2, 3, 4, 5, 6)
    paths = selections = 0
    for length in range(len(t)+1):
        for seq in permutations(t, length):
            p = 0
            prefix = []
            for mass in seq:
                old = p
                p += mass
                assert (2*p-mass)**2-4*p*old == mass**2
                prefix.append(p)
            paths += 1
            for mask in range(1 << length):
                J = [i for i in range(length) if mask >> i & 1]
                q = len(J)
                val = prod(seq[i]**2 for i in J)
                assert val*factorial(q)**2 <= 4**q*p**q*prod(prefix[i] for i in J)
                selections += 1
    return paths, selections


def jump_events():
    # Use a designated outside point of mass T, hence a separate p-value.
    den = 24
    count = crossings = good = 0
    for s, t, T, rest in ((1, 2, 6, (1, 2)), (1, 1, 5, (1, 2, 3)),
                          (2, 2, 7, (2, 3)), (1, 3, 8, (2, 2))):
        p = s+t
        delta = F(den-p-T-sum(rest), den)
        assert T > p and delta > 0
        for x in product(range(1, den+1), repeat=len(rest)):
            lo = maximum(rest, x, t+T)
            hi = maximum(rest, x, p+T)
            before = maximum(rest, x, t)
            assert hi-lo >= s
            # The no-rejection event used to control all offsets.
            accepted = maximum(tuple(F(v)/(1-delta/2) for v in rest), x, 0) == 0
            count += 1
            if accepted:
                assert hi <= 2*(p+T)/delta and before <= 2*t/delta
                good += 1
            for u in range(lo+1, hi+1):
                assert u > T
                assert maximum(rest+(T,), x+(u,), t) == before
                assert maximum(rest+(T,), x+(u,), p) == hi
                crossings += 1
    return count, good, crossings


def constants():
    assert prod(factorial(j+1) for j in range(1, 8)) < 2**53
    assert 80*4 < 512
    assert 2*F(1, 2**32)+64*F(1, 2**32) < F(1, 16)
    assert factorial(21)*2**72 < 2**462
    assert 44-72 == -28 and -28 <= -26-2
    assert 181-199 == -18
    assert F(1, 2**17)-F(1, 2**18) == F(1, 2**18)
    assert 2**11*2**14 <= 2**26
    assert (F(1, 2)**2-F(1, 4)**2)/2 >= F(1, 16)
    # Bounds from (2)-(5) of Note 865, replacing 4^(-1/16) by 1/2.
    assert F(1, 4*4*16*2*2*8) >= F(1, 2**15)
    assert F(1, 8*8*32*2*2) >= F(1, 2**14)
    assert F(1, 4*2*8*4*16) == F(1, 2**12)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Grid cells, forced coordinates, nonuniform terms", *moments())
    print("Deletion paths and marked selections", *all_paths())
    print("Outside configurations, accepted, pivot crossings", *jump_events())
    constants()
    print("Finite checks passed. Analytic inequalities require separate review.")
