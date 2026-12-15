"""Finite exact checks for Notes 885-887. No simulated clocks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def exploration(t, k, starts):
    # Integer masses, including the mass of label 0, in the last slot.
    # Active roots have indices 0,...,k-1 in this implementation.
    stop = len(t)-1
    outside = tuple(range(k, stop))
    ids = range(len(t))
    direct = Counter()
    streamed = Counter()
    assignments = streams = 0
    # First enumerate complete independent random maps and then starts.
    for dest in product(ids, repeat=len(outside)):
        arrow = dict(zip(outside, dest))
        roots = list(ids)
        for i in outside:
            j = i
            seen = set()
            while j in arrow and j not in seen:
                seen.add(j)
                j = arrow[j]
            roots[i] = stop if j in seen else j
        for sources in product(ids, repeat=starts):
            first = [starts+1]*k
            for step, i in enumerate(sources, 1):
                if roots[i] < k:
                    first[roots[i]] = min(first[roots[i]], step)
            direct[tuple(first)] += prod(t[i] for i in dest+sources)
            assignments += 1
    # Now use a single stream with exactly the same sample denominator.
    # At most len(outside) first encounters can use a draw without
    # completing a start. Unused draws are included in the probability.
    for seq in product(ids, repeat=starts+len(outside)):
        seen = set()
        first = [starts+1]*k
        done = 0
        counts = Counter()
        for i in seq:
            counts[i] += 1
            if i < k:
                first[i] = min(first[i], done+1)
            if i == stop or i < k or i in seen:
                done += 1
            seen.add(i)
            assert done == sum(counts.values())-sum(j in seen for j in outside)
            assert done >= sum(counts.values())-len(seen-{stop})
            if done == starts:
                break
        assert done == starts
        streamed[tuple(first)] += prod(t[i] for i in seq)
        streams += 1
    assert direct == streamed
    assert sum(direct.values()) == sum(t)**(starts+len(outside))
    return assignments, streams, len(direct)


def insertions():
    # Check monotonicity of the collision counter at every prefix
    # when one earlier observation of a given label is added.
    checked = 0
    for seq in product(range(4), repeat=5):
        for place in range(6):
            for label in range(3):
                old = seq[:place]
                new = old+(label,)
                for end in range(place, 6):
                    a = old+seq[place:end]
                    b = new+seq[place:end]
                    before = len(a)-len(set(a)-{3})
                    after = len(b)-len(set(b)-{3})
                    assert before <= after <= before+1
                    checked += 1
    return checked


def weights():
    # Algebraic checks for arbitrary ordered scales. Use rational,
    # truncated sums with several increasing choices of scale ratio.
    checks = 0
    for m in range(3, 7):
        for power in (1, 3, 11):
            edges = list(combinations(range(m), 2))
            u = [F(1, 2**(power*i)) for i in range(m)]
            for ratio in (F(1), F(3, 2), F(2)):
                b = [min(F(1), sum(F(33, 64)**j*min(1, x*ratio**j)
                                   for j in range(9))) for x in u]
                # Raise ratios A_i to the 32nd power to clear theta=1/32.
                A = [b[i]**32/u[i]**33 for i in range(m)]
                assert A == sorted(A) and min(A) >= 1
                for e, f in product(edges, repeat=2):
                    if m-1 in e:
                        continue
                    hits = Counter(e+f)
                    # Cancel equal u powers on both sides of (4).
                    assert prod(A[i] for i in range(m) if hits[i] == 2) <= A[-1]**2
                    assert hits[m-1] <= 1
                    checks += 1
    return checks


def constants():
    for p in (6, 12):
        assert F(31, 32)-(1+(p-2)*F(33, 32))/p >= F(1, 64)
    assert F(45, 16)-F(5, 2)*F(33, 32) >= 0
    assert 2**(11*6) <= 2**(36*2)
    assert 2**(11*12) <= 2**(36*4)
    assert F(127, 128)**64 >= F(1, 2)
    assert 50+1+2+36+4+44 <= 140
    assert 140*3+1-447 == -26
    for n in range(3, 257):
        assert (4*n)**3 <= 2**(4*n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases = [((1, 2, 1), 2, 4), ((1, 3, 4, 2), 2, 4),
             ((2, 1, 3, 2, 1), 2, 4), ((5, 3, 1, 1, 2), 3, 4),
             ((1, 2, 3, 4, 5, 1), 3, 3)]
    runs = [exploration(*case) for case in cases]
    print("Complete maps with starts, label streams, first-hit vectors",
          *(sum(a) for a in zip(*runs)))
    print("Collision comparisons after insertion", insertions())
    print("Endpoint compensation comparisons", weights())
    constants()
    print("Finite checks passed. Poisson and analytic estimates need separate review.")
