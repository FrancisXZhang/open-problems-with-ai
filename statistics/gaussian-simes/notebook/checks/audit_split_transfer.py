"""Small independent point checks for the continuous block certificates."""
from check_blocks import (A,ctx,need,Path,tempfile,subprocess,os,build,test,unit,V,labels,
                          product,comb,factorial,prod,permutations)
from check_pair_rotations import begin
from functools import lru_cache
ctx.prec=256


def check_rows(m,d):
    # Deadlines in {0,...,m}, now in increasing order of p-values.
    rows=set()
    for x in labels(range(m+1),d):
        slots=list(range(1,m+1))
        for i in x:
            choices=[v for v in slots if v<=i]
            if not choices:
                slots=None
                break
            slots.remove(max(choices))
        row=[]
        for y in labels(range(m+1),m-d):
            ok=all(t>=j+1 for j,t in enumerate(sorted(x+y)))
            need(ok==(slots is not None and all(v<=j for v,j in zip(slots,y))))
            if ok:
                row.append(y)
        if row:
            rows.add(tuple(row))
    need(len(rows)==comb(m,d))
    return len(rows)


def bins(m,n,u):
    # Unscaled bin masses via explicit probabilists' Hermite coefficients.
    out=[[A(1)-u]+[u/m]*(m-1)]
    for h in range(1,n+1):
        prev=A(0)
        row=[]
        for j in range(m):
            z=A(2).sqrt()*(1-u*(m-j)/m).erfinv()
            f=2*h-1
            H=sum((-1)**k*factorial(f)*z**(f-2*k)/
                  (2**k*factorial(k)*factorial(f-2*k)) for k in range(h))
            w=-(2/A.pi()).sqrt()*(-z*z/2).exp()*H/prod(range(1,2*h,2))
            row.append(w-prev)
            prev=w
        out.append(row)
    return out


def direct(m,s,masses):
    # Reveal the subset of *remaining* variables assigned to each bin.
    factors=[masses[h] for h in s]+[masses[0]]*(m-len(s))
    @lru_cache(None)
    def recur(j,free):
        if free==0:
            return A(1)
        if j==m:
            return A(0)
        r=A(0)
        part=free
        while True:
            left=free^part
            if left.bit_count()<=m-j-1:
                x=prod(factors[i][j] for i in range(m) if part&(1<<i))
                r+=x*recur(j+1,left)
            if not part:
                return r
            part=(part-1)&free
    return recur(0,(1<<m)-1)


def count(h,d):
    return [s for s in labels(range(h+1),d) if sum(s)==h]


def check(m,n,proc,registry,l,r):
    _,minimum,_,_=test(proc,l,r,m,n)
    out=list(map(int,proc.stdout.readline().split()))
    need(len(out)==2*len(registry)+m//2)
    u=A(l+r)/(2*unit)
    masses=bins(m,n,u)
    need((direct(m,(),masses)+u-1).contains(0))
    coeff={}
    for j,s in enumerate(registry):
        x=direct(m,s,masses)/(1-u)
        need(x*V>=out[2*j] and x*V<=out[2*j+1],m,s,x,out[2*j:2*j+2])
        coeff[s]=x
    q=A(289)/400
    for i in range(65):
        z=i*q/64
        value=sum(coeff[h,h]*comb(2*h,h)/4**h*z**(h-1) for h in range(1,n+1))
        need(value*V>minimum)
    for d in range(1,m//2+1):
        loss=A(0)
        for h in range(2,n+1):
            term=A(0)
            for x,y in product(count(h,d),count(h,m-d)):
                k=tuple(sorted(i for i in x+y if i))
                if len(k)==2:
                    continue
                v=coeff[k]
                if (h in x or h in y) and v>0:
                    continue
                a=len(set(permutations(x)))*len(set(permutations(y)))
                term+=v**2*a*prod(comb(2*j,j) for j in k)/4**(2*h)
            loss+=q**(h-1)*(term*len(count(h,d))/(d*(m-d))).sqrt()
        need(loss*V<out[2*len(registry)+d-1])
    return len(coeff)


def main():
    n=6
    with tempfile.TemporaryDirectory() as folder:
        exe=str(Path(folder)/'audit')
        src=Path(__file__).resolve().with_name('block_spectrum.cpp')
        subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17','-DAUDIT',str(src),'-o',exe],check=True)
        for m in (5,6):
            rows=[check_rows(m,d) for d in range(1,m//2+1)]
            registry=[]
            with begin(exe,build(m,n,registry)) as proc:
                values=[check(m,n,proc,registry,l,r) for l,r in
                        [(100000,101000),(33000000,33010000),(50000000,50000025),
                         (98700000,98710000),(99000000,99001000),(unit-1,unit)]]
                proc.stdin.close()
                need(proc.wait()==0)
            print(m,'nonempty row counts',rows,'degree',n,'boxes',len(values),'moment comparisons',sum(values))
    print('OK')


if __name__=='__main__':
    main()
