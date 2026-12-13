"""Exact rational checks for notes 35 and 36. Python standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
def require(condition):
    if not condition:raise ArithmeticError("Failed check")

def exp_lower(x):
    require(x>=0)
    ans=term=Q(1)
    for k in range(1,51):
        term*=x/k
        ans+=term
    return ans
def dominates(label,k,c,power=0):
    # e^(k*a^2)>c*a^power by a finite Taylor lower bound at a=100,
    # followed by monotonicity of e^(k*a^2)/a^power.
    x=Q(k)*10000
    require(x>0 and 2*x>=power)
    require(exp_lower(x)>c*100**power)
    print(label, "exponent margin", k, "power",power)
def check_constants():
    gamma=Q('.0055')
    b2=1+2*gamma
    require(b2<Q('1.006')**2)
    dominates("m^(-100) implies mass condition",100*gamma-Q('.5'),3,1)
    require(Q('1.006')+Q(2,100)==Q('1.026'))
    dominates("minimum sine",Q('.019')-3*gamma,200*Q('1.026')**2,2)
    dominates("local deficit",1/Q('1.01')-Q('.5')-3*gamma-Q('.472'),6,1)
    require(Q(11,4)**3<32 and 400*32<10**5)
    c2=b2*Q('.86')/Q('1.14')
    require(Q('.25')<c2<1)
    dominates("symmetric tail",Q('.383')-c2/2,3,1)
    require(Q('.472')-Q('.383')-Q('.05')==Q('.039'))
    require(Q('.05')-Q('.019')==Q('.031'))
    dominates("conditional error I",Q('.039')-Q('.029'),3*(10**5+1))
    dominates("conditional error II",Q('.05')-Q('.029'),12,1)
    dominates("conditional error III",Q('.031')-Q('.029'),72,1)
    dominates("increase under conditioning",Q('.029')-gamma-Q('.019'),12)
    require(b2+Q(2,10000)<Q('1.01')**2)
    require(Q('.14')*(1+Q('1.01'))<1)
    require(2*gamma+1==Q('1.011') and 128*9==1152)
    require(Q(3,2)/(1+2*Q('.14'))==Q('1.171875'))
    dominates("triple vs pair",Q('1.171875')-5*gamma-b2-2*Q('.04'),16*1152)
    dominates("small correlation covariance",Q('.04')-gamma,2)
    dominates("small correlation triple rate",Q('.04'),298)
    require(Q(3,2)/(1+Q(2,298))==Q('1.49'))
    require(2*100*16**2*8<10**6 and Q('1.49')*Q(3,4)==Q('1.1175'))
    dominates("Taylor remainder vs pair",Q('1.1175')-9*gamma-b2,10**6*1152)
def check_chains(n):
    # Each vector of ranks beginning at 0 with no gaps describes a strict chain.
    cnt=0;terms=0
    for a in product(range(n),repeat=n):
        if len(set(a))!=max(a)+1:continue
        cnt+=1
        choices=[[j for j in range(n) if a[i]<=a[j]] for i in range(n)]
        for assigned in product(*choices):
            # Formal order of threshold arguments, for all positive weights.
            require(all(a[i]<=a[j] for i,j in enumerate(assigned)))
            terms+=1
    print("chain length bound",n,"chains",cnt,"assignments",terms)
def check_outcomes():
    count=0
    for w in [(1,1,1,1),(1,1,2,3)]:
        n=len(w)
        def inds(s):return [i for i in range(n) if s>>i&1]
        weight=[sum(w[i] for i in inds(s)) for s in range(1<<n)]
        for p in product(range(1,sum(w)+2),repeat=n):
            success=[s for s in range(1,1<<n) if max(p[i] for i in inds(s))<=weight[s]]
            A=[0]*(1<<n)
            for s in success:
                for t in range(1<<n):
                    if s&t==s:A[t]=1
            coef={}
            for s in success:
                coef[s]=1-sum(coef[t] for t in coef if s&t==t)
            B=sum((-1)**(n-s.bit_count())*A[s] for s in range(1<<n))
            require(coef.get((1<<n)-1,0)==B)
            require(sum(coef.values())==A[-1])
            R=Q(0)
            for i in range(n):
                m=max(weight[s] for s in range(1<<n) if (s>>i)&1 and
                      all(j==i or p[j]<=weight[s] for j in inds(s)))
                if p[i]<=m:R+=Q(w[i],m)
            require(R==A[-1])
            single=[A[1<<i] for i in range(n)]
            H=A[-1]-sum(single)-sum(A[(1<<i)|(1<<j)]-single[i]-single[j]
                                  for i in range(n) for j in range(i))
            if sum(t<=sum(w) for t in p)<3:require(H==0)
            count+=1
    print("Möbius, forced coordinates, pair correction:",count,"cases")
if __name__=='__main__':
    check_constants()
    for n in range(2,6):check_chains(n)
    check_outcomes()
