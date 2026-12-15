"""Four tests, arbitrary two-pair cross-covariance up to a norm bound."""
from check_pair_rotations import (column,need,unit,P,V,Counter,Rat,factorial,isqrt,scale,
                      Path,ProcessPoolExecutor,os,subprocess,tempfile,begin)
from math import comb

n=192
limit=60
q=Rat(2401,2500)


def rounded(sign,num,den):
    if not sign:
        return 0,0
    a=isqrt(num*scale**2//den)
    return (a,a+1) if sign>0 else (-a-1,-a)


def weights(h,l):
    v=[1,4*l]
    for j in range(1,h):
        a=4*l*v[j]-(2*h-j+1)*v[j-1]
        need(a%(j+1)==0)
        v.append(a//(j+1))
    denominator=factorial(h+2*l)*factorial(h-2*l)*4**h
    for i in range(h//2+1):
        signed=v[2*i]*(-1)**i
        t=signed**2*factorial(2*i)*factorial(2*h-2*i)*(1 if l==0 else 2)
        mult=1 if i*2==h else 2
        b=comb(2*i,i)*comb(2*h-2*i,h-i)
        yield (*rounded(signed,t*mult**2*b,denominator*4**h),
               *rounded(signed,t,denominator))


def mag(h,i):
    b=comb(2*i,i)*comb(2*h-2*i,h-i)
    mult=1 if i*2==h else 2
    return 1+isqrt(mult*b*scale**2//4**h)


def header():
    lines=[f'{n} {limit} {q.numerator} {q.denominator}']
    for h in range(1,limit+1):
        for l in range(h//2+1):
            lines.append(' '.join(str(x) for row in weights(h,l) for x in row))
    for h in range(limit+1,n+1):
        lines.append(' '.join(str(mag(h,i)) for i in range(h//2+1)))
    return ('\n'.join(lines)+'\n').encode()


def compile_cpp(folder):
    exe=Path(folder)/'mixed'
    src=Path(__file__).resolve().with_name('pair_two_angles.cpp')
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(src),'-o',str(exe)],check=True)
    return str(exe)


def test(proc,a,b):
    cols=[column(a,b,k,n)[0] for k in (4,3,2,1)]
    t=q**n*P/unit
    tail=1+isqrt((6*b*(unit-a)*t*t)//1)
    lines=[str(tail)]+[' '.join(str(v) for x in seq for v in x) for seq in zip(*cols)]
    proc.stdin.write(('\n'.join(lines)+'\n').encode())
    proc.stdin.flush()
    h,g,d,p=map(int,proc.stdout.readline().split())
    return h,g,d,p,tail


def verify(job):
    left,right=job
    stack=[(left,right,0)]
    counter=Counter()
    size=0
    margin=P
    while stack:
        a,b,depth=stack.pop()
        h,g,d,p,tail=test(process,a,b)
        if h==n and unit*g>10*P:
            size+=b-a
            counter[depth]+=1
            margin=min(margin,g)
        else:
            need(b-a>=2,a,b,h,g/P)
            m=(a+b)//2
            stack.extend(((a,m,depth+1),(m,b,depth+1)))
    need(size==right-left)
    return counter,margin


def batch(jobs):
    global process
    with begin(program,initial) as process:
        values=[verify(job) for job in jobs]
        process.stdin.close()
        need(process.wait()==0)
    return values


def main():
    global program,initial
    import multiprocessing as mp
    workers=int(os.environ.get('SIME_WORKERS',min(6,os.cpu_count() or 1)))
    bounds=[50000,100000,300000,700000,950000,990000,999000,999900]
    widths=[120,520,1600,1900,1000,350,70]
    jobs=[(x,min(x+w,r)) for l,r,w in zip(bounds,bounds[1:],widths)
          for x in range(l,r,w)]
    with tempfile.TemporaryDirectory() as folder:
        program=compile_cpp(folder)
        initial=header()
        with ProcessPoolExecutor(max_workers=workers,mp_context=mp.get_context('fork')) as pool:
            packets=[jobs[i::workers] for i in range(workers)]
            results=[None]*len(jobs)
            for i,values in enumerate(pool.map(batch,packets)):
                results[i::workers]=values
    total=0
    minimum=P
    print('degrees',limit,n,'q',q)
    for l,r in zip(bounds,bounds[1:]):
        counter=Counter()
        margin=P
        for (a,b),(c,d) in zip(jobs,results):
            if l<=a<r:
                counter+=c
                margin=min(margin,d)
        total+=sum(counter.values())
        minimum=min(minimum,margin)
        print(l,r,'by depth',sorted(counter.items()),'minimum',margin)
    print('intervals',total,'minimum',minimum,'of',P)
    print('normalized lower bound exceeds 1e-5')


if __name__=='__main__':
    main()
