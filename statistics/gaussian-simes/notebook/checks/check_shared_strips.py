"""Finite rational path tests of Notes 1133, 1136 and 1138. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import lcm


# Time t, masses, and threshold z(m)=a+m are in a common unit.
# Coordinates and E(t) are encoded in eighths of this unit.
A = 3
D = 8
K = lcm(*range(1, 40))
L = lcm(*range(1, 32))


def subset_sums(weights):
    return tuple(sorted({sum(v for j, v in enumerate(weights) if mask & (1 << j))
                         for mask in range(1 << len(weights))}))


def require(ok, details):
    if not ok:
        raise ArithmeticError(details)


def run(weights, pos, slopes, shift, direction, mode, diagnostic=False):
    # For the shared tests the order is B,B,A,A. There are two B labels.
    # For the single-pool test every label is in B.
    E0, E1 = shift
    n = len(weights)
    ns = n if mode == "single" else 2
    w = sum(weights[:ns])
    stop = w if mode != "small" else 2*w
    anchor = 2 if mode == "large" else 0
    require(slopes[anchor] == 0 and abs(pos[anchor])+2*(E0+stop*E1) < D*A,
            (pos, slopes, shift))
    require(mode != "single" or max(map(abs, slopes)) <= D, slopes)
    if mode == "small":
        require(max(map(abs, slopes[:ns]))+E1 <= D//2, slopes)
    levels = [m for m in subset_sums(weights) if m <= stop]
    # The indicator of failure is constant between breaks.  A witness m can be
    # reduced to the sum of the weights strictly below the threshold z(m).
    cut = {0, stop*K}
    cut.update(m*K for m in levels)

    def root(c, q):
        if q:
            require(K % q == 0, q)
            t = -c * (K//q)
            if 0 < t < stop*K:
                cut.add(t)

    for intercept, slope, r in zip(pos, slopes, direction):
        for side in (-1, 1):
            root(side*intercept - D*A + 2*E0, side*slope + 2*E1)
            for m in levels:
                root(side*(intercept-r*E0) - D*(A+m), side*(slope-r*E1))

    # Use integer time points at twice the break resolution to include midpoints.
    def sample(t):
        e = 2*K*E0 + t*E1
        bar = [2*K*p + s*t for p, s in zip(pos, slopes)]
        actual = [abs(x-r*e) for x, r in zip(bar, direction)]
        eligible = [v if abs(x)+2*e < 2*K*D*A else 0 for x, v in zip(bar, weights)]
        for m in levels:
            if 2*K*m > t:
                break
            if sum(v for y, v in zip(actual, weights) if y < 2*K*D*(A+m)) <= m:
                return m, 0, False, False
        b = sum(eligible[:ns])
        a = sum(eligible[ns:])
        if mode == "single":
            den = b
        else:
            den_b = b + (a if diagnostic else min(a, b))
            den_a = 2*(b+a)
            require((b*L//den_b if b else 0) + a*L//den_a <= L, (a, b))
            den = den_a if mode == "large" else den_b
        require(den and L % den == 0 and eligible[anchor], (den, eligible))
        return None, L//den, a > 0 and b > 0, a > b > 0

    total = 0
    first = None
    breaks = sorted(cut)
    shares = capped = later = False
    for left, right in zip(breaks, breaks[1:]):
        if first is None:
            m = sample(2*left)[0]
            if m is not None:
                first = (left, m)
        m, charge, mixed, cap = sample(left+right)
        require(m is None or first is not None, (left, right, m))
        later |= m is None and first is not None
        shares |= mixed
        capped |= cap
        total += (right-left)*charge
    if first is None:
        m = sample(2*breaks[-1])[0]
        if m is not None:
            first = (breaks[-1], m)
    value = F(total, K*L)
    if diagnostic:
        return value
    if mode == "single":
        target = F(1)
    elif mode == "small":
        eta = max(F(0), F(max(map(abs, slopes[ns:])) + E1, D)-1)
        target = max(F(1, 2), 1-eta)
    else:
        # Test the weaker 1/64 bound for horizon >= 1, total mass <= 15,
        # and speeds <= 12. With no failure the integral is at least 1/30.
        require(max(map(abs, slopes))+E1 <= 12*D and stop >= 1 and sum(weights) <= 15,
                slopes)
        target = F(1, 64)
    require(value >= target, (mode, value, target, weights, pos, slopes, shift))
    return (first is not None, later, shares, capped, value == target, value < 1)


def report(mode, cases):
    counts = [0]*6
    total = 0
    for params in cases:
        result = run(*params, mode)
        counts = [p+int(q) for p, q in zip(counts, result)]
        total += 1
    require(total > 0 and counts[0] > 0, counts)
    if mode == "single":
        require(counts[4] > 0 and counts[5] == 0, counts)
    if mode == "small":
        require(counts[2] > 0 and counts[3] > 0 and counts[5] > 0, counts)
    print(mode, "cases", total, "first failure", counts[0], "recovery", counts[1],
          "shared", counts[2], "cap binds", counts[3], "exact bound", counts[4],
          "below one", counts[5])


def single():
    for w, p, q, u, v in product(((1, 1, 1), (1, 2, 5), (7, 2, 1)),
                                 (-48, -24, 0, 16, 25, 50), (-24, 20, 31),
                                 (-8, -4, 0, 4, 8), (-8, -4, 0, 4, 8)):
        yield w, (0, p, q), (0, u, v), (0, 0), (0, 0, 0)


def shared(mode):
    for w, p, q, r, k, e in product(((1, 1, 1, 3), (1, 3, 2, 1), (3, 1, 1, 4)),
                                     (-42, 11, 25, 48), (-48, -12, 4, 20, 38),
                                     (-30, 0, 20, 24), (7, 8, 10, 12),
                                     ((0, 0), (1, 0), (0, 1))):
        if mode == "small":
            yield w, (0, p, q, r), (0, -3, k, 8), e, (0, -1, 1, 1)
        else:
            yield w, (q, p, 0, r), (-3*k, 2*k, 0, 8), e, (0, -1, 1, 1)


if __name__ == "__main__":
    report("single", single())
    report("small", shared("small"))
    report("large", shared("large"))
    # Remove the cap in the denominator as a negative control, not as a claim
    # about the realizability of any path by jointly Gaussian observations.
    failures = 0
    for case in shared("small"):
        eta = max(F(0), F(max(map(abs, case[2][2:])) + case[3][1], D)-1)
        value = run(*case, "small", diagnostic=True)
        failures += value < max(F(1, 2), 1-eta)
    sample = ((1, 1, 1, 3), (0, 11, -48, -30), (0, -3, 8, 8), (0, 0), (0, -1, 1, 1))
    value = run(*sample, "small", diagnostic=True)
    require(value == F(119, 120) and failures == 29, (value, failures))
    print("uncapped failures", failures, "uncapped example", value)
