"""Exact finite checks for Notes 1123, 1125, 1127. Python 3.10+, standard library."""
from fractions import Fraction
from itertools import product


def require(condition, witness):
    if not condition:
        raise ArithmeticError(witness)


def subsets(weights):
    n = len(weights)
    for mask in range(1, 1 << n):
        members = tuple(i for i in range(n) if mask & (1 << i))
        yield members, sum(weights[i] for i in members)


def check_shares():
    # Encode each p value in units of beta / sum(weights); the sign encodes direction.
    total = accepted = simultaneous = 0
    for weights in ((1, 1, 1, 1), (1, 1, 2, 3), (1, 2, 4)):
        top = sum(weights)
        domain = [s * j for s in (-1, 1) for j in range(1, top + 2)]
        families = tuple(subsets(weights))
        for values in product(domain, repeat=len(weights)):
            total += 1
            feasible = [(I, m) for I, m in families if
                        all(0 < values[i] <= m for i in I)
                        or all(-m <= values[i] < 0 for i in I)]
            q = [0] * len(weights)
            # Separate computation by growing the admissible thresholds, including ties.
            for sign in (-1, 1):
                for cut in range(1, top + 1):
                    members = [i for i, x in enumerate(values) if 0 < sign*x <= cut]
                    mass = sum(weights[i] for i in members)
                    if mass >= cut:
                        for i in members:
                            q[i] = mass
            direct = [max((m for I, m in feasible if i in I), default=0)
                      for i in range(len(weights))]
            require(q == direct, (weights, values, q, direct))
            cost = sum(Fraction(w, m) for w, m in zip(weights, q) if m)
            signs = set(values[I[0]] > 0 for I, _ in feasible)
            require(cost == len(signs), (weights, values, cost, signs))
            accepted += bool(feasible)
            simultaneous += len(signs) == 2
    print("signed subset cases", total, "accepted", accepted, "both signs", simultaneous)


def check_windows():
    # Exact lengths on a common partition of the U interval; endpoints are null sets.
    cases = 0
    for n in range(1, 17):
        for weights in product(range(1, 5), repeat=3):
            mass = sum(weights)
            for bits in product((0, 1), repeat=3):
                length = sum(b*w for b, w in zip(bits, weights))
                for reference in (0, 1):
                    # Widen the strip by n/16 of a mass unit.
                    original = length * 16
                    shifted = min(mass*16, original + n)
                    changes = sum((i < original) != reference for i in range(16*mass))
                    require(changes == sum(16*w*abs(b-reference)
                                           for w, b in zip(weights, bits)), bits)
                    require(0 <= shifted - original <= n, (bits, n))
                    cases += 1
    print("interval lengths", cases)


def check_paired_shifts():
    # a=4, u=1/4096, xi=1/32. Measure residuals and scores in units xi/4096.
    # The core consists of indices 0..3. The last label is outside the core.
    # Use a star of distant pairs with the last label at the centre.
    weights = (2048, 1024, 512, 511, 1)
    mass, clip, spread = 4096, 128, 16
    sets = [(I, m) for I, m in subsets(weights) if m * 2 >= mass]
    cases = central = varied = clipped = witnesses = trimmed = 0
    domain = (-550000, -9000, -512, -128, -65, -24, -9, -2, 0, 2, 9, 24, 65, 128, 512, 9000, 550000)
    for rest in product(domain, repeat=4):
        h = (0,) + rest
        cases += 1
        scores = []
        for sign in (-1, 1):
            y = tuple(x * sign for x in h)
            direct = max(min(y[i] for i in I) + m - mass for I, m in sets)
            greedy = max(cut - sum(w for w, r in zip(weights, y) if r < cut)
                         for cut in set(y)
                         if 2*sum(w for w, r in zip(weights, y) if r >= cut) >= mass)
            require(greedy == direct, (y, direct, greedy))
            scores.append(max(-clip, greedy))
            clipped += greedy < -clip
            # Each hypothetical witness of weight >= 3/4 has some retained members.
            # In score units the correction is sum(w*abs(h))/(a*mass/xi).
            bad_mass_charge = sum(w*abs(x) for w, x in zip(weights, y))
            for I, p in sets:
                if 4*p < 3*mass or bad_mass_charge > mass * 131072:
                    continue
                kept = tuple(i for i in I if y[i] > -524288)
                trimmed += len(kept) < len(I)
                require(sum(weights[i] for i in kept)*2 >= mass, (y, I))
                target = min(y[i] for i in kept) - (mass-p)
                require(scores[-1]*524288 + bad_mass_charge >= target*524288, (y, I))
                witnesses += 1
        scaled_q = 4*sum(w*abs(x) for w, x in zip(weights[:-1], h[:-1]))
        loss = -sum(scores)
        require(loss*mass >= -2*scaled_q, h)
        if 2*scaled_q <= clip*mass:
            central += 1
            require(loss >= 0, h)
            far = sum(w for w, x in zip(weights[:-1], h[:-1])
                      if abs(x-h[-1]) >= spread)
            # N = far/(mass-1), since every core row has the same unique partner.
            if 4*far > mass-1:
                varied += 1
                require(loss*16 >= 1, (h, loss, far))
    require(0 < varied < central < cases and clipped > 0 and trimmed > 0, "coverage")
    print("paired profiles", cases, "moderate", central,
          "moderate with spread", varied, "clipped signs", clipped)
    print("retained-set checks", witnesses, "with trimming", trimmed)


if __name__ == "__main__":
    check_shares()
    check_windows()
    check_paired_shifts()
