"""Finite deterministic checks for 630-633. No Brownian simulation.

The envelope calculation uses coprime grid denominators on [0,1]:
distinct running heights cannot tie at a maximum on these particular grids.
A separate example illustrates why this hypothesis is needed.
"""
from itertools import combinations_with_replacement, product


def check_envelope():
    # The obstacles increase to 35 in steps of 7. Running maxima use
    # steps of 5, starting at zero. Exclude the possible gap of 35.
    barriers = [tuple(7*j for j in b)+(35,)
                for b in combinations_with_replacement(range(6), 3)]
    heights = [(0,)+tuple(5*j for j in b)
               for b in combinations_with_replacement(range(7), 3)]
    total = ties = distinct = 0
    for R in barriers:
        for G in heights:
            values = [a-b for a, b in zip(R, G)]
            base = max(values)
            active = [i for i in range(4) if values[i] == base]
            last = active[-1]
            assert len({R[i] for i in active}) == 1
            for P in barriers:
                # theta=1/100. An inactive value is at least 1 below
                # the maximum, and the change in any gap is at most .70.
                trial = max(99*r+p-100*g for r, p, g in zip(R, P, G))
                assert trial-100*base == P[last]-R[last]
                assert abs(trial-100*base) <= max(abs(p-r) for p, r in zip(P, R))
                ties += (len(active) > 1)
                distinct += (P[last] != P[active[0]])
                total += 1
    # If distinct levels tie, the last point need not give the derivative.
    # R=(0,1), G=(0,1), P=(1,1): maximum increases by theta, last slope=0.
    r, g, p = (0, 1), (0, 1), (1, 1)
    trial = max(99*a+b-100*c for a, b, c in zip(r, p, g))
    assert trial == 1 and trial != p[-1]-r[-1]
    return total, ties, distinct


def reject(values, masses):
    # Exhaust all subsets for a small table.
    for mask in range(1, 1 << len(values)):
        idx = [i for i in range(len(values)) if mask & (1 << i)]
        if max(values[i] for i in idx) <= sum(masses[i] for i in idx):
            return True
    return False


def check_sorting():
    total = changes = 0
    for masses in product(range(1, 4), repeat=3):
        if sum(masses) >= 8:
            continue
        for old in product(range(1, 9), repeat=3):
            order = sorted(range(3), key=old.__getitem__)
            prefixes = [sum(masses[i] for i in order[:j]) for j in range(1, 4)]
            left = reject(tuple(p-1 for p in old), masses)
            right = reject(tuple(p+1 for p in old), masses)
            original = reject(old, masses)
            for delta in product((-1, 0, 1), repeat=3):
                new = tuple(p+d for p, d in zip(old, delta))
                actual = reject(new, masses)
                assert right <= actual <= left
                if original != actual:
                    assert any(abs(old[i]-q) <= 1 for i, q in zip(order, prefixes))
                    changes += 1
                total += 1
    return total, changes


def check_lines():
    # Integer vectors all have Euclidean norm 65.
    lines = [(a, b, c) for a in range(66) for b in range(-65, 66)
             for c in range(-65, 66) if a*a+b*b+c*c == 65**2]
    def dot(u, v):
        return abs(sum(i*j for i, j in zip(u, v)))
    def close(u, v):
        return 16*dot(u, v)**2 >= 15*65**4
    triples = 0
    for center in lines:
        near = [v for v in lines if close(center, v)]
        for u, v in product(near, repeat=2):
            assert 8*dot(u, v) >= 7*65**2
            # Under the dichotomy the two outer vectors must be close.
            assert 4*dot(u, v) > 65**2
            triples += 1
    return len(lines), triples


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    total, ties, distinct = check_envelope()
    print(f"Envelope comparisons: {total}. Multiple maxima: {ties}. Different slopes: {distinct}.")
    total, changes = check_sorting()
    print(f"Perturbed tables: {total}. Changed decisions: {changes}.")
    directions, triples = check_lines()
    print(f"Integer directions: {directions}. Ordered triples with a common neighbor: {triples}.")
