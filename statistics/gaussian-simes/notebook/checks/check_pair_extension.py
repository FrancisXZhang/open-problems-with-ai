"""Combines a Bernstein coefficient bound and a continuation to the boundary."""
from check_pair_cost import cost,scale,cuts
from check_star_bernstein import (A,ctx,V,P,unit,cap,floor,need,Counter,column,
                                 Rat,os,tempfile,subprocess,Path)
from check_star_bridge import large,entries,up
from itertools import combinations_with_replacement
from concurrent.futures import ProcessPoolExecutor


def setup(directory):
    exe=Path(directory)/'pairs'
    src=Path(__file__).resolve().with_name('pair_elevation.cpp')
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(src),'-o',str(exe)],check=True)
    return str(exe)


def open_pipe(exe):
    return subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)


def improved(l,r,n,Q):
    cols=[column(l,r,j,n)[0] for j in (4,3,2,1)]
    z=list(zip(reversed(cuts(r)),reversed(cuts(l))))
    H=n+1
    high=large(z,(H+1)//2)
    split=8
    near=large(z,H-split+1)
    rows=[[(col[j][0],col[j][1]) for col in cols] for j in range(split)]
    box=[-floor(-v*V) for v in large(z,split)]
    rows.append([(-t,t) for t in box])
    worst=0
    for i,j in combinations_with_replacement(range(split+1),2):
        a,b=rows[i],rows[j]
        c=high if i==split else near
        d=high if j==split else near
        small=[]
        for x,y in a:
            for u,v in b:
                corners=x*u,x*v,y*u,y*v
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
        weights=[up(u*v) for u in c for v in d]
        worst=max(worst,sum(w*max(-x,y) for w,x,y in zip(weights,los,his)))
    q=Rat(Q,unit)
    s=A(Q)/unit
    tail=-floor(-P*s**n/(1-s)*worst/(scale*V*V)/(A.pi()*H).sqrt())
    rows=[' '.join(str(y) for pair in row for y in pair) for row in zip(*cols)]
    return f'{n} {q.numerator} {q.denominator}'+'\n'+'\n'.join(rows)+f'\n{tail}\n',tail


def step(proc,l,r,n,Q):
    msg,tail=improved(l,r,n,Q)
    proc.stdin.write(msg)
    proc.stdin.flush()
    layers,smallest,last=map(int,proc.stdout.readline().split())
    return layers,smallest,last,tail

# Endpoints in millionths, coarse and fine maximum width, q in millionths, degree.
bands=[
    ( 50000,100000,1920,240,992000,400),
    (100000,300000,2800,280,992000,400),
    (300000,530000,3200,320,992000,400),
    (530000,620000,3000,300,993000,445),
    (620000,730000,3300,330,995000,575),
    (730000,840000,3100,310,996000,680),
    (840000,970000,3600,360,996500,810),
    (970000,990000,2000,400,996000,690),
    (990000,999900, 550,240,996000,690),
]


def large_enough(g,l,r):
    # Strictly greater than 10^-6 + 10^-4 sqrt(6 alpha (1-alpha)).
    t=unit*g-P
    return t>0 and (10000*t)**2 > 6*P**2*r*(unit-l)


def verify(job):
    exe,group,left,right=job
    _,_,_,width,Q,n=bands[group]
    bound=cost(left,right,Q,350)
    width=min(width,(unit-left)//20)
    stack=[(a,min(a+width,right),0) for a in range(left,right,width)]
    counts=Counter()
    least=P
    prefix=P
    covered=0
    with open_pipe(exe) as proc:
        while stack:
            l,r,depth=stack.pop()
            layers,early,end,tail=step(proc,l,r,n,Q)
            loss=bound if depth<2 else cost(l,r,Q,600)
            gap=((end-tail)*Q*scale-loss*P*unit)//(unit*scale)
            if layers==n and large_enough(min(early,gap),l,r):
                counts[depth]+=1
                least=min(least,gap)
                prefix=min(prefix,early)
                covered+=r-l
            else:
                need(r-l>=2,l,r,layers,early,end,tail,loss,gap)
                mid=(l+r)//2
                stack.extend(((l,mid,depth+1),(mid,r,depth+1)))
        proc.stdin.close()
        need(proc.wait()==0)
    need(covered==right-left)
    return group,counts,least,prefix


def main():
    workers=int(os.environ.get('SIME_WORKERS',min(6,os.cpu_count() or 1)))
    ctx.prec=128
    total=0
    minimum=P
    start=50000
    with tempfile.TemporaryDirectory() as folder:
        exe=setup(folder)
        with ProcessPoolExecutor(max_workers=workers) as pool:
            for i,(l,r,block,w,Q,n) in enumerate(bands):
                need(l==start and l<r and 0<Q<unit)
                start=r
                tasks=[]
                a=l
                while a<r:
                    b=min(a+block,a+(unit-a)//16,r)
                    need(b>a)
                    tasks.append((exe,i,a,b))
                    a=b
                counts=Counter()
                loss_gap=P
                prefix=P
                for group,boxes,least,early in pool.map(verify,tasks,chunksize=1):
                    need(group==i)
                    counts+=boxes
                    loss_gap=min(loss_gap,least)
                    prefix=min(prefix,early)
                total+=sum(counts.values())
                minimum=min(minimum,loss_gap,prefix)
                print(l,r,'q',Q,'degree',n,'blocks',len(tasks),'levels by depth',sorted(counts.items()),
                      'prefix',prefix,'extension',loss_gap,flush=True)
    need(start==999900 and minimum>0)
    print('intervals',total,'minimum',minimum,'of',P)
    print('strict lower bound above 1e-6 + 1e-4 sqrt(6 alpha (1-alpha)) on each interval')


if __name__=='__main__':
    main()
