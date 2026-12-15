"""Two-sided Simes with four to six tests in a spectral interval."""
from check_blocks import (ctx,need,V,unit,partitions,comb,prod,isqrt,orbit,Path,os,subprocess,
                          tempfile,column,Counter,Rat,ProcessPoolExecutor)
from check_blocks import labels,permutations,normalized,lru_cache
from check_pair_rotations import begin
ctx.prec=256


@lru_cache(None)
def dimension(m,n):
    if n==0:
        return Rat(1)
    return dimension(m,n-1)*(m+2*n-2)/(2*n)


def projection(m,n):
    return 8*dimension(m,n)/(m*(m-1)*(m+2))


@lru_cache(None)
def no_linear(m,n):
    if n==0:
        return Rat(1)
    return (m//2)*sum((no_linear(m,i) for i in range(n-1)),Rat(0))/n


def radial(m,n):
    if m==4:
        return Rat(1,2)
    return min(4*dimension(m,n)/(m*(m+2)),no_linear(m,n)/(m//2))


def active(m,n):
    return (t for t in partitions(n,m) if 2*t[-1]<=n)


def header(m,N,q):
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
    record={}
    for h in range(2,N+1):
        pair=-1
        items=[]
        for t in active(m,h):
            s=tuple(i for i in t if i)
            k=len(s)
            a=k//2
            i=shapes.setdefault(s[:a],len(shapes))
            j=shapes.setdefault(s[a:],len(shapes))
            left=terms.setdefault((k,i),len(terms))
            index=len(moments)
            need(s not in moments)
            moments[s]=(index,left,j)
            if k==2:
                need(pair==-1)
                pair=index
                continue
            factor=prod(comb(2*i,i) for i in s)*orbit(t)*projection(m,h)
            u=isqrt((factor*V**2)//(4**h))+1
            direct=int(2*t[-1]==h or (k==3 and h%2==0))
            items.append((index,u,direct))
        need((pair==-1)==(h%2==1))
        record[h]=(pair,items)
    put(len(shapes))
    for shape in shapes:
        put(len(shape),*shape)
    put(len(terms))
    for k,i in terms:
        put(k,i)
    put(len(moments))
    for index,i,j in moments.values():
        put(i,j)
    for h,(pair,items) in record.items():
        b=0 if h%2 else comb(h,h//2)*V//2**h
        put(pair,b,1+(V*radial(m,h))//1,len(items))
        for t in items:
            put(*t)
    return ('\n'.join(lines)+'\n').encode()


def tail(m,N,r,b):
    # Squared tail ratio <= r^2*a. For the second bound use a >= sqrt(a).
    a=Rat(2*N+2+m,2*N+4)
    x=projection(m,N+1)*V**2*r**(2*N-2)
    need(a*r<1)
    u=4*m*m*x/(1-r*a)**2
    if b<unit:
        u=min(u,x*b/((unit-b)*(1-r*r*a)))
    return isqrt(u//1)+1


def compile_cpp(folder,audit=False):
    src=Path(__file__).resolve().with_name('radial_dense.cpp')
    exe=Path(folder)/'radial'
    flags=['-DAUDIT'] if audit else []
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',*flags,str(src),'-o',str(exe)],check=True)
    return str(exe)


def test(proc,m,a,b,N,r,audit=False):
    cols=[column(a,b,m,j,N//2) for j in range(m,0,-1)]
    data=[' '.join(str(x) for part in row for x in part) for row in zip(*cols)]
    t=tail(m,N,r,b)
    msg=f'{a} {b} {N} {t}\n'+'\n'.join(data[1:])+'\n'
    proc.stdin.write(msg.encode())
    proc.stdin.flush()
    def row():
        return tuple(map(int,proc.stdout.readline().split()))
    debug=[row() for _ in range(3,N+1)] if audit else []
    out=row()
    need(len(out)==3 and out[0]==out[1]-out[2]-t)
    return out+(t,debug)


def verify(job):
    m,left,right,N,r=job
    stack=[(left,right,0)]
    counter=Counter()
    size=0
    margin=V
    while stack:
        a,b,depth=stack.pop()
        g,s,c,t,_=test(process,m,a,b,N,r)
        need(t>0 and c>=0)
        if 10**8*g>V:
            counter[depth]+=1
            margin=min(margin,g)
            size+=b-a
        else:
            need(b-a>=2,m,a,b,N,r,[x/V for x in (g,s,c,t)])
            mid=(a+b)//2
            stack.extend(((a,mid,depth+1),(mid,b,depth+1)))
    need(size==right-left)
    return counter,margin


def batch(jobs):
    global process
    ctx.prec=256
    with begin(program,initial) as process:
        out=[verify(job) for job in jobs]
        process.stdin.close()
        need(process.wait()==0)
    return out


def tasks(m):
    if m==4:
        return (Rat(17,20),[5000000,9000000,20000000,40000000,53000000,67000000,
                         80000000,94000000,98000000,99000000,unit],
                [68,66,64,62,64,66,66,70,74,80],
                [95000,180000,270000,240000,120000,125000,130000,60000,20000,120000])
    r=Rat(3,4) if m==5 else Rat(7,10)
    limits=[100000,200000,500000,1000000,3000000,5000000,10000000,20000000,
            40000000,60000000,80000000,94000000,98000000,99000000,unit]
    degrees=[54,52,48,44,40,38,36,34,34,34,34,36,38,42] if m==5 else \
            [46,44,42,40,36,34,32,30,30,30,30,32,34,36]
    widths=[850,2000,6400,14000,33000,64000,120000,180000,180000,180000,
            180000,100000,46000,180000]
    return r,limits,degrees,widths


def certify(m,workers):
    import multiprocessing as mp
    global initial
    r,limits,levels,widths=tasks(m)
    need(len(limits)==len(levels)+1==len(widths)+1 and workers>=1)
    print('m',m,'radius',r,'scale',V,'level denominator',unit)
    jobs=[(m,x,min(x+w,b),N,r) for a,b,w,N in zip(limits,limits[1:],widths,levels)
          for x in range(a,b,w)]
    initial=header(m,max(levels),r)
    with ProcessPoolExecutor(max_workers=workers,mp_context=mp.get_context('fork')) as pool:
        packets=[jobs[i::workers] for i in range(workers)]
        results=[None]*len(jobs)
        for i,values in enumerate(pool.map(batch,packets)):
            results[i::workers]=values
    pos=unit//20 if m==4 else unit//1000
    minimum=V
    total=0
    for a,b,N in zip(limits,limits[1:],levels):
        counter=Counter()
        margin=V
        for (j,x,y,n,q),(c,g) in zip(jobs,results):
            if a<=x<b:
                need(pos==x and n==N and q==r and j==m)
                pos=y
                counter+=c
                margin=min(margin,g)
        need(pos==b)
        minimum=min(minimum,margin)
        total+=sum(counter.values())
        print(m,a,b,'degree',N,'by depth',sorted(counter.items()),'minimum',margin)
    need(pos==unit)
    print(m,'intervals',total,'minimum',minimum,'of',V)
    print('normalized lower bound exceeds 1e-8')


def main():
    global program
    workers=int(os.environ.get('SIME_WORKERS',min(6,os.cpu_count() or 1)))
    with tempfile.TemporaryDirectory() as folder:
        program=compile_cpp(folder)
        for m in (4,5,6):
            certify(m,workers)


if __name__=='__main__':
    main()
