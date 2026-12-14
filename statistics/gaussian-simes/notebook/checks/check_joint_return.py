"""Exact finite checks for parts of Notes 522–526, not the analytic proof."""
from itertools import permutations, product
from fractions import Fraction as Q
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def conditional_counts():
    # p in units of 1/512. alpha=1/2, W=(1/4,1/4,1/2), k=4/512.
    # R in units of 1/64. Include both ties and one tick beyond a cutoff.
    weights = (64, 64, 128)
    probs = ((1, 63), (8, 56), (16, 48))
    n = 3
    rules = []
    subsets = []
    for order in permutations(range(n)):
        cut = [0]*n
        total = 0
        for j in order:
            total += weights[j]
            cut[j] = total
        rules.append(tuple(cut))
    for mask in range(1, 1 << n):
        S = tuple(j for j in range(n) if mask & (1 << j))
        subsets.append((S, sum(weights[j] for j in S)))
    picks = [(c, prod(probs[j][c[j]] for j in range(n)))
             for c in product(range(2), repeat=n)]
    ticks = (64, 65, 129, 193, 256, 257)
    lookup = {}
    for x, y in product(ticks, repeat=2):
        for j in range(n):
            for cut in set(rule[j] for rule in rules):
                d = ((x-cut)*16, (y-cut)*16)
                # Supremum of allowable single-group shares.
                R = max([0]+[min(a, sum(w for b, w in zip(d, probs[j]) if b >= a))
                              for a in d])
                lookup[x, y, j, cut] = (R, d)
    m = active = rich = edge = 0
    for data in product(ticks, repeat=6):
        p = tuple(zip(data[::2], data[1::2]))
        parts = [tuple(lookup[p[j][0], p[j][1], j, cut[j]] for j in range(n)) for cut in rules]
        R = max(min(r for r, d in row) for row in parts)
        f = f2 = 0
        for c, prob in picks:
            z = tuple(p[j][c[j]] for j in range(n))
            score = max(t-max(z[j] for j in S) for S, t in subsets)
            f += prob*(score < 0)
            f2 += prob*(16*score < -2*R)
        m += 1
        assert (R > 0) == (f > 0)
        if not f:
            continue
        active += 1
        # Independently check interval just to the left of R and at its boundary.
        found = closed = strong = False
        for row in parts:
            ds = [d for r, d in row]
            below = [sum(w for a, w in zip(d, g) if a >= R)
                     for d, g in zip(ds, probs)]
            at = [sum(w for a, w in zip(d, g) if a > R)
                  for d, g in zip(ds, probs)]
            assert min(at) <= R
            found |= min(below) >= R
            closed |= min(at) >= R
            if 2*f2 >= f:
                base = [sum(w for a, w in zip(d, g) if a > 0)
                        for d, g in zip(ds, probs)]
                deep = [sum(w for a, w in zip(d, g) if a > 2*R)
                        for d, g in zip(ds, probs)]
                assert prod(base) <= f
                if 12*prod(deep) >= f:
                    assert min(base) > 0 and min(deep) <= R
                    assert all(12*a >= b for a, b in zip(deep, base))
                    strong = True
        assert found
        edge += not closed
        assert 2*f2 < f or strong
        rich += strong
    assert 0 < edge < active
    print("522/523:", m, "tables,", active, "positive scales,", edge,
          "unattained suprema,", rich, "permutation selections")


def multiplicity():
    # List every nonempty subset of a 2 x 2 x 3 grid with unequal weights.
    masses = ((1, 12), (4, 1), (3, 2, 6))
    probs = [tuple(Q(x, sum(row)) for x in row) for row in masses]
    choices = list(product(*(range(len(row)) for row in probs)))
    wt = {b: prod(row[i] for i, row in zip(b, probs)) for b in choices}
    worst = 0
    product_fails = 0
    for mask in range(1, 1 << len(choices)):
        kept = [b for i, b in enumerate(choices) if mask & (1 << i)]
        sizes = {}
        for b in kept:
            for j, i in enumerate(b):
                key = (j, b[:j]+b[j+1:])
                sizes[key] = sizes.get(key, 0)+probs[j][i]
        s = u = 0
        for b in kept:
            a = [sizes[j, b[:j]+b[j+1:]] for j in range(len(b))]
            s += wt[b]/min(a)
            u += wt[b]/prod(a)
        assert s <= len(masses)
        worst = max(worst, s)
        product_fails += u > len(masses)
    assert product_fails
    print("525:", mask, "subsets, max inverse-min sum", worst,
          "and", product_fails, "failures of the product substitute")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def move(u, e, factor):
    z = dot(u, e)
    return tuple(x+(factor-1)*z*d for x, d in zip(u, e))


def projection_checks():
    # e=0 represents no residual. Other directions are rational unit
    # vectors with arbitrarily signed or repeated projections.
    dirs = [(Q(a, d), Q(b, d)) for a, b, d in
            [(0, 0, 1), (1, 0, 1), (0, -1, 1), (3, 4, 5),
             (-3, -4, 5), (3, -4, 5), (3, 4, 5)]]
    s = [Q(i, 100) for i in (0, 3, 7, 5, 3, 2, 6)]
    assert all(dot(e, e) == int(sig > 0) for e, sig in zip(dirs, s))
    g = Q(257, 256)
    Z = Q(1)
    indices = range(len(s))
    fwd = back = pairs = 0
    for shift in (-2, 0, 2):
        mu = [Q(p+shift, 100) for p in (97, 100, 85, 110, 80, 99, 101)]
        # These means can be realized on separate core axes of total
        # squared length less than 16.
        norm2 = sum(x*x/(1-h*h) for x, h in zip(mu, s))
        assert norm2 < 16
        for a, b in product(range(-8, 9), repeat=2):
            uu = (Q(a), Q(b))
            z = [dot(e, uu) for e in dirs]
            for i in indices:
                returned = move(uu, dirs[i], 1/g)
                assert move(returned, dirs[i], g) == uu
                back += 1
                for l in indices:
                    x = mu[l]+s[l]*z[l]
                    if (abs(z[l]) >= abs(z[i]) and abs(x) < Z and
                            s[l]*z[l] <= Q(1, 4) and x >= -Q(1, 4)):
                        assert abs(mu[l]/g+s[l]*dot(dirs[l], returned)) < Z
                        fwd += 1
            # Here uu is a target. t=1/128, v=t-log(257/256), A=2.
            before = [move(uu, e, g) for e in dirs]
            valid = [i for i in indices if norm2+(g*z[i])**2 <= 256 and
                     abs(mu[i]+s[i]*dot(dirs[i], before[i])) < Z]
            for i, l in product(valid, repeat=2):
                cross = mu[l]+s[l]*dot(dirs[l], before[i])
                own = mu[l]+s[l]*dot(dirs[l], before[l])
                assert abs(cross-own) <= s[l]/4
                assert abs(cross) < Z+s[l]/4 and mu[l] <= Z+16*s[l]
                pairs += 1
    print("524/525:", back, "inversions,", fwd, "forward bounds,",
          pairs, "inverse bounds")


if __name__ == '__main__':
    conditional_counts()
    multiplicity()
    projection_checks()
