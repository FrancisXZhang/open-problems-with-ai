"""Independent integer/rational verification of the 0.48 / 5% row.

Standard library only. Run with assertions enabled. See Note 1068.
"""
from fractions import Fraction as F
from functools import lru_cache
from bisect import bisect_right

if not __debug__:
    raise RuntimeError("Enable assertions.")

S=10**26
N=2**24
phi0=F(39894228040143267,10**17)
Phi0=phi0+F(1,10**17)
a=F(19599,10000)
B=F(342,100)
U=F(27,10)
c=F(12,25)
mu=F(17,50)
K=F(37,100)
E=F(1639,10**6)
slo,shi=F(87726,100000),F(87727,100000)
eta_upper=F(59275,100000)
ha,HB=F(23377,10000),F(36761,10000)


def ceildiv(i,j):
    return -((-i)//j)


def arctan_pair(n):
    # Alternating Taylor sums ending in a negative and a positive term.
    lo=sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(18))
    return lo,lo+F(1,37*n**37)


def exp_lower_int(p,q):
    # S times a lower bound on exp(-p/q).
    assert 0<=p<N*q
    x=S-ceildiv(S*p,q*N)
    for _ in range(24):
        x=x*x//S
    return x


def e_lo(x):
    return F(exp_lower_int(x.numerator,x.denominator),S)


def e_hi(x):
    assert x>=0
    y=ceildiv(S*N*x.denominator,N*x.denominator+x.numerator)
    for _ in range(24):
        y=ceildiv(y*y,S)
    return F(y,S)


def density(x):
    return phi0*e_lo(x*x/2),Phi0*e_hi(x*x/2)


@lru_cache(None)
def tail(x):
    # Integrate the Taylor bounds of degrees 64 and 65 in t^2/2.
    assert 0<=x<=5
    p,q=x.numerator,x.denominator
    t,T=S*p//q,ceildiv(S*p,q)
    lo=hi=0
    for n in range(66):
        if n%2==0:
            lo+=t//(2*n+1)
            hi+=ceildiv(T,2*n+1)
        else:
            lo-=ceildiv(T,2*n+1)
            if n<65:
                hi-=t//(2*n+1)
        den=2*q*q*(n+1)
        t,T=t*p*p//den,ceildiv(T*p*p,den)
    assert 0<=lo<=hi
    return F(1,2)-Phi0*hi/S,F(1,2)-phi0*lo/S


def hazard(x):
    q,Q=tail(x)
    p,P=density(x)
    assert q>0
    return p/Q,P/q


def constants():
    p,P=arctan_pair(5)
    q,Q=arctan_pair(239)
    assert 2*(16*P-4*q)*phi0**2<1<2*(16*p-4*Q)*Phi0**2
    assert slo**2<1-c*c<shi**2
    assert (1-c)/(1+c)<eta_upper**2
    assert 2*tail(a)[0]>F(1,20)
    assert ha<hazard(a)[0] and hazard(B)[1]<HB
    assert ha>F(4,5)
    assert a<U<B
    assert U**2*(1-eta_upper**2)>a*hazard(a)[1]
    assert a*a/eta_upper**2>(eta_upper*B)**2+1
    k=F(205,100)
    assert slo*ha>k
    assert 2*phi0*c/shi*k/hazard(k)[1]>K
    assert density(a)[1]*shi/(2*c*c*a)*e_hi(c*a*a/(1-c))<E
    print("Rational constants verified. K > 0.370 and E < 0.001639.")


def large_median():
    # I(l) >= l lambda(z) whenever l <= the normal tail at z.
    mesh=256
    grid=[F(j,mesh) for j in range(5*mesh+1)]
    neg=[-tail(x)[0] for x in grid]
    assert neg==sorted(neg)
    ratios=[hazard(x)[0] for x in grid]
    n=1800
    step=(B-U)/n
    base=tail(a)[0]
    total=0
    for i in range(n):
        u=U+step*i
        l=tail(eta_upper*(u+step))[0]-tail(u)[1]/base
        if l>0:
            idx=bisect_right(neg,-l)-1
            assert idx>=0 and l<=tail(grid[idx])[0]
            total+=(l*ratios[idx]*S)//1
    return F(total,S)*step*K/(2*Phi0)


def small_median():
    # u_i=i/1000, q_j=j/800. Use another integer scale for grid endpoints.
    D=10**8
    assert D%1000==0 and D%800==0
    assert (D*mu/800).denominator==1 and (D*HB).denominator==1
    mq=int(D*mu/800)
    h=int(D*HB)
    total=0
    for i in range(800):
        u=F(i,1000)
        v=F(i+1,1000)
        peak=max(v/slo,eta_upper*B-u/shi)
        rho=density(peak)[0]/shi
        cut=min(mu,u*mu/(1-c),1-e_hi(ha*u-u*u/2))
        best=(cut*S)//1
        for j in range(800):
            m=S*mq*j//D
            if m>=best:
                break
            step=D*(j+1)//800
            y=ceildiv(25*(i+1)*(D//1000)+13*step,12)
            # y/D rounds ((i+1)/1000+(1-c)(j+1)/800)/c upward.
            num=y*(2*(h+step)+y)
            val=m+exp_lower_int(num,2*D*D)
            best=min(best,val)
        assert best>=0
        total+=(best*rho)//1
    return F(total,1000*S)/(1+mu/K)


if __name__=="__main__":
    constants()
    high=large_median()
    low=small_median()
    for name,bound in [("J",low),("T",high)]:
        units=bound*10**9//1
        assert F(units,10**9)>F(201,200)*E
        print(name,"lower bound",units,"/ 1000000000")
    print("Both bounds exceed (201/200) times the upper bound on E.")
