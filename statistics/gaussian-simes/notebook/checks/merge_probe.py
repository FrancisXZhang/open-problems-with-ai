"""Deterministic angular quadrature for probing a weighted merge step (not certified)."""
import numpy as np
from scipy.special import ndtri
from itertools import combinations
from weight_probe import integrator
from math import pi

def probe(x,w,n=2048):
    m=len(w)
    F=integrator(x,n)
    f=F(w)
    gaps=[]
    for i,j in combinations(range(m),2):
        tmp=w.copy()
        tmp[i]+=tmp[j]
        tmp[j]=0
        a=F(tmp)-f
        tmp[j]+=tmp[i]
        tmp[i]=0
        b=F(tmp)-f
        gaps.append([a,b,(w[i]*a+w[j]*b)/(w[i]+w[j]), abs(np.cos(x[i]-x[j]))])
    return f,np.array(gaps)
def demo():
    np.set_printoptions(precision=8,suppress=True)
    rng=np.random.default_rng(3005)
    for m in [3,4,5,6]:
        seen=set()
        for k in range(1200):
            x=pi*rng.random(m)
            alpha=rng.uniform(.02,.998)
            w=alpha*(np.ones(m)/m if k%3==0 else rng.dirichlet(3*np.ones(m)))
            def tags(g):
                t=g[np.argmax(g[:,3])]
                return {s for s,v in [('avg-min',np.min(g[:,2])),('best-min',np.min(np.max(g[:,:2],axis=1))),('near-avg',t[2]),('near-max',max(t[:2])),('avg-max',np.max(g[:,2])),('best-max',np.max(g[:,:2]))] if v<-1e-5}
            f,g=probe(x,w,384)
            if tags(g)-seen:
                f,g=probe(x,w,8192)
                diff=tags(g)-seen
                if diff:
                    print(m,k,diff,x/pi,w,f,g,flush=True)
                    seen.update(diff)
                    if 'best-max' in seen: break
        print('done',m,seen,flush=True)
if __name__=='__main__': demo()
