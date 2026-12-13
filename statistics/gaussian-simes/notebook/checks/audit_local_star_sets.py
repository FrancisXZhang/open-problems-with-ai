"""Finite checks of the deterministic comparisons in the local star proof.
0 means weak, +1 aligned strong, -1 opposed strong. No PSD assumption.
"""
from fractions import Fraction as Q
from itertools import combinations,product
from math import comb

def verify_graph(n):
    ed=list(combinations(range(n),2))
    vertices=set(range(n))
    triples=list(combinations(range(n),3))
    seen=0
    for labels in product((-1,0,1),repeat=len(ed)):
        strong={p for p,r in zip(ed,labels) if r}
        bad={p for p,r in zip(ed,labels) if r!=1}
        def mixed(T):
            sides=tuple(combinations(T,2))
            return any(p in strong for p in sides) and any(p in bad for p in sides)
        total=sum(map(mixed,triples))
        assert len(strong)*len(bad)<=36*n*total
        for i,j in bad:
            if not strong:continue
            adj={v for v in vertices-{i,j} if mixed(tuple(sorted((i,j,v))))}
            outside={(u,v) for u,v in strong if {i,j}.isdisjoint((u,v)) and not adj.intersection((u,v))}
            assert len(strong)<=n*len(adj)*3+len(outside)
        seen+=1
    print('labelled graphs on',n,'vertices',seen)

def check_weights(w):
    n=len(w)
    V=(1<<n)-1
    masks=range(1<<n)
    def members(A):
        return [i for i in range(n) if (A>>i)&1]
    m=[members(A) for A in masks]
    wt=[sum(w[i] for i in m[A]) for A in masks]
    levels=sorted(set(wt)-{0})+[sum(w)+1]
    ed=list(combinations(range(n),2))
    edges=[(i,j,(1<<i)|(1<<j)) for i,j in ed]
    graphs=[]
    for labs in product((-1,0,1),repeat=len(ed)):
        pos=[1<<i for i in range(n)]
        strong=[];weak=[];bad=[]
        for (i,j,a),r in zip(edges,labs):
            if r==1:pos[i]|=1<<j;pos[j]|=1<<i
            else:bad.append(a)
            (strong if r else weak).append(a)
        graphs.append((pos,strong,bad))
    count=0
    for vals in product(levels,repeat=n):
        S=[0]*(V+1)
        for A in range(1,V+1):
            if max(vals[i] for i in m[A])<=wt[A]:
                S[A]=A
            else:
                for i in m[A]:S[A]|=S[A^(1<<i)]
        assert all(S[A]&~A==0 for A in masks)
        B=[int(bool(s)) for s in S]
        for i in range(n):
            for A in masks:
                if (A>>i)&1:B[A]-=B[A^(1<<i)]
        q=S[V]
        k=len(m[q])
        assert all(B[A]==0 or A&~q==0 for A in masks)
        shares=[{P:Q(w[i],wt[S[P]]) if S[P]&(1<<i) else 0 for P in masks if P&(1<<i)} for i in range(n)]
        singleton=[int(vals[i]<=w[i]) for i in range(n)]
        for pos,strong,bad in graphs:
            L=sum(shares[i][P] for i,P in enumerate(pos))
            r=int(k>0)-L-sum(B[p] for p in bad)
            if k<=2:assert r==0
            if not any(p&~q==0 for p in strong):
                assert r==sum(B[A] for A in masks if len(m[A])>=3)
                assert L==sum(singleton)
            if k>=3:
                a=sum(wt[p] for p in bad if p&~q==0)
                b=sum(int(all(singleton[i] for i in m[p])) for p in bad)
                assert r<=Q(a,wt[q])+b
            count+=1
    print('weights',*w,'threshold cells',len(levels)**n,'graph and threshold cases',count)

if __name__=='__main__':
    for n in (3,4,5):verify_graph(n)
    for w in [(1,2,4),(1,1,1,1),(1,1,2,2)]:check_weights(w)
