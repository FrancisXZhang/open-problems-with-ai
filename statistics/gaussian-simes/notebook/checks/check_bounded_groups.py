"""Finite consistency checks for Notes 983-989. These do not certify limits."""
from itertools import product
from math import lcm, prod

from flint import arb, ctx


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
ctx.prec = 192


def discrete(weights, external, outside):
    """Compare explicit subset selection with a sort of the full system."""
    n = len(weights)
    size = 1 << n
    whole = size - 1
    members = [tuple(i for i in range(n) if j & (1 << i)) for j in range(size)]
    parts = [[j for j in range(size) if j & s == j] for s in range(size)]
    mass = [sum(weights[i] for i in row) for row in members]
    scale = 64
    assert max(outside) <= scale and sum(external) + sum(weights) < scale
    unit = lcm(*range(1, scale))
    t = sum(weights)
    exterior = list(zip(outside, external))

    def forced(b):
        # Only the exterior is enumerated here.
        best = b
        for bits in product([False, True], repeat=len(exterior)):
            chosen = [(p, h) for (p, h), bit in zip(exterior, bits) if bit]
            total = b + sum(h for p, h in chosen)
            if all(p <= total for p, h in chosen):
                best = max(best, total)
        return best

    cutoff = [forced(b) for b in mass]
    q, q0 = cutoff[whole], cutoff[0]
    jump = q - q0
    large = 2 * jump >= q
    assert jump >= t
    # Each tuple represents a cell (left, right] in each coordinate.
    ends = sorted(set(cutoff + [scale]) - {0})
    widths = {b: b - a for a, b in zip([0] + ends, ends)}
    integrals = [0] * size
    count = 0
    nonzero = 0
    for p in product(ends, repeat=n):
        volume = prod(widths[v] for v in p)
        feasible = [all(p[i] <= cutoff[j] for i in members[j]) for j in range(size)]
        H = [0] * size
        for mask in range(1, size):
            j = max((j for j in parts[mask] if feasible[j]), key=mass.__getitem__)
            assert all(k & j == k for k in parts[mask] if feasible[k])
            if j:
                H[mask] = mass[j] * (unit // cutoff[j])
            integrals[mask] += volume * H[mask]

        # Find the largest successful prefix in the ordered global sample.
        data = [(x, h, 0) for x, h in exterior]
        data += [(p[i], weights[i], weights[i]) for i in range(n)]
        total = internal = direct = 0
        for pv, h, b in sorted(data):
            total += h
            internal += b
            if pv <= total:
                direct = internal * (unit // total)
        assert direct == H[whole]
        diff = H.copy()
        for i in range(n):
            for s in range(size):
                if s & (1 << i):
                    diff[s] -= diff[s ^ (1 << i)]
        assert sum(diff) == direct
        for s in range(1, size):
            if max(p[i] for i in members[s]) > q:
                assert diff[s] == 0
                continue
            if len(members[s]) < 3:
                continue
            if diff[s]:
                nonzero += 1
            if large:
                bound = sum(t * (unit // cutoff[j]) for j in parts[s]
                            if j and p[members[j][0]] <= cutoff[j])
                assert abs(diff[s]) <= size * bound
            else:
                window = int(any(p[i] > q0 for i in members[s]))
                assert abs(diff[s]) * q*q <= 2*size*t*unit*(jump + window*q)
        count += 1
    for mask in range(size):
        assert integrals[mask] == mass[mask] * scale**(n - 1) * unit
    return int(large), count, nonzero


def pair_ratio(k):
    # Bound the exact bivariate derivative divided by correlation.
    # The resulting integral needs only the weight integral r^2 / 2.
    t = arb(2)**(-k)
    a = arb(2).sqrt() * t.erfcinv()
    b = arb(2).sqrt() * (t/2).erfcinv()
    d = 1 - t*t

    def bound(x, y):
        v = t*x*y/d
        lower = 2*x*y/arb.pi() * (-(x*x+y*y)/(2*d)).exp()
        upper = (2*x*y/arb.pi() * (-(x*x+y*y)/2).exp()
                 * (v.sinh()/v) / (d*d.sqrt()))
        return lower.union(upper)

    return 2 * (2*bound(a, b)-bound(a, a)) / (t*t*a*a*d.sqrt())


def main():
    counts = [[0, 0, 0], [0, 0, 0]]
    for weights in [(1, 2, 3), (1, 1, 1, 1), (1, 1, 1, 2)]:
        for outside in [(1, 1), (2, 50), (1, 18), (4, 15), (5, 19),
                        (8, 20), (3, 30), (30, 18), (40, 50)]:
            j, n, m = discrete(weights, (3, 13), outside)
            counts[j][0] += 1
            counts[j][1] += n
            counts[j][2] += m
    for i, name in enumerate(["2D < q", "2D >= q"]):
        assert min(counts[i]) > 0
        print(name, "exteriors, cells, nonzero differences of order >= 3", *counts[i])
    print("Exact integer checks of shares, independent means and support passed.")
    print("Two equal weights, alpha = correlation = 2^(-k), Arb precision", ctx.prec)
    limit = 4*arb(2).log()
    last = arb(4)
    for k in [32, 64, 256, 1024, 4096, 16384, 65536, 262144, 1048576]:
        value = pair_ratio(k)
        assert limit < value < last
        last = value
        n = int((value*10**12).floor().unique_fmpz())
        assert arb(n)/10**12 < value < arb(n+1)/10**12
        print("k =", k, "ratio times 10^12 strictly between", n, "and", n + 1)
    assert last - limit < arb(4)/10**12
    print("Final distance to 4 log(2) below 4e-12. Finite checks only.")


if __name__ == "__main__":
    main()
