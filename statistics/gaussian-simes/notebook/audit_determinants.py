"""Exact finite audits of the determinant identities in 86/88 and the differences in 90."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, factorial
from sympy import Matrix,diag,eye,zeros,symbols,simplify,expand

def subsets(n):
    for k in range(n+1):
        yield from combinations(range(n),k)

def dpp():
    # Kernels need not commute.
    K=Matrix([[9,-1,1,2],[-1,11,0,1],[1,0,8,-2],[2,1,-2,10]])/20
    v=Matrix([1,1,-1,2])/8
    sets=list(subsets(4))
    def probs(B):
        assert B.is_positive_definite and (eye(4)-B).is_positive_definite
        generating=expand((eye(4)+B*(diag(*symbols('y0:4'))-eye(4))).det(method='berkowitz'))
        probs=[]
        for A in sets:
            T=eye(4)
            for j in range(4):
                T[:,j]=B[:,j] if j in A else (eye(4)-B)[:,j]
            probs.append(T.det())
        y=symbols('y0:4')
        from math import prod
        assert all(p>=0 for p in probs) and sum(probs)==1
        assert expand(generating-sum(p*prod(y[i] for i in A) for p,A in zip(probs,sets)))==0
        return probs
    p,q=probs(K),probs(K+v*v.T)
    masks=[sum(1<<i for i,B in enumerate(sets) if set(A)<=set(B)) for A in sets]
    ups={0}
    for mask in masks:ups.update({u|mask for u in ups})
    assert len(ups)==168
    for u in ups:assert sum(q[i]-p[i] for i in range(16) if u>>i&1)>=0
    print("4-D determinant polynomial laws checked. Increasing events:",len(ups))
    S=diag(2,3,1,4)*K*diag(2,3,1,4)
    r=diag(2,3,1,4)*v
    for subset in sets:
        if not subset: continue
        A=S.extract(subset,subset)
        w=r.extract(subset,[0])
        assert (A+w*w.T).det()-A.det()==(w.T*A.adjugate()*w)[0]
    print("Rank-one principal-minor differences checked:",len(sets)-1)

def three():
    r,s,c,a,b=symbols('r s c a b')
    R=Matrix([[1,r,s],[r,1,c],[s,c,1]])
    S=R[1:,1:]-Matrix([r,s])*Matrix([[r,s]])
    T=diag(a,b)
    delta=R.det()
    p=r*r+s*s-2*c*r*s
    assert expand((eye(2)+R[1:,1:]*T).det()-(eye(2)+S*T).det()-r*r*a-s*s*b-p*a*b)==0
    lam=(1-s*s)/delta
    assert simplify(p-s*s/lam-(r-c*s)**2/(1-s*s))==0
    u,v=S.inv()*Matrix([r,s])
    assert simplify(delta*(r*u+s*v)-p)==0
    assert simplify(delta*u*u/lam-(r-c*s)**2/(1-s*s))==0
    assert simplify((R.inv()[0,1:]*R[1:,1:]*R.inv()[1:,0])[0]-R.inv()[0,0]*(R.inv()[0,0]-1))==0
    print("Symbolic 3-D determinant and inverse identities: OK")

def grid(n):
    # n partners, one forced test. Each grid step is a mass t.
    count=0
    subs=list(subsets(n))
    for data in product(range(1,n+3),repeat=n):
        bins=[sorted(data[j] for j in S) for S in subs]
        q=[max([1]+[j for j,val in enumerate(values,2) if val<=j]) for values in bins]
        m=[sum(1<<i for i in S) for S in subs]
        for i in range(n):
            for idx,S in enumerate(subs):
                if i not in S and data[i]>len(S)+2:
                    assert q[idx]==q[m.index(m[idx]|(1<<i))]
        for pivot in range(1,n+3):
            u=Q(pivot)
            values=[0]*(1<<n)
            for mask,r in zip(m,q):values[mask]=min(1,u)-min(1,u/r)
            orig=values[-1]
            for j in range(n):
                for mask in range(1<<n):
                    if (mask>>j)&1:values[mask]-=values[mask^(1<<j)]
            assert sum(values)==orig
            for S,mask in zip(subs,m):
                if not S:continue
                if pivot>len(S)+1 or any(data[j]>len(S)+1 for j in S):assert values[mask]==0
                assert abs(values[mask])<=2**(len(S)-1)
            count+=1
    return count

def constants():
    for m in range(3,10):
        for k in range(2,m):
            assert sum(sum((j+1)**2 for j in T) for T in combinations(range(m-1),k))==comb(m-2,k-1)*sum(i*i for i in range(1,m))
    c=lambda k:2**(k-1)*Q(5,4)**k*Q((k+1)**k,factorial(k-1))*Q(7*k,4)*Q(9*k,8)
    assert c(2)<222 and all(c(k+1)<23*c(k) for k in range(2,9))
    assert Q(222,400-23)<Q(3,5)
    assert (1-2*Q(7,10)/9)*Q(9,10)*Q(63,64)>Q(7,10)
    assert Q(9,8)**2/Q(7,8)<Q(5,4)**2
    assert (Q(1,18)+(1+Q(9,4)/9)/Q(7,8))/Q(7,8)<Q(7,4)
    assert Q(631,1000)**5>Q(1,10)
    assert Q(109,100)**5*Q(9,10)**4>1
    assert Q(449,1000)*Q(78,100)-Q(24,100)*Q(137,100)==Q(2142,100000)
    print("Subset square sums and rational constants: OK. First prefactor:",c(2))

if __name__=="__main__":
    dpp()
    three()
    constants()
    print("Finite-difference grid cases:",sum(grid(n) for n in range(1,5)))
