"""Second-order coefficients of weighted Gaussian Simes rejection under pair collapse."""
import numpy as np
from scipy.special import ndtri
from scipy.optimize import linprog
from functools import lru_cache
from itertools import combinations,product
from math import comb

@lru_cache(None)
def enumer(m):
    ij=np.array(list(combinations(range(m),2)))
    I=np.r_[ij[:,0],ij[:,1]][:,None]
    J=np.r_[ij[:,1],ij[:,0]][:,None]
    others=np.array([[k for k in range(m) if k!=i and k!=j] for i,j in zip(I.ravel(),J.ravel())],dtype=int)
    X=np.array(list(product(range(3),repeat=m-2))).reshape(-1,m-2) if m>2 else np.empty((1,0))
    C,D=(X==0).astype(float),(X==1).astype(float)
    E=(X==2).astype(float)
    return I,J,others,C,D,C.sum(1),D.sum(1),E.sum(1)

def h(u):
    z=ndtri(u/2)
    return -np.sqrt(2/np.pi)*z*np.exp(-z**2/2)

def coeff(w):
    m=len(w)
    I,J,others,C,D,nC,nD,nE=enumer(m)
    u=w[I]+w[others]@C.T
    d=w[J]+w[others]@D.T
    v=u+d
    pr=u**nC*d**(nD-1)*w[J]*(1-w.sum())*(1-v)**(nE-1)
    if np.max(abs(pr.sum(axis=1)-1))>1e-6:raise ValueError((w,pr.sum(1)))
    cv=h(v)
    arr=.5*(w[I]*cv*(h(u)/u-cv/v)*pr).sum(1)
    n=len(arr)//2
    return arr[:n]+arr[n:]

def merging(w,i,j):
    m=len(w)
    def one(i,j):
        r=w.copy()
        r[i]+=w[j]
        a=coeff(np.delete(r,j))
        b=np.zeros(comb(m,2))
        ix=[k for k,e in enumerate(combinations(range(m),2)) if j not in e]
        b[ix]=a
        return b
    return np.array([one(i,j),one(j,i)])

def delta(w,i,j):
    return coeff(w)-merging(w,i,j)
def allbest(w,avg=False):
    m=len(w)
    sh=coeff(w)
    arr=[]
    for i,j in combinations(range(m),2):
        z=sh-merging(w,i,j)
        if avg: arr.append(np.average(z,axis=0,weights=[w[i],w[j]]))
        else: arr.extend(z)
    A=np.array(arr)
    n=A.shape[1]
    res=linprog(np.r_[np.zeros(n),1.],A_ub=np.c_[A/np.max(A),-np.ones(len(A))],b_ub=np.zeros(len(A)),A_eq=[np.r_[np.ones(n),0]],b_eq=[1],bounds=[(0,1)]*n+[(None,None)],method='highs')
    return res.fun,res.x
if __name__=='__main__':
    rng=np.random.default_rng(20262)
    for m in range(3,9):
        best=1000
        for trial in range(500 if m<7 else 70):
            w=rng.dirichlet(np.ones(m)*1.5)*rng.uniform(.015,.998)
            if w.min()<1e-6:continue
            z=delta(w,0,1)
            gap=np.average(z,axis=0,weights=w[:2])
            v=(gap[0]+np.minimum(gap[1:],0).sum())/gap[0]
            if v<best:
                best=v
                example=w,gap/gap[0]
            if trial<40:
                cost,r=allbest(w,avg=True)
                if cost<-1e-6:
                    print('no average merge',m,cost,r,w,allbest(w,False),flush=True)
                    break
        print(m,best,example,flush=True)
