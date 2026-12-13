"""Reuse ordered projections to evaluate deletion size for many directions."""
from math import pi
import numpy as np
from scipy.special import ndtri,gammaincc
from scipy.stats import qmc
def stats(c,alpha,d=2):
    m=c.shape[-1]
    c=np.maximum(np.sort(c,axis=-1)[:,::-1],1e-240)
    q=ndtri(.5*alpha*np.arange(1,m+1)/m)**2
    r=ndtri(.5*alpha*np.arange(1,m)/(m-1))**2
    a=(q/c).min(axis=1)
    # deleting rank k, survivors 0..k-1 unshifted, k+1..m-1 shifted
    h=np.full((len(a),1),1e300)
    l=np.c_[h,np.minimum.accumulate(r/c[:,:-1],axis=1)]
    u=np.c_[np.minimum.accumulate((r/c[:,1:])[:,::-1],axis=1)[:,::-1],h]
    b=np.minimum(l,u)
    F=(lambda x:np.exp(-x/2)) if d==2 else (lambda x:gammaincc(d/2,x/2))
    return F(a),F(b)
def rank2(a,alpha,n=8192):
    c=np.cos((pi*(np.arange(n)+.5)/n)[:,None]-np.asarray(a))**2
    f,g=stats(c,alpha)
    t=np.empty_like(g)
    np.put_along_axis(t,np.argsort(-c,axis=1),g,axis=1)
    return f.mean(),t.mean(axis=0)-f.mean()
def hd(v,alpha,N=14,seed=333):
    m,d=v.shape
    z=ndtri(qmc.Sobol(d,scramble=True,seed=seed).random_base2(N))
    z/=np.linalg.norm(z,axis=1,keepdims=True)
    c=(z@v.T)**2
    f,g=stats(c,alpha,d)
    t=np.empty_like(g)
    np.put_along_axis(t,np.argsort(-c,axis=1),g,axis=1)
    return f.mean(),t.mean(axis=0)-f.mean()
if __name__=='__main__':
    for m in [3,4,5,6,7,8,9,10,12,16,20,30,50,80]:
        best=10
        for alpha in [.005,.025,.05,.1,.3,.4,.5,.6,.7,.8,.9,.92,.95,.99,.999]:
            f,g=rank2(pi*np.arange(m)/m,alpha,16384)
            if best>g.mean():
                best=g.mean()
                res=alpha,f,g.mean(),g.max()
        print(m,res,flush=True)
