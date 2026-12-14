"""Exact finite and interval checks for Notes 398-405. No asymptotic certification."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Use Python without -O")
ctx.prec = 180


def weights():
    # On a three-atom probability space, take arbitrary discrete likelihoods
    # of mean 1. Test both ways of retaining weight and the row bound.
    rows = [tuple(F(x, 2) for x in a) for a in product(range(7), repeat=3) if sum(a) == 6]
    checked = 0
    for L in product(rows, repeat=2):
        for w in [(F(1, 3), F(1, 3)), (F(1, 4), F(3, 4)), (F(1, 8), F(1, 2))]:
            omega = sum(w)
            M = [sum(wi*l[x] for wi,l in zip(w,L)) for x in range(3)]
            for u in (omega, F(1)):
                cap = [F(1)/max(F(1), y/u) for y in M]
                retained = [sum(l[x]*cap[x] for x in range(3))/3 for l in L]
                assert sum(x*y for x,y in zip(w,retained)) == sum(min(u,y) for y in M)/3
            for l in L:
                A = sum(x*y for x,y in zip(l,M))/3
                for mask in product((0,1), repeat=3):
                    f = [l[x]*mask[x] for x in range(3)]
                    if sum(f)*2 < 3:
                        continue
                    ratio = sum(f[x]/(1+M[x]) for x in range(3))/3
                    assert ratio*(1+A) >= (sum(f)/3)**2 >= F(1,4)
                    checked += 1
    print(checked, "rational row comparisons on a three-atom space")


def roots(p,D):
    # Count nonzero polynomials by number of roots. For k specified distinct roots
    # there are p^(D-k)-1 nonzero choices. Triangular binomial inversion is exact.
    counts = [0]*D
    for k in reversed(range(D)):
        counts[k] = comb(p,k)*(p**(D-k)-1)-sum(comb(j,k)*counts[j] for j in range(k+1,D))
    assert min(counts) >= 0 and sum(counts) == p**D-1
    assert sum(j*c for j,c in enumerate(counts))+p == p**D
    return counts


def construction():
    direct = 0
    for p,D in [(3,2), (5,3), (7,4), (11,4), (13,3), (17,3), (37,2), (41,2)]:
        bins = [0]*D
        for a in product(range(p),repeat=D):
            if not any(a):
                continue
            k = sum(sum(v*x**j for j,v in enumerate(a))%p == 0 for x in range(p))
            bins[k] += 1
            direct += 1
        assert bins == roots(p,D)
    print(direct, "nonzero polynomials enumerated directly")
    for p in (37, 251, 1031, 4099, 32771, 65537, 1048583):
        assert all(p%j for j in range(2,isqrt(p)+1))
        D = 1
        while (D+1)**5 <= p:
            D += 1
        J = 3*int((D*arb(p).log()).sqrt().floor().unique_fmpz())
        k = p**D
        N = J*k
        m = 2*N
        T = arb(m).log()
        u = 1/T
        v = 1/T.sqrt().sqrt()
        r = ((1-u)*(1-v)).sqrt()
        # Ordered pairs. Each cross-population match has two orientations.
        a = [(N,arb(1)), (N*(N//3-k),u), (N*(N-N//3),u/2)]
        b = [(N,arb(1)),(N*(N-k),arb(0))]
        cross = [(2*N,r),(2*N*(N-k),arb(0))]
        for j,count in enumerate(roots(p,D)):
            a.append((N*count,u+(1-u)*j/p))
            b.append((N*count,v+(1-v)*j/p))
            cross.append((2*N*count,r*j/p))
        all_pairs = a+b+cross
        rank_cap = 2+J*(1+p*p)
        assert sum(x for x,y in a) == N*N
        assert sum(x for x,y in b) == N*N
        assert sum(x for x,y in cross) == 2*N*N
        assert sum(x for x,y in all_pairs) == m*m
        if D >= 3:
            assert rank_cap < m
        assert arb(D-1)/p < u
        def average(pairs,func):
            return sum(count*func(z) for count,z in pairs)/(m*m)
        M = average(all_pairs,lambda z: (T*2*z/(1+z)).exp())
        assert M < 2+(4*T*v).exp()
        n = T/2
        assert average(a,lambda z: (n*z).exp()) < arb(1).exp()/4+n.exp()/(2*m)
        assert n*n*average(a,lambda z:z*z) > (1-arb(1)/N)/64
        assert average(all_pairs,lambda z:z*z) > (1-arb(1)/k)*v*v/(4*J)
        # Independent summation of the attenuated square sum using equal row totals.
        A = 2*average(a,lambda z:(n*z).cosh())
        U = n*n*average(a,lambda z:z*z)/(1+A)**2
        assert U > arb(1)/1024
        print(f"p={p} D={D} J={J}: pair totals and interval bounds passed, U_I > 1/1024")


def profile():
    # Product identity for the limiting no-crossing probabilities and
    # the monotonicity of the prefix crossing formula in the surviving mass.
    checks = 0
    for h in (F(21,20), F(2), F(20), F(200)):
        for n in range(1,13):
            for bits in product((0,1),repeat=n-1):
                b = [F(1)]+[1-F(i+1,n) for i,v in enumerate(bits) if v]+[F(0)]
                surv = 1
                for r,t in zip(b,b[1:]):
                    prev = surv
                    surv *= 1-(r-t)/(h-t)
                    assert 0 < surv < prev
                    assert 1-surv == (1-t)/(h-t)
                    assert h*(1-surv)+t*surv == 1
                    checks += 1
    print(checks, "exact prefix comparisons for finite mass sequences")
    print("The convexity arguments and limiting implications still require independent review.")


if __name__ == "__main__":
    weights()
    construction()
    profile()
