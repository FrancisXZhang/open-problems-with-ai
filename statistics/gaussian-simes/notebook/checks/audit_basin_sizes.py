"""Finite arithmetic checks for Note 609.

Enumerate all arrows directly, resolving a root's labels by repeated
preimages. Compare with the two count formulas and sequential conditioning.
No random sampling, floating point arithmetic or external modules.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def count_maps(m, k, p, q):
    """Mass per label is p/q. Target m is the unused probability."""
    n = m - k
    counts = Counter()
    for arrows in product(range(m + 1), repeat=n):
        def size(root):
            found = {root}
            while True:
                coming = {v for v in range(n) if arrows[v] in found}
                if coming <= found:
                    return len(found)
                found.update(coming)

        zeros = arrows.count(m)
        counts[size(n), size(n + 1)] += (q - m*p)**zeros * p**(n-zeros)
    assert sum(counts.values()) == q**n
    return {key: Fraction(num, q**n) for key, num in counts.items()}


def one(m, k, p, q, a):
    n = m - k
    return Fraction(comb(n, a-1) * (a*p)**(a-1) * (q-a*p)**(n-a+1),
                    a * q**n)


def two(m, k, p, q, a, b):
    n = m - k
    other = n - a - b + 2
    return Fraction(comb(n, a-1)*comb(n-a+1, b-1)
                    * (a*p)**(a-1) * (b*p)**(b-1)
                    * (q-(a+b)*p)**other, a*b*q**n)


def audit(m, k, p, q, direct):
    n = m - k
    enumerated = count_maps(m, k, p, q) if direct else None
    joint = {}
    for a in range(1, n + 2):
        for b in range(1, n-a + 3):
            joint[a, b] = two(m, k, p, q, a, b)
            assert joint[a, b] == one(m, k, p, q, a) * one(
                m-a, k-1, p, q-a*p, b)
    assert sum(joint.values()) == 1
    if direct:
        assert enumerated == joint
    for a in range(1, n + 2):
        marginal = sum(joint[a, b] for b in range(1, n-a + 3))
        assert marginal == one(m, k, p, q, a)
    # A simple path of h arrows to the root has h distinct new labels.
    paths, falling = Fraction(1), 1
    for h in range(1, n + 1):
        falling *= n - h + 1
        paths += falling * Fraction(p, q)**h
    assert paths == sum(a*v for (a, b), v in joint.items())
    return len(joint)


if __name__ == "__main__":
    tables = maps = pairs = 0
    for m in range(2, 9):
        for k in range(max(2, m-5), m+1):
            for p, q in [(1, m+1), (2, 2*m+1), (1, 2*m), (1, 7*m)]:
                pairs += audit(m, k, p, q, True)
                tables += 1
                maps += (m+1)**(m-k)
    print(f"Direct tables: {tables}. Directed maps: {maps}. Pair cells: {pairs}.")
    tables = pairs = 0
    for m in (16, 23, 37, 64, 100):
        for k in (2, 4, m//2):
            for p, q in [(1, m+1), (m*m, m**3+1), (1, 2*m)]:
                pairs += audit(m, k, p, q, False)
                tables += 1
    print(f"Additional formula tables: {tables}. Pair cells: {pairs}.")
    print("Exact marginals, joint masses, conditional laws and path means matched.")
