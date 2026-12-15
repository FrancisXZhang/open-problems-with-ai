"""Cross-checks of the two-pair proofs. Finite checks supplement the analysis."""
from itertools import product,combinations_with_replacement
from functools import lru_cache
from fractions import Fraction as F
from math import factorial,comb
from pathlib import Path
import subprocess,tempfile,os
import check_pair_extension as ext
import check_star_bernstein as base
from audit_star_bridge import truth_tables,ok,add,down,product as interval_product
from check_star_bernstein import need,V,P,unit,A


def tensor(ind):
    # Direct expansion of accepted bins, ordered by increasing absolute value.
    return sum((-1)**sum(z) for z in product((0,1),repeat=4)
               if ok([4-i-j for i,j in zip(ind,z)]))


def classes():
    labels=list(combinations_with_replacement(range(5),2))
    rows={}
    for a in labels:
        row=tuple(b for b in labels if ok(a+b))
        if row:
            rows.setdefault(row,[]).append(a)
    need(list(rows.values())==[[(1,2),(2,2)],[(1,3)],[(1,4)],
                               [(2,3),(3,3)],[(2,4)],[(3,4),(4,4)]])
    need(all(tensor(s)==base.tensor(s) for s in product(range(4),repeat=4)))
    print('nonzero row classes',len(rows),'tensor entries',4**4)


def expansion():
    # Extract even degrees from exp(sum x_i y_j) by enumerating edge counts.
    checked=0
    for n in range(1,16):
        for i,j in product(range(n+1),repeat=2):
            deg=i,n-i,j,n-j
            val=F(0)
            for a in range(2*min(i,j)+1):
                b,c=2*i-a,2*j-a
                d=2*n-a-b-c
                if d>=0:
                    val+=F(1,factorial(a)*factorial(b)*factorial(c)*factorial(d))
            for k in deg:
                val*=F(factorial(2*k),2**k*factorial(k))
            need(val==F(comb(2*n,n)*comb(n,i)*comb(n,j),4**n))
            checked+=1
    print('coefficients by edge counts',checked)


def recurrence(p,l,r,n,Q,compressed):
    text,_=ext.improved(l,r,n,Q)
    lines=text.splitlines()
    # The short truncations test finite recurrence only.
    p.stdin.write('\n'.join(lines[:-1])+'\n0\n')
    p.stdin.flush()
    got=tuple(map(int,p.stdout.readline().split()))
    rows=[]
    for line in lines[1:-1]:
        t=list(map(int,line.split()))
        rows.append(tuple(zip(t[::2],t[1::2])))
    indices=list(combinations_with_replacement(range(4),2) if compressed
                 else product(range(4),repeat=2))
    table={(x,y):tensor(x+y) for x in indices for y in indices}
    @lru_cache(None)
    def pair(i,j,ab):
        a,b=ab
        value=interval_product(rows[i][a],rows[j][b])
        if compressed and a!=b:
            value=add(value,interval_product(rows[i][b],rows[j][a]))
        return down(value,V)
    @lru_cache(None)
    def bound(h,i,j):
        a,b,c,d=(h-i,h-j,i,j) if compressed else (i,h-i,j,h-j)
        val=0
        for x in indices:
            u=(0,0)
            for y in indices:
                t=table[x,y]
                if t:
                    u=add(u,interval_product((t,t),pair(c,d,y)))
            val+=interval_product(pair(a,b,x),u)[0]
        return val
    prev={(0,0):0}
    low=P
    w=(1<<49,)*2
    for h in range(1,n+1):
        now={}
        for i,j in product(range(h+1),repeat=2):
            parent=0
            for x,y in product((0,1),repeat=2):
                count=(i if x else h-i)*(j if y else h-j)
                if count:
                    parent+=count*prev[i-x,j-y]
            a,b=sorted((min(i,h-i),min(j,h-j)))
            z=bound(h,a,b)
            now[i,j]=parent//h**2+min(t*z for t in w)//2**62
        prev=now
        last=min(now.values())
        need(last>0)
        low=min(low,last)
        w=down(tuple(x*Q*(2*h+1) for x in w),unit*(2*h+2))
    need(got==(n,low,last),compressed,got,(n,low,last))
    return len(prev)


