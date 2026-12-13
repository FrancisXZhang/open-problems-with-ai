"""Exact finite checks for 138--139. Python integers and rational numbers."""
from itertools import combinations, product
from math import comb,prod
from fractions import Fraction as Q


def subsets(idx):
    idx=tuple(idx)
    for k in range(len(idx)+1):
        yield from map(frozenset,combinations(idx,k))


def count_acceptance(m,level,weights):
    # DP over bins, assigning available labels in all possible ways.
    cases={0:1}
    for b,w in enumerate(weights):
        nxt={}
        for i,mass in cases.items():
            for j in range(m-i+1):
                if b<level and i+j>b:
                    continue
                nxt[i+j]=nxt.get(i+j,0)+mass*comb(m-i,j)*w**j
        cases=nxt
    return cases[m]


def pair_kernel():
    checks=0
    # Signed perturbation in two labeled places, via the same perturbation
    # at all coordinates and extraction of the quadratic coefficient.
    for m,c in product(range(2,11),(1,2,9)):
        s=m+c
        for mode in range(3):
            z=[(i+2)**mode*(-1)**(i*mode) for i in range(m)]
            z.append(-sum(z))
            cumulative=[sum(z[:i]) for i in range(m+1)]
            # Evaluate the whole polynomial on the integers 0,...,m, then
            # interpolate [v^2] by the exact forward differences at 0.
            values=[count_acceptance(m,m,[w+v*t for w,t in zip([1]*m+[c],z)])
                    for v in range(m+1)]
            assert values[0]==c*s**(m-1)
            binom=[Q(1)]
            second=Q(0)
            for k in range(m+1):
                if k>=2:
                    second+=values[0]*binom[2]
                values=[b-a for a,b in zip(values,values[1:])]
                binom=[(b-k*a)/(k+1) for a,b in zip(binom+[Q(0)],[Q(0)]+binom)]
            direct=second/(s**m*comb(m,2))
            integral=Q(0)
            for l in range(2,m+1):
                t=Q(1,s)
                w=l*t
                pl=comb(m-2,l-2)*w**(l-2)*(1-w)**(m-l)*c*t/(1-w)
                for j in range(1,l):
                    q=Q(comb(l-2,j-1)*j**(j-1)*(l-j)**(l-1-j),l**(l-2)*(l-j))
                    gj=Q(cumulative[j],j)
                    gl=Q(cumulative[l],l)
                    integral+=pl*q*2*t*t*l*gl*(gj-gl)
            assert direct==integral
            checks+=1
    print("second coefficients by forward differences and external ranks",checks)


def truncate():
    checks=0
    nonzero=0
    # Discrete dependent vectors with every coordinate an arbitrary value. Other
    # coordinates in the projection are uniform over m+c equal atoms.
    for m in range(2,7):
        allset=frozenset(range(m))
        sets=list(subsets(allset))
        c=2
        s=m+c
        for J in range(1,m+1):
            for case in range(5):
                vals=[(case+1)*(i+case)%s for i in range(m)]
                def accept(filled):
                    return int(all(sum(v<j for v in filled)<j for j in range(1,J+1)))
                # Direct conditional distribution for each group fixed at vals.
                E={}
                for S in sets:
                    E[S]=Q(sum(accept([vals[i] for i in S]+list(part))
                                  for part in product(range(s),repeat=m-len(S))),s**(m-len(S)))
                D={S:sum((-1)**(len(S)-len(T))*E[T] for T in subsets(S)) for S in sets}
                assert sum(D.values())==E[allset]
                # Independent derivation via anchored coefficients at the last bin:
                # uniform expectations of f with the factors outside S replaced by the last bin.
                grid={}
                for n in range(m+1):
                    for S in (S for S in sets if len(S)<=n):
                        grid[n,S]=Q(sum(accept([vals[i] for i in S]+list(part))
                                     for part in product(range(s),repeat=n-len(S))),s**(n-len(S)))
                h={(n,S):sum((-1)**(len(S)-len(T))*grid[n,T]
                             for T in subsets(S)) for n,S in grid}
                for S in sets:
                    val=sum(comb(m-len(S),l-len(S))*sum((-1)**(l-u)*comb(l-len(S),u-len(S))*h[u,S]
                            for u in range(len(S),l+1)) for l in range(len(S),m+1))
                    assert val==D[S]
                    checks+=1
                    nonzero+=int(val!=0)
    print("anchored and centered coefficients",checks,"nonzero",nonzero)


if __name__=="__main__":
    pair_kernel()
    truncate()
