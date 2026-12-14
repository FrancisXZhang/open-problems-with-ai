"""Exact checks of Notes 559-560. Python standard library, no random draws."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")


def verify(weights, alpha):
    n = len(weights)
    b = alpha * (1 - F(sum(weights[: 1 if n % 2 else 2]), sum(weights)))
    c = 1 - b
    eps = F(1, 3)
    h = b * (1 - alpha)
    mass = [alpha * w / sum(weights) for w in weights]

    def H(x):
        return min(c * x, b * (1 - x))

    if n % 2:
        extra = eps * mass[0] * h ** (n - 1)
    else:
        d = mass[0] + mass[1]
        extra = (
            eps
            * h
            * (
                sum(max(d - t, 0) * H(alpha - t) ** (n - 2) for t in mass)
                - d * h ** (n - 2)
            )
        )
    assert extra > 0 and 0 < b < alpha < 1
    # Integer label k means the p-value is in ((k-1)*step, k*step].
    # A final label covers (alpha,1]. Compare to the sorted prefix rule.
    total = sum(weights)
    step = alpha / total
    width = [step] * total + [1 - alpha]
    factor = [-c if (i + 1) * step <= b else b for i in range(total + 1)]
    assert sum(w * f for w, f in zip(width, factor)) == 0
    counts = Counter()
    if len(set(weights)) == 1:
        grid = combinations_with_replacement(range(total + 1), n)
    else:
        grid = product(range(total + 1), repeat=n)
    for p in grid:
        s = 0
        for i in sorted(range(n), key=p.__getitem__):
            s += weights[i]
            if p[i] < s:
                multiplicity = 1
                if len(set(weights)) == 1:
                    multiplicity = factorial(n) // prod(
                        factorial(j) for j in Counter(p).values()
                    )
                counts[
                    (sum(k == total for k in p), sum((k + 1) * step <= b for k in p))
                ] += multiplicity
                break
    independent = perturbation = 0
    for (outside, small), number in counts.items():
        volume = number * (1 - alpha) ** outside * step ** (n - outside)
        independent += volume
        perturbation += volume * eps * (-c) ** small * b ** (n - small)
    assert independent == alpha and perturbation == extra
    print("weights", weights, "alpha", alpha, "b", b, "excess", extra)


def moments():
    # Coefficient of the unique monomial surviving the product perturbation
    # at total degree 2*d, before division by d**d.
    count = 0
    for d in range(2, 8):
        for k in range(1, d + 1):
            # Enumerate even exponents as weak compositions of k.
            coef = 0
            for dividers in combinations_with_replacement(range(k + 1), d - 1):
                col = (0, *dividers, k)
                powers = [2 * (j - i) for i, j in zip(col, col[1:])]
                if all(powers):
                    coef += factorial(2 * k) // prod(factorial(a) for a in powers)
            assert coef == (0 if k < d else factorial(2 * d) // 2**d)
            count += 1
    print(count, "even-moment coefficients match.")


if __name__ == "__main__":
    for n in range(3, 9):
        verify([1] * n, F(1, 20))
    for w in ([1, 2, 3], [1, 1, 2, 4], [1, 2, 2, 2, 2], [1, 1, 1, 1, 1, 2]):
        verify(w, F(7, 8))
    moments()
