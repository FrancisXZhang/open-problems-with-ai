"""Test a special case of closure under adding two dependent p-values. Exploration only."""
from independent_probe import checker,rej
import itertools
import numpy as np
from scipy.special import ndtri
from scipy.integrate import quad
def cop(N,r):
    u=np.arange(N+1)/N
    C=np.minimum.outer(u,u)
    if isinstance(r,int):
        a=r/N
        s=np.minimum(u,a)
        t=u-s
        C=np.outer(s,s)/a+np.outer(t,t)/(1-a)
    else:
        for i in range(1,N):
            for j in range(i,N):
                a,b=-ndtri([u[i]/2,u[j]/2])
                def der(d):
                    return (np.exp(-.5*(a*a+b*b-2*d*a*b)/(1-d*d))-np.exp(-.5*(a*a+b*b+2*d*a*b)/(1-d*d)))/np.pi/np.sqrt(1-d*d)
                C[i,j]=C[j,i]=u[i]*u[j]+quad(der,0,r)[0]
    return C
def probe(N,rhos,pqd=True,sym=True):
    X,solve=checker(N,sym=sym,pqd=pqd)
    Cs=np.array([cop(N,r) for r in rhos])
    best=np.zeros(len(rhos))
    good={}
    for a,b in itertools.product(range(1,N-3),repeat=2):
        if sym and a>b:continue
        R=rej(X,(a,b))
        def mass(s):
            return np.where((X[:,0]<=a+s)&(X[:,1]<=a+b+s) | (X[:,1]<=b+s)&(X[:,0]<=a+b+s) | ((X[:,0]<=a+b+s)&(X[:,1]<=a+b+s)),a+b,
                 a*(X[:,0]<=s+a)+b*(X[:,1]<=s+b))
        for s,t in itertools.combinations_with_replacement(range(1,N-a-b),2):
            if a+b+s+t>=N:continue
            x,y,z=s+mass(s),t+mass(t),s+t+mass(s+t)
            f=(x+y)/N+Cs[:,z,z]-Cs[:,x,z]-Cs[:,y,z]
            f[:,R]=1.
            for j,obj in enumerate(f):
                p=solve(obj)
                e=(p@obj-(a+b+s+t))/N
                if e>best[j]+1e-8:
                    best[j]=e
                    good[rhos[j]]=(a,b,s,t),p.reshape(N,N)
    print(N,sym,pqd,best,flush=True)
    return good
if __name__=='__main__':
    for N in range(5,11):
        rhos=[.3,.75,.96]+list(range(1,N))
        for pqd in [True,False]:
            res=probe(N,rhos,pqd)
            if res:print(res.keys(),next(iter(res.values())),flush=True)
