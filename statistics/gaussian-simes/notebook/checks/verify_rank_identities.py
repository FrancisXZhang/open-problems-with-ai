"""Exact checks of discrete steps in notes 142, 149, 152. No Gaussian quadrature."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from functools import lru_cache


def check(ok):
    if not ok:
        raise ArithmeticError("Identity failed")


def signed_checks():
    """G of a positive cosine decreases then increases in every positive block."""
    cases=0
    for n in range(2,6):
        for w in product((1,2), repeat=n):
            levels=(1, 2, sum(w)//2+1, sum(w), sum(w)+1)
            for values in product(sorted(set(levels)),repeat=n):
                i=values.index(min(values))
                if any(values[k]<values[k+1] for k in range(i)):
                    continue
                if any(values[k]>values[k+1] for k in range(i,n-1)):
                    continue
                p=values+(100,)*n
                @lru_cache(None)
                def E(l,r):
                    # Independent sorted-prefix definition
                    indices=sorted(range(l,r+1),key=lambda j:p[j%(2*n)])
                    mass=0
                    for j in indices:
                        mass+=w[j%n]
                        if p[j%(2*n)]<=mass:
                            return 1
                    return 0
                ans=0
                for l in range(2*n):
                    for r in range(l,l+n):
                        v=E(l,r)
                        ans+=v-E(l+1,r)-E(l,r-1)+E(l+1,r-1)
                        mass=sum(w[k%n] for k in range(l,r+1))
                        a,b=p[l],p[r%(2*n)]
                        check(v==max(E(l+1,r),E(l,r-1),int(max(a,b)<=mass)))
                check(ans==E(0,n-1))
                cases+=1
    print("142 rational positive blocks", cases)


def integral_checks():
    """Piecewise constant Q on u in [a,b], with exact antiderivatives in s."""
    cases=0
    for n in range(2,7):
        for q in combinations_with_replacement(range(1,n+1),n):
            # x increases when u decreases. Each Q_i lies on a grid boundary.
            q=tuple(reversed(q))
            for lo in range(n):
                p=max([lo]+[i+1 for i in range(lo,n) if q[i]>=i+1])
                I=sum((F(1,q[i]) for i in range(lo,p)), F(0))
                loss=F(0)
                for k in range(max(1,lo),n):
                    # s lies strictly in (k,k+1), y in (lo,s).
                    # Same cell y in (k,s) contributes zero.
                    gain=sum(int(q[i]>=k+1)-int(q[k]>=k+1)
                             for i in range(lo,k))
                    loss+=gain*(F(1,k)-F(1,k+1))
                tail=F(lo,p) if p else F(1)
                check(I+loss+tail==1 and loss>=0 and I>=0)
                cases+=1
    print("149 exact truncation and denominator integrals",cases)


def promotion_checks():
    # All p-values change only by the movement of the selected old coordinate.
    # Rejection and actual membership are determined by independent subset tests.
    cases=0
    for weights in [(3,4,1,1),(4,4,1,2),(6,5,2,1)]:
        W=sum(weights[2:])
        old=(0,1)
        masks=[{k for k in range(4) if mask>>k&1} for mask in range(1,16)]
        mass=lambda S:sum(weights[i] for i in S)
        S0=[S for S in masks if max(S)<2]
        for p in product(range(1,sum(weights)+2),repeat=4):
            def success(S):
                return max(p[i] for i in S)<=mass(S)
            if any(success(S) for S in S0):
                continue
            for D in masks:
                S=D.intersection(old)
                if not S or not success(D):
                    continue
                q=mass(S)
                l=max(S,key=lambda i:p[i])
                delta=p[l]-q
                check(0<delta<=sum(weights[j] for j in (2,3) if p[j]<=q+W))
                check(all(p[i]<=q+W for i in S|D))
                for U in S0:
                    if U<=S-{l}:
                        check(not success(U))
                    if not U&S:
                        check(max(p[i] for i in U)>q+mass(U))
                cases+=1
    print("152 mixed successes with no prior rejection",cases)


if __name__=="__main__":
    signed_checks()
    integral_checks()
    promotion_checks()
