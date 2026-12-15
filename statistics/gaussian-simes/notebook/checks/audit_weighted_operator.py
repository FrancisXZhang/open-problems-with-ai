"""Exact finite checks for Notes 847-851. No floating point quadrature."""
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, combinations, permutations, product
from math import comb, factorial, prod


def inverse(s, cap, u):
    p = [cap]
    factors = []
    for x, a in reversed(list(zip(accumulate(s), u))):
        factors.append(p[-1]-x)
        p.append(x+a*factors[-1])
    return list(reversed(p[1:])), list(reversed(factors))


def boxes():
    cases = 0
    # Absolute values of all real corners test the affine bounds for
    # complex disks since all coefficients of each affine map are real.
    for k in range(1, 5):
        for s in permutations(F(j, 64) for j in range(1, k+1)):
            for u in product((F(1, 4), F(3, 4)), repeat=k):
                p, b = inverse(s, F(1), u)
                assert all(x < y for x, y in zip(accumulate(s), p))
                assert p == sorted(p)
                assert all(b[j] == s[j+1]+u[j+1]*b[j+1] for j in range(k-1))
                a = [F(1, 2)]*k
                for i in range(k):
                    while a[i] >= p[i]:
                        a[i] /= 2
                    assert a[i] < p[i] <= 2*a[i]
                delta = [v/(64*k) for v in a]
                ps, bs = inverse([v+d for v, d in zip(s, delta)],
                                 1+2*sum(delta), u)
                assert all(x <= y <= 2*x for x, y in zip(p, ps))
                assert all(x < y <= 4*x for x, y in zip(a, ps))
                for signs in product((-1, 1), repeat=k):
                    t = [v+d*e for v, d, e in zip(s, delta, signs)]
                    pc, bc = inverse(t, F(1), u)
                    assert all(abs(y-x) <= x/64 for x, y in zip(p, pc))
                    assert all(abs(y) <= x for x, y in zip(bs, bc))
                    cases += 1
    return cases


def mean_uniform_acceptance():
    # Integrate each product of affine Jacobian factors recursively.
    # The product is a polynomial in the integration variables.
    count = 0
    for k in range(1, 7):
        total = F(0)
        for s in permutations(F(j, 64) for j in range(1, k+1)):
            # Polynomial coefficients in B_j after multiplying B_1 ... B_j.
            poly = [F(0), F(1)]
            for j in range(1, k):
                # B_j = s[j] + u * B_{j+1}, then integrate u and
                # multiply by B_{j+1}.
                nxt = [F(0)]*(len(poly)+1)
                for deg, coef in enumerate(poly):
                    for a in range(deg+1):
                        nxt[a+1] += coef*comb(deg, a)*s[j]**(deg-a)/(a+1)
                poly = nxt
            total += sum(coef*(1-sum(s))**i for i, coef in enumerate(poly))
            count += 1
        assert total == 1-F(k*(k+1), 128)
    return count


def circuits():
    # Independent counts from vertex words with a distinguished origin.
    words = types = 0
    for n in range(2, 9):
        counts = Counter()
        for word in product(range(4), repeat=n):
            if any(word[i-1] == word[i] for i in range(n)):
                continue
            edges = tuple(sorted(tuple(sorted((word[i-1], word[i]))) for i in range(n)))
            counts[edges] += 1
            words += 1
        for graph, number in counts.items():
            degrees = Counter(x for edge in graph for x in edge)
            a = prod(factorial(v) for v in Counter(graph).values())
            lower = prod(factorial(v//2-1) for v in degrees.values())
            assert lower <= number*a
            assert prod(factorial(d) for d in degrees.values()) <= (4**n*number*a)**2
            types += 1
    return words, types


def matrix_sums():
    B = ((0, 1, 2), (1, 0, 3), (2, 3, 0))
    C = ((0, 5, 4), (5, 0, 1), (4, 1, 0))
    w = (F(1, 2), F(1, 3), F(1, 6))

    def multiply(A, D):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*D)]
                for row in A]

    power = [[int(i == j) for j in range(3)] for i in range(3)]
    for n in range(2, 9):
        direct = 0
        marked = F(0)
        for word in product(range(3), repeat=n):
            edges = [(word[i-1], word[i]) for i in range(n)]
            direct += prod((C if a < 2 else B)[i][j] for a, (i, j) in enumerate(edges))
            marked += (w[word[0]]+w[word[1]])/2*prod(B[i][j] for i, j in edges)
        c2 = multiply(multiply(C, C), power)
        b2 = multiply(multiply(B, B), power)
        assert direct == sum(c2[i][i] for i in range(3))
        assert marked == sum(w[i]*b2[i][i] for i in range(3))
        power = multiply(power, B)
    return 7


def bounds():
    assert F(20, 3)**5 < 2**14
    assert F(3, 4*24) > F(1, 64)
    assert F(1, 8)+F(1, 128) < F(1, 5)
    assert 16*4*4*64*16 == 2**18
    for c in range(2, 129):
        n = 2*c
        assert 2*c*(c-1)*(c+2)**(c+2) <= factorial(c)*2**(4*n)
        for q, d in product(range(3), range(2, 2*c+1, 2)):
            assert (d+2)*q <= 2*(d-q)+4*q
            assert d+2 <= 2*d
    eps = F(1, 2**72)
    remainder = 2**18*eps + 2*2**124*eps**2/(1-2**31*eps)
    assert remainder < F(1, 1024)
    for m in range(3, 101):
        # Count each off-diagonal entry twice.
        assert 2*sum(1 for i, j in combinations(range(m), 2)
                     if j-i <= 2) == 4*m-6
    return remainder


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Jacobian box corners", boxes())
    print("Ordered uniform integrals", mean_uniform_acceptance())
    print("Closed walks and multigraphs", *circuits())
    print("Pairs of trace identities", matrix_sums())
    print("Remainder coefficient bound", bounds())
    print("Finite checks passed. Analytic claims require separate review.")
