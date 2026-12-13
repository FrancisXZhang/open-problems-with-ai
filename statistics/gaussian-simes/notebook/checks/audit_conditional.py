"""Exact finite cross-checks of 120, 121, 122, 124, 128. SymPy and Python integers."""
from collections import Counter
from functools import lru_cache
from itertools import product, combinations, permutations
from math import prod
from fractions import Fraction as Q
import sympy as sym


def clipped():
    # Blocks use the rational Walsh eigenbasis, some have concentrated spikes.
    blocks = [(Q(3,4),)*3 + (Q(7,4),), (Q(1,8),)*3 + (Q(29,8),),
              (Q(1,4), Q(1,2), Q(5,4), Q(2)), (Q(1),)*4]
    W = sym.Matrix(4,4,lambda i,j: (-1)**(bin(int(i) & int(j)).count("1"))*sym.Rational(1,2))
    checks = 0
    for num in (1,2,3,4):
        U = sym.diag(*([W]*num))
        spectra = sum(blocks[:num],())
        S = U * sym.diag(*spectra) * U.T
        S0 = U * sym.diag(*[min(x,Q(5,4)) for x in spectra]) * U.T
        s0 = sym.Rational(1,32)
        n = S.rows
        base = S0-s0*sym.eye(n)
        assert all(S[i,i] == 1 for i in range(n))
        pivots = set()
        while True:
            i = next((i for i in range(n) if i not in pivots and base[i,i]+s0 < Q(3,4)), None)
            if i is None:
                break
            assert base[i,i] > 0
            base -= base[:,i]*base[i,:]/base[i,i]
            pivots.add(i)
        Sigma = base + s0*sym.eye(n)
        V = S-Sigma
        assert V.is_positive_semidefinite
        assert Sigma.is_positive_definite
        assert (2*sym.diag(*[Sigma[i,i] for i in range(n)])-Sigma).is_positive_semidefinite
        assert all(Sigma[i,i]==s0 or Sigma[i,i]>=Q(3,4) for i in range(n))
        # Independently recompute the final Gram complement in one step.
        B = S0-s0*sym.eye(n)
        P = sorted(pivots)
        if P:
            assert B-B[:,P]*B.extract(P,P).inv()*B[P,:] == base
        print("spectral split m",n,"pivots",len(P),"latent trace",V.trace())
        checks+=1
    return checks


def ball():
    # For the uniform angular law U on S^(d-1), (m+d-1)E U_i U^p
    # equals p_i E U^(p-e_i), m = |p|. This yields 120 (5) after radial IBP.
    def moment(p):
        if any(i%2 for i in p):
            return Q(0)
        return Q(prod(prod(range(1,i,2)) for i in p),prod(range(len(p),len(p)+sum(p),2)))
    cases = 0
    for n in range(1,6):
        for exps in product(range(6), repeat=n):
            if sum(exps)>9:
                continue
            for i,k in enumerate(exps):
                up = tuple(x+int(i==l) for l,x in enumerate(exps))
                down = tuple(x-int(i==l) for l,x in enumerate(exps))
                assert (sum(exps)+n-1)*moment(up) == (k*moment(down) if k else 0)
                cases+=1
    print("ball angular moments",cases)


def poly_mul(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def check_hermite():
    # Hermite recurrence for integer generalized covariances. The cross covariance
    # parameter u is taken rational, so the actual tested matrices are positive definite.
    m=4
    c = [[0,-1,2,-1],[-1,0,1,3],[2,1,0,1],[-1,3,1,0]]
    cases=0
    for u in (Q(1,20),Q(1,10),Q(-1,8)):
        @lru_cache(None)
        def wick(p):
            if not any(p):
                return 1
            i = next(i for i,k in enumerate(p) if k)
            return sum(u*c[i][j]*p[j]*wick(tuple(x-int(l in (i,j)) for l,x in enumerate(p)))
                       for j in range(m) if i!=j and p[j])
        def avg(rows):
            return sum(prod(z for _,z in terms)*wick(tuple(n for n,_ in terms)) for terms in product(*rows))
        for phase in range(5):
            even = [[(0,1),(2,(i+phase)%4-2),(4,2-i)] for i in range(m)]
            odd = [[(1,i+1),(3,phase-3)] for i in range(m)]
            f1 = [[(n-1,n*x) for n,x in a if n] for a in even]
            f2 = [[(n-1,n*x) for n,x in a if n] for a in f1]
            g = [[(n-1,x) for n,x in a] for a in f1]
            def changed(changes):
                return avg([changes.get(j,even[j]) for j in range(m)])
            direct = sum((sum(n for n,_ in q)//2)*prod(z for _,z in q)*
                         wick(tuple(n for n,_ in q))/u for q in product(*even))
            first = sum(c[i][j]*changed({i:f1[i],j:f1[j]}) for i,j in combinations(range(m),2))
            same = sum(c[i][j]**2*changed({i:g[i],j:f2[j]}) for i,j in permutations(range(m),2))
            different = sum(c[i][j]*c[i][k]*changed({i:g[i],j:f1[j],k:f1[k]})
                            for i,j,k in permutations(range(m),3))
            assert direct == first == u*(same+different)/2
            for k in (1,3):
                assert sum(changed({i:odd[i] for i in pick}) for pick in combinations(range(m),k)) == 0
            cases+=1
    print("unequal even products, two derivative formulas and odd cancellation",cases)


def check_support():
    # A toy discrete latent variable changes which labels are classified as extreme.
    # Compute every support by direct signed masses and separately by splitting
    # the polynomial in the anomalous and ordinary positions.
    cases=0
    accepted=0
    for m in range(2,7):
        for c in (1,3):
            base=[1]*m+[c]
            for phase in range(3):
                rare={i for i in range(m) if (i+phase)%4==0}
                regular=set(range(m))-rare
                shifts=[]
                for i in range(m):
                    move=[0]*(m+1)
                    move[(i+phase)%(m+1)]+=1
                    move[(2*i+1)%(m+1)]-=1
                    shifts.append(move)
                total = Counter()
                grouped = Counter()
                mass=0
                for bins in product(range(m+1),repeat=m):
                    if any(p<j for j,p in enumerate(sorted(bins),1)):
                        continue
                    accepted+=1
                    ordinary=[base[x] for x in bins]
                    diff=[s[x] for s,x in zip(shifts,bins)]
                    mass+=prod(x+y for x,y in zip(ordinary,diff))
                    for k in range(m+1):
                        total[k]+=sum(prod(diff[i] if i in pick else ordinary[i] for i in range(m))
                                      for pick in combinations(range(m),k))
                    left=right=[1]
                    for i in regular:
                        left=poly_mul(left,[ordinary[i],diff[i]])
                    for i in rare:
                        right=poly_mul(right,[ordinary[i],diff[i]])
                    for i,x in enumerate(left):
                        for j,y in enumerate(right):
                            grouped[i+j]+=x*y
                assert total == grouped and sum(total.values()) == mass
                assert total[0] == c*(m+c)**(m-1)
                cases+=1
    print("signed support regroupings",cases,"accepted labeled cells",accepted)


if __name__=='__main__':
    clipped()
    ball()
    check_hermite()
    check_support()
