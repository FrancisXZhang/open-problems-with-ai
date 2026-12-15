"""Independent integral for the middle levels. Python 3.10+ and python-flint 0.9.0.

Condition on X+Y, then integrate X-Y and Z with normal CDFs.
The final one-dimensional quadrature has an analytic remainder.
"""
from collections import Counter
from itertools import combinations_with_replacement
from flint import arb as B,ctx

ctx.prec=104
Q=10**6
root=B(2).sqrt()
norm=2*B.pi().sqrt()
M8=3**8*2*4*320


def floor(x):
    k=x.floor().unique_fmpz()
    if k is None:
        raise ArithmeticError(x)
    return int(k)


def coefficients():
    T=(B(6)/5).sqrt()
    r=B(30).sqrt()
    result=[]
    for e in (-1,1):
        x=((3+2*T*e)/7).sqrt()
        w=(18-e*r)/36
        result.extend(((x,w),(-x,w)))
    return result


rule=coefficients()


def phi(x):
    return (1+(x/root).erf())/2


def part(ix,iy,allowed):
    # Work with s=(X+Y)*Q in the integer ordering of the breakpoints.
    a,b=ix
    c,d=iy
    ends={a+c,b+d,a+d,b+c}
    for l,r,h in allowed:
        for p in (-h,h):
            for v in (l,r):
                if a+c<p-v<b+d:
                    ends.add(p-v)
    endpoints=sorted(ends)
    total=B(0)
    error=B(0)
    npts=0
    for l,r in zip(endpoints,endpoints[1:]):
        mid=l+r
        spans=[(x,y,h) for x,y,h in allowed if 2*x+mid<2*h and 2*y+mid > -2*h]
        if not spans:
            continue
        n=((r-l)*8+Q-1)//Q
        width=B(r-l)/(Q*n)
        error+=2*M8*n*width**9/(256*40320)
        npts+=4*n
        for j in range(n):
            center=B(l)/Q+width*(2*j+1)/2
            for xi,wt in rule:
                s=center+width*xi/2
                dlo=2*B(a)/Q-s if mid<=2*(a+d) else s-2*B(d)/Q
                dhi=2*B(b)/Q-s if mid>=2*(b+c) else s-2*B(c)/Q
                integral=((dhi/2).erf()-(dlo/2).erf())/2
                zprob=B(0)
                for x,y,h in spans:
                    left=B(x)/Q if 2*x+mid>=-2*h else -B(h)/Q-s
                    right=B(y)/Q if 2*y+mid<=2*h else B(h)/Q-s
                    zprob+=phi(right)-phi(left)
                total+=width*wt/2*(-s*s/4).exp()/norm*integral*zprob
    return total-error,npts


def lower(T):
    cuts=[root*(1-T*k/4).erfinv() for k in range(4,0,-1)]
    br=[0]+[floor(c*Q) for c in cuts]
    h=[floor(c*B(3).sqrt()*Q) for c in cuts]
    signs=[(br[i],br[i+1],i) for i in range(4)]
    signs+=[(-r,-l,i) for l,r,i in signs]
    total=B(0)
    pts=0
    for i,j in combinations_with_replacement(range(8),2):
        if i>=4:
            continue
        # same-sign negative pairs have the same integrated mass
        weight=(1+(i!=j))*(1+(j<4))
        bands=[]
        for l,r,k in signs:
            labels=signs[i][2],signs[j][2],k
            cap=3
            for q in range(1,4):
                n=sum(v>=q for v in labels)
                if n>4-q:
                    cap=-1
                elif n==4-q:
                    cap=min(cap,q-1)
            if cap>=0:
                bands.append((l,r,h[cap]))
        if bands:
            val,n=part(signs[i][:2],signs[j][:2],bands)
            total+=weight*val
            pts+=n
    penalty=4*sum((-c*c/2).exp() for c in cuts)/(3*249)
    return total-penalty,pts


def main():
    stack=[(50,960,0)]
    accepted=Counter()
    minimum=10**9
    points=0
    while stack:
        # Subdivide with the endpoints in units of one millionth.
        a,b,k=stack.pop()
        if k==0:
            a*=1000
            b*=1000
        low,n=lower(B(b)/10**6)
        points+=n
        valid=floor((low-1+B(a)/10**6)*10**9)
        if valid>0:
            minimum=min(minimum,valid)
            accepted[k]+=1
        else:
            if b-a<=1:
                raise ArithmeticError(a,b,valid)
            # The right half was already evaluated at this upper endpoint.
            cut=(a+b)//2
            while True:
                check=floor((low-1+B(cut)/10**6)*10**9)
                if check>0:
                    minimum=min(minimum,check)
                    accepted[k+1]+=1
                    stack.append((a,cut,k+1))
                    break
                if b-cut<=1:
                    raise ArithmeticError(a,b,check)
                k+=1
                stack.append((a,cut,k))
                a=cut
                cut=(a+b)//2
    print("Arb precision",ctx.prec,"quadrature nodes evaluated",points)
    print("certified intervals",sum(accepted.values()),"by depth",sorted(accepted.items()))
    print("minimum certified surplus in billionths",minimum)


if __name__=="__main__":
    main()
