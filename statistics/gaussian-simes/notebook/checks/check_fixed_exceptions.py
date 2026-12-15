"""Exact finite checks for Notes 1143, 1150, 1153, 1154. Python 3.10+.

All masses and p-values have denominator N. A cut is the largest p-value
numerator for X at which a nonempty subset succeeds, with 0 and N allowed.
The reported finite counts do not estimate Gaussian probabilities.
"""
from itertools import product

N = 20
X = 8
W = (2, 1, 1, 3, 2)
GROUPS = ((0, 1), (2, 3), (4,))
V = tuple(sum(W[i] for i in group) for group in GROUPS)
B = sum(W)
ALPHA = X + B
GRID = (1, 2, 3, 4, 5, 7, 9, 10, 13, 16, 17, 18)


def require(test, *details):
    if not test:
        raise ArithmeticError(details)


def index_sets(n):
    return [tuple(i for i in range(n) if (mask >> i) & 1) for mask in range(1 << n)]


def subsets(weights):
    return [(indices, sum(weights[i] for i in indices)) for indices in index_sets(len(weights))]


def by_subsets(p, sets):
    # Give priority to an exterior-only witness. Otherwise record a witness
    # containing X at the largest possible mass.
    cut, witness = X, ()
    for indices, mass in sets:
        if not indices:
            continue
        largest = max(p[i] for i in indices)
        if largest <= mass:
            return N, indices
        if largest <= X + mass and cut < X + mass:
            cut, witness = X + mass, indices
    return cut, witness


def by_order(p, weights):
    # Compare the two definitions without enumerating p_X.
    cut, total = X, 0
    for value, w in sorted(zip(p, weights)):
        total += w
        if value <= total:
            return N
        if value <= X + total:
            cut = X + total
    return cut


def run():
    require(B == sum(V) and ALPHA < N, B, V, ALPHA)
    full = subsets(W)
    compressed = subsets(V)
    solo = [subsets(tuple(W[i] for i in group)) for group in GROUPS]
    pairs = ((0, 1), (0, 2), (1, 2))
    table = {}
    for p in product(GRID, repeat=len(V)):
        cut = by_subsets(p, compressed)[0]
        require(cut == by_order(p, V), "compressed", p)
        table[p] = cut

    models = choices = losses = gains = equal = close = tight = 0
    pair_tests = triple = triple_needed = 0
    tight_example = triple_example = gain_example = None
    for p in product(GRID, repeat=len(W)):
        models += 1
        cut, witness = by_subsets(p, full)
        require(cut == by_order(p, W), "full", p)
        # Note 1150 (1) at a fixed exterior sample, counting the N
        # possible numerators of p_X. The endpoints have mass here.
        band = ALPHA - min(ALPHA, cut)
        center = (N - ALPHA) * (cut == N)
        require(ALPHA - cut == band - center, "split", p)
        # Class activation and full-cluster success are distinct.
        grouped = [tuple(p[i] for i in group) for group in GROUPS]
        active = sum(min(q) <= B for q in grouped)
        succeeded = sum(by_subsets(q, s)[0] == N for q, s in zip(grouped, solo))
        excess = int(cut == N) - succeeded
        spread = max(max(q) - min(q) for q in grouped)
        selected = set(witness)
        used = [j for j, group in enumerate(GROUPS) if not selected.isdisjoint(group)]
        added = sum(V[j] for j in used) - sum(W[i] for i in witness)
        old_mass = sum(W[i] for i in witness) + (0 if cut == N else X)
        require(all(p[i] <= old_mass for i in witness), "witness", p)
        if cut != N:
            require(cut == old_mass, "witness with X", p)
        for rep in product(*grouped):
            choices += 1
            other = table[rep]
            if cut > other:
                losses += 1
                # Note 1154. The new mass is old_mass + added. Some
                # representative must miss even this increased cutoff.
                require(added >= min(W), "partial", p, rep)
                failing = [j for j in used if rep[j] > old_mass + added]
                require(failing and all(rep[j] - min(p[i] for i in GROUPS[j]
                                                       if i in selected) > added
                                        for j in failing), "gap", p, rep)
                if spread == min(W) + 1:
                    tight += 1
                    if tight_example is None:
                        tight_example = (p, rep, cut, other, added)
            elif cut < other:
                gains += 1
                if spread <= min(W) and gain_example is None:
                    gain_example = (p, rep, cut, other)
            else:
                equal += 1
            if spread <= min(W):
                close += 1
                require(cut <= other, "collapse", p, rep)
            # Note 1153. Test the relaxed pair bound when every class
            # member stays within 1/N of the representative in p units.
            if spread > 1:
                continue
            bound = 0
            for i, j in pairs:
                u, v, s = V[i], V[j], V[i] + V[j]
                bound += int(u - 1 < rep[i] <= s + 1 and v - 1 < rep[j] <= s + 1)
                bound -= int(rep[i] <= u - 1 and rep[j] <= v - 1)
            if active <= 2:
                pair_tests += 1
                require(excess <= bound, "pairs", p, rep, excess, bound)
            else:
                triple += 1
                if excess > bound:
                    triple_needed += 1
                    if triple_example is None:
                        triple_example = (p, rep, excess, bound)
    require(models == len(GRID) ** len(W), models)
    require(choices == losses + gains + equal, choices)
    require(all((tight, pair_tests, triple_needed, gain_example)), "missing coverage")
    print("denominator", N, "X mass", X, "exterior masses", W, "class masses", V)
    print("exterior tuples", models, "representative choices counted with tuples", choices)
    print("cuts original > collapsed", losses, "original < collapsed", gains, "equal", equal)
    print("within-class range <= 1, comparisons", close, "losses 0")
    print("range 2, losses", tight, "first (p, rep, original cut, collapsed cut, added)", tight_example)
    print("range <= 1, first gain (p, rep, original cut, collapsed cut)", gain_example)
    print("pair bounds checked", pair_tests, "three active classes", triple)
    print("failures if the triple remainder is omitted", triple_needed)
    print("first (p, rep, excess, pair bound)", triple_example)
    print("OK")


if __name__ == "__main__":
    run()
