"""Finite checks for Notes 498-508. These do not prove the probability bounds."""
from itertools import product
from flint import arb, ctx, fmpq as Q, fmpq_mat

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 256


def tail(x):
    return (x/arb(2).sqrt()).erfc()


def g(x):
    return (2/arb.pi()).sqrt()*(-x*x/2).exp()


def one_line():
    # At h=20, find the critical projection x by bracketing the first
    # zero of d/ds [P(abs(b*x+sigma*N)>=s) - 20*G(s)] on s>=z.
    z = arb(2).sqrt()*(arb(19)/20).erfinv()
    assert tail(z).contains(arb(1)/20) or tail(z).overlaps(arb(1)/20)
    count = 0
    for k in (8, 12, 16, 24, 32, 48, 64, 96):
        sigma = arb(1)/2**k
        b = (1-sigma*sigma).sqrt()
        u = sigma*(-2*sigma.log()).sqrt()

        def reaches(x):
            mean = b*x

            def density_difference(s):
                return (g((s-mean)/sigma)+g((s+mean)/sigma))/(2*sigma)-20*g(s)

            def exceed(s):
                return (tail((s-mean)/sigma)+tail((s+mean)/sigma))/2

            # The density ratio is unimodal, by the sign of
            # x*tanh(mean*s/sigma^2)-b*s. The derivative of the tail
            # difference has the opposite sign to density_difference.
            assert mean > z and density_difference(mean) > 0
            if density_difference(z) > 0:
                return False
            assert density_difference(z) < 0
            lo, hi = z, mean
            for _ in range(64):
                mid = (lo+hi)/2
                v = density_difference(mid)
                if v < 0:
                    lo = mid
                else:
                    assert v > 0
                    hi = mid
            if exceed(hi) > 20*tail(lo):
                return True
            assert exceed(lo) < 20*tail(hi)
            return False

        left, right = z+u/2, z+2*u
        assert not reaches(left) and reaches(right)
        for _ in range(22):
            mid = (left+right)/2
            if reaches(mid):
                right = mid
            else:
                left = mid
        # Loss divided by its leading term u*g(z).
        lower = (arb(1)/20-tail(left))/(u*g(z))
        upper = (arb(1)/20-tail(right))/(u*g(z))
        a = (10000*lower).floor().unique_fmpz()
        c = (10000*upper).ceil().unique_fmpz()
        assert a is not None and c is not None and 0 < a < c < a+3
        assert arb(int(a))/10000 < lower and upper < arb(int(c))/10000
        print(f"One line, alpha=0.05, sigma=2^-{k}: loss/leading term in [{a}, {c}] / 10000")
        count += 1
    print("One-line enclosures:", count)


def dilation():
    # Note 498. Start at a tail threshold x>=a. Raising x by the
    # proposed factor pays for the lost conditional tail probability.
    total = 0
    for a, b, v, j in product((1, 2, 3), (2, 6, 9), (2, 3, 4, 5, 6), range(1, 13)):
        a, b, v = arb(a), arb(b)/10, arb(v)
        sigma = (1-b*b).sqrt()
        x = a+arb(j)/5
        ell = -(1-tail(v)/2).log()
        scale = (1+(sigma*v+ell/g(arb(0)))/a)/b
        assert ell < -tail(a).log()
        y = b*scale*x-sigma*v
        assert y > x and tail(y) < (1-tail(v)/2)*tail(x)
        total += 1
    print("Dilation checks:", total)


def clusters():
    total = 0
    # Exact rational correlation matrices. The construction in Note 508
    # gives their Gram representations.
    for L, k in product(range(2, 15), (3, 5, 12)):
        noise = Q(1, 2**(2*k))
        b2 = 1-noise
        for groups in (2, 3):
            def entry(i, j):
                a, r = divmod(i, L)
                b, s = divmod(j, L)
                rho = 1 if a == b else (noise/2 if groups == 2 else Q(-1, 2))
                sign = -1 if groups == 2 and a != b else 1
                return b2*rho + noise*sign*int(r == s)
            N = groups*L
            R = fmpq_mat([[entry(i, j) for j in range(N)] for i in range(N)])
            assert R == R.transpose() and all(R[i, i] == 1 for i in range(N))
            assert R.rank() == L+groups-1
            if groups == 2:
                assert R[0, 1]*R[1, L]*R[L, 0] < 0
            within = sum(R[i, j]**2 for i in range(N) for j in range(i)
                         if i//L == j//L)/N**2
            assert within == (L-1)*b2**2/(2*groups*L)
            total += 1
    print("Exact singular Gram matrices:", total)


def majority():
    # Note 502. Check all nonempty selections of mass at least 2/5
    # in small centered tables, with the negative-part correction.
    total = 0
    for values in product(range(-3, 4), repeat=4):
        if sum(values):
            continue
        for mask in range(1, 16):
            selected = [i for i in range(4) if mask >> i & 1]
            if len(selected) < 2:
                continue
            missing = sum(abs(values[i]) for i in range(4) if i not in selected)
            d = max(-values[i] for i in selected)
            assert 8*d >= sum(map(abs, values))-8*missing
            total += 1
    print("Partial selection comparisons:", total)


if __name__ == "__main__":
    one_line()
    dilation()
    clusters()
    majority()
