"""Finite moment, threshold and correlation checks for Notes 390-396."""
from fractions import Fraction as F
from itertools import product
from flint import arb, acb, ctx

if not __debug__:
    raise SystemExit("Use Python without -O")
ctx.prec = 160


def ibp():
    # Positive half of 390 (3), with polynomial f. Integrate the left and
    # right separately to x=18. Bound discarded positive tails using
    # barPhi(x) <= phi(x)/x and x^k <= 18^k exp(k*(x-18)/18) for x >= 18.
    root = (2*arb.pi()).sqrt()
    upper = 18
    n = 0
    for z in (arb(1)/8, arb(1)/2, arb(1), arb(2), arb(4), arb(6)):
        for k in (1, 2, 3, 4, 6, 8):
            left = acb.integral(lambda x, _: x**k*(-x*x/2).exp(), z, upper).real/root
            left -= z**k*(z/arb(2).sqrt()).erfc()/2
            right = acb.integral(lambda x, _: k*x**(k-1)*(x/arb(2).sqrt()).erfc()/2,
                                 z, upper).real
            error = arb(upper)**k*(-arb(upper)**2/2).exp()/root/(upper-arb(k)/upper)
            # Each tail is below error. Check a bound for normalized integrals too.
            residual = (abs(left-right)+2*error)/(z/arb(2).sqrt()).erfc()
            assert residual < arb("1e-28") and left > 0 and right > 0
            n += 1
    print(n, "one-sided Gaussian integration by parts checks, normalized residual < 1e-28")


def convolution():
    # Verify 391 using a finite collection of time steps with exact rational e^t.
    n = 0
    for w, x, p in product(range(1, 23), range(1, 23), (8, 11, 16, 40)):
        # An observation has e^W=w, current e^t=x, d=1/p.
        smooth = F(x)*min(F(1), F(w, x)**p)
        padded = F(p, p-1)*F(1, x)**(p-1)+F(min(w, x)**p-1, x**(p-1))
        assert padded == smooth+F(1, (p-1)*x**(p-1))
        for y in range(1, x+1):
            if w >= y:
                assert padded >= y*F(y, x)**(p-1)
            n += 1
    print(n, "exact backward averaging and lower bound checks")


def walsh():
    # Four coordinate bases, each paired with an unnormalized Walsh basis.
    total = 0
    for k in (8, 32, 128, 512):
        r = k//2
        # Rather than floating square roots, take r a square.
        scale = 1 << ((r.bit_length()-1)//2)
        assert scale**2 == r
        def sign(i, j):
            return 1-2*((i & j).bit_count() % 2)
        for i in range(r):
            assert sum(sign(i, j) for j in range(r)) == (r if i == 0 else 0)
        for i, j in product(range(k), repeat=2):
            if i < r and j < r:
                inner = F(int(i == j))
            elif i >= r and j >= r:
                # Walsh products are the rows labelled by XOR.
                inner = F(int(((i-r) ^ (j-r)) == 0))
            else:
                inner = F(sign(i % r, j % r), scale)
            u = F(1, 20)
            corr = u+(1-u)*(1+inner)/2
            if i == j:
                assert corr == 1
            else:
                assert 0 < corr < 1 and abs(corr-(1+u)/2) <= (1-u)/(2*scale)
            total += 1
    print(total, "within-block ordered pairs for the two-basis construction")


def growth():
    # Count pairs in the example directly by type, using the signs of the Walsh entries.
    for N in (3*2**10, 3*2**20, 3*2**50, 3*2**100, 3*2**200, 3*2**500):
        S = arb(N).log()
        k = 2**int((S*(arb(1)/2+1/S.log())/arb(2).log()).ceil().unique_fmpz())
        u = 1/S
        m = N*k
        T = arb(m).log()
        half = k//2
        center = (1+u)/2
        offset = (1-u)/(2*arb(half).sqrt())
        counts = [(m, arb(1)),
                  (N*2*half*(half-1), center),
                  (N*(half**2+half), center+offset),
                  (N*(half**2-half), center-offset),
                  (N*(N//3-1)*k*k, u),
                  (N*(N-N//3)*k*k, u/2)]
        assert sum(cnt for cnt, r in counts) == m*m
        def avg(f):
            return sum(cnt*f(r) for cnt, r in counts)/(m*m)
        n = S/2
        M = avg(lambda r: (T*2*r/(1+r)).exp())
        assert avg(lambda r: (n*r).exp()) < (arb(1)/2).exp()+(-S/2).exp()
        assert n*n*avg(lambda r: r*r) > (1-arb(1)/N)/16
        assert N*(1+half)+2 < m
        # Ratio is asymptotically 2/3. Report outward decimal bins, not point values.
        ratio = M.log()*S.log()/S
        slot = int((1000*ratio).floor().unique_fmpz())
        assert slot < ratio*1000 < slot+1
        print(f"N=3*2^{N.bit_length()-2}: 1000 log(M) log(S)/S in ({slot}, {slot+1})")
    print("Checks cover finite inputs only. No asymptotic claim certified.")


if __name__ == "__main__":
    ibp()
    convolution()
    walsh()
    growth()
