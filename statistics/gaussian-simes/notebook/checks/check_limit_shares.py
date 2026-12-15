"""Exact finite checks for the moment recursion and the ray integral in 991-994."""
from fractions import Fraction
from itertools import product
from math import lcm


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def moment_check():
    # Independently sample one uniform bin per group. Within a group each
    # coordinate permutes the bins. All thresholds are multiples of 1/N.
    N = 20
    rows = [
        [(1, 1, 0), (2, -1, 19), (1, 3, 7)],
        [(1, 7, 5), (3, 7, 5)],
        [(2, 9, 3), (2, -3, 4)],
    ]
    for group in rows:
        for _, a, b in group:
            assert len({(a*i+b) % N for i in range(N)}) == N
    weights = [sum(h for h, a, b in row) for row in rows]
    Q1, Q2 = {}, {}
    samples = 0
    for mask in range(1 << len(rows)):
        chosen = [j for j in range(len(rows)) if mask & (1 << j)]
        total = sum(weights[j] for j in chosen)
        size = N - total + 1
        m1, m2 = [0]*size, [0]*size
        for states in product(range(N), repeat=len(chosen)):
            ordered = sorted(((a*state+b) % N+1, h)
                             for j, state in zip(chosen, states)
                             for h, a, b in rows[j])
            mass, starts = 0, []
            for value, h in ordered:
                mass += h
                starts.append((value - mass, mass))
            for s in range(size):
                best = s + max((w for threshold, w in starts if threshold <= s), default=0)
                m1[s] += best
                m2[s] += best*best
                samples += 1
        for s in range(size):
            Q1[mask, s] = Fraction(m1[s], N**len(chosen))
            Q2[mask, s] = Fraction(m2[s], N**len(chosen))
            # Convert each mass to probability units only in the multiplier.
            upper = s*Q1[mask, s] + sum(
                Fraction(weights[j], N)*Q2[mask ^ (1 << j), s + weights[j]]
                for j in chosen)
            assert Q2[mask, s] <= upper
    print("Moment recursion: systems with forced mass", len(Q2), "cells", samples)


def thresholds(weight):
    n = len(weight)
    masks = range(1 << n)
    sets = [[i for i in range(n) if m & (1 << i)] for m in masks]
    u = [sum(weight[i] for i in row) for row in sets]
    for v in [
            u,
            [x+20 for x in u],
            [x+17*(2*x >= sum(weight)) for x in u],
            [u[j]+13*(j & 1)+7*((j & 6) == 6) for j in masks],
            [u[j]+len(sets[j])**3 for j in masks]]:
        assert all(v[m] < v[m | (1 << i)] for m in masks for i in range(n)
                   if not m & (1 << i))
        yield sets, v


def ray_check():
    counts = [0, 0, 0, 0]
    for n in range(2, 6):
        for weights in [(1,)*n, tuple(range(1, n+1))]:
            for sets, v in thresholds(weights):
                unit = lcm(*v[1:])
                for L in product(range(1, 5), repeat=n):
                    # Form all breakpoints and take the union of the sets
                    # feasible on each open-left, closed-right interval.
                    events = {}
                    for j in range(1, 1 << n):
                        y = v[j]*min(L[i] for i in sets[j])
                        events[y] = events.get(y, 0) | j
                    ends = sorted(events, reverse=True) + [0]
                    integrals = [0]*n
                    selected = 0
                    for right, left in zip(ends, ends[1:]):
                        selected |= events[right]
                        assert right <= v[selected]*min(L[i] for i in sets[selected])
                        for i in sets[selected]:
                            integrals[i] += (right-left)*weights[i]*(unit//v[selected])
                    bound = [unit*u*l for u, l in zip(weights, L)]
                    assert all(x <= y for x, y in zip(integrals, bound))
                    assert (integrals == bound) == (len(set(L)) == 1)
                    counts[0] += 1
                    counts[1] += n
                    counts[2] += int(integrals == bound)
                    counts[3] += len(events)
    print("Rays, coordinate integrals, equality cases, intervals:", *counts)


if __name__ == "__main__":
    moment_check()
    ray_check()
    print("Exact checks passed. The Gaussian limit and uniformity need analytic review.")
