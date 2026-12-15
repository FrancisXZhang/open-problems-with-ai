"""Two interval calculations for the proposed deletion inequality in Note 1005."""
from functools import lru_cache
from itertools import product
from math import factorial

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
ctx.prec = 448
degree = 64


def model(m, alpha_den, rho_den):
    alpha = 1/A(alpha_den)
    rho = 1/A(rho_den)
    error = A(0, (rho**(degree+2)/4).upper())

    def system(counts):
        n = sum(counts)
        top = n*alpha_den  # probability 1 in multiples of alpha/n

        def p(i):
            return A(i)/top

        @lru_cache(None)
        def coeffs(i):
            x = A(2).sqrt()*p(i).erfcinv()
            scale = (2/A.pi()).sqrt()*(-x*x/2).exp()
            h = [A(1), x]
            for k in range(1, degree-1):
                h.append(x*h[-1] - k*h[-2])
            return {k: scale*h[k-1] for k in range(2, degree+1, 2)}

        @lru_cache(None)
        def J(i, j):
            if min(i, j) == 0 or max(i, j) == top:
                return p(i)*p(j)
            assert 0 < i <= n and 0 < j <= n
            x, y = coeffs(i), coeffs(j)
            return p(i)*p(j) + sum(rho**k*x[k]*y[k]/factorial(k) for k in x) + error

        def pair(i, j):
            return J(i, i+j)+J(j, i+j)-J(i+j, i+j)

        i, j, _ = counts
        # Integrate out the third independent uniform.
        deficit = (1-alpha)*pair(i, j) + p(i)*pair(j, n-j) + p(j)*pair(i, n-i)
        # Separately integrate by weighted sorting on all grid cells.
        endpoints = sorted({sum(w*f for w, f in zip(counts, flags))
                            for flags in product([0, 1], repeat=3)} | {top})
        bins = list(zip(endpoints, endpoints[1:]))
        success = A(0)
        total = A(0)
        for (x, X), (y, Y), (z, Z) in product(bins, repeat=3):
            mass = (J(X, Y) - J(X, y) - J(x, Y) + J(x, y))*p(Z-z)
            assert mass > 0
            total += mass
            weight = 0
            for rank, count in sorted(zip((X, Y, Z), counts)):
                weight += count
                if rank <= weight:
                    success += mass
                    break
        assert total.contains(1)
        assert success.overlaps(alpha-deficit)
        assert deficit > 0 and success < alpha
        return deficit, success, len(bins)**3

    rows = [system(vec) for vec in [(2, 2, m-4), (1, 2, m-4),
                                    (2, 1, m-4), (2, 2, m-5)]]
    d0, f0, _ = rows[0]
    gap1 = (2*rows[1][0]+2*rows[2][0]+(m-4)*rows[3][0])/m - d0
    gap2 = f0 - (2*rows[1][1]+2*rows[2][1]+(m-4)*rows[3][1])/m
    assert gap1.overlaps(gap2)
    print("m =", m, "alpha = 1/", alpha_den, "rho = 1/", rho_den,
          "grid cells =", sum(row[2] for row in rows))
    return d0.union(alpha-f0), gap1.union(gap2)


def enclose(name, value, power):
    scaled = value*10**power
    k = int(scaled.floor().unique_fmpz())
    assert k > 0 and k < scaled < k+1
    print(name, "times 10^"+str(power), "strictly between", k, "and", k+1)


if __name__ == "__main__":
    print("Arb precision", ctx.prec, "Hermite degree", degree)
    assert 3**12 > 2**19
    print("Integer comparison:", 3**12, ">", 2**19)
    deficit, gap = model(1024, 20, 20)
    enclose("alpha - F", deficit, 18)
    enclose("F - average after deletion", gap, 24)
    eps = A(1)/10**24
    assert 8*1024**2*eps < gap and 4*1024**2*eps < deficit
    assert gap-8*1024**2*eps > A(24)/10**16
    print("Positive definite perturbation: gap still above 2.4e-15.")
    deficit, gap = model(16, 10**64, 10**4)
    enclose("alpha - F", deficit, 144)
    enclose("F - average after deletion", gap, 148)
    print("Both models satisfy the underlying Simes inequality.")
