"""Uniform bound for two pairs, with both singular values at most 9/10."""
from check_star_bernstein import A,ctx,V,unit,need,floor,column,Counter
from check_star_bridge import entries
from math import comb,isqrt
from concurrent.futures import ProcessPoolExecutor
import os

degree=48
scale=10**14
qnum,qden=81,100
binom=[comb(2*i,i) for i in range(degree+1)]


def pair(a,b):
    x=[]
    for l,h in a:
        for c,d in b:
            corner=l*c,l*d,h*c,h*d
            x.append((min(corner),max(corner)))
    lo,hi=[0]*16,[0]*16
    for i,j,sign in entries:
        l,h=x[j]
        if sign==1:
            lo[i]+=l
            hi[i]+=h
        else:
            lo[i]-=h
            hi[i]-=l
    return x,tuple(zip(lo,hi))


def contract(big,small):
    lo=hi=0
    for (x,y),(u,v) in zip(big,small):
        corner=x*u,x*v,y*u,y*v
        lo+=min(corner)
        hi+=max(corner)
    return lo,hi


def root_up(a,b):
    return 1+isqrt(a*scale**2//b)


def test(l,r):
    n=degree
    v=list(zip(*(column(l,r,k,n)[0] for k in (4,3,2,1))))
    x,y=pair(v[0],v[1])
    first=contract(x,y)[0]*scale//(2*V**4)
    if first<=0:
        return first
    tail=root_up(6*r*(unit-l),unit**2)
    gap=first-(tail*qnum**n//qden**n+1)
    for h in range(2,n+1):
        s=h//2+1
        coeff=[binom[i]*binom[h-i]*(1 if 2*i==h else 2) for i in range(s)]
        table=[pair(v[i],v[h-i]) for i in range(s)]
        total=0
        for i,(x,_) in enumerate(table):
            for j in range(i,s):
                lo,hi=contract(x,table[j][1])
                mag=max(0,-lo) if i==0 else max(-lo,hi)
                total+=mag**2*coeff[i]*coeff[j]*(1 if i==j else 2)
        pen=root_up(total*max(4,s),4*(4**(2*h))*V**8)
        gap-=pen*qnum**(h-1)//qden**(h-1)+1
        if gap<=0:
            return gap
    return gap


def run(job):
    l,r=job
    stack=[(l,r,0)]
    counts=Counter()
    smallest=scale
    size=0
    while stack:
        a,b,depth=stack.pop()
        val=test(a,b)
        if val>scale//10**6:
            counts[depth]+=1
            smallest=min(smallest,val)
            size+=b-a
        else:
            need(b-a>=2,a,b,val)
            mid=(a+b)//2
            stack.extend(((a,mid,depth+1),(mid,b,depth+1)))
    need(size==r-l)
    return counts,smallest


def main():
    ctx.prec=128
    workers=int(os.environ.get('SIME_WORKERS',min(6,os.cpu_count() or 1)))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        bounds=[50000,100000,300000,600000,900000,990000,999900]
        count=0
        minimum=scale
        for l,r in zip(bounds,bounds[1:]):
            jobs=[(x,min(x+5000,r)) for x in range(l,r,5000)]
            counts=Counter()
            low=scale
            for detail,margin in pool.map(run,jobs):
                counts+=detail
                low=min(low,margin)
            count+=sum(counts.values())
            minimum=min(minimum,low)
            print(l,r,'intervals by depth',sorted(counts.items()),'lower bound',low,flush=True)
        print('squared norm at most',qnum,'/',qden,'degrees',degree)
        print('intervals',count,'minimum per squared Frobenius norm',minimum,'of',scale)


if __name__=='__main__':
    main()
