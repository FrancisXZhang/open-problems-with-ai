"""Discrete and arithmetic cross-checks for the four-test argument."""
import itertools, tempfile, subprocess
from fractions import Fraction as F
from functools import lru_cache
from flint import arb,ctx
import check_star_bernstein as base
import check_star_bridge as jump
import check_star_merge as merge
from check_star_bernstein import need


def ok(labels):
    # p-value band j means j*t < p <= (j+1)*t, with band 4 above alpha.
    return int(not any(sum(x<k for x in labels)>=k for k in (1,2,3,4)))


def truth_tables():
    rows={'12':'34 44','13':'24','14':'23 33','23':'14','24':'13','34':'12 22',
          '22':'34 44','33':'14 24','44':'12 13 22 23 33'}
    n=0
    for i,j in itertools.product(range(1,5),repeat=2):
        for u,v in itertools.product(range(5),repeat=2):
            d=ok([i,j,u,v])+ok([i-1,j-1,u,v])-ok([i-1,j,u,v])-ok([i,j-1,u,v])
            key=f'{min(i,j)}{max(i,j)}'
            uv=f'{min(u,v)}{max(u,v)}'
            expected=(1 if i!=j else -1) if uv in rows.get(key,'').split() else 0
            need(d==expected)
            n+=1
    for u,v in itertools.product(range(5),repeat=2):
        need(sum(f'{min(u,v)}{max(u,v)}' in rows[k].split() for k in ('22','33','44'))<=1)
    print('mixed differences',n,'diagonal disjointness passed')
    sizes=[]
    for dim,fn in ((4,base.tensor),(3,merge.gamma)):
        items={a:fn(a) for a in itertools.product(range(4),repeat=dim)}
        for labels in itertools.product(range(5),repeat=dim):
            value=sum(v for a,v in items.items() if all(x+y>=4 for x,y in zip(a,labels)))
            actual=labels if dim==4 else (labels[0],)+labels
            need(value==ok(actual),labels,value)
        sizes.append(5**dim)
    print('reconstructed acceptance indicators',*sizes)


def direct_integrals():
    # At each endpoint use Hermite polynomials of every order, including even orders.
    count=0
    for l,r,h in ((50000,50250,340),(701000,701330,600),
                  (903000,903350,790),(999896,999900,695)):
        for j in (1,2,3,4):
            boxes,_=base.column(l,r,j,h)
            ctx.prec=4*h+200
            for k in (l,r):
                x=arb(2).sqrt()*(1-arb(k)*j/4000000).erfinv()
                f=-(2/arb.pi()).sqrt()*(-x*x/2).exp()
                H0,H1=arb(1),x
                denom=1
                for t in range(1,2*h):
                    if t%2:
                        denom*=t
                        v=f*H1*base.V/denom
                        a,b=boxes[(t+1)//2]
                        need(a<=v and v<=b,k,j,t)
                        count+=1
                    H0,H1=H1,x*H1-t*H0
            ctx.prec=128
    print('endpoint integrals enclosed',count)


def product(x,y):
    values=[a*b for a in x for b in y]
    return min(values),max(values)


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def down(x,c):
    return x[0]//c,-(-x[1]//c)


def verify_recurrence(p,a,b,n,Q):
    raw=jump.improved(a,b,n,F(Q,10**6))
    # Check only the finite recurrence. Its short truncation has no useful tail bound.
    raw=raw.rstrip().rsplit('\n',1)[0]+'\n0\n'
    p.stdin.write(raw)
    p.stdin.flush()
    got=tuple(map(int,p.stdout.readline().split()))
    rows=raw.splitlines()
    values=[]
    for row in rows[1:-1]:
        z=list(map(int,row.split()))
        values.append(list(zip(z[::2],z[1::2])))
    pairs=list(itertools.combinations_with_replacement(range(4),2))
    @lru_cache(None)
    def combo(i,j,s):
        a,b=s
        y=product(values[i][a],values[j][b])
        if a!=b:
            y=add(y,product(values[i][b],values[j][a]))
        return down(y,base.V)
    T={(s,t):base.tensor(s+t) for s in pairs for t in pairs}
    @lru_cache(None)
    def bound(h,i,j,k):
        z=0
        for s in pairs:
            val=(0,0)
            for t in pairs:
                if T[s,t]:
                    val=add(val,product((T[s,t],)*2,combo(j,k,t)))
            z+=product(val,combo(h,i,s))[0]
        return z
    w=(2**49,)*2
    prev={(0,0,0):0}
    least=base.P
    for h in range(1,n+1):
        cur={}
        for a in range(h+1):
            for b in range(h+1-a):
                pos=(a,b,h-a-b)
                par=0
                for j,mult in enumerate(pos):
                    if mult:
                        u=list(pos)
                        u[j]-=1
                        par+=mult*prev[tuple(u)]
                z=bound(h,*sorted(pos,reverse=True))
                cur[pos]=par//h+min(z*weight for weight in w)//(2**62)
        best=min(cur.values())
        need(best>0)
        least=min(least,best)
        prev=cur
        w=down(tuple(x*Q*(2*h+1) for x in w),10**6*(2*h+2))
    need(got==(n,least,best,int(rows[-1])),got)
    return len(prev)


def recurrence():
    total=0
    with tempfile.TemporaryDirectory() as d,base.build(d) as p:
        for a,b,q in [(50000,50250,990000),(701000,701330,995000),
                       (903000,903350,996500),(999896,999900,996000)]:
            for degree in (8,13,22,33):
                total+=verify_recurrence(p,a,b,degree,q)
        p.stdin.close()
        need(p.wait()==0)
    print('uncompressed recurrence checks 16, final ordered counts',total)


def constants():
    e=arb(1)/10**10
    lo=arb(959)/1000
    need(2*e/(1+(1-2*e).sqrt())<11*e/10)
    need(2*e.sin()>11*e/10)
    need(6*e<arb(1)/1000)
    need((arb(985)/1000).sqrt()-2*e>(arb(123)/1000).cos())
    need(2*(arb(123)/1000).cos()**2>2*arb(984)/1000)
    need((arb(1570796)/10**6)<arb.pi()/2)
    need(arb(82)/1000*(lo+2*arb(40).log())<lo**2)
    need(F(745447,2**40)/625>F(8,10**10))
    need(F(17197497,10**12)/625>F(8,10**10))
    print('weak correlations and perturbation bounds passed')


if __name__=='__main__':
    constants()
    truth_tables()
    direct_integrals()
    recurrence()
    print('OK')
