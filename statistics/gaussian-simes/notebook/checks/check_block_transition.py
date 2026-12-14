"""Finite checks for Notes 406-415. These do not certify any asymptotic argument."""
from itertools import product
from math import comb, factorial
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Run without -O")
ctx.prec = 180


def cycles():
    # Every rotation is counted by its starting position.
    count = 0
    for d in range(1, 9):
        for y in product(range(4), repeat=d):
            good = 0
            for first in range(d):
                height = 0
                for j in range(d):
                    height += 1-y[(first+j) % d]
                    if height <= 0:
                        break
                else:
                    good += 1
            assert good == max(0, d-sum(y))
            count += 1
    print(count, "cyclic count vectors, including repeated entries and tied paths")

    # Weight each vector by the number of ways to allocate k labelled balls
    # to the d cells. Count the paths with every partial sum strictly below time.
    ways = [1]
    coeffs = 0
    for d in range(1, 65):
        ways = [sum(comb(k, j)*n for j,n in enumerate(ways) if j <= k)
                for k in range(d)]
        for k,n in enumerate(ways):
            assert d*n == (d-k)*d**k
            coeffs += 1
    print(coeffs, "Poisson coefficients via labelled allocations up to 64 bins")


def matchings(items):
    if not items:
        yield ()
        return
    i = items[0]
    for l,j in enumerate(items[1:],1):
        for p in matchings(items[1:l]+items[l+1:]):
            yield ((i,j),) + p


def tensors():
    # Compute the full tensor in a 3-dimensional diagonal basis, then
    # independently compute the sum of alternating-cycle products.
    weights = (1, 2, 5)
    nchecks = 0
    for k in range(1,5):
        pi = list(matchings(tuple(range(2*k))))
        assert len(pi) == factorial(2*k)//(2**k*factorial(k))
        table = {}
        for p in pi:
            for labels in product(range(len(weights)), repeat=k):
                coord = [None]*(2*k)
                value = 1
                for (i,j),z in zip(p, labels):
                    coord[i] = coord[j] = z
                    value *= weights[z]
                key = tuple(coord)
                table[key] = table.get(key,0) + value
        total = 0
        for p,q in product(pi, repeat=2):
            components = [{i} for i in range(2*k)]
            for i,j in p+q:
                both = components[i] | components[j]
                for z in both:
                    components[z] = both
            value = 1
            for i,s in enumerate(components):
                if i == min(s):
                    assert len(s)%2 == 0
                    value *= sum(t**len(s) for t in weights)
            if p == q:
                assert value == sum(t*t for t in weights)**k
            total += value
            nchecks += 1
        assert total == sum(v*v for v in table.values())
    print(nchecks, "pairs of matchings, contraction sum equals direct tensor norm")


def codes():
    # Use all affine polynomials, plus a higher-degree family.
    tests = 0
    for p,D in [(3,1),(5,1),(7,1),(5,2)]:
        def graph(P):
            return tuple(sum(a*x**j for j,a in enumerate(P)) % p for x in range(p))
        # p times the entries of the centred graphs before normalisation.
        polys = list(product(range(p), repeat=2*D))
        graphvals = [graph(a) for a in polys]
        vec = [tuple(p*int(b==y)-1 for b in vals for y in range(p)) for vals in graphvals]
        assert all(sum(a)==0 for a in vec)
        for i,j in product(range(len(polys)), repeat=2):
            roots = sum(x==y for x,y in zip(graphvals[i],graphvals[j]))
            assert i==j or roots <= 2*D-1
            assert sum(x*y for x,y in zip(vec[i],vec[j])) == p*p*(roots-1)
            tests += 1
        # Find three constant polynomials with all pairwise products negative.
        v = [vec[polys.index((c,)+(0,)*(2*D-1))] for c in range(3)]
        assert all(sum(a*b for a,b in zip(x,y)) < 0 for x,y in zip(v,v[1:]+v[:1]))
    print(tests, "centred polynomial graph pairs and 4 negative triangles")

def Phi(x):
    return (-x/arb(2).sqrt()).erfc()/2


def finite_gate():
    # J=n=2^k. In the equicorrelated model, the normalised group mean has
    # correlation a with each row. Bracket Pr(|X_g|<=b | |Z_i|>=z(t))
    # by restricting the exponential overshoot of t to [0,24].
    def z(t):
        return arb(2).sqrt()*(-t).exp().erfcinv()
    nchecks = 0
    for k in [2**32, 2**36, 2**40]:
        L = k*arb(2).log()
        T = 2*L
        w = 20*T.log()
        for c in range(-2,3):
            q = arb(1)/2+c/(2*T).sqrt()
            a2 = q+(1-q)*(-L).exp()
            a,s = a2.sqrt(), (1-a2).sqrt()
            target = Phi(arb(-c))
            for b,t in product([z(L-w), z(L+w)], [T-w,T,T+arb(20).log()]):
                def given(x):
                    return Phi((b-a*x)/s)-Phi((-b-a*x)/s)
                low = given(z(t+24))*(1-arb(-24).exp())
                high = given(z(t))
                assert low > target-arb("0.02") and high < target+arb("0.02")
                assert low < high
                nchecks += 1
    print(nchecks, "finite conditional gate enclosures within 0.02 of Phi(-c)")


def peak():
    h = arb(20)
    def f(x):
        return (h*(x*x/2).exp()).acosh()
    def objective(b):
        d = f(b)/b
        return 2*Phi(-d)+(Phi(d-b)+Phi(d+b)-1)/40
    def slope(b):
        u = f(b)
        return u-b*b/u.tanh()
    def sign(b):
        return slope(b)-b*b*f(b).tanh()
    def enclose(x, lower, upper):
        assert arb(lower) < x and x < arb(upper)
        return f"({lower}, {upper})"
    assert slope(arb(2))>0
    half = arb(1)/40
    one,two = objective(arb(2).sqrt()), objective(arb(2))
    assert two < half and half < one
    print("kappa=0: 1/40")
    print("kappa=1:", enclose(one,"0.02519899","0.02519900"))
    print("kappa=2:", enclose(two,"0.02446868","0.02446869"))
    # Signs at two separate rational endpoints. Evaluate the peak value
    # over the whole bracketing interval, not at its midpoint.
    assert sign(arb("1.56818918567022")) > 0
    assert sign(arb("1.56818918567024")) < 0
    b = arb("1.56818918567023 +/- 1.1e-14")
    assert b.contains(arb("1.56818918567022"))
    assert b.contains(arb("1.56818918567024"))
    assert slope(b)>0
    print("peak kappa:",enclose(b*b/2,"1.22960866","1.22960867"))
    print("peak rejection:",enclose(objective(b),"0.02524998","0.02525000"))


if __name__ == "__main__":
    cycles()
    tensors()
    codes()
    finite_gate()
    peak()
    print("Finite checks only. The Gaussian and asymptotic proofs require independent review.")
