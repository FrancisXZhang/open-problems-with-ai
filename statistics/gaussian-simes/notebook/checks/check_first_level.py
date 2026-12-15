"""Bounds for a single row, any number of Gaussian tests and any weights.

Python 3.10+ and python-flint 0.9.0. Each row is (c, alpha cap, a0, U, B).
"""
from flint import arb as A, ctx
if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec=128
one=A(1)
root=A(2).sqrt()
normal=1/(2*A.pi()).sqrt()
mu=17*one/50
rows=[
    (".30",".0000003","5.1234","7.7","8.24"),
    (".35",".0004","3.54","5.1","5.73"),
    (".40",".006","2.7477","3.9","4.52"),
    (".45",".025","2.2414","3.1","3.78"),
    (".48",".05","1.9599","2.7","3.42"),
    (".50",".065","1.8452","2.5","3.25"),
    (".55",".12","1.5547","2.1","2.87"),
    (".60",".19","1.3105","1.8","2.58"),
    (".65",".26","1.1263","1.6","2.34"),
    (".70",".35","0.9345","1.3","2.15"),
    (".75",".40","0.8416","1.2","1.94"),
    (".80",".50","0.6744","1","1.80"),
    (".85",".58","0.5533","0.9","1.64"),
    (".90",".68","0.4124","0.7","1.51"),
    (".95",".77","0.2923","0.6","1.31"),
    (".975",".83","0.2147","0.5","1.17"),
    (".99",".85","0.1891","0.5","0.94"),
]


def tail(y):
    return (y/root).erfc()/2


def phi(y):
    return normal*(-y*y/2).exp()


def hazard(y):
    return phi(y)/tail(y)


def tall(a,lo,B,eta,K,n):
    J=A(0)
    base=tail(a)
    delta=(B-lo)/n
    for i in range(n):
        u=lo+delta*i
        lower=tail(eta*(u+delta))-tail(u)/base
        if lower>0:
            assert lower<one/2
            z=root*(1-2*lower).erfinv()
            J+=phi(z)
    return J*delta*K/(2*normal)


def short(a,c,B,eta,sigma,K,n,k):
    ha,hb=hazard(a),hazard(B)
    total=A(0)
    step=4*one/(5*n)
    assert ha>4*one/5
    shifts=[(mu*i/k, hb+(one+i)/k, (1-c)*(i+1)/k) for i in range(k)]
    for i in range(n):
        u=i*step
        v=u+step
        density=phi((v/sigma).max(eta*B-u/sigma))/sigma
        f=mu.min(u*mu/(1-c)).min(1-(-ha*u+u*u/2).exp())
        for m,h,x in shifts:
            if m>f:
                break
            y=(v+x)/c
            f=f.min(m+(-y*(h+y/2)).exp())
        total+=density*f
    return step*total/(1+mu/K)


def check(row,n,k):
    c,alpha,a,u,B=map(A,row)
    assert 2*tail(a)>alpha
    sigma=(1-c*c).sqrt()
    v=c/sigma
    eta=(1-c)/sigma
    k0=hazard(a)*sigma
    K=2*normal*v*k0/hazard(k0)
    E=phi(a)/(2*c*a*v)*(-c*a*a/(1-c)).exp()
    assert a<u and u<B
    assert u*u*(1-eta*eta)>a*hazard(a)
    assert a*a/(eta*eta)>(eta*B)**2+1
    J=short(a,c,B,eta,sigma,K,n,k)
    T=tall(a,u,B,eta,K,4*n)
    # A relative slack of 0.5 percent is enough.
    assert J>201*E/200 and T>201*E/200,(row,J/E,T/E)
    def pct(d):
        return int((d/E*1000).lower().floor().unique_fmpz())
    print(*row,"ratios in thousandths",pct(J),pct(T),flush=True)


if __name__=="__main__":
    for row in rows:
        n,k=(640,600) if row[0]==".48" else (160,160)
        check(row,n,k)
