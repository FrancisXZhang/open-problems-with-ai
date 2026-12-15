"""Finite exact tests for Notes 1159, 1163 and 1165. Python 3.10+.

The first test uses integer coordinates in a deterministic band. The others
use independent uniform p-value numerators or count fixed grid events.
No Gaussian probabilities are estimated here.
"""
from itertools import product


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def subsets(t):
    ans = []
    for mask in range(1 << len(t)):
        group = tuple(i for i in range(len(t)) if (mask >> i) & 1)
        ans.append((group, sum(t[i] for i in group)))
    return ans


def band():
    n = gain = changed = 0
    first = None
    # Classes in order A, A, B, C. A coordinate may move by at most 1.
    # For the envelope, all four coordinates increase by 1 in absolute value.
    for t in ((1, 2, 4, 1), (1, 9, 2, 1), (13, 1, 2, 4)):
        C = (0, 0, 1, 2)
        sets = subsets(t)
        for curved in (0, 1):
            a = 5
            z = [a + 4*m + curved*m*m for m in range(sum(t)+1)]
            grid = sorted({0, a-2, a-1, a, a+1, z[-1]+2}.union(
                {z[m]-i for _, m in sets if m and m < sum(t) for i in (1, 2)}))
            # An exterior set S can succeed with X only after total omission
            # m=t(all)-t(S), and only if its elements can reach z(m).
            ordered = sorted((sum(t)-w, S) for S, w in sets)
            for p in product(grid, repeat=len(t)):
                n += 1
                mstar = next(m for m, S in ordered if all(p[i]+1 >= z[m] for i in S))
                q = sum(w for x, w in zip(p, t) if x+1 < a)
                if not q:
                    require(mstar == 0, "full", p, t, mstar)
                    continue
                base = tuple(sum(t[i] for i in range(4) if p[i]+1 < a and C[i] != j)
                             for j in range(3))
                T = raw = q
                for j, w in enumerate(t):
                    if p[j] < a:
                        continue
                    threshold = z[base[C[j]]]
                    T += w * (p[j]+1 < threshold)
                    raw += w * (p[j] < threshold)
                require(q <= T <= mstar, "band", curved, p, t, T, mstar)
                gain += T > q
                if raw > mstar:
                    changed += 1
                    if first is None:
                        first = (t, curved, p, q, T, raw, mstar)
    require(gain and changed, gain, changed)
    print("band tuples", n, "second count raises the lower bound", gain)
    print("failures without the movement allowance in the second count", changed)
    print("first (masses, curvature, coordinates, Q, T, unpadded T, true cut)", first)


def succeeds(p, sets):
    return any(S and all(p[i] <= q for i in S) for S, q in sets)


def critical(p, sets, S, q, i):
    # Note 1163. Equality p_i=q is imposed outside this predicate.
    if any(p[l] > q for l in S if l != i):
        return False
    for U, u in sets:
        if not U:
            continue
        if all(l in S and l != i for l in U) and all(p[l] <= u for l in U):
            return False
        if all(l not in S for l in U) and all(p[l] <= q+u for l in U):
            return False
    return True


def independent():
    # Integrate over all old p-values on the grid. Counting equality p_i=q
    # supplies the factor 1/N, which cancels the denominator of q/N.
    # Independently compute q_i by forcing the i-th label into the set.
    for N, t in ((16, (3, 4, 5)), (12, (1, 3, 1, 5)), (9, (3, 1, 2))):
        sets = subsets(t)
        num = forced = events = 0
        for p in product(range(1, N+1), repeat=len(t)):
            events += succeeds(p, sets)
            for i in range(len(t)):
                hit = [q for S, q in sets if i in S and p[i] == q and critical(p, sets, S, q, i)]
                num += sum(hit)
                keep = not any(U and i not in U and all(p[l] <= u for l in U)
                               for U, u in sets)
                q_i = max(q for S, q in sets if i in S and all(p[l] <= q for l in S if l != i))
                require(hit == ([q_i] if keep and p[i] == q_i else []), "critical", p, i, hit)
                forced += keep*q_i
        count = N**len(t)
        require(forced == num*N == events*N == sum(t)*count, t, num, forced, events)
        print("independent masses", t, "denominator", N, "critical numerator", num, "of", count)


def additions():
    # Test the deterministic width estimate before the regression comparison
    # in Note 1165, with two new labels. Their combined mass is less than
    # each old one. All numerators have denominator 18.
    t, extras, N = (4, 5, 4), (1, 2), 18
    V = sum(extras)
    sets = subsets(t)
    newsets = subsets(extras)
    candidates = hits = tight = mutation = 0
    first = None
    newdata = []
    for y in product(range(1, N+1), repeat=len(extras)):
        by_q = {}
        for S, q in sets:
            if not S or q in by_q:
                continue
            cap = max(w for U, w in newsets if all(y[i] <= q+w for i in U))
            wide = sum(w for i, w in enumerate(extras) if y[i] <= q+V)
            narrow = sum(w for i, w in enumerate(extras) if y[i] <= q)
            by_q[q] = (cap, wide, narrow)
        newdata.append((y, by_q))
    for p in product(range(1, N+1), repeat=len(t)):
        if succeeds(p, sets):
            continue
        for S, q in sets:
            if not S:
                continue
            d = max(p[i] for i in S)-q
            require(d > 0, p, S, d)
            candidates += len(newdata)
            if d > V:
                continue
            require(not any(U and all(l not in S for l in U)
                            and all(p[l] <= q+u for l in U) for U, u in sets), "outside", p, S)
            for y, by_q in newdata:
                cap, wide, narrow = by_q[q]
                if d <= cap:
                    hits += 1
                    require(d <= wide, p, S, y, cap, d, wide)
                    tight += (d == wide)
                    if d > narrow:
                        mutation += 1
                        if first is None:
                            first = (p, S, y, q, d, wide, narrow)
    require(tight and mutation, hits, tight, mutation)
    print("addition candidates", candidates, "successful extensions", hits, "tight widths", tight)
    print("failures if q+V is replaced by q", mutation)
    print("first (old, zero-based subset, new, q, d, wide, narrow)", first)


if __name__ == "__main__":
    band()
    independent()
    additions()
    print("OK")
