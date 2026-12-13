"""Exact finite tests for the conditional coupling and log determinant argument, 136."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def centered(m,n):
    return [[Q(1) if i==j else (Q(-1,n-1) if max(i,j)<n else Q(0))
             for j in range(m)] for i in range(m)]


def conditional():
    compared=diffs=0
    for m in (3,6,10,16):
        for n in sorted(set([3,min(6,m),m])):
            R=centered(m,n)
            for u in (Q(1,m**24), Q(1,100),Q(1,2),Q(9,10)):
                Ru=[[(1-u)*x+u*int(i==j) for j,x in enumerate(row)] for i,row in enumerate(R)]
                for i in range(m):
                    rows=[j for j in range(m) if j!=i]
                    for j,k in product(rows,repeat=2):
                        rr=R[j][i]*R[k][i]
                        residual=R[j][k]-rr
                        reconstructed=(1-u)*residual+u*(1-u)*rr+u*int(j==k)
                        conditional=Ru[j][k]-Ru[j][i]*Ru[k][i]
                        assert conditional==reconstructed
                        compared+=1
                        if j==k:
                            assert Q(3,4)<=residual<=conditional<=1
                            # For |x|<=1 the change in the conditional mean contributes at most u^2 rr.
                            upper=u**2*rr+u**2*residual+u*(1-u)*rr+u
                            assert upper<=3*u
                            diffs+=1
    print("conditional covariance entries",compared,"coordinate mean-square bounds",diffs)


def pivot_check():
    # Spectrum A is clipped at 5/4. Orthogonal block spectra are rational.
    # Test all pivot choices up to ties by iterating two different orders.
    tests=zero_modes=chosen=0
    for n in (4,8,16):
        for count in (1,2,3):
            for tiny in (Q(1,n**24),Q(1,10)):
                spectrum=[tiny]*count+[Q(1,8)]*(n-1-count)
                spectrum+=[n-sum(spectrum)]
                assert sum(spectrum)==n
                clipped=[min(x,Q(5,4)) for x in spectrum]
                def entry(i,j):
                    return sum(v*(-1)**bin((i^j)&k).count("1")
                             for k,v in enumerate(clipped))/n
                B=[[entry(i,j) for j in range(n)] for i in range(n)]
                assert all(row[i]<=1 for i,row in enumerate(B))
                for order in (list(range(n)),list(reversed(range(n)))):
                    G=[row[:] for row in B]
                    active=set(range(n))
                    det=Q(1)
                    while True:
                        i=next((i for i in order if i in active and G[i][i]<Q(3,4)),None)
                        if i is None:
                            break
                        diag=G[i][i]
                        assert diag>0
                        det*=diag
                        active.remove(i)
                        G=[[G[j][k]-G[j][i]*G[k][i]/diag for k in range(n)] for j in range(n)]
                        assert all(not x for x in G[i])
                    p=n-len(active)
                    assert prod(clipped)<=det<=Q(3,4)**p
                    chosen+=p
                    zero_modes+=count
                    tests+=1
                    # Continuing with the remaining Gram-Schmidt directions gives exactly the determinant.
                    for i in order:
                        if i in active:
                            diag=G[i][i]
                            assert 0<diag<=1
                            det*=diag
                            G=[[G[j][k]-G[j][i]*G[k][i]/diag for k in range(n)] for j in range(n)]
                    assert det==prod(clipped)
    print("rational pivot orders",tests,"small spectral modes",zero_modes,"short pivots selected",chosen)


if __name__=="__main__":
    conditional()
    pivot_check()
