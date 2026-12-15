"""A single-edge comparison for the four-test star, including the singular boundary."""
from check_star_bernstein import (A,ctx,unit,P,V,cap,floor,need,column,terms,
                                build,Rat,Counter,tempfile,Path,subprocess,os)
from itertools import combinations_with_replacement
from functools import lru_cache
from math import isqrt
ctx.prec=128
scale=10**13


@lru_cache(None)
def cuts(k):
    return tuple(A(2).sqrt()*(1-A(j*k)/(4*unit)).erfinv() for j in (1,2,3,4))


def up(x):
    return -floor(-x*scale)


def down(x):
    return floor(x*scale)


@lru_cache(None)
def cells(Q):
    q=A(Q)/unit
    h=1-q
    grid=[Q//3]+list(range(340000,980001,10000))+[985000]
    result=[]
    for left,right in zip(grid,grid[1:]):
        # x is the squared largest correlation before removing variance.
        L=A(left)/unit
        R=A(right)/unit
        r=(L-h).sqrt()
        b=R.sqrt()
        s=(1-R).sqrt()
        S=(1-L+h).sqrt()
        jump=h/(((1-R+h).sqrt()+s)*r)
        extra=h.sqrt()/r
        sharp=2/(1-R/(1-R)).sqrt() if right<500000 else None
        result.append((r,b,s,S,jump,extra,sharp))
    return result


def jump_bound(l,u,Q,info=False):
    H=1-A(Q)/unit
    D=1-A(l)/unit
    lo,hi=cuts(u),cuts(l)
    a=hi[3]
    bound=0
    for idx,(r,b,s,S,J,extra,sharp) in enumerate(cells(Q)):
        def event(c):
            if not c<H.sqrt():
                return J
            return cap(J,c*(2*H.sqrt()-c)/(2*r*s))
        def opp(i,j):
            return (-(lo[i]**2+lo[j]**2+2*r*lo[i]*lo[j])/(2*S*S)).exp()
        e2,e3,e4=[(-z*z/(1+b)).exp() for z in lo[1:]]
        bad=2*(opp(0,1)+opp(0,2)+opp(1,2))
        old=opp(0,3)+opp(1,3)+opp(2,3)
        # Contributions with both threshold indices below four.
        early=cap(J,D*(J+extra))
        if sharp is not None:
            early=cap(early,D*J*sharp)
        common=(bad+e2+e3)*early
        F=event(A(4)*a/5)
        G=event(A(4)*a*b/5)
        lower=(-a*a/(1-b)).exp()
        end=e4*J-lower*(J-G)
        off=old*(F+G)
        first=common+end+off
        # Compare the three diagonal events to a single conditional distribution.
        tv2=event(A(2)*(1-r)*(hi[1]-lo[2])/5)
        tv4=event(A(2)*(1-r)*(hi[2]-lo[3])/5)
        second=J*e4+e2*tv2+e4*tv4+bad*early+off
        val=up(cap(first,second)/A.pi())
        if val>bound:
            bound=val
            index=idx
    if info:
        return bound/scale,index
    return bound


def large(z,h):
    # ODE bound on the oscillating factors.
    return [cap(A(4)/5*high,A(4)/5*(-low*low/4).exp()/
               (2*h-A(1)/2-high*high/4).sqrt()) for low,high in z]


def improved(l,r,n,q):
    cols=[column(l,r,j,n)[0] for j in (4,3,2,1)]
    z=list(zip(reversed(cuts(r)),reversed(cuts(l))))
    H=n+1
    big=large(z,H)
    wide=large(z,(H+2)//3)
    split=5
    rows=[[(col[j][0],col[j][1]) for col in cols] for j in range(split)]
    coarse=[-floor(-v*V) for v in large(z,split)]
    rows.append([(-t,t) for t in coarse])
    weights=[up(big[i]*wide[j]) for i in range(4) for j in range(4)]
    worst=0
    for a,b in combinations_with_replacement(rows,2):
        small=[]
        for x,y in a:
            for m,t in b:
                corners=x*m,x*t,y*m,y*t
                small.append((min(corners),max(corners)))
        los=[0]*16
        his=[0]*16
        for index,k,sgn in entries:
            L,R=small[k]
            if sgn==1:
                los[index]+=L
                his[index]+=R
            else:
                los[index]-=R
                his[index]-=L
        worst=max(worst,sum(w*max(-x,y) for w,x,y in zip(weights,los,his)))
    s=A(q.numerator)/q.denominator
    tail=-floor(-P*s**n/(1-s)*worst/(scale*V*V)/(A.pi()*H).sqrt())
    rows=[' '.join(str(y) for pair in row for y in pair) for row in zip(*cols)]
    return f'{n} {q.numerator} {q.denominator}'+'\n'+'\n'.join(rows)+f'\n{tail}\n'


from check_star_bernstein import tensor
entries=[(4*i+j,4*k+t,tensor((i,j,k,t))) for (i,j,k,t),_ in terms]


def test_region(proc,l,r,n,Q):
    q=Rat(Q,unit)
    msg=improved(l,r,n,q)
    proc.stdin.write(msg)
    proc.stdin.flush()
    steps,initial,last,tail=map(int,proc.stdout.readline().split())
    return steps,initial,last,tail


# Level, maximum level, initial mesh size, squared projection and final degree.
bands=[
    (50000,100000,250,990000,340),
    (100000,300000,400,990000,340),
    (300000,530000,500,990000,340),
    (530000,620000,325,990000,350),
    (620000,840000,330,995000,600),
    (840000,970000,350,996500,790),
    (970000,990000,375,996000,695),
    (990000,999000,140,996000,695),
    (999000,999900,16,996000,695),
]


def verify(job):
    exe,group,initial=job
    _,_,_,Q,n=bands[group]
    with subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as p:
        s=[(l,r,0) for l,r in initial]
        counts=Counter()
        least=P
        centers=P
        states=0
        while s:
            l,r,k=s.pop()
            steps,early,end,tail=test_region(p,l,r,n,Q)
            cost=jump_bound(l,r,Q)
            gap=((end-tail)*Q*scale-cost*P*unit)//(unit*scale)
            if steps==n and gap>0:
                counts[k]+=1
                least=min(least,gap)
                centers=min(centers,early)
                states+=r-l
            else:
                need(r-l>=2,l,r,steps,end,tail,cost,gap)
                mid=(l+r)//2
                s.extend(((l,mid,k+1),(mid,r,k+1)))
        p.stdin.close()
        need(p.wait()==0)
    need(states==sum(r-l for l,r in initial))
    return group,counts,least,centers


def main():
    from concurrent.futures import ProcessPoolExecutor
    workers=int(os.environ.get('SIME_WORKERS',min(6,os.cpu_count() or 1)))
    ctx.prec=128
    total=0
    minval=P
    with tempfile.TemporaryDirectory() as directory:
        with build(directory) as proc:
            proc.stdin.close()
            need(proc.wait()==0)
            exe=proc.args[0]
        with ProcessPoolExecutor(max_workers=workers) as pool:
            for i,(l,r,w,q,n) in enumerate(bands):
                mesh=[(x,min(x+w,r)) for x in range(l,r,w)]
                boxes=Counter()
                weakest=P
                local=P
                tasks=[(exe,i,mesh[j:j+4]) for j in range(0,len(mesh),4)]
                for index,b,g,c in pool.map(verify,tasks,chunksize=1):
                    need(index==i)
                    boxes+=b
                    weakest=min(weakest,g)
                    local=min(local,c)
                total+=sum(boxes.values())
                minval=min(minval,weakest,local)
                print(l,r,'q',q,'degree',n,'levels by depth',sorted(boxes.items()),
                      'prefix',local,'extension',weakest,flush=True)
    print('intervals',total,'minimum',minval,'of',P)


if __name__=='__main__':
    main()
