"""Exact finite checks for notes 06 and 07. Standard library only.
The interval is for the leading coefficient only, not a finite-m size bound.
"""
from math import factorial
from fractions import Fraction as F
from itertools import combinations

def verify(q,*a):
    if not q:
        raise AssertionError(a)

def graph_checks():
    count=0
    for n in range(1,7):
        edge=[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
        for k in range(n+1):
            # Relabel singleton vertices 0,...,k-1. The base (retained)
            # edges between repeated indices are not differentiated.
            single=(1<<k)-1
            masks=[e for e in edge if e&single]
            for a in range(1<<len(masks)):
                active=0
                connected=[1<<i for i in range(n)]
                forest=0
                bits=a
                while bits:
                    b=bits&-bits
                    e=masks[b.bit_length()-1]
                    active|=e
                    i=(e&-e).bit_length()-1
                    j=e.bit_length()-1
                    if connected[i]!=connected[j]:
                        forest+=1
                        part=connected[i]|connected[j]
                        for t in range(n):
                            if (1<<t)&part:
                                connected[t]=part
                    bits-=b
                coef=sum((-1)**s.bit_count() for s in range(1<<k) if not s&active)
                verify(coef==int((single&active)==single),n,k,a)
                verify(not coef or 2*forest>=k,'forest',a,k)
                count+=1
    print('PASS 06.4  centered-indicator graph terms:',count)

def constants():
    u,v=F(1,20),F(1,10000)
    e=v/8
    b=e/12
    verify(7*v<u/2,'06.10')
    verify(4*v+e<u/2,'06.15')
    verify(v/2>e and u/8>v/2,'06.13')
    verify(5*b<e,'06.16')
    print('PASS 06    exponent comparisons')

def hermite():
    # Check the OU identity -(d^2/dx^2-x*d/dx) He_n = n He_n.
    prev,now=[],[1]
    for n in range(40):
        for j in range(n+1):
            c=now[j]
            val=j*c-((j+2)*(j+1)*now[j+2] if j+2<=n else 0)
            verify(val==n*c,'OU',n,j)
        nxt=[0]+now
        for j,c in enumerate(prev):
            nxt[j]-=n*c
        now,prev=nxt,now
    print('PASS 06    OU eigenvalues for degrees 0..39')

def log_interval(k,d=32):
    # log(k)=j log(2)+log(k/2^j). The series for log(z) has ratio <=1/9.
    def local(z):
        t=(z-1)/(z+1)
        verify(0<=t<=F(1,3),'atanh argument')
        lo=2*sum(t**(2*l+1)/(2*l+1) for l in range(d))
        return lo,lo+2*t**(2*d+1)/((2*d+1)*(1-t*t))
    j=k.bit_length()-1
    a,b=local(F(k,1<<j))
    l,r=local(F(2))
    return a+j*l,b+j*r

def enclose_coefficient():
    # At alpha=1/20, every derivative contribution with k>=2 is positive.
    q=F(1,20)
    K=40
    loE=sum((-q)**j/factorial(j) for j in range(22))
    hiE=loE+q**22/factorial(22)
    lower,upper=F(0),F(0)
    for k in range(2,K+1):
        l,r=log_interval(k)
        score=(1-q)*k/q-1/q-1/(1-q)
        verify(0<score<=20*k,'derivative',k)
        base=(1-q)*(q*k)**(k-1)/factorial(k-1)*score
        lower+=loE**k*base*l
        upper+=hiE**k*base*r
    # pi_{k+1}/pi_k<=q exp(1-q)<3/20, pi_1<1, log k<=k.
    # After the cutoff each majorant term 20*k^2*(3/20)^(k-1)
    # has successive ratio bounded by the ratio at k=K+1.
    ratio=F(3,20)*F(K+2,K+1)**2
    upper+=20*(K+1)**2*F(3,20)**K/(1-ratio)
    lower*=q*q/2
    upper*=q*q/2
    scale=10**18
    low=lower*scale//1
    high=-((-upper*scale)//1)
    verify(low>0 and high-low<=2,'interval too wide',low,high)
    print(f"PASS 07    at alpha=1/20: {low}/10^18 < alpha^2*g_prime(alpha)/2 < {high}/10^18")

if __name__=='__main__':
    constants()
    hermite()
    graph_checks()
    enclose_coefficient()
