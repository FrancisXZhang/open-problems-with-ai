"""Integer subset sums and Gaussian rectangle checks for Notes 762-768."""
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, factorial, fsum, pi, prod, sqrt

from audit_finite_directions import nodes


def check_sorting():
    # kappa = 2/5, so the prefix has at most 10*k labels.
    checked = nonempty = 0
    for n, base, step in ((75, 23, 0), (96, 5, 1), (84, 2, 4)):
        weights = [base+step*(n-i) for i in range(3, n)]
        total = 100*sum(weights)
        head = 33*sum(weights)
        w = [head]*3 + weights
        assert sum(w) == total and 25*max(w) <= 9*total
        # Omitting any of the three largest entries forces d_K^2 >= .33.
        for k in (3, 4, 5):
            cut = min(n, 10*k)
            tail = sum(w[cut:])
            for extra in combinations(range(3, n), k-3):
                K = (0, 1, 2)+extra
                J = tuple(i for i in K if i >= cut)
                rest = total-sum(w[i] for i in K)
                inside = sum(w[i] for i in J)
                assert 0 < 10*rest < total
                assert sum(i < cut and 5*k*w[i] >= total for i in K) >= 2
                assert inside <= rest and tail <= 2*rest
                for j in (None,)+J:
                    B = [i for i in J if i != j]
                    lhs = prod(w[i] for i in B)
                    assert lhs*tail**len(B) <= lhs*(2*rest)**len(B)
                checked += 1
                nonempty += bool(J)
    print("Exact near-singular subsets, including nonempty tails",
          checked, nonempty)


def subset_factors():
    checked = 0
    for w in ((1,)*7, (10, 6, 2, 1, 1, 1), (5, 4, 3, 2, 0, 0)):
        q = [F(a, sum(w)) for a in w]
        for m in range(len(w)+1):
            sets = list(combinations(range(len(w)), m))
            ordinary = factorial(m)*sum(prod(q[j] for j in s) for s in sets)
            assert ordinary <= 1
            for i in range(len(w)):
                pinned = factorial(m)*sum(
                    prod(q[j] for j in s if i != j) for s in sets if i in s)
                assert pinned <= m
                checked += 1
    for k in range(3, 1001):
        assert k-2-F(1, 4) >= F(3, 8)*(k-1)
    print("Exact designated-label sums", checked)


def phi(x):
    return exp(-x*x/2)/sqrt(2*pi)


def measures(left, right, rule):
    # First column is ordinary integration, second includes both boundary terms.
    inside = [(x, (right-left)*w*phi(x))
              for t, w in rule for x in [left+t*(right-left)]]
    parts = [(left, -phi(left)), (right, phi(right))]
    return inside, parts+[(x, x*w) for x, w in inside]


def transfer():
    cases = opposite = 0
    rule = nodes(40)
    for d, signs, offset, third in product(
            (.6, .16, .04, .02), product((-1, 1), repeat=2),
            (-1.25, .15, 2.), (-3.1, 2.7)):
        c = d/3
        a = sqrt((1-d*d-c*c)*.53)
        b = sqrt(1-d*d-c*c-a*a)
        x0, y0 = 2.3*signs[0], 2.55*signs[1]
        first = measures(x0-.1, x0+.1, rule)
        second = measures(y0-.13, y0+.13, rule)
        target = a*x0+b*y0+c*third+d*offset

        def direct_density(x, y):
            v = target-a*x-b*y-c*third
            # Differentiate log p twice in c with d(c)^2 = 1-a^2-b^2-c^2.
            first_log = (c+v*third)/d**2-v*v*c/d**4
            second_log = ((1-third**2)/d**2+(2*c*c+4*c*v*third-v*v)/d**4
                          -4*c*c*v*v/d**6)
            return phi(v/d)/d*(first_log**2+second_log)

        def moved_density(x, y):
            v = target-a*x-b*y-c*third
            # Differentiate twice in the third spatial coordinate instead.
            # The common factor phi(third) cancels on both sides.
            return phi(v/d)/d*((third-c*v/d**2)**2-1-c*c/d**2)

        direct = fsum(u*v*direct_density(x, y)
                      for x, u in first[0] for y, v in second[0])
        moved = fsum(u*v*moved_density(x, y)
                     for x, u in first[1] for y, v in second[1])/(a*b)
        assert abs(direct-moved) < 2e-10*max(abs(direct), 1e-6), (direct, moved)
        cases += 1
        opposite += signs[0] != signs[1]
    print("Floating rectangles, including opposite signs", cases, opposite)


if __name__ == "__main__":
    check_sorting()
    subset_factors()
    transfer()
