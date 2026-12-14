"""Trivariate Simes at low levels. Six pair probabilities in the inner region."""

from flint import arb, ctx
from functools import lru_cache
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 100
Z = arb(0)
O = arb(1)
pi = arb.pi()
rt = arb(2).sqrt()
den = 1000000


# h grid in 10^-4. The endpoint 0 uses the analytic limit.
@lru_cache(None)
def data(j):
    if j == 0:
        return O, [-arb(2).log(), Z, (arb(3) / 2).log()]
    b = 100 / arb(j).sqrt()
    t = (b / rt).erfc() / 2
    m = b * t * (2 * pi).sqrt() * (b * b / 2).exp()
    return m, [(b * b - 2 * (t * k).erfcinv() ** 2) / 2 for k in (1, 2, 3)]


def down(v):
    assert v.is_finite()
    return int((v * den).lower().floor().unique_fmpz())


def up(v):
    return -down(-v)


def coeff(j, k):
    h0 = arb(j) / 10000
    h1 = arb(k) / 10000
    m0, d0 = data(j)
    m1, d1 = data(k)
    m = m0.union(m1)
    d = [x.union(y) for x, y in zip(d0, d1)]
    h = h0.union(h1)
    v = [(1 - 2 * h * a).sqrt() for a in d]
    C = 4 / (2 * pi).sqrt() / m
    for i, l in [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]:
        A = ((v[i] + v[l]) / 2) ** 2 / 2
        B = ((d[l] - d[i]) / (v[i] + v[l])) ** 2 / 2 if i != l else Z
        F = C * ((d[i] + d[l]) / 2).exp()
        assert A > 0 and F > 0 and (i == l or B > 0)
        yield A, B, F, h, h1


def integrate(args, n, step, maxu):
    A, B, F, h, h1 = args
    total = Z
    ls = [0]
    hs = [0]
    # Enclose both angular densities throughout each subinterval.
    for j in range(1, maxu * n // 1000 + 1):
        v = arb(j) / n
        w = arb(j - 1) / n
        y = (w * w).union(v * v)
        if j == 1 and B > 0:
            pos = Z.union((-B / (v * v)).exp())
        else:
            pos = (-A * y - (B / y if B > 0 else 0)).exp()
        neg = Z.union((-A / (h1 * v) ** 2).exp())
        total += F * (pos - neg) / (1 + h * y) / n
        if j % (step * n // 1000) == 0:
            ls.append(down(total))
            hs.append(up(total))
    return ls, hs


def array(j, k, N=1000, step=5, end=1400):
    assert 130 % step == 0 and 800 % step == 0 and end % step == 0 and N % 1000 == 0
    pairs = [integrate(z, N, step, end) for z in coeff(j, k)]
    rows = []
    for i in range(130 // step, end // step):
        a, b, c, d, e, f = (x[0][i] for x in pairs)
        A, B, C, D, E, F = (x[1][i + 1] for x in pairs)
        rows.append(
            (
                b - 2 * D,
                2 * den - a - c + 2 * E,
                c - E - F,
                D + F - e,
                2 * den - c - 2 * a - 2 * b + 4 * D + 4 * E,
                -c + 2 * E + 2 * F,
            )
        )
    return rows


def examine(j, k, N=1000, step=5, end=1400):
    p = array(j, k, N, step, end)
    cd = (800 - 130) // step
    # Rows for u >= end/1000 only need monotonicity of W and D>=0.
    missed = []
    covered = 0
    cnt = [0] * 5

    def worst(seq):
        return (
            min(x[0] for x in seq),
            max(x[1] for x in seq),
            min(x[2] for x in seq),
            max(x[3] for x in seq),
            max(x[4] for x in seq),
            max(x[5] for x in seq),
        )

    def test(x, y, z):
        if x[0] + y[0] > z[1]:
            return 1
        if 2 * x[3] < y[2] + z[2]:
            return 2
        if x[4] + y[4] + z[4] < 0:
            return 3
        if x[5] + y[5] + z[5] < 0:
            return 4
        return 0

    assert min(x[0] for x in p[:cd]) > p[-1][1]

    @lru_cache(None)
    def row(a, b):
        return worst(p[a:b])

    def audit(ax, bx, ay, by, az, bz):
        nonlocal covered
        if ax >= by or ay >= bz or ax >= bz:
            return
        ay = max(ay, ax)
        az = max(az, ay)
        by = min(by, bz)
        bx = min(bx, by)
        g = test(row(ax, bx), row(ay, by), row(az, bz))
        if g:
            # Count every ordered triple independently by its middle bin.
            covered += sum(
                max(0, min(bx, q + 1) - ax) * max(0, bz - max(az, q))
                for q in range(ay, by)
            )
            cnt[g] += 1
            return
        L = max(bx - ax, by - ay, bz - az)
        if L == 1:
            cnt[0] += 1
            if len(missed) < 5:
                missed.append((ax * step + 130, ay * step + 130, az * step + 130))
            return
        if L == bx - ax:
            m = (ax + bx) // 2
            audit(ax, m, ay, by, az, bz)
            audit(m, bx, ay, by, az, bz)
        elif L == by - ay:
            m = (ay + by) // 2
            audit(ax, bx, ay, m, az, bz)
            audit(ax, bx, m, by, az, bz)
        else:
            m = (az + bz) // 2
            audit(ax, bx, ay, by, az, m)
            audit(ax, bx, ay, by, m, bz)

    audit(0, cd, 0, len(p), 0, len(p))
    expected = comb(len(p) + 2, 3) - comb(len(p) - cd + 2, 3)
    assert covered == expected and expected > 0
    row.cache_clear()
    if missed:
        print("miss", j, k, cnt, missed)
    return cnt, covered


if __name__ == "__main__":
    counts = [0] * 5
    covered = 0
    for j in range(0, 2220, 10):
        ans, num = examine(j, j + 10, step=2)
        covered += num
        assert ans[0] == 0
        counts = [a + b for a, b in zip(counts, ans)]
    print(
        "222 level intervals. Unresolved, projection, merger, first table, second table:",
        *counts,
    )
    print("Ordered triples across level intervals:", covered)
    print("All endpoint comparisons for the outside third correlation passed.")
