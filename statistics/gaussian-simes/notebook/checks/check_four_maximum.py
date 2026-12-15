"""A fixed common weight for each maximal-correlation interval.
Python 3.10+, python-flint 0.9.0. Use the same folder as check_four_surface.py.
"""
from functools import lru_cache
from math import isqrt
from flint import arb as A, ctx
from check_four_surface import a,b,levels,lam,points

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec = 120
S = 10**6
K = 2000
Q = 600000
N = 128
UNIT = S//200
one = A(1)
rt = A(2).sqrt()


def down(x):
    v = int((S*x).lower().floor().unique_fmpz())
    assert v <= S*x and S*x <= v+1
    return v


def up(x):
    return down(x)+1


def prices():
    n = 160
    tab = points(n)
    out = []
    for i in range(200):
        if i>=170:
            out.append(1)
            continue
        # Only the negative endpoint in the directed formula.
        best = 0
        for j in range(4):
            lo,hi=A(4*i+j)/800,A(4*i+j+1)/800
            fac=hi/(1-hi**2).sqrt()
            val=A(0)
            for _,ms,_,cost in tab:
                for k,(l,m,(u,_)) in enumerate(zip(levels,ms,cost),2):
                    val += (k*fac*u/2)*(-(l*l+m)*lo/(1-lo)).exp()
            best=max(best,up(val/n))
        out.append(best)
    # The bound 7 exp(-5/sigma^2)/sigma applies for r >= 0.85.
    assert 7*(-A(450)/100/(1-(A(85)/100)**2)).exp() < one/S
    assert max(out)<320000 and max(out[100:])<25000
    print("Loss bounds in millionths",max(out),max(out[100:]),flush=True)
    return out


def cdf():
    zero = (one/2)
    out = [S//2]
    for i in range(1,6*K+1):
        out.append(up((A(i)/(rt*K)).erfc()*zero))
    assert out[-1]==1
    return out


def upper_tail(x,t,tab):
    # x and t are scaled by S. t is the upper sigma if x>=0, the lower otherwise.
    if x>=0:
        return tab[min(6*K,x*K//t)] if t>0 else S
    if t<=0:
        return S
    j=(-x*K+t-1)//t
    return min(S,S+1-tab[j]) if j<=6*K else S


def probability(m,l,t,T,tab):
    return min(S,upper_tail(l-m,t if l<m else T,tab)+upper_tail(l+m,T,tab))


def cut_index(h):
    if h < 550000:
        return 5
    if h < 600000:
        return 11
    if h < 680000:
        return 16
    if h < 770000:
        return 23
    if h < 810000:
        return 31
    if h < 850000:
        return 45
    if h < 880000:
        return 55
    return 64


@lru_cache(None)
def rulers(n):
    tab=[]
    for i in range(1,n):
        x,y=A(i)/n,A(i+1)/n
        D=(b*b-2*x.log()).sqrt()-b
        M=b*((lam(b)**2-2*y.log()).sqrt()-lam(b))
        tab.append((i,D,M,(1/y-1).min(one)))
    return tab


def weights(h,H):
    lo,hi=A(h)/S,A(H)/S
    data=[]
    for i,D,M,v in rulers(N):
        if i<(cut_index(h)*N)//128 or i==N-1:
            continue
        E=lo*(b*b+M)/(1+lo)-(hi*D)**2/(2*(1-hi**2))
        B=v*lo/(1-lo**2).sqrt()*E.exp()/(1+D/lam(b))
        data.append((up(D),down(B)))
    return data


def ceildiv(x,y):
    return -((-x)//y)


def estimate(h,H,s,U,q,V,data,tab,pr):
    # h<=r<=H, s<=side1<=U, q<=side2<=V. 0<=abs(side2)<=side1<=r.
    A0=max(0,s+q)
    A1=U+V
    B0=max(0,s-V)
    B1=U-q
    if U<s or V<q or A1<0 or B1<0:
        return True
    t2=S*S-ceildiv(A1*A1*S,2*(S+h))-ceildiv(B1*B1*S,2*(S-H))
    T2=S*S-A0*A0*S//(2*(S+H))-B0*B0*S//(2*(S-h))
    if T2<=0:
        return True
    t,T=isqrt(max(0,t2)),isqrt(T2)+1
    ga=A0*S//(S+H)
    gb=min(ceildiv(A1*S,S+h),ceildiv(2*H*S,S+H))
    du=ceildiv(B1*S,S-H)
    dl=B0*S//(S-h)
    cp=ceildiv(gb+du,2)
    ep=max(0,ceildiv(gb-dl,2))
    en=max(0,ceildiv(du-ga,2))
    b1=ceildiv(gb*2255,1000)
    b2=ceildiv(gb*2230,1000)
    g1=ga*195//100
    g2=ga*206//100
    v=0
    for D,w in data:
        r1=ceildiv(cp*D,S)
        r2=ceildiv(ep*D,S)
        r3=ceildiv(en*D,S)
        total=(probability(b1+r1,1950000,t,T,tab)
               +probability(b2+r1,2060000,t,T,tab)
               +probability(max(b1+r2,r3-g1),1950000,t,T,tab)
               +probability(max(b2+r2,r3-g2),2060000,t,T,tab))
        v+=(2*S-total)*w
    l1=max(pr[s//UNIT:U//UNIT+1])
    l2=max(pr[max(0,q,-V)//UNIT:max(abs(q),abs(V))//UNIT+1])
    return v>4*N*S*(l1+l2+180000)


def cover(h,H,tab,pr):
    data=weights(h,H)
    todo=[(0,H,-min(H,Q),min(H,Q))]
    leaves=0
    while todo:
        s,U,q,V=todo.pop()
        s=max(s,q,-V)
        q=max(q,-U)
        V=min(V,U)
        if estimate(h,H,s,U,q,V,data,tab,pr):
            leaves+=1
        elif U-s<=2 and V-q<=2:
            return (s,U,q,V)
        elif U-s>=V-q:
            j=(s+U)//2
            todo.extend([(s,j,q,V),(j,U,q,V)])
        else:
            j=(q+V)//2
            todo.extend([(s,U,q,j),(s,U,j,V)])
    return leaves


def run():
    assert (A(3)/2).log()/lam(levels[1]) < A(17)/100
    assert (A(2)).log()/lam(a) < A(305)/1000
    table=cdf()
    pr=prices()
    for left,right in [(500000,600000),(600000,700000),(700000,800000),
                       (800000,850000),(850000,900000),(900000,950000)]:
        todo=[(i,i+5000) for i in range(left,right,5000)]
        count=width=leaves=0
        while todo:
            h,H=todo.pop()
            val=cover(h,H,table,pr)
            if isinstance(val,tuple):
                if H-h<=20:
                    raise ArithmeticError((h,H,val))
                mid=(h+H)//2
                todo.extend([(h,mid),(mid,H)])
            else:
                count+=1
                width+=H-h
                leaves+=val
        assert width==right-left
        print(left,right,"bands",count,"leaves",leaves,flush=True)


if __name__=="__main__":
    print("Grid",N,"tail grid",K,"precision",ctx.prec)
    run()
    N=192
    K=1536
    ctx.prec=160
    print("Grid",N,"tail grid",K,"precision",ctx.prec)
    run()
