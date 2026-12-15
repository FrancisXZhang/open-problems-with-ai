"""Angular interval check for two independent singular Gaussian triples.

Requires Python 3.10+ and python-flint 0.9.0. No conditional share formulas.
"""
from itertools import combinations_with_replacement

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 128
one = A(1)
zero = A(0)
m = 6
levels = [(A(j)/120).erfcinv()**2 for j in range(1,m+1)]
states = list(combinations_with_replacement(range(1,m+2),3))


def cutoff(y,q):
    # W = exp(-radius^2/2) is uniform. Avoid a division by a ball
    # containing zero by evaluating each endpoint separately.
    def endpoint(t):
        return zero if t == 0 else (-q/(t*t)).exp()
    a = endpoint(y.abs_lower()).union(endpoint(y.abs_upper()))
    assert a.is_finite()
    return a


def angular(u,n):
    v = (1-u*u).sqrt()
    vals = {state:zero for state in states}
    step = A.pi()/n
    for j in range(n):
        t = (j*step).union((j+1)*step)
        cs,sn = t.cos(),t.sin()
        x,y,z = abs(v*sn-u*cs),abs(v*sn+u*cs),abs(cs)
        hi,lo = x.max(y),x.min(y)
        mags = (hi.max(z),lo.max(hi.min(z)),lo.min(z))
        B,C,D = [[zero]+[cutoff(c,q) for q in levels]+[one] for c in mags]
        for l in range(1,m+2):
            for k in range(l,m+2):
                lower = B[l-1].max(C[k-1])
                upper = B[l].min(C[k])
                if upper < lower:
                    continue
                for r in range(k,m+2):
                    width = (upper.min(D[r])-lower.max(D[r-1])).max(zero)
                    vals[l,k,r] += width
    assert sum(vals.values()).contains(A(n))
    return {k:v/n for k,v in vals.items()}


def hit(state):
    return any(u<=k for k,u in enumerate(sorted(state),1))


def combine(P,Q):
    # First method uses the product distribution of the two ordered triples.
    a = sum(v*w for i,v in P.items() for j,w in Q.items() if hit(i+j))
    # The complementary event uses counts at each threshold.
    b = sum(v*w for i,v in P.items() for j,w in Q.items()
            if all(sum(q<=l for q in i+j)<l for l in range(1,m+1)))
    assert (a+b).contains(one)
    return a.intersection(1-b)


def run(n):
    Q = angular(one/2,n)
    v = combine(angular(one/20,n),Q)
    assert v > A(4615)/100000 and v < A(4768)/100000
    print(n, "panels, h=0.995. Probability strictly between 0.04615 and 0.04768.")
    ans = []
    for j in range(10):
        u = (A(j)/200).union(A(j+1)/200)
        q = combine(angular(u,n),Q)
        assert q < A(495)/10000
        ans.append(q)
    print("Ten intervals covered 0.995 to 1. Probability below 0.0495 throughout.")
    return ans


if __name__ == "__main__":
    assert (-one).union(one).abs_lower() == 0
    assert len(states) == 84
    first = run(4096)
    second = run(4861)
    assert all(x.overlaps(y) for x,y in zip(first,second))
    print("All corresponding probability enclosures overlap.")
