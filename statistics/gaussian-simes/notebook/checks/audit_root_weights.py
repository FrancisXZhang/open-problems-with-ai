"""Exact discrete checks of Notes 770-776. Standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod

from audit_forced import families, reach


@lru_cache(maxsize=None)
def grid(m, mass, h):
    fam = families(mass)
    hist = Counter()
    for p in product(range(1, m+1), repeat=len(mass)):
        if not reach(fam, p, 0)[0]:
            hist[reach(fam, p, h)] += 1
    assert sum(w*c for (w, S), c in hist.items()) == h*m**len(mass)
    return hist


def moment(m, mass, h, p):
    num = sum(c*w**(p+1) for (w, S), c in grid(m, mass, h).items())
    return F(num, h*m**(len(mass)+p))


def mappings():
    cases = cells = rec = 0
    for m, roots, mass in ((12, (1, 2), (1, 1, 1)),
                           (16, (2, 1, 1), (1, 2, 1)),
                           (15, (1, 1), (1, 1, 2, 1)),
                           (19, (1, 3), (1, 1, 1, 2))):
        h, r, n = sum(roots), len(roots), len(mass)
        free = m-h-sum(mass)
        weights = roots+mass+(free,)
        by_root = Counter()
        for arrow in product(range(len(weights)), repeat=n):
            q = list(roots)
            for j, a in enumerate(mass, r):
                seen = set()
                while r <= j < n+r and j not in seen:
                    seen.add(j)
                    j = arrow[j-r]
                if j < r:
                    q[j] += a
            for i in range(r):
                by_root[i, sum(q)] += q[i]*prod(weights[j] for j in arrow)
            cases += 1
        for i, a in enumerate(roots):
            for w in range(h, h+sum(mass)+1):
                count = sum(c for (v, S), c in grid(m, mass, h).items() if v == w)
                assert a*w*(m-w)*count == by_root[i, w]*h*free
                cells += 1
        for p in range(1, 8):
            rhs = F(h, m)*moment(m, mass, h, p-1)
            for j, a in enumerate(mass):
                rest = mass[:j]+mass[j+1:]
                rhs += F(a, m)*moment(m, rest, h+a, p)
            assert rhs == moment(m, mass, h, p)
            rec += 1
    print("Exact random maps, weighted root bins, moment recursions", cases, cells, rec)


def exterior():
    tests = prefixes = tv = 0
    for m, mass, w in ((13, (1, 2, 2), 1), (15, (2, 1), 4),
                       (14, (1, 1, 1, 1), 3), (16, (1, 2, 1, 2), 2)):
        fam = families(mass)
        rows = [p for p in product(range(1, m+1), repeat=len(mass))
                if not reach(fam, p, w)[1]]
        n = len(rows)
        tests += n
        assert n == (m-w-sum(mass))*(m-w)**(len(mass)-1)
        for j, a in enumerate(mass):
            groups = defaultdict(Counter)
            for p in rows:
                groups[p[:j]][p[j]] += 1
            # Every conditional p-value is stochastically larger than uniform.
            for hist in groups.values():
                total = sum(hist.values())
                partial = 0
                for i in range(1, m+1):
                    partial += hist[i]
                    assert m*partial <= total*i
                prefixes += 1
            hist = Counter(p[j] for p in rows)
            dist = F(sum(abs(m*hist[i]-n) for i in range(1, m+1)), 2*m*n)
            assert dist <= F(w, m)+F(a, m-w-sum(mass)+a)
            tv += 1
    print("Exact exterior samples, conditional prefixes, marginal TV bounds",
          tests, prefixes, tv)


def algebra():
    count = 0
    for n in range(1, 10):
        e = F(1, 8*n)
        delta = e/(4*(1+e))
        assert (1-2*delta)*(1+e) >= 1
        for k in range(2, 1000):
            assert k-1-F(k-2, 2) == F(k, 2)
            assert 2+F(k-2, 2) >= F(k-1, 2)
            count += 1
    assert F(1, 6)-F(1, 48) > F(1, 8) > F(1, 64)+F(4, 10**12)
    assert F(1, 12)-F(1, 48) > 0
    print("Exact exponent comparisons", count)


if __name__ == "__main__":
    mappings()
    exterior()
    algebra()
