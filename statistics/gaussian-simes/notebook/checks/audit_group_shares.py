"""Finite checks for Notes 244–246. Thresholds use integer weight units."""
from itertools import combinations, product
from math import lcm
from fractions import Fraction as Q

def check_graphs(groups,weights):
    g=len(groups)
    rows=range(g)
    allmask=(1<<g)-1
    masks=range(1<<g)
    edges=[(i,j,2**i+2**j) for i,j in combinations(rows,2)]
    W=[sum(weights[j] for j in G) for G in groups]
    cap=sum(W)
    scale=lcm(*range(1,cap+1))
    ix=[[i for i in rows if A>>i & 1] for A in masks]
    members=[[j for i in ix[A] for j in groups[i]] for A in masks]
    totals=[sum(W[i] for i in ix[A]) for A in masks]
    graphs=[]
    for lab in product((-1,0,1),repeat=len(edges)):
        stars=[1<<i for i in rows]
        bad=[]
        strong=[]
        for label,(i,j,p) in zip(lab,edges):
            if label:strong.append(p)
            if label==1:
                stars[i]|=1<<j
                stars[j]|=1<<i
            else:bad.append((i,j,p))
        graphs.append((stars,bad,strong))
    count=partial=0
    for p in product(range(1,cap+2), repeat=len(weights)):
        if any(max(p[j] for j in C)>2*min(p[j] for j in C) for C in groups):continue
        count+=1
        S=[]
        mass=[]
        for A in masks:
            T=members[A]
            while True:
                u=sum(weights[j] for j in T)
                sub=[j for j in T if p[j]<=u]
                if sub==T:break
                T=sub
            S.append(set(T))
            mass.append(u)
        I=[int(bool(s)) for s in S]
        B=I.copy()
        for i in rows:
            for A in masks:
                if A>>i & 1:B[A]-=B[A^(1<<i)]
        actual=S[allmask]
        touched=sum(1<<i for i in rows if actual.intersection(groups[i]))
        q=len(ix[touched])
        if mass[allmask]<totals[touched]:partial+=1
        assert mass[allmask]<=totals[touched]<=2*mass[allmask]
        for A in masks:
            if not B[A]:continue
            assert A & ~touched == 0
            assert all(p[groups[i][0]]<=2*totals[A] for i in ix[A])
        pay=[[sum(weights[j] for j in groups[i] if j in S[A])*scale//mass[A]
              if mass[A] else 0 for A in masks] for i in rows]
        for stars,bad,strong in graphs:
            L=sum(pay[i][stars[i]] for i in rows)
            miss=I[allmask]*scale-L
            err=miss-scale*sum(B[e] for _,_,e in bad)
            if q<=2:assert err==0
            if not any(e & ~touched == 0 for e in strong):
                assert L==scale*sum(I[1<<i] for i in rows)
                assert err==scale*sum(B[A] for A in masks if len(ix[A])>=3)
            if q:
                incidence=sum(totals[e] for _,_,e in bad if e & ~touched == 0)
                double=sum(I[1<<i]*I[1<<j] for i,j,_ in bad)
                assert miss*totals[touched]<=2*scale*incidence
                assert err*totals[touched]<=2*scale*incidence+scale*double*totals[touched]
    assert partial
    print('weights',*weights,'samples',count,'partial groups',partial,'with graphs',count*len(graphs))

def compare_cores():
    # Two groups, each with a representative, one more core member and an outlier.
    # weight data are (3,1,1), (2,1,1), and core deviation is measured in p units.
    w=(3,1,1,2,1,1)
    W=(5,4)
    delta=2
    checks=0
    def success(values,weights):
        t=sum(weights)
        while True:
            u=sum(wi for pi,wi in zip(values,weights) if pi<=t)
            if u==t:return bool(u)
            t=u
    sample=[v for v in product(range(1,11),repeat=3) if max(v)<=2*min(v)]
    for v,z in product(sample,repeat=2):
        p=v+z
        reps=(v[0],z[0])
        true=success(p,w)
        ideal=success(reps,W)
        if true==ideal:continue
        checks+=1
        width=max(abs(v[1]-v[0]),abs(z[1]-z[0]))
        assert any(abs(reps[i]-s)<=width+delta for i in (0,1) for s in (W[i],sum(W)))
    # The maximal successful set must include a core member.
    out=0
    for v,z in product(sample,repeat=2):
        p=v+z
        score=sum(w)
        while True:
            keep=[i for i,x in enumerate(p) if x<=score]
            value=sum(w[i] for i in keep)
            if value==score:break
            score=value
        if keep and set(keep)<={2,5}:
            out+=1
    assert checks>0 and out==0
    print('disagreements',checks,'all in strips','outlier-only maxima',out)

def scalars():
    U=Q(41,20)
    eta=Q(1,500)
    d=Q(3,1000)
    for k in range(2,12):
        gap=k-1-k*(k-1)*U*d-eta
        assert gap>Q(98,100)
        print('weak group order',k,'margin',gap)
    assert Q(18,10)**2>3 and 1-2*d*U>Q(98,100)
    assert 11>U+eta+5
    print('all exact comparisons passed')

if __name__=='__main__':
    check_graphs(((0,1),(2,),(3,)),(1,1,1,1))
    check_graphs(((0,1),(2,3),(4,)),(1,2,2,1,1))
    check_graphs(((0,1),(2,3),(4,)),(2,2,1,1,2))
    compare_cores()
    scalars()
