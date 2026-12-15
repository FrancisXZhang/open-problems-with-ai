"""Enclosures for the Bernstein recurrence. Python 3.10+, python-flint 0.9.0."""
from flint import arb as A,ctx
from itertools import product
from fractions import Fraction as Rat
import tempfile,subprocess,os
from pathlib import Path
from collections import Counter
ctx.prec=128
V=2**26
P=2**40
Z=2**52
unit=10**6


def need(ok,*data):
    if not ok:
        raise ArithmeticError(data)


def floor(x):
    v=x.floor().unique_fmpz()
    if v is None:
        raise ArithmeticError(x)
    return int(v)


def cap(x,y):
    return x if x<y else y


def tensor(iv):
    total=0
    for mask in product((0,1),repeat=4):
        seq=sorted(m+i for m,i in zip(mask,iv))
        if all(i>=v for i,v in enumerate(seq)):
            total+=(-1)**sum(mask)
    return total


terms=[(idx,abs(tensor(idx))) for idx in product(range(4),repeat=4) if tensor(idx)]
need(len(terms)==75)


def column(l,r,j,n):
    L=A(l)*j/(4*unit)
    R=A(r)*j/(4*unit)
    lo=A(2).sqrt()*(1-R).erfinv()
    hi=A(2).sqrt()*(1-L).erfinv()
    need(lo>0 and hi<3)
    center=floor((lo+hi)*(Z//2))
    radius=floor((hi-lo)*(Z//2))+3
    # Work at a dyadic point. Extra precision handles forward recurrence growth.
    ctx.prec=2*n+128
    x=A(center)/Z
    u=-x*x/2
    g=(2/A.pi()).sqrt()*u.exp()
    f=[A(0),-g*x]
    for i in range(1,n):
        f.append(((x*x-4*i+1)*f[i]-(2*i-2)*f[i-1])/(2*i+1))
    ctx.prec=128
    d=A(radius)/Z
    deriv=g
    values=[(V*(4*unit-r*j)//(4*unit),V-((V*l*j)//(4*unit)))]
    for i in range(1,n+1):
        v=f[i]+A(0)
        deriv=-x*v-deriv
        pad=d*cap(A(4)/5,abs(deriv)+d*A(2*i+1).sqrt()*2/5)
        values.append((max(-V,floor((v-pad)*V)),min(V,-floor(-(v+pad)*V))))
    base=cap(A(1),4*hi/5)
    return values,base


def data(l,r,n,q):
    columns,base=zip(*(column(l,r,j,n) for j in (4,3,2,1)))
    H=n+1
    main=[cap(b,A(4)/5/A(2*H-1).sqrt()) for b in base]
    other=[cap(b,A(4)/5/A(2*((H+2)//3)-1).sqrt()) for b in base]
    W=sum(c*main[i]*other[j]*base[k]*base[t] for (i,j,k,t),c in terms)
    # Central binomial factor <= 1/sqrt(pi*H).
    s=A(q.numerator)/q.denominator
    tail=-floor(-P*s**n/(1-s)*W/(A.pi()*H).sqrt())
    rows=[' '.join(str(y) for pair in row for y in pair) for row in zip(*columns)]
    return f'{n} {q.numerator} {q.denominator}'+'\n'+'\n'.join(rows)+f'\n{tail}\n'


def measure(process,l,r,n,q):
    msg=data(l,r,n,q)
    process.stdin.write(msg)
    process.stdin.flush()
    passed,weakest,last,tail=map(int,process.stdout.readline().split())
    return passed,weakest,last,tail


def build(d):
    exe=Path(d)/'bernstein'
    src=Path(__file__).resolve().with_name('star_bernstein.cpp')
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(src),'-o',str(exe)],check=True)
    return subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)


def run(n,q):
    with tempfile.TemporaryDirectory() as folder,build(folder) as proc:
        stack=[(50000,999900,0)]
        bydepth=Counter()
        minimum=P
        while stack:
            l,r,depth=stack.pop()
            steps,anygap,last,tail=measure(proc,l,r,n,q)
            if steps==n and last>tail:
                bydepth[depth]+=1
                minimum=min(minimum,anygap,last-tail)
            else:
                need(r-l>1,l,r,steps,anygap,last,tail)
                c=(l+r)//2
                stack.extend(((c,r,depth+1),(l,c,depth+1)))
        proc.stdin.close()
        need(proc.wait()==0)
    print('squared projection at most',q,'degree',n,'level bounds 50000 999900 of',unit)
    print('certified intervals',sum(bydepth.values()),'by depth',sorted(bydepth.items()))
    print('minimum lower bound after division by squared projection',minimum,'of',P)


if __name__=='__main__':
    run(540,Rat(99,100))