def compare():
    total=count=0
    with tempfile.TemporaryDirectory() as folder:
        for compressed in (False,True):
            if compressed:
                exe=ext.setup(folder)
            else:
                exe=str(Path(folder)/'direct')
                src=Path(__file__).resolve().with_name('rank_one_pairs.cpp')
                subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',
                                str(src),'-o',exe],check=True)
            with ext.open_pipe(exe) as proc:
                for l,r,q in ((50000,50240,992000),(681000,681330,995000),
                              (857000,857360,996500),(999895,999900,996000)):
                    for n in (8,13,20):
                        total+=recurrence(proc,l,r,n,q if compressed else 980000,compressed)
                        count+=1
                proc.stdin.close()
                need(proc.wait()==0)
    print('ordered recurrences',count,'final pairs of counts',total)


def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def transpose(a):
    return list(zip(*a))


def inverse(a):
    (x,y),(z,t)=a
    d=x*t-y*z
    need(d>0)
    return [[t/d,-y/d],[-z/d,x/d]]


def sub(a,b):
    return [[x-y for x,y in zip(row,col)] for row,col in zip(a,b)]


def moments():
    directions=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(5,13),F(12,13)),
                (F(24,25),F(7,25)),(F(119,169),F(120,169))]
    count=0
    for (b,u),(c,v),rho in product(directions,directions,(F(1,3),F(79,80),F(9999,10000))):
        need(b*b+u*u==c*c+v*v==1)
        s=rho*rho
        r=rho*b*c
        a=[[1,r],[r,1]]
        d=[[1,rho*u*v],[rho*u*v,1]]
        w=[[0,rho*u*c],[rho*b*v,0]]
        regression=mm(w,inverse(a))
        cov=sub(d,mm(regression,transpose(w)))
        need(cov[0][0]==(1-s*c*c)/(1-r*r) and cov[1][1]==(1-s*b*b)/(1-r*r))
        M=mm(mm(transpose(regression),inverse(cov)),regression)
        need(M[0][0]==s*b*b/(1-s)-r*r/(1-r*r))
        need(M[1][1]==s*c*c/(1-s)-r*r/(1-r*r))
        need(M[0][1]==M[1][0]==-r/(1-s)+r/(1-r*r))
        need(sum(map(sum,M))==s*(b-c)**2/(1-s)+2*s*b*c*(1-b*c)/((1+rho)*(1+r)))
        count+=1
    print('rational conditional covariance and mean checks',count)


def constants():
    h=(A(985)/1000).sqrt()
    e=A(1)/10**10
    q=A(1)/10000
    need(h-q/h*(1-h)-2*e>(A(123)/1000).cos())
    need(A(15)/1000+(q/h)**2<A(1)/20)
    need(1/(1+(1-e).sqrt())<A(3)/5)
    need(2*(e/2).sin()>3*e/5)
    need(16*e/A.pi()<A(1)/(625*10**6))
    need(16*e/A.pi()<(A(11266796)/10**12)/625)
    need((A(82)/1000)*(A(959)/1000+2*A(40).log())<(A(959)/1000)**2)
    print('merge and perturbation constants passed')


def spectrum():
    # Full counts including swaps, using rational arithmetic for the penalties.
    import check_pair_spectrum as sp
    from math import isqrt
    def up_root(x):
        return 1+isqrt(x.numerator*sp.scale**2//x.denominator)
    count=0
    for l,r in ((50000,50030),(271500,271900),(900000,900500),(999899,999900)):
        n=sp.degree
        vals=list(zip(*(base.column(l,r,k,n)[0] for k in (4,3,2,1))))
        q=F(81,100)
        for h in range(1,n+1):
            table=[sp.pair(vals[i],vals[h-i]) for i in range(h+1)]
            total=F(0)
            for i,j in product(range(h+1),repeat=2):
                u,v=sorted((min(i,h-i),min(j,h-j)))
                a,b=sp.contract(table[u][0],table[v][1])
                if h==1:
                    first=F(a,2*V**4)
                    continue
                z=max(0,-a) if i*j*(h-i)*(h-j)==0 else max(-a,b)
                factor=F(1)
                for d in (i,h-i,j,h-j):
                    factor*=F(comb(2*d,d),4**d)
                total+=factor*F(z,V**4)**2
                count+=1
            if h==1:
                value=first*sp.scale//1-up_root(F(6*r*(unit-l),unit**2))*q**n//1-1
            else:
                weight=max(F(1),F(h//2+1,4))
                value-=1+up_root(total*weight)*q**(h-1)//1
        need(value==sp.test(l,r) and value>sp.scale//10**6,l,r,value)
    print('full spectral sums on four intervals, ordered entries',count)


if __name__=='__main__':
    truth_tables()
    classes()
    expansion()
    moments()
    constants()
    compare()
    spectrum()
    print('OK')
