"""Floating-point screen for deleting one test and rescaling its surviving weights."""
import numpy as np
from math import pi
from weight_probe import integrator
from merge_local import coeff
from itertools import combinations
from scipy.optimize import linprog

def gaps(x,w,n=1024):
    a=w.sum()
    f=integrator(x,n)
    base=f(w)
    T=np.ones((len(w),len(w)))-np.eye(len(w))
    rows=T*w
    return base,np.array([f(a*row/row.sum())-base for row in rows])

def near_lp(w):
    m=len(w)
    row=coeff(w)
    allpairs=list(combinations(range(m),2))
    delta=[]
    for i in range(m):
        a=np.delete(w,i)
        a*=w.sum()/a.sum()
        d=row.copy()
        d[[k for k,e in enumerate(allpairs) if i not in e]]-=coeff(a)
        delta.append(d)
    A=np.array(delta)
    n=A.shape[1]
    res=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[A/np.max(A),-np.ones(len(A))],b_ub=np.zeros(len(A)),A_eq=[np.r_[np.ones(n),0]],b_eq=[1],bounds=[(0,1)]*n+[(None,None)],method='highs')
    return res.fun,res.x[:-1]
if __name__=='__main__':
    rng=np.random.default_rng(42001)
    for m in range(3,10):
        for equal in [True,False]:
            seen=set()
            for trial in range(350):
                x=pi*rng.random(m)
                w=rng.uniform(.005,.995)*(np.ones(m)/m if equal else rng.dirichlet(np.ones(m)))
                if trial<40 and m<=7 and 'lp' not in seen:
                    z=near_lp(w)
                    if z[0]<-1e-6:
                        print(m,equal,'LP fails',w,z,flush=True)
                        seen.add('lp')
                def tags(g):return {s for s,t in [('best',g.max()),('average',g.mean()),('mass',g@w),('inverse',(g*(w.sum()-w)).sum())] if t<-5e-6}
                f,g=gaps(x,w,384)
                if tags(g)-seen:
                    f,g=gaps(x,w,12000)
                    t=tags(g)-seen
                    if t:
                        print(m,equal,t,x/pi,w,f,g,flush=True)
                        seen|=t
                if 'best' in seen and trial>40:break
            print('done',m,equal,seen,flush=True)
