"""Exact checks of selected finite steps for Notes 362-369."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import prod, lcm

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def exponents():
    u, eps, h, cap = map(F, ("0.165", "0.16", "0.055", "0.17"))
    smooth, width, band = map(F, ("0.02", "0.30", "0.20"))
    late = 1 - 2*smooth - cap
    assert late == F("0.79")
    assert late-3*eps == F("0.31") > eps
    assert 1-2*u-3*eps == F("0.19") > eps
    assert (late+u)/2 > F("0.47")
    assert min(band, 1-width-2*band) > eps
    assert F("0.05") < h < width
    assert F("0.10")+h < eps < u
    assert F(1, 8)-3*F(1, 40) == F(1, 20) > F(1, 40)
    assert 1-4*F(1, 8) == F(1, 2)
    assert F(1, 1000)-F(1, 40000) > F(50, 10**6)
    assert F(1, 20)**2 > 2*(F(1, 1000)+F(1, 40000))
    assert F(1, 4)**2 / 2 > F(3, 20)**2
    assert F(1, 10**8)/128 == F("0.000000000078125")
    print("Window powers, truncation gaps and the pair threshold checked exactly")


def switching():
    # Conditional mean of the signed difference is zero in each stratum.
    heads = [p for p in product(range(-2, 3), repeat=4) if sum(p) == 0]
    count = 0
    for row in heads:
        for weights in product(range(1, 3), repeat=4):
            # row contains signed, already weighted contributions.
            for mask in product(range(2), repeat=4):
                kept = sum(x*b for x, b in zip(row, mask))
                cost = sum(w*(1-b) for w, b in zip(weights, mask))
                assert kept == -sum(x*(1-b) for x, b in zip(row, mask))
                assert 2*kept**2 <= cost*sum(x*x*2//w for x, w in zip(row, weights))
                count += 1
    print(count, "conditional endpoint switches and excluded-mass bounds")


def shares():
    # Bin m+1 is outside the observed range. Compare removal with insertion.
    count = top = 0
    for m in range(1, 10):
        den = lcm(*range(1, m+1))
        for J in range(1, m+1):
            for bins in combinations_with_replacement(range(1, J+2), m):
                n = [sum(x <= k for x in bins) for k in range(J+1)]
                k = max(j for j in range(J+1) if n[j] >= j)
                score = 0
                for x in bins:
                    l = max(j for j in range(1, J+1) if n[j]-(x <= j) >= j-1)
                    if x <= l:
                        assert k == l
                        score += den//l
                assert score >= den*(k > 0)
                assert (score > den) == (k == J and n[J] > J)
                top += score > den
                count += 1
    print(count, "ordered bin profiles including", top, "strict excesses at the cap")


def survival():
    # Uniform ranks are represented by increasing integers with ties.
    count = 0
    for J in range(2, 6):
        for u in combinations_with_replacement(range(1, 6), J-1):
            for p in combinations_with_replacement(range(7), J):
                L = max([1]+[k for k in range(2, J+1) if p[k-1] >= u[k-2]])
                alive = [all(p[l-1] < u[l-2] for l in range(k, J+1))
                         for k in range(2, J+1)]
                for i in range(1, J+1):
                    initial = int(i == J)
                    diff = sum(a*(int(i == k-1)-int(i == k))
                               for k, a in enumerate(alive, 2))
                    assert initial+diff == (i == L)
                count += 1
    print(count, "survival decompositions, tested on every basis vector")


def sampling():
    # Two retained bins, one outside. Compare the complete count laws by TV.
    count = 0
    den = 8
    types = [(i, j, den-i-j) for i in range(4) for j in range(4)]
    m = 3
    bins = list(product(range(3), repeat=m))

    def masses(rows):
        result = {}
        for xs in bins:
            key = xs.count(0), xs.count(1)
            result[key] = result.get(key, 0)+prod(r[x] for r, x in zip(rows, xs))
        return result

    for rows in combinations_with_replacement(types, m):
        original = masses(rows)
        sampled = masses([tuple(map(sum, zip(*rows)))]*m)
        delta = sum(abs(m**m*a-sampled[k]) for k, a in original.items())
        cost = sum((r[0]+r[1])**2 for r in rows)
        assert delta*den**2 <= 4*(m*den)**m*cost
        count += 1
    print(count, "three-label count laws versus sampling with replacement")


def examples():
    n = 0
    for k in range(1, 40):
        # Three balanced groups of k rows. Common covariances are 3/5 and -3/10.
        a, b = F(3, 5), -F(3, 10)
        inside = 3*k*(k-1)*a*a + 6*k*k*b*b
        assert inside == F(9, 25)*(F(9, 2)*k*k-3*k)
        assert a+2*b == 0 and b**3 < 0
        assert 2*(3*k)*abs(b)**2 <= inside
        n += 1
    assert F(2*3, 5+3) == F(3, 4)
    assert F(1, 25)+F(3, 4)-1 < -F(1, 5)
    print(n, "three-direction examples and the sparse-residual exponent")


if __name__ == "__main__":
    exponents()
    switching()
    shares()
    survival()
    sampling()
    examples()
