"""Finite independent checks for Notes 421–426. Run without -O."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import lcm
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def assignments():
    # Arbitrary neighbourhood graphs. Test the local exponent when the
    # graph induced by active points is a union of cliques.
    total = cliques = outsider = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            balls = [{i} for i in range(n)]
            for t, (i, j) in enumerate(edges):
                if mask >> t & 1:
                    balls[i].add(j)
                    balls[j].add(i)
            for states in product(range(3), repeat=n):
                total += 1
                active = {i for i, s in enumerate(states) if s}
                nearest = {i: min((states[j], j) for j in active & balls[i])[1]
                           for i in active}
                portions = {i: {j for j in active if nearest[j] == i}
                            for i in active}
                assert sum(map(len, portions.values())) == len(active)
                outsider += any(p and i not in p for i, p in portions.items())
                if any(not (active & balls[i] <= balls[j])
                       for i in active for j in active & balls[i]):
                    continue
                cliques += 1
                # Compare formal coefficients, keeping even the labels.
                coeff = {}
                for i in active:
                    group = tuple(sorted(active & balls[i]))
                    coeff[group] = coeff.get(group, F(0)) + F(1, len(group))
                assert coeff == {tuple(sorted(g)): F(1)
                                 for g in portions.values() if g}
    assert outsider > 0
    print(total, "graphs with point states,", cliques, "clique cases,",
          outsider, "cases with a centre assigned others but not itself")


def payments():
    # Positions are in units of alpha/den. Every endpoint is integral,
    # so integration reduces to an exact sum, independent of alpha.
    den = 5
    count = flat = strict = 0
    for n in range(1, 6):
        for tail in combinations_with_replacement(range(1, den + 1), n - 1):
            q = (den,) + tail[::-1]
            assert sum(min(i, j) for i in q for j in q) == sum(
                (2 * j + 1) * v for j, v in enumerate(q))
            slack = sum(q) - max(j * v for j, v in enumerate(q, 1))
            assert (slack == 0) == (q[-1] == den)
            assert all(slack >= min(a - b, b) for a in q for b in q)
            for m in range(5):
                top = m + n
                scale = lcm(*range(1, top + 1))
                for bg in combinations_with_replacement(range(1, top + 2), m):
                    count += 1
                    # For each rank, find the last source position giving
                    # a crossing. Include background-only crossings.
                    cuts = []
                    for k in range(1, top + 1):
                        need = k - sum(i <= k for i in bg)
                        cuts.append(top * den if need <= 0
                                    else k * q[need-1] if need <= n else 0)
                    pay = [0] * n
                    k = top
                    for x in range(1, top * den + 1):
                        while k and cuts[k-1] < x:
                            k -= 1
                        if k == 0:
                            break
                        assert sum(v <= k for v in bg) + sum(
                            x <= k * v for v in q) == k
                        for j, v in enumerate(q):
                            if x <= k * v:
                                pay[j] += scale // k
                    assert all(x <= y * scale for x, y in zip(pay, q))
                    if not m:
                        assert sum(pay) == (sum(q) - slack) * scale
                    if not slack:
                        flat += 1
                        assert sum(pay) == sum(q) * scale
                    strict += sum(pay) < sum(q) * scale
    print(count, "exact insertion integrals,", flat, "flat batches,",
          strict, "strict inequalities")


def chain():
    # Intervals for the orthogonal comparison in Note 426. No claim
    # about an asymptotic cutoff is inferred from the finite examples.
    ctx.prec = 128
    cases = 0
    for n in (2, 3, 8, 21, 64, 159):
        c = [(arb.pi() * j / (2 * n)).cos() for j in range(n + 1)]
        for a in range(n + 1):
            for b in range(n + 1):
                if a + b == 0:
                    continue
                # 1-cos(a Delta)cos(b Delta) >= (a+b)^2/(8 n^2)
                assert 8*n*n*(1-c[a]*c[b]) > (a+b)**2
                cases += 1
    print(cases, "interval comparisons of chain distances")


if __name__ == "__main__":
    assignments()
    payments()
    chain()
    print("Finite checks only. The conditional limit argument requires independent review.")
