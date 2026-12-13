"""Finite exact checks for note 25, using only the Python standard library.
Not a test of the Gaussian tail estimates or the limiting arguments.
"""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)

def all_masks(n):
    return range(1, 1 << n)

def members(mask, n):
    return [j for j in range(n) if mask >> j & 1]

def check_shares(weights):
    # Scaled p/alpha on a grid with ties and nonrejections. After signing
    # the observation, positive edges identify admissible local partners.
    n = len(weights)
    total = sum(weights)
    masks = [0] + list(all_masks(n))
    mass = [sum(weights[j] for j in members(M, n)) for M in masks]
    edges = list(combinations(range(n), 2))
    sets = []
    for graph in masks_for_edges(len(edges)):
        positive = [1 << i for i in range(n)]
        for h, (i, j) in enumerate(edges):
            if graph >> h & 1:
                positive[i] |= 1 << j
                positive[j] |= 1 << i
        sets.append(positive)
    cases = missing = conflict = 0
    for values in product(range(1, total + 2), repeat=n):
        success = [M for M in masks if all(values[j] <= mass[M] for j in members(M, n))]
        largest = []
        for A in masks:
            U = 0
            for M in success:
                if M & A == M:
                    U |= M
            require(U in success, (values, A, U))
            largest.append(U)
        S = largest[-1]
        q = mass[S]
        for positive in sets:
            cases += 1
            if not S:
                continue
            f = F(0)
            loss = F(0)
            for i, A in enumerate(positive):
                M = largest[A]
                require((M | S) == S, (M, S))
                if M >> i & 1:
                    f += F(weights[i], mass[M])
                elif S >> i & 1:
                    loss += F(weights[i], q)
                    if 2 * mass[A & S] < q:
                        conflict += 1
            missing += loss > 0
            require(f + loss >= 1, (weights, values, positive, S, f, loss))
    return cases, missing, conflict

def masks_for_edges(n):
    return range(1 << n)

def check_integral(rng, n):
    # The anchor has scaled p value u. For the others take arbitrary
    # nondecreasing affine scores in u. Enumerate every subset containing it.
    raw = [rng.randint(1, 8) for _ in range(n)]
    weights = [F(w, sum(raw)) for w in raw]
    slopes = [F(1)] + [F(rng.randint(1, 11),rng.randint(1, 8)) for _ in raw[1:]]
    offsets = [F(0)] + [F(rng.randint(-5, 10), 10) for _ in raw[1:]]
    candidates = set()
    for mask in range(1, 1 << n, 2):
        J = members(mask, n)
        v = sum(weights[j] for j in J)
        limit = min((v-offsets[j])/slopes[j] for j in J)
        if limit > 0:
            require(limit <= v, (v, limit))
            candidates.add((v, limit))
    # Integrate the original conditional share directly in u.
    p = max(l for _, l in candidates)
    ugrid = sorted({F(0), F(1)} | {l for _, l in candidates})
    share = F(0)
    for left, right in zip(ugrid, ugrid[1:]):
        q = max((v for v,l in candidates if l >= right), default=0)
        if q:
            share += (right-left) / q
    # Independently evaluate the layer integral in v first. The length
    # in u with Q(u) >= v equals the largest limit among eligible subsets.
    grid = sorted({F(0), p, F(1)} | {v for v, _ in candidates})
    layers = F(0)
    for left, right in zip(grid, grid[1:]):
        L = max((l for v,l in candidates if v >= right), default=F(0))
        if right <= p:
            require(L >= right, (L, right, p))
            continue
        require(L <= left, (L, left, p))
        layers += L * (1/left - 1/right)
    require(0 <= share <= 1 and layers == 1-share, (layers, share))
    return int(share < 1)

def check_variance(rng, n):
    # Rational probability space for W, independent Bernoulli inclusion.
    events = [rng.randrange(1, 1 << 13) for _ in range(n)]
    probs = [F(rng.randrange(0, 8), 7) for _ in range(n)]
    eps = F(max(j.bit_count() for j in events),13)
    U = [F(0)]
    for mask in all_masks(n):
        joined = 0
        for j in members(mask, n):
            joined |= events[j]
        U.append(F(joined.bit_count(), 13))
    mu = second = loss = F(0)
    for M,val in enumerate(U):
        pr = F(1)
        for j, p in enumerate(probs):
            pr *= p if M >> j & 1 else 1-p
        delta = [val-U[M & ~(1<<j)] for j in range(n)]
        require(sum(delta) <= val, (M, val, delta))
        mu += val*pr
        second += val*val*pr
        loss += pr*sum(x*x for x in delta)
    require(0 <= second-mu*mu <= loss <= eps*mu, (mu, second, loss, eps))

if __name__ == '__main__':
    rng = Random(251213)
    for w in [(1,1,1,1),(1,1,2,3)]:
        print('weights', w, 'cases, cases with missing share, minority incidences', check_shares(w), flush=True)
    gaps=sum(check_integral(rng, 2 + j % 6) for j in range(800))
    print('layer identity 800 cases, positive deficit', gaps, flush=True)
    for j in range(160):
        check_variance(rng, 2+j%6)
    print('random subset variance 160 exact finite spaces. PASS')
