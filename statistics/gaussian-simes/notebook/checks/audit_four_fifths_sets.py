"""Finite deterministic tests for the 4/5 draft. No Gaussian law is used.
Mass units are positive integers. The p coordinates measure p_i / alpha
in the same units. The extra endpoint represents a value above all cutoffs.
"""
from itertools import combinations, product
from fractions import Fraction as F
from collections import Counter
from math import lcm

def data(w):
    n=len(w)
    group={t:tuple(i for i in range(n) if t>>i&1) for t in range(1<<n)}
    mass={t:sum(w[i] for i in s) for t,s in group.items()}
    parts={t:[u for u in group if u&t==u and u] for t in group}
    return group,mass,parts

def signed(w):
    group,mass,parts=data(w)
    eligible=[t for t in group if len(group[t])>=3]
    found=Counter()
    for p in product(range(1,sum(w)+2),repeat=len(w)):
        works={t:all(p[i]<=mass[t] for i in s) and t!=0 for t,s in group.items()}
        A={t:int(any(works[u] for u in parts[t])) for t in group}
        B=A.copy()
        for i in range(len(w)):
            for t in group:
                if t>>i&1:
                    B[t]-=B[t^(1<<i)]
        found['cells']+=1
        for t in eligible:
            if B[t]==0:
                continue
            s=group[t]
            top=max(s,key=lambda j:w[j])
            L=w[top]
            if p[top]<=L:
                u=t^(1<<top)
                assert B[t]==-B[u]!=0
                found['remove']+=1
            else:
                u=t
                assert p[top]<=L+max(w[j] for j in s if j!=top)*(len(s)-1)
            assert all(p[j]<=mass[u] for j in group[u])
            S=min(w[j] for j in group[u])
            hits=[(m,j) for m in parts[u] for j in group[m]
                  if mass[m]-S<p[j]<=mass[m]]
            assert hits
            found['short']+=1
            if all(mass[m]<2*S for m,j in hits):
                found['at_zero']+=1
            if u==t and all(j!=top for m,j in hits):
                found['two_bands']+=1
    print('support',w,dict(sorted(found.items())),flush=True)
    return found

def relaxed(w):
    # p_i / p'_i = (2w_i+1)/(2w_i), so eta_i*w_i=1/2.
    group,mass,parts=data(w)
    W=sum(w)
    base=lcm(*(2*j*(2*j+1) for j in w))
    cells=[]
    for i,m in enumerate(w):
        cuts={W*base}
        for t in group:
            if t>>i&1:
                cuts.update([mass[t]*base,mass[t]*base*(2*m+1)//(2*m)])
        cells.append([(x,x*2*m//(2*m+1)) for x in sorted(cuts|{max(cuts)+base})])
    # Verify that the common unit made every division exact, even at ties.
    assert all(q*(2*w[i]+1)==p*(2*w[i]) for i,a in enumerate(cells) for p,q in a)
    ordered=sorted((t for t in group if t),key=lambda t:len(group[t]))
    stats=Counter()
    for sample in product(*cells):
        stats['cells']+=1
        if any(all(sample[i][0]<=base*mass[t] for i in group[t]) for t in ordered):
            continue
        ok=[t for t in ordered if len(group[t])>=2 and
            all(sample[i][1]<=base*mass[t] for i in group[t])]
        if not ok:continue
        k=len(group[ok[0]])
        stats['loss'+str(k)]+=1
        for t in ok:
            J=group[t]
            if len(J)>k:break
            Q=mass[t]
            crossing=[i for i in J if sample[i][0]>base*Q]
            assert crossing
            for i in crossing:
                if k==2:
                    j=next(j for j in J if i!=j)
                    assert base*w[j]<sample[j][0]<=base*(w[j]+2*w[i])
                else:
                    assert any(sample[j][1]>base*(Q-w[i]) for j in J if j!=i)
            if k==2:continue
            a,b,*rest=sorted(J,key=lambda i:-w[i])
            if 4*w[a]<Q:
                stats['diffuse']+=1
                scale=F(W)
                while scale>=2*Q:scale/=2
                assert F(1000)*sum(w[i]*w[j]*w[l] for i,j,l in combinations(J,3))>=scale**3
            else:
                stats['leader']+=1
                u=max(sample[a][1],sample[b][1])-base*(w[a]+w[b])
                assert u>0
                assert sum(w[j]*base for j in rest)>=max(base*min(w),u)
    print('relaxation',w,dict(sorted(stats.items())),flush=True)
    return stats

if __name__=='__main__':
    cases=[(1,2,3,5),(1,1,1,1,1),(1,1,1,2,3)]
    a=sum((signed(w) for w in cases),Counter())
    b=sum((relaxed(w) for w in cases),Counter())
    assert min(a['remove'],a['two_bands'],a['at_zero'],b['leader'],b['diffuse'])>0
    print('total support cells',a['cells'],'total relaxation cells',b['cells'])
