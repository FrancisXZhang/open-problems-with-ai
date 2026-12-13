"""LP exploration of independent composition of discretized Simes-valid laws.
All results are floating point unless separately certified. Domain p in 1,...,N.
"""
import numpy as np
import itertools
from scipy.optimize import linprog
def states(N,n):
    return np.array(list(itertools.product(range(1,N+1),repeat=n)))
def rej(p,w):
    p=np.asarray(p)
    d=p[...,None,:]<=p[..., :,None]
    # For each p_k, sum w with p_i<=p_k.
    return np.any((d @ w)>=p,axis=-1)
def checker(N,sym=True,pqd=False):
    X=states(N,2)
    eq=[(X[:,i]==q).astype(float) for i in range(2) for q in range(1,N+1)]
    E=list(np.ones(2*N))
    if sym:
        for i in range(N):
            for j in range(i):
                o=np.zeros((N,N));o[i,j]=1;o[j,i]=-1
                eq.append(o.ravel());E.append(0.)
    def C(i,j):
        return np.outer(np.clip(i-np.arange(N),0,1),np.clip(j-np.arange(N),0,1)).ravel()
    def diff(i,w):return C(w,w)-C(i,w)-C(w,w-i)
    A=[];b=[]
    for k in range(N):
        for j in range(1,k+1):
            for i in [0,1]:
                D=[diff(j,k+t) if i==0 else diff(k+t-j,k+t) for t in (0,.5,1)]
                for z in [D[0],D[2],2*D[1]-.5*(D[0]+D[2])]:
                    A.append(z);b.append(0.)
    if pqd:
        for i in range(1,N):
            for j in range(1,N):
                A.append(-C(i,j));b.append(-i*j/N)
    def solve(g):
        r=linprog(-g,A_ub=A,b_ub=b,A_eq=eq,b_eq=E,method='highs')
        if not r.success:raise ArithmeticError
        return r.x
    return X,solve

def checkbatch(N,pqd=False):
    X,solve=checker(N,pqd=pqd)
    rng=np.random.default_rng(43902)
    initial=[solve(rng.normal(size=len(X))) for _ in range(3)]
    P=np.concatenate((np.repeat(X,len(X),axis=0),np.tile(X,(len(X),1))),axis=1)
    best=0.
    for s,t in itertools.combinations_with_replacement(range(1,N//2),2):
        w=(s,s,t,t)
        if sum(w)>=N:continue
        M=rej(P,w).reshape(len(X),len(X)).astype(float)
        for b in initial:
            for _ in range(3):
                a=solve(M@b)
                b=solve(a@M)
            score=a@M@b-N*sum(w)
            if score>best+1e-6:
                best=score
                sol=w,a.reshape(N,N),b.reshape(N,N)
    print('done',N,pqd,best,flush=True)
    if best:return sol

if __name__=="__main__":
    print(checkbatch(5,pqd=True))
