"""Rational checks of the local projection bookkeeping and graph bounds in 115--118."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod, lcm


def check_grid(m, c, k):
    # t = 1/(m+c); successive cells have integer masses 1,...,1,c.
    masses = [1]*m + [c]
    size = m+c
    ends = [1, 2, 4] if m==5 else [1, 2]
    ends.append(m+1)
    den = lcm(*(size-l for l in ends[:-1]))
    funcs = []
    for i in range(k):
        # Deliberately repeat one function to check that distinct factors get distinct tags.
        a = 0 if i==k-1 else i
        h = [((a+2)*p**2+3*p+a) % 11 for p in range(m+1)]
        mean = sum(x*y for x,y in zip(masses,h))
        funcs.append([den*(size*x-mean) for x in h])
    rows = []
    for cut in ends:
        def truncated(h):
            if cut == m+1:
                return h
            value, rem = divmod(sum(x*y for x,y in zip(masses[cut:],h[cut:])),size-cut)
            assert rem == 0
            return h[:cut]+[value]*(m+1-cut)
        rows.append([truncated(a) for a in funcs])
    lhs = rhs = coef = 0
    # Labeled product and a direct computation of a multilinear coefficient.
    for bins in product(range(m+1),repeat=m):
        wt = prod(masses[x] for x in bins)
        first = min((j for j,x in enumerate(sorted(bins),1) if x < j), default=m+1)
        def term(arr):
            return prod(h[bins[i]] for i,h in enumerate(arr))
        if first==m+1:
            lhs += wt*term(funcs)
            rhs += wt*term(rows[0])
            coeff = [1]+[0]*((1<<k)-1)
            for x in bins:
                for bits in range((1<<k)-1,0,-1):
                    coeff[bits] += sum(coeff[bits^(1<<i)]*funcs[i][x]
                                       for i in range(k) if bits&(1<<i))
            coef += wt*coeff[-1]
        else:
            for l,cut in enumerate(ends[:-1]):
                if first>cut:
                    rhs -= wt*(term(rows[l+1])-term(rows[l]))
    assert lhs == rhs
    assert lhs*(factorial(m)//factorial(m-k)) == coef
    return (m+1)**m, bool(lhs)


def check_graphs(n):
    # Four possible labels, absolute weights divided by 7. Each row l2 norm < 1.
    B = ((0,4,1,3),(4,0,2,1),(1,2,0,4),(3,1,4,0))
    assert max(sum(x*x for x in row) for row in B) <= 49
    energy = sum(x*x for row in B for x in row)
    edges = list(combinations(range(n),2))
    count = 0
    for mult in product(range(3), repeat=len(edges)):
        degree = [sum(x for x,pair in zip(mult,edges) if i in pair) for i in range(n)]
        weak = [(a,b) for (a,b),v in zip(edges,mult) for _ in range(v)]
        for q in range(1,n+1):
            if min(degree[:q]) < 2 or any(a>=q for a,b in weak):
                continue
            # Count sums for all fixed choices of labels at the anchored vertices.
            values = {}
            for idx in product(range(4),repeat=n):
                root = idx[q:]
                values[root] = values.get(root,0)+prod(B[idx[a]][idx[b]] for a,b in weak)
            for v in values.values():
                bound = 2**q * 7**len(weak)
                if q==n:
                    assert v*4*49 <= bound*energy
                else:
                    assert v <= bound
                count += 1
    return count


def check_exponents():
    checks = 0
    for r in (Q(1,100),Q(1,2),Q(9,10),Q(999,1000),1-Q(1,10**10)):
        for K in (4, 11, 1000):
            kappa=(1-r)/100
            eta=kappa/(10*K)
            for b in sorted(set([2,3,K-1])):
                for j in range(101):
                    rho=r*j/100
                    lam=min(r,rho*(b-1))
                    d=Q(b,1)/(1+lam+2*eta)-1
                    assert d >= (1-rho)/(1+rho)+(b-2)*(1-r)/4-2*b*eta
                    checks+=1
    return checks


if __name__ == '__main__':
    grids = [check_grid(m,c,k) for m in (4,5) for c in (1,3) for k in (2,3,4)]
    print("projection and coefficient identities",len(grids),"nonzero",sum(a for _,a in grids),
          "labeled cells",sum(n for n,_ in grids))
    print("multigraph sums including fixed labels",sum(check_graphs(n) for n in (2,3,4)))
    print("rational exponent checks",check_exponents())
