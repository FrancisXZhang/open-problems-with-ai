"""Two internally independent blocks, orders five and six, equal weights."""
from check_star_bernstein import A,ctx,Rat,need,floor,Path,tempfile,subprocess,os,Counter
from itertools import product,combinations_with_replacement as labels,permutations
from functools import lru_cache
from math import factorial,comb,isqrt,prod
from concurrent.futures import ProcessPoolExecutor

unit=10**8
V=2**36
q=Rat(289,400)
ctx.prec=256


@lru_cache(None)
def partitions(h,d,lo=0):
    if d==1:
        return ((h,),) if h>=lo else ()
    return tuple((i,)+t for i in range(lo,h//d+1) for t in partitions(h-i,d-1,i))


@lru_cache(None)
def orbit(t):
    return factorial(len(t))//prod(factorial(x) for x in Counter(t).values())


def divide_at_one(poly):
    # Coefficients in ascending order.
    v=[]
    t=0
    for c in poly:
        t+=c
        v.append(t)
    need(t==0)
    return v[:-1]


def complement(poly):
    return [(-1)**i*sum(comb(j,i)*poly[j] for j in range(i,len(poly)))
            for i in range(len(poly))]


@lru_cache(None)
def kernel(m,s):
    # Before normalization by delta. The denominator is m^(m-len(s)).
    if len(s)==m:
        value=0
        for mask in product((0,1),repeat=m):
            t=sorted(x+d for x,d in zip(s,mask))
            if all(x<=i for i,x in enumerate(t)):
                value+=(-1)**sum(mask)
        return (value,)
    out=[0]*(m-len(s)+1)
    for k in range(m):
        v=kernel(m,tuple(sorted(s+(k,))))
        for j,x in enumerate(v):
            out[j]+=m*x
            out[j+1]-=(m-k)*x
    return tuple(out)


def normalized(m,s):
    poly=list(kernel(m,s))
    count=s.count(0)
    if count==0:
        poly=divide_at_one(poly)
    for _ in range(count-1):
        poly=[x-y for x,y in zip(poly+[0],[0]+poly)]
    if not any(poly):
        return []
    need(len(poly)<=m)
    poly.extend([0]*(m-len(poly)))
    return poly+complement(poly)


def build(m,N,registry=None):
    lines=[]
    def put(*row):
        lines.append(' '.join(map(str,row)))
    put(m,N,q.numerator,q.denominator)
    tags=[None]+[list(labels(range(m),j)) for j in (1,2,3)]
    for seq in tags[1:]:
        put(len(seq))
        for s in seq:
            values=sorted(set(permutations(s)))
            put(len(values),*(i for v in values for i in v))
    for k in range(2,m+1):
        a=k//2
        mat=[]
        for i,s in enumerate(tags[a]):
            for j,t in enumerate(tags[k-a]):
                p=normalized(m,tuple(sorted(s+t)))
                if p:
                    mat.append((i,j,*p))
        put(m**(m-k),len(mat))
        for row in mat:
            put(*row)
    shapes={}
    terms={}
    moments={}
    records={}
    for h in range(1,N+1):
        for d in range(1,m//2+1):
            left,right=partitions(h,d),partitions(h,m-d)
            lines_h=[]
            for u,v in product(left,right):
                s=tuple(sorted(i for i in u+v if i))
                k=len(s)
                if s not in moments:
                    a=k//2
                    i=shapes.setdefault(s[:a],len(shapes))
                    j=shapes.setdefault(s[a:],len(shapes))
                    l=terms.setdefault((k,i),len(terms))
                    moments[s]=(len(moments),l,j)
                if k==2:
                    continue
                z=prod(comb(2*i,i) for i in s)*orbit(u)*orbit(v)
                a=isqrt((z*V**2)//(d*(m-d)*4**(2*h)))+1
                lines_h.append((moments[s][0],a,int(u[-1]==h or v[-1]==h)))
            records[h,d]=(len(left),lines_h)
    if registry is not None:
        registry.extend(moments)
    put(len(shapes))
    for shape in shapes:
        put(len(shape),*shape)
    put(len(terms))
    for k,i in terms:
        put(k,i)
    put(len(moments))
    for index,i,j in moments.values():
        put(i,j)
    for h in range(1,N+1):
        b=comb(2*h,h)*V//4**h
        put(moments[h,h][0],b)
        for d in range(1,m//2+1):
            s,record=records[h,d]
            put(s,len(record))
            for row in record:
                put(*row)
    return ('\n'.join(lines)+'\n').encode()


def column(l,r,m,j,n):
    # j=m for the central interval, divided by 1-alpha in that column.
    if j==m and l>=99*unit//100:
        z=A(2).sqrt()*(1-A(l)/unit).erfinv()
        out=[(V,V)]
        for i in range(1,n+1):
            pad=1-floor(-V*((2*i+2)*z*z/6)*(z*z/2).exp())
            s=(-1)**i*V
            out.append((s-pad,s+pad))
        return out
    lo=A(2).sqrt()*(1-A(r)*j/(m*unit)).erfinv()
    hi=A(2).sqrt()*(1-A(l)*j/(m*unit)).erfinv()
    need(0<lo and hi<4)
    Z=2**52
    x=A(floor((lo+hi)*(Z//2)))/Z
    d=A(floor((hi-lo)*(Z//2))+3)/Z
    g=(2/A.pi()).sqrt()*(-x*x/2).exp()
    f=[A(0),-g*x]
    for i in range(1,n):
        f.append(((x*x-4*i+1)*f[i]-(2*i-2)*f[i-1])/(2*i+1))
    deriv=g
    out=[(0,0)]
    for i in range(1,n+1):
        deriv=-x*f[i]-deriv
        pad=d*(abs(deriv)+d*A(2*i+1).sqrt()*2/5)
        a,b=f[i]-pad,f[i]+pad
        if j!=m:
            out.append((floor(a*V),-floor(-b*V)))
        else:
            out.append((min(floor(a*V*unit/(unit-e)) for e in (l,r)),
                        max(-floor(-b*V*unit/(unit-e)) for e in (l,r))))
    return out


def tail(l,r,m,n):
    if l>=99*unit//100:
        t=2*m*q**n*V/(1-q)
        return isqrt(3*t*t//1)+1
    t=q**n*V
    return isqrt((3*r*t*t)//(unit-r))+1


def compile_cpp(folder):
    exe=Path(folder)/'blocks'
    src=Path(__file__).resolve().with_name('block_spectrum.cpp')
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(src),'-o',str(exe)],check=True)
    return str(exe)


def test(proc,l,r,m,n):
    cols=[column(l,r,m,j,n) for j in range(m,0,-1)]
    u=tail(l,r,m,n)
    rows=[' '.join(str(v) for x in row for v in x) for row in zip(*cols)]
    data=f'{l} {r} {n} {u}\n'+'\n'.join(rows[1:])+'\n'
    proc.stdin.write(data.encode())
    proc.stdin.flush()
    return tuple(map(int,proc.stdout.readline().split()))+(u,)


def verify(job):
    m,left,right,n=job
    stack=[(left,right,0)]
    counter=Counter()
    size=0
    margin=V
    while stack:
        a,b,depth=stack.pop()
        g,s,c,t=test(process,a,b,m,n)
        need(g==s-c-t and t>0 and c>=0)
        if 10**8*g>V:
            size+=b-a
            counter[depth]+=1
            margin=min(margin,g)
        else:
            need(b-a>=2,m,a,b,n,[i/V for i in (g,s,c,t)])
            mid=(a+b)//2
            stack.extend(((a,mid,depth+1),(mid,b,depth+1)))
    need(size==right-left)
    return counter,margin


def batch(jobs):
    global process
    from check_pair_rotations import begin
    ctx.prec=256
    with begin(program,initial) as process:
        out=[verify(job) for job in jobs]
        process.stdin.close()
        need(process.wait()==0)
    return out


def main():
    global program,initial
    import multiprocessing as mp
    workers=int(os.environ.get('SIME_WORKERS',min(6,os.cpu_count() or 1)))
    limits=[100000,200000,500000,1000000,3000000,5000000,10000000,
            20000000,40000000,60000000,80000000,94000000,98500000,99000000,unit]
    levels=[40,37,34,31,28,26,23,21,20,20,22,24,25,26]
    widths=[3500,7000,16500,30000,55000,100000,180000,
            300000,350000,350000,290000,150000,50000,150000]
    need(len(limits)==len(levels)+1==len(widths)+1 and workers>=1)
    print('q',q,'scale',V,'level denominator',unit)
    with tempfile.TemporaryDirectory() as folder:
        program=compile_cpp(folder)
        for m in (5,6):
            initial=build(m,max(levels))
            jobs=[(m,x,min(x+w,r),n) for l,r,w,n in zip(limits,limits[1:],widths,levels)
                  for x in range(l,r,w)]
            with ProcessPoolExecutor(max_workers=workers,mp_context=mp.get_context('fork')) as pool:
                packets=[jobs[i::workers] for i in range(workers)]
                results=[None]*len(jobs)
                for i,values in enumerate(pool.map(batch,packets)):
                    results[i::workers]=values
            total=0
            minimum=V
            pos=unit//1000
            for l,r,n in zip(limits,limits[1:],levels):
                counter=Counter()
                margin=V
                for (_,a,b,j),(c,d) in zip(jobs,results):
                    if l<=a<r:
                        need(pos==a and j==n)
                        pos=b
                        counter+=c
                        margin=min(margin,d)
                need(pos==r)
                total+=sum(counter.values())
                minimum=min(minimum,margin)
                print(m,l,r,'degree',n,'by depth',sorted(counter.items()),'minimum',margin)
            need(pos==unit)
            print(m,'intervals',total,'minimum',minimum,'of',V)
    print('normalized lower bound exceeds 1e-8')


if __name__=='__main__':
    main()
