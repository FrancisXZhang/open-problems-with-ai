"""Rank-one cross-covariance. Uses the Hermite integral enclosures for the star."""
from check_star_bernstein import (A,ctx,P,column,need,terms,floor,cap,unit,Path,
                                 Counter,tempfile,subprocess,os,Rat)


def data(l,r,n,q):
    cols,base=zip(*(column(l,r,j,n) for j in (4,3,2,1)))
    H=n+1
    both=[cap(t,(A(4)/5)/A(2*((H+1)//2)-1).sqrt()) for t in base]
    W=sum(c*both[i]*both[j]*base[k]*base[t] for (i,j,k,t),c in terms)
    s=A(q.numerator)/q.denominator
    tail=-floor(-P*s**n*W/(1-s)/(A.pi()*H).sqrt())
    rows=[' '.join(str(y) for pair in row for y in pair) for row in zip(*cols)]
    return f'{n} {q.numerator} {q.denominator}'+'\n'+'\n'.join(rows)+f'\n{tail}\n'


def cover(proc,n,q):
    st=[(50000,999900,0)]
    counts=Counter()
    margin=P
    while st:
        l,r,d=st.pop()
        proc.stdin.write(data(l,r,n,q))
        proc.stdin.flush()
        layers,smallest,last=map(int,proc.stdout.readline().split())
        if layers==n and smallest>0:
            margin=min(margin,smallest)
            counts[d]+=1
        else:
            need(r-l>=2,l,r,layers)
            m=(l+r)//2
            st.extend(((l,m,d+1),(m,r,d+1)))
    print('rank-one pairs, squared norm at most',q,'degree',n)
    print('levels',50000,999900,'of',unit,'intervals',sum(counts.values()),'by depth',sorted(counts.items()))
    print('minimum normalized bound',margin,'of',P)


def run(n,q):
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'pairs'
        src=Path(__file__).resolve().with_name('rank_one_pairs.cpp')
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(src),'-o',str(exe)],check=True)
        with subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as p:
            cover(p,n,q)
            p.stdin.close()
            need(p.wait()==0)


if __name__=='__main__':
    run(284,Rat(49,50))
