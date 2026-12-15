"""Independent ball enclosures for the transition in Notes 1041 and 1043."""
from flint import acb, arb as A, ctx
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
ctx.prec=192


def via_integral(a):
    err=A(0,(1/A(10**40)).upper())
    assert 2*10**40<factorial(37)

    def f(y,analytic):
        if analytic and not abs(y)<96:
            return acb("nan")
        s=(-y).exp()
        if abs(y)<1:
            p=acb(0)
            for k in range(36,0,-1):
                p=k/A(factorial(k+1))-y*p
            num=y*p+acb(err,err)
        else:
            num=(1-s)/y-s
        return s*num/(y+2*a)

    end=A(72)
    tol=1/A(10**24)
    ans=acb.integral(f,0,end,abs_tol=tol,rel_tol=tol,eval_limit=100000)
    assert ans.imag.contains(0)
    return 4*(A(2).log()+ans.real+A(0,(-end).exp().upper()))


def via_series(a):
    def e1(z):
        assert 0<z<=4
        # E_1(z) plus the elementary factor exp(z).
        total=-A.const_euler()-z.log()
        term=A(1)
        for k in range(1,121):
            term*=-z/k
            total-=term/k
        tail=abs(term*z/121**2).upper()
        return z.exp()*(total+A(0,tail))

    u=2*a
    v=e1(2*u)
    return 4*(A(2).log()+(A(2).log()-e1(u)+v)/u-v)


def check(a,scale=10**16):
    first=via_integral(a)
    second=via_series(a)
    assert second.overlaps(first)
    both=first.union(second)
    k=int((both*scale).floor().unique_fmpz())
    assert k<both*scale<k+1
    return k,both


def critical_ratio(a):
    return 999*via_series(a)/1000-A(1997)/500


if __name__=="__main__":
    print("Arb precision",ctx.prec)
    for d in [10**8,20000,10000,1000,10,1]:
        k,x=check(1/A(d))
        print(f"K(1/{d}) times 10^16 between {k} and {k+1}")
    # theta=xi=1/2000, H0=1, c0=1/10000.
    scale=10**16
    lo,hi=scale//20000,scale//10000
    assert critical_ratio(A(lo)/scale)>0>critical_ratio(A(hi)/scale)
    while lo+1<hi:
        mid=(lo+hi)//2
        val=critical_ratio(A(mid)/scale)
        if val>0:
            lo=mid
        else:
            assert val<0
            hi=mid
    for m in [lo,hi]:
        k,x=check(A(m)/scale,10**18)
        gap=999*x/1000-A(1997)/500
        assert gap>0 if m==lo else gap<0
    print(f"Transition A times 10^16 between {lo} and {hi}")
    print("Row sum choice: copies on the correlated pair.")
    print("Degree choice: copies on independent outside variables.")
    print("These computations test the kernel. Optimality requires the proof.")
