"""All-single-deletion obstruction. Exact integer masses and Arb coefficients."""
from functools import lru_cache
from itertools import product
from math import comb

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

ctx.prec = 384


def interval_count(length, number, surplus):
    # Lattice numerator for no new success in an interval of given length.
    if not number:
        assert length == surplus
        return 1
    return surplus * length**(number-1)


def joint_counts(n, i, j, single, denominator):
    # There are q ordinary external labels of mass 2/denominator and
    # optionally one label of mass 1/denominator.
    q = (n-i-j-single)//2
    assert q >= 0 and i+j+2*q+single == n and n < denominator
    states = [(0, 0), (0, 1), (1, 1)] if single else [(0, 0)]
    for a, b in states:
        for l in range(q+1):
            w = i+j+2*l+b
            tail = interval_count(denominator-w, q-l+single-b, denominator-n)
            outer = comb(q, l) * tail
            for k in range(l+1):
                u = i+2*k+a
                middle = interval_count(w-u, l-k+b-a, j)
                count = outer * comb(l, k) * u**(k+a) * middle
                yield u, w, count


def direct():
    tested = 0
    for i, j, single, q in [(2, 2, 0, 3), (1, 2, 0, 3), (2, 1, 0, 3),
                           (2, 2, 1, 2), (2, 2, 1, 3)]:
        ext = [2]*q + [1]*single
        n = i+j+sum(ext)
        d = 13
        table = {}
        for u, w, count in joint_counts(n, i, j, single, d):
            table[u, w] = table.get((u, w), 0)+count

        def force(data, start):
            total = result = start
            for pv, weight in data:
                total += weight
                if pv <= total:
                    result = total
            return result

        for p in product(range(1, d+1), repeat=len(ext)):
            data = sorted(zip(p, ext))
            key = force(data, i), force(data, i+j)
            table[key] -= 1
            tested += 1
        assert not any(table.values())
    print("Forced totals checked by direct sorting on", tested, "cells.")


def coefficient(n, i, j, single, alpha_den):
    d = n * alpha_den
    q = (n-i-j-single)//2
    total = d**(q+single)

    @lru_cache(None)
    def K(x):
        z = A(2).sqrt()*(A(x)/d).erfcinv()
        return (2/A.pi()).sqrt()*z*(-z*z/2).exp()

    def directed(h, other):
        acc, mass, rows = A(0), 0, 0
        for u, w, count in joint_counts(n, h, other, single, d):
            acc += count * K(w)*(K(u)/u-K(w)/w)
            mass += count
            rows += 1
        assert mass == total
        return acc*h/(2*total), rows

    left, x = directed(i, j)
    right, y = directed(j, i)
    return left+right, x+y


def bound(label, y, scale):
    x = y*10**scale
    k = int(x.floor().unique_fmpz())
    assert k > 0 and k < x < k+1
    print(label, "times 10^"+str(scale), "strictly between", k, "and", k+1)


def check(m, alpha_den, power, noise, digits):
    assert m % 4 == 0
    blocks = m//4
    r = A(1)/10**power
    e = A(1)/10**noise
    full, n0 = coefficient(m, 2, 2, 0, alpha_den)
    first, n1 = coefficient(m-1, 1, 2, 0, alpha_den)
    rest, n2 = coefficient(m-1, 2, 2, 1, alpha_den)
    c = blocks * full
    diff = first + (blocks-1)*rest - c
    print("m", m, "alpha denominator", alpha_den, "r = 10^-"+str(power),
          "noise = 10^-"+str(noise), "rows", n0+n1+n2)
    bound("Full deficit coefficient", c, digits[0])
    bound("Increase of coefficient after any deletion", diff, digits[1])
    # The sum of the squared coefficients of order >= r^4 is bounded by
    # sum_{k>=2}(blocks*r^4)^k, giving an L2 bound of 2*blocks*r^4.
    assert blocks*r**4 < A(1)/2 and e < A(1)/4
    remainder = 2*blocks*r**4
    perturbation = 4*m*m*e
    assert c*r*r > remainder+perturbation
    lower = diff*r*r - 2*(remainder+perturbation)
    assert lower > A(1)/10**digits[2]
    print("Positive definite model: full probability below alpha and",
          "above every deletion by more than 10^-"+str(digits[2]))


if __name__ == "__main__":
    print("Arb precision", ctx.prec)
    direct()
    check(16, 10**64, 70, 286, (136, 140, 271))
    check(512, 20, 7, 31, (13, 18, 23))
