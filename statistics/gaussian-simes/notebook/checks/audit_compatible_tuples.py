"""Finite audits for Notes 297–300. No analytic implication is automated."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod


def compatible():
    # All labeled graphs on five vertices. A zero weight means a missed test.
    # Count ordered admissible tuples via unordered independent sets.
    vertices = tuple(range(5))
    edges = list(combinations(vertices, 2))
    subsets = [s for n in range(1, 6) for s in combinations(vertices, n)]
    weights = [w for w in product(range(4), repeat=5) if any(w)]
    masses = [[prod(w[i] for i in s)*factorial(len(s)) for s in subsets]
              for w in weights]
    local_sums = [[sum(w[i] for i in vertices if mask >> i & 1)
                   for w in weights] for mask in range(32)]
    total = [sum(w) for w in weights]
    sizes = [len(s) for s in subsets]
    counts = [0]*6
    strict = [0]*6
    trials = 0
    for graph in range(1 << len(edges)):
        closed = [1 << i for i in vertices]
        for k, (i, j) in enumerate(edges):
            if graph >> k & 1:
                closed[i] |= 1 << j
                closed[j] |= 1 << i
        independent = [k for k, s in enumerate(subsets)
                       if all(not (closed[i] >> j & 1) for i, j in combinations(s, 2))]
        bound = list(map(max, zip(*(local_sums[m] for m in closed))))
        for w, A, B in zip(masses, total, bound):
            exact = [0]*6
            for k in independent:
                exact[sizes[k]] += w[k]
            lower = 1
            for n in range(1, 6):
                lower *= max(0, A-(n-1)*B)
                assert exact[n] >= lower
                if lower:
                    counts[n] += 1
                    strict[n] += int(exact[n] > lower)
            trials += 1
    assert trials == 1024*(4**5-1) and min(counts[1:]) > 0
    print("graphs x nonempty weight vectors", trials)
    print("positive lower bounds by tuple size", *counts[1:])
    print("strict among positive bounds", *strict[1:])


def exponents():
    # Express every bound after division by its reference mass in powers of K.
    # T<=K, D*T<=K and mu^{-1}<=100*K*T, with constants suppressed.
    r, g, cut, gap = 36, 48, 4, 60
    assert F(406, 10**5) < F(1,100)
    assert F(14*201, 10**7) < F(1,100)
    assert 2**2*F(g,200) < F(98,100)**2
    slack_r = -r-cut-F(1,2)
    slack_g = -g-F(3,2)
    losses = (-F(200,3)+3, 6+1+2-gap, 1+1+1+1+cut-gap)
    assert max(losses) < min(slack_r, slack_g)
    # The strong contribution uses D*T^(3/2)<=K^(3/2).
    mixed = max(4+F(3,2)-g, 4+F(3,2)-gap, 5+2-gap)
    assert mixed < slack_r
    # For triples with two strong edges use T^2*D <= K^2.
    triples = 5+2+2-F(r,3)
    single = 5+2+4-gap
    shift = 4+F(3,2)+2+(4-gap)
    gradient = 1+F(1,2)+max(1-gap, 1+6-r)
    weak = 6+3+max(-gap, gradient)
    loss_p = max(triples, single, shift, weak)
    assert loss_p < -F(5,2) and loss_p < -F(3,2)
    assert F(1,200)-F(7,1500) == F(1,3000)
    assert F(1,2)*(1-F(1,1500)) > F(gap,200)
    print("R and G slack, largest replacement error", slack_r, slack_g, max(losses))
    print("R interaction, two strong, one strong, shift, weak",
          mixed, triples, single, shift, weak)
    print("minimum spare exponent after absorbing pair costs", -F(5,2)-loss_p)


if __name__ == "__main__":
    exponents()
    compatible()
