"""Finite audits for notes 03-05. All checks here use exact integers or fractions.
They do not check the limiting probability estimates or settle Simes.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod
from random import Random

def check(ok,*items):
    if not ok:
        raise AssertionError(items)

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def trace(a):
    return sum(r[i] for i,r in enumerate(a))

def grid_paths():
    count=0
    for n in range(1,514):
        N=1<<(n-1).bit_length()
        steps=[1<<k for k in range(N.bit_length()-1)]
        # Dyadic increments are disjoint in each layer. Paths need only
        # one increment per layer; none of the positive paths uses index 0.
        for j in range(1,n+1):
            k=j
            for b in steps:
                check(k%b==0,'grid not aligned',j,k,b)
                if k%(2*b):
                    check(b<=k<k+b<=N,'left or right endpoint',k,b,N)
                    k+=b
            check(k==N,'path not complete',n,j,k,N)
            count+=1
    print('PASS 04.3  positive grid paths:',count)

def gram_audit():
    rng=Random(31539492)
    count=0
    for m in [2,3,4,5,7]:
        for _ in range(22):
            d=rng.randrange(2,6)
            X=[[rng.randrange(-3,4) for _ in range(d)] for _ in range(m)]
            X[0][0]=1
            v=[row+[rng.randrange(-5,6)] for row in X]
            B=[[dot(u,z) for u in v] for z in v]
            R=[[dot(u,z) for u in X] for z in X]
            T=mm(list(zip(*X)),X) # second moment with the factor 1/m omitted
            T2=mm(T,T)
            tau=trace(T2)
            check(tau==sum(z*z for row in R for z in row),'trace relation')
            C=max(abs(B[i][j]) for i,j in combinations(range(m),2))
            L=max(B[i][i] for i in range(m))
            # Row bound (2) with all deterministic subsets and varying diagonals <=L.
            frob=sum(z*z for row in B for z in row)
            for mask in range(1<<m):
                h=mask.bit_count()
                sub=sum(z*z for i,row in enumerate(B) if (mask>>i)&1 for z in row)
                check(sub**2<=(C*C*h*h+L*L*h)*frob,'restricted trace')
                count+=1
            # Gaussian moment recurrence from log det(I-2tT^2)^{-1/2}.
            tpow=T2
            moments=[1]
            traces=[0]
            double=1
            for k in range(1,7):
                traces.append(trace(tpow))
                tpow=mm(tpow,T2)
                moment=sum((2**(j-1))*prod(range(k-j+1,k))*traces[j]*moments[k-j]
                           for j in range(1,k+1))
                moments.append(moment)
                double*=2*k-1
                sumR=sum(z**(2*k) for row in R for z in row)
                sumB=sum(z**(2*k) for row in B for z in row)
                left=sum(dot(row,[dot(a,row) for a in T])**k for row in X)
                check(sumR<=sumB,'Schur comparison',m,k)
                check(left*m**(k-1)>=tau**k,'Jensen',m,k)
                check(sumR*moment>=double*left**2,'Wick bound',m,k)
                if k==1:
                    check(sumR*moment==double*left**2,'equality at order 2')
                count+=3
    print('PASS 04.1, 05.1  Schur powers, moments, row bounds:',count)

def canonical(edges):
    labels={}
    return tuple(tuple(labels.setdefault(i,len(labels)) for i in edge) for edge in edges)

def triple_patterns():
    pats=set()
    for j,k,u,v in product(range(5),repeat=4):
        if 0 in (j,k) or u==v or (j==k and set((u,v))=={0,j}):
            continue
        pats.add(canonical(((0,j),(0,k),(u,v))))
    count=0
    for edges in pats:
        d=len(set(sum(edges,())))
        deg=[sum(i in pair for pair in edges) for i in range(d)]
        check(1 in deg or (d==3 and set(deg)=={2}), 'not leaf or triangle',edges)
    for m in [2,3,4,5]:
        c=[[0]*m for _ in range(m)]
        for i,j in combinations(range(m),2):
            c[i][j]=c[j][i]=1+(11*i+17*j+3*m)%7
        r=max(map(sum,c))
        D=sum(z*z for row in c for z in row)
        for edges in pats:
            d=len(set(sum(edges,())))
            total=sum(prod(c[x[i]][x[j]] for i,j in edges) for x in product(range(m),repeat=d))
            check(total*m**3<=D*r*m**d, 'triple bound',edges,m)
            count+=1
    print('PASS 05.3  labeled edge patterns:',len(pats),'integer inequalities:',count)

def matching_bounds():
    # Worst case after p-1 prior choices, including the endpoints w=1000*p*q^2.
    count=0
    for q in range(2,64):
        for p in range(1,q+1):
            w0=1000*p*q*q
            for w in (w0,w0+1,2*w0,10**80+w0):
                check(F(w,4*q)-p+1 >= F(w,8*q),'marked tuple')
                check(F(w*(w-1),8*q*q)-2*(p-1)*w>=F(w*w,32*q*q),'disjoint edges')
                union=F(q,w)*F(w,4*q)+F(q*(q-1),w*(w-1))*F(w*(w-1),8*q*q)
                check(union<=F(3,8),'good tuple')
                count+=3
    print('PASS 05.2  tuple bounds at selected sizes:',count)

if __name__=='__main__':
    grid_paths()
    gram_audit()
    triple_patterns()
    matching_bounds()
