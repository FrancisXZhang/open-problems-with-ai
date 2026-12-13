"""Exact finite checks of notes 205--210, requiring SymPy.
No finite test certifies the Gaussian limits or the conjecture.
"""
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb
import sympy as sp

def check(ok, what):
    if not ok:
        raise ArithmeticError(what)

def margin(label,v):
    check(v>0,label)
    print(label, str(v), "approx", round(float(v),9))

def algebra():
    g=Q(367,1000)
    check(1-2*g-2*g*g<0,"strictly beyond gamma star")
    margin("207 separation",1-Q(5,2)*g)
    margin("207 quantiles",Q(6,5)**2-1-g)
    check(Q(38,100)*(1+Q(6,5)**2)<1,"208 density derivative")
    exps=[]
    for k in range(3,12):
        t=Q(25,k+24)-Q(1,1000)
        power=k*t-2-g*(k-t)
        check(power>0,"208 subset exponent")
        exps.append((power,k))
    print("weak minimum order",min(exps)[1])
    margin("208 subset",min(exps)[0])
    margin("208 positive limit tail",Q(12*25,36)-12*g-2-2*g)
    margin("208 zero limit tail",12-12*g-6-2*g)
    margin("208 Taylor tail",12*Q(99,100)-16*g-2-2*g)
    margin("209 small triples",3/(1+2*Q(1,2500))-g-(1+g)*Q(25,13))
    margin("209 c>=2",Q(2,5)-g)
    r,G=sp.symbols('r G')
    theta=1/(1+2*r)
    c=3*theta
    d=2/(1+r)
    h=c-d
    lam=(1-r)/(1+r)
    p=(1-G)/lam-1
    lower=(1-G)/(1+2*r)-G
    single=h+(theta-d+1)*p-2*(1-theta)*G
    check(sp.factor(h-lam/(1+2*r))==0,'h')
    check(sp.factor(theta-d+1-2*r**2/((1+2*r)*(1+r)))==0,'coefficient')
    check(sp.factor(single-lower-2*(G-r)*(1-2*r)/((1-r)*(1+2*r)))==0,'209 singleton')
    check(sp.factor(h*(1+p)-G-lower)==0,"209 heavy")
    check(sp.factor((1+G)*h.subs(r,G)-G-lower.subs(r,G))==0,"209 diffuse")
    check(sp.factor(lower.subs(r,G)-(1-2*G-2*G**2)/(1+2*G))==0,"root")
    check(sp.factor(sp.diff(h,r)*(1+r)**2*(1+2*r)**2-(2*r*r-4*r-4))==0,"monotone")
    for power in (Q(1,3),Q(9,25),Q(366,1000)):
        margin("209 last gap at "+str(power),(1-2*power-2*power*power)/(1+2*power))
    print("three exact algebraic comparisons OK")

def integer_grids():
    # Units are chosen so that a singleton has threshold w_i and alpha=W/M<1.
    # Every coordinate cell is (p-1,p], so s in 1..M tests all threshold patterns.
    for w in [(1,1,1,1,1),(1,2,3,4),(1,1,2,4),(2,3,5)]:
        n=len(w)
        W=sum(w)
        M=W+1
        full=2**n-1
        subsets=[tuple(i for i in range(n) if s>>i&1) for s in range(full+1)]
        wt=[sum(w[i] for i in S) for S in subsets]
        alltrip=list(permutations(range(n),3))
        union_count=[0]*(full+1)
        positive=heavy=diffuse=nonzero=0
        # Only the full-set Möbius coefficient is needed for the support check.
        jj=w.index(min(w))
        tight=[(wt[s]-w[jj],wt[s],subsets[s]) for s in range(full+1) if s>>jj&1]
        for p in product(range(1,M+1),repeat=n):
            success=[int(bool(s) and all(p[i]<=wt[s] for i in S))
                     for s,S in enumerate(subsets)]
            A=success.copy()
            for i in range(n):
                for s in range(full+1):
                    if s>>i&1:
                        A[s]=max(A[s],A[s^(1<<i)])
            for s in range(full+1):
                union_count[s]+=A[s]
            mob=sum((-1)**(n-len(S))*A[s] for s,S in enumerate(subsets))
            if mob:
                nonzero+=1
                check(max(p)<=W,"208 support")
                check(any(lo<p[i]<=hi for lo,hi,S in tight for i in S),
                      "208 narrow interval")
            N=sum(p[i]<=w[i] for i in range(n))
            J=sum(w[i]<p[i]<=w[i]+w[j] and w[j]<p[j]<=w[i]+w[j]
                  for i in range(n) for j in range(i+1,n))
            H=A[full]-N+comb(N,2)-J
            if H<=0:
                continue
            positive+=1
            if N>=3:
                check(H<=comb(N,3),"singleton triples")
                continue
            check(N==0 and not J and H==1,"209 other event")
            s=max((s for s in range(full+1) if success[s]),key=lambda s:wt[s])
            S=subsets[s]
            check(len(S)>=3,'need 3')
            if 4*max(w[i] for i in S)<wt[s]:
                diffuse+=1
                score=sum(w[i]*w[j]*w[k] for i,j,k in permutations(S,3))
                check(8*score>=3*wt[s]**3,"209 diffuse charge")
            else:
                heavy+=1
                i=max(S,key=lambda t:w[t])
                actual=sum(w[k] for l,j,k in alltrip if i==l and j in S and k in S)
                check(actual>=max(p[i]-w[i],min(w)),"209 narrow gap")
                pay=sum(Q(w[k],max(p[i]-w[i],min(w))) for i,j,k in alltrip
                        if w[i]>=max(w[j],w[k]) and w[i]<p[i]<=4*w[i]
                        and max(p[j],p[k])<=4*w[i])
                check(pay>=1,"209 sum of ordered triples")
        for s in range(full+1):
            check(union_count[s]==wt[s]*M**(n-1),"independent weighted rejection")
        print("weights",w,"cells",M**n,"nonzero full coefficients",nonzero,
              "positive H",positive,"heavy",heavy,"diffuse",diffuse)
    # Deterministic location containment, homogeneous system in (x,X,L).
    score=0
    for X in range(1,81):
        for x in range(1,X):
            for z in range((x+1)//2,x+1):
                L=z*(X-x)
                check(x*x<=2*L or X*X-x*x<=6*L,"205 common endpoint")
                score+=1
    print("205 triples (x,X,z)",score)

if __name__=="__main__":
    algebra()
    integer_grids()
