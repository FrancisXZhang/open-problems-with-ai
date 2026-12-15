"""Second implementation of the two-direction estimates in Notes 1051 and 1058.

No precomputed normal CDFs, no fixed-point discretization of the means,
and no imports from the other scripts. Use Python 3.10+, python-flint 0.9.0.
"""
from fractions import Fraction as Q
from functools import lru_cache
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec = 104
one = A(1)
b = A(223)/100
levels = (b,A(206)/100,A(195)/100)
rt = A(2).sqrt()
scale = 800


def real(x):
    return A(x.numerator)/x.denominator


def tail(x):
    return (x/rt).erfc()/2


def hazard(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()/tail(x)


def unit(x):
    return (1-x*x).sqrt()


def primitive(x,k):
    if x*k<=1:
        return (k-1)*real(x)
    return 1+(k*real(x)).log()-real(x)


def losses():
    # Integrate min(k,1/p)-1 exactly, upper bound the exponential separately.
    n = 132
    terms = []
    for k,d in enumerate(levels,2):
        h=hazard(d)
        for i in range(1,n+1):
            p=Q(i,n)
            m=d*((h*h-2*real(p).log()).sqrt()-h)
            w=primitive(p,k)-primitive(Q(i-1,n),k)
            terms.append((d*d+m,k*w/2))
    result=[]
    for j in range(17*scale//20):
        r,R=A(j)/scale,A(j+1)/scale
        u=-r/(1-r)
        x=R/unit(R)*sum(w*(c*u).exp() for c,w in terms)
        assert x<32*one/100
        if j>=scale//2:
            assert x<one/40
        result.append(x.upper())
    assert 7*(-9*one/2/(1-(17*one/20)**2)).exp()<one/10**6
    print("Loss integrals on 680 intervals and analytic tail passed.",flush=True)
    return result+[(one/10**6).upper()]*(scale//5)


@lru_cache(None)
def penalty(s,S):
    return max(loss[int(s*scale):int(S*scale)+1])


def folded(m,d,t,T):
    # m bounds the magnitude of the mean from above.
    v=d-m
    if v>=0:
        return (tail(v/T)+tail((d+m)/T)).min(one)
    if not t>0:
        return one
    return (tail(v/t)+tail((d+m)/T)).min(one)


def cover(limits,rows,make):
    count=0
    stack=[(limits,0)]
    while stack:
        box,depth=stack.pop()
        model=make(*box)
        if model is not None:
            t,T,m1,m2,f,g,cost=model
            total=A(0)
            target=cost+18*one/100
            for a,w in rows:
                v=f*a
                u=g*a
                cumul=A(0)
                for d,shift in [(levels[1],A(17)/100),(levels[2],A(305)/1000)]:
                    base=m2*(d+shift)
                    cumul+=folded(base+v,d,t,T)
                    cumul+=folded((base+u).max(a*m1[0]-m1[1]*d),d,t,T)
                total+=w*(2-cumul)/4
            if not total>target:
                if depth==34:
                    return None
                s,S,q,H=box
                if S-s>H-q:
                    j=(S+s)/2
                    stack.extend([((s,j,q,H),depth+1),((j,S,q,H),depth+1)])
                else:
                    j=(H+q)/2
                    stack.extend([((s,S,q,j),depth+1),((s,S,j,H),depth+1)])
                continue
        count+=1
    return count


def regular(h,H,n):
    lo,hi=real(h),real(H)
    lam=hazard(b)
    cut=max(m for z,m in [(50,5),(55,11),(60,16),(68,23),(77,31),(81,45),(85,55),(88,64)]
            if 100*h>=z)
    rows=[]
    for i in range(cut*n//128,n-1):
        D=(b*b-2*(A(i)/n).log()).sqrt()-b
        M=b*((lam*lam-2*(A(i+1)/n).log()).sqrt()-lam)
        weight=lo/unit(lo)*(A(n)/(i+1)-1).min(one)*lam/(lam+D)/n
        rows.append((D,weight*(lo*(b*b+M)/(1+lo)-(hi*D/unit(hi))**2/2).exp()))

    def bounds(s,S,q,Qmax):
        amin=max(0,q,-Qmax)
        if amin>S:
            return None
        s=max(s,amin)
        q,Qmax=max(-S,q),min(S,Qmax)
        c,d=real(max(0,s+q)),real(S+Qmax)
        x,y=real(max(0,s-Qmax)),real(S-q)
        a=1-c*c/(2+2*hi)-x*x/(2-2*lo)
        if a<=0:
            return None
        T=a.sqrt() if a>0 else one
        v=1-d*d/(2+2*lo)-y*y/(2-2*hi)
        t=v.sqrt() if v>0 else A(0)
        lower=c/(1+hi)
        gamma=(d/(1+lo)).min(2*hi/(1+hi))
        f=(gamma+y/(1-hi))/2
        g=(gamma-x/(1-lo)).max(0)/2
        other=(y/(1-hi)-lower).max(0)/2
        cost=penalty(s,S)+penalty(amin,max(abs(q),abs(Qmax)))
        return t,T,(other,lower),gamma,f,g,cost

    end=min(H,Q(3,5))
    return cover((Q(0),H,-end,end),rows,bounds)


def near(u,U,n):
    m=(real(u)*b).max(16*one/100)
    rows=[]
    step=27*one/(20*n)
    for i in range(1,n):
        y=step*(i+1)
        w=23*step*(-y*y/2).exp()*(1-(-m*i*step).exp()).min((-7*y/10).exp())
        rows.append((y,w))

    def bounds(q,H,v,V):
        amin=max(Q(0),q,-H)
        if amin**2+v*v>=1:
            return None
        gmax=H+U*V*20/39
        if gmax<0:
            return None
        t=real(max(Q(0),1-max(q*q,H*H)-V*V)).sqrt()
        T=real(1-amin**2-v*v).sqrt()
        inc=real(max(Q(0),U*max(Q(0),H)-Q(19,20)*v))
        return (t,T,(one,real(max(Q(0),q))),real(gmax),real(V),inc,
                2*penalty(amin,Q(1)))

    return cover((Q(-161,1000),Q(3,5),Q(0),Q(1)),rows,bounds)


def merge_checks():
    a=A(195)/100
    root=A(1733)/1000
    assert root*root>3
    for p,w,z in [(17,2,424),(21,3,540)]:
        y=A(p)/100
        cap=(1+1/(a*a))*(y*y/2+root*y)/(1-root*y/(a*a))
        assert cap<one*z/1000 and one*z/1000<one*w/4
    assert (3*one/2).log()*b*b/(b*b+2*A(2).log()+1)>one/5
    assert (21*one/100)**2/2<one/5
    assert (1-(16*one/100/b)**2).sqrt()>95*one/100
    assert 16*one/95<17*one/100
    assert (one/5)/(1-one/50/(b*b))<21*one/100
    print("Both merge radii and the strict comparison constants passed.")


if __name__=="__main__":
    merge_checks()
    loss=losses()
    ranges=[(Q(j,200),Q(j+1,200)) for j in range(100,190)]
    leaves=0
    width=Q(0)
    count=0
    while ranges:
        h,H=ranges.pop()
        val=regular(h,H,160)
        if val is None:
            assert H-h>Q(1,3200),(h,H)
            mid=(h+H)/2
            ranges.extend([(h,mid),(mid,H)])
        else:
            leaves+=val
            width+=H-h
            count+=1
    assert width==Q(9,20)
    print("Direct regular check. Bands",count,"leaves",leaves,"margin above 0.18",flush=True)
    cuts=[Q(x,1000) for x in (0,96,193,255,313)]
    ns=[near(u,U,121) for u,U in zip(cuts,cuts[1:])]
    assert all(ns)
    print("Direct near-one check. Leaves",ns,"margin above 0.18")
