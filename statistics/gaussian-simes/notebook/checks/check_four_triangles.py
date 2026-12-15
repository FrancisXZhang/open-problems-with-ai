"""Four Gaussian tests up to level 1/20. Finite bounds for correlations <= 1/2.

Run with Python 3.10+ and python-flint 0.9.0. The proof of the reduction
to these bounds, including the two contributions per edge, is separate.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec = 120
one = A(1)
a, b = A(195)/100, A(223)/100
lam = A(23)/10
cut = {2: b, 3: A(206)/100, 4: a}
root = A(2).sqrt()
phimax = 1/(2*A.pi()).sqrt()


def phi(x):
    return phimax*(-x*x/2).exp()


def tail(x):
    return (x/root).erfc()/2


def constants():
    for k, l in cut.items():
        assert 2*tail(l) > A(k)/80
    assert phi(a)/tail(a) > lam and phi(a)/tail(a) < 6*a/5
    assert A(2).log()/lam < A(305)/1000
    assert (b*b+2*A(64).log()).sqrt()-b < A(145)/100
    assert (1+2*A(64).log()/(b*b)).sqrt()/4 < one/2
    assert A(2).log()*2-one/32 > A(1355)/1000
    assert 4*phi(one) < A(968)/1000
    h = one/10
    gap = a-(a+A(305)/1000)/5-A(112)/1000*145/100
    gain = (1-2*(tail(gap)+tail(a)))*1355/1000
    assert gain > A(103)/100
    lower = 1-h-4*h*h/(1-h)
    m = sum(k*A(k).log()*(1+(1-A(5)/3*(A(k)/2).log()).max(0)/(b*b))
            for k in cut)
    cost = (A(968)/1000*m*h*(-a*a*h/(1-h)).exp()/
            ((1-h*h).sqrt()*(1-h)**2*lower))
    assert cost < A(99)/100
    assert a*a*h < (1-h)**2
    print("Small correlations. Gain > 1.03 and loss < 0.99 per squared correlation.")


def labels():
    # Each code is the first rank passed, or 5 if none is passed.
    def Q(pair, start):
        p,q = sorted(pair)
        return max([start]+[start+1]*(p <= start+1)+[start+2]*(q <= start+2))
    for pair in product(range(1,6),repeat=2):
        u,k = Q(pair,1), Q(pair,2)
        assert u < k
        assert (k==2) == (max(pair)>4 and min(pair)>3)
        assert (k==3) == (min(pair)<=3 and max(pair)>4)
        assert (k==4) == (max(pair)<=4)
        assert (k==2) or sum(q<=4 for q in pair)>=1
        if k>=3:
            assert sum(q<=k for q in pair)==k-2
            assert u==k-1 or any(q==k for q in pair)
    from itertools import combinations
    for data in product(range(1,6),repeat=4):
        for i,j in combinations(range(4),2):
            pair = [data[k] for k in range(4) if k!=i and k!=j]
            for src,dst in ((i,j),(j,i)):
                force = list(data)
                force[src] = 1
                best = max(k for k,q in enumerate(sorted(force),1) if q<=k)
                w = Q(pair,2)
                assert best == (w if data[dst]<=w else Q(pair,1))
    print("Outside labels: 25. Full label patterns: 625. Directed transitions: 7500.")


def ball(q):
    return A(q.numerator)/q.denominator


def primitive(x, k, i):
    if x <= F(i,k):
        return ball(x)*k/i
    return 1+(ball(x)*k/i).log()


@lru_cache(None)
def pieces(k, fine):
    grid = set([F(0), F(1)])
    for j in range(14):
        for i in range(fine):
            grid.add(F(fine+i,2*fine*2**j))
    grid = sorted(grid)
    l = cut[k]
    out = []
    for x,y in zip(grid,grid[1:]):
        val = [primitive(y,k,i)-primitive(x,k,i) for i in range(1,k+1)]
        d = (l*l-2*ball(x).log()).sqrt()-l if x else None
        out.append((x,d,val[0]-val[-1],val[-2]-val[-1],val[0]-val[-2]))
    return out


@lru_cache(None)
def component(i, j, n, fine):
    # r in [i/n, (i+1)/n], u <= j/n.
    r, R, u = A(i)/n, A(i+1)/n, A(j)/n
    sig = (1-R*R).sqrt()
    lo2 = 1-2*u*u/(1-R)
    lo = lo2.sqrt() if lo2 > 0 else None
    G = A(0)
    L = A(0)
    for k in (2,3,4):
        l = cut[k]
        if k == 2:
            den, other, th = 1+r,1-R,a
        else:
            den, other, th = 1-R,1+r,l
        U = a+(A(4)/k).log()/lam if k == 2 else l
        width = (A(k)/(k-1)).log()/lam
        cost = A(0)
        for p,d,v,v1,v2 in pieces(k,fine):
            gap = A(-1)
            if d is not None and 2*j <= (n+i if k==2 else n-i-1):
                gap = th-u*(((2*U+d)/den)**2+(d/other)**2).sqrt()
            P = (tail(gap)+tail(th)).min(one) if gap > 0 else one
            if k == 2:
                if p >= (F(1,64) if 5*(i+1) <= n else F(1,8)):
                    G += (1-2*P)*v
                cost += P*v
            else:
                band = P
                if lo is not None:
                    band = P.min(width*(phi(gap.max(0))+phi(th))/lo)
                cost += P*v1/(k-2)+band*v2
        L += k*(-l*l*r/(1-r)).exp()*cost
    # For both outside labels together the net probability is >= 0.
    # The r^2 factor multiplies both allocated terms before rounding.
    gain = G.max(0)*r*r + G.min(0)*R*R
    return gain-R*L/(2*sig*b*b)


def lower(i,j,k,n,fine):
    u = isqrt(((j+1)**2+(k+1)**2-1)//2)+1
    assert 2*u*u >= (j+1)**2+(k+1)**2
    return component(i,u,n,fine)


def triangles(fine):
    todo = [(h,j,k,10) for h in range(5) for j in range(h+1)
            for k in range(j+1)]
    leaves = {}
    bounds = [-A(14)/10000, A(15)/10000]
    volumes = [F(0),F(0)]
    while todo:
        h,j,k,n = todo.pop()
        val = (lower(h,j,k,n,fine)+lower(j,h,k,n,fine)
               +lower(k,h,j,n,fine))
        large = int(10*h >= n)
        assert large or 10*(h+1) <= n
        if val > bounds[large]:
            leaves[n] = leaves.get(n,0)+1
            count = 1 if h==k else 3 if h==j or j==k else 6
            volumes[large] += F(count,n**3)
            continue
        if n >= 2560:
            raise ArithmeticError((h,j,k,n,val,large))
        for a1,a2,a3 in product(range(2),repeat=3):
            H,J,K = 2*h+a1,2*j+a2,2*k+a3
            if H>=J>=K:
                todo.append((H,J,K,n*2))
    assert volumes == [F(1,1000),F(1,8)-F(1,1000)]
    print("Sorted triangle cover, subdivisions per octave", fine)
    print("Leaves by denominator", sorted(leaves.items()))
    print("Volumes with permutations", *volumes)
    print("Strict lower bounds for triangle sums", "-0.0014", "0.0015")


if __name__ == "__main__":
    constants()
    labels()
    triangles(2)
    triangles(3)
