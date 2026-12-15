"""Checks of the transforms, moment bounds and constants in Notes 1035-1037."""
from fractions import Fraction as Q
from math import comb
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
ctx.prec=160


def moments():
    checked=0
    for n in range(33):
        for span in (2,4,9,18):
            d=n+span
            c=Q(span,d)
            t=Q(1,d)
            for j in range(1,span):
                # x=j/d, each of n independent exterior masses is 1/d.
                # Direct counts of the maximal set by its cardinality.
                x=j*t
                counts=[]
                for k in range(n+1):
                    pre=comb(n,k)*(j+k)**k*(d-j-k)**(n-k)*(span-j)
                    val,rem=divmod(pre,d-j-k)
                    assert not rem
                    counts.append(val)
                assert sum(counts)==d**n
                b1=Q(sum(a*(j+k) for k,a in enumerate(counts)),d**(n+1))
                b2=Q(sum(a*(j+k)**2 for k,a in enumerate(counts)),d**(n+2))
                # Expand the forced mass recurrence on the remaining paths.
                m1=m2=Q(0)
                for k in range(n,-1,-1):
                    q=(j+k)*t
                    m1=q+(n-k)*t*m1
                    m2=q*m1+(n-k)*t*m2
                assert m1==b1 and m2==b2
                assert x*(1/c-t/c**3)<=m1<=x/c+t/c**2
                assert m2<=x*x/c**2+3*t*x/c**3+3*t*t/c**4
                loss=c*c*m2/x**2-2*c*m1/x+1
                assert 0<=loss<=3*t/(x*c)+3*(t/(x*c))**2+2*t/c**2
                checked+=1
    print("Exact first and second moment cases",checked)


def transform(i,p,q,a,N=220):
    # nu puts p/100 on 1 and q/100 on 2, evaluated at x=H(log(a)).
    c=100-p-2*q
    assert c>0
    z=A(a).log()
    x=z-A(p)*(a-1)/(100*a)-A(q)*(a*a-1)/(100*a*a)
    assert x>0
    known=A(c)*a*a/((100*a*a-p*a-2*q)*a**i)
    base=(-(A(p+q)/100+x)).exp()
    v=[A(1)]
    w=[A(1)]
    for k in range(1,N+1):
        v.append(v[-1]*p/(100*k))
        w.append(w[-1]*q/(100*k))
    powers=[base**u for u in range(i+2*N+1)]
    total=A(0)
    for k in range(N+1):
        for l in range(N+1-k):
            u=i+k+2*l
            total+=powers[u]*v[k]*w[l]*u**(k+l)
    total*=A(c)/100
    ratio=A(p+q)/(100*x+p+q)
    assert ratio<1
    tail=A(c)/100*ratio**(N+1)/(1-ratio)
    assert tail<1/A(10**18)
    assert (total+A(0,tail.upper())).overlaps(known)
    assert abs(total-known)<1/A(10**18)
    return Q(c*a*a,(100*a*a-p*a-2*q)*a**i)


if __name__ == "__main__":
    assert Q(99,100)**2/3-Q(1,4)>Q(1,16)
    assert Q(2,3)*Q(99,100)-64*Q(1,100)>0
    assert A(2).log()>A(2)/3
    print("Variance and coefficient bounds passed.")
    moments()
    print("Arb precision",ctx.prec)
    for p,q in [(5,2),(30,25),(75,10),(97,1)]:
        for a in (2,3):
            for i in (1,5):
                val=transform(i,p,q,a)
                print(f"p={p}, q={q}, a={a}, i={i}: L={val}")
    print("All 16 transform sums matched with tail bounds below 10^-18.")
    print("Uniformity and optimality require the analytic proofs.")
