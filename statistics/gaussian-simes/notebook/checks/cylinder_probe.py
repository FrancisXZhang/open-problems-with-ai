"""Floating feasibility screen for positive cylinder certificates. No inference from solver alone."""
from itertools import combinations_with_replacement
from math import factorial,prod
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from collections import Counter
def screen(m):
    # Formal monomial basis: w_h is the average one-coordinate function 1{bin>h}. w_0=1.
    # iid expectation of symmetric functions determines them by polarization.
    b=Counter()
    for ranks in combinations_with_replacement(range(1,m+2),m):
        if any(r<=i for i,r in enumerate(ranks,1)):continue
        ways=factorial(m)//prod(factorial(k) for k in Counter(ranks).values())
        p=Counter({():-ways})
        for r in ranks:
            q=Counter()
            for v,c in p.items():
                q[tuple(sorted(v+(r-1,)))]+=c
                if r<=m:q[tuple(sorted(v+(r,)))]-=c
            p=q
        b.update(p)
    b[(0,)*m]+=1-m
    b[(0,)*(m-1)+(1,)]+=m
    keys=list(combinations_with_replacement(range(m+1),m))
    lookup={k:i for i,k in enumerate(keys)}
    cols=[];rows=[];vals=[];labels=[];bounds=[]
    for k in range(1,m):
        for w in combinations_with_replacement([r for r in range(m+1) if r!=k],m-1):
            for v,c in [(k-1,1),(k,-2),(k+1,1)]:
                cols.append(len(labels))
                rows.append(lookup[tuple(sorted(w+(v,)))])
                vals.append(c)
            labels.append((k,w))
            bounds.append((None if w[-1]==0 else 0,None))
    A=coo_matrix((vals,(rows,cols)),shape=(len(keys),len(labels)))
    y=np.array([b[k] for k in keys])
    ans=linprog(np.zeros(len(labels)),A_eq=A,b_eq=y,bounds=bounds,method='highs')
    print(m,A.shape,ans.message)
    if ans.success:
        print([(l,v) for l,v in zip(labels,ans.x) if abs(v)>1e-8][:40])
    elif m<=4:print([(k,b[k]) for k in keys if b[k]])
if __name__=='__main__':
    for m in range(2,8):screen(m)
