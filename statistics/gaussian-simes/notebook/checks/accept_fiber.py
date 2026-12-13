"""Rank two. Acceptance share with first coordinate fixed in [-a,a].
Other coordinates are parametrized by signed cotangents r.
"""
import numpy as np
from scipy.special import ndtri,ndtr
def fiber(x,r,w,alpha,details=False):
    # r of shape (m-1,), w full, x 1D array => examples pre-broadcasted x[...,None].
    x=np.asarray(x)[...,None]
    a=-ndtri(.5*alpha)
    m=w.shape[-1]
    z=lambda q:-ndtri(.5*alpha*q)
    y=r*x;u=np.sqrt(1+r*r)
    times=a*u-y
    v=2*ndtr(-times)
    # Given V>=0, find first crossing among all subsets.
    sh=np.broadcast_shapes(y.shape[:-1],w.shape[:-1])
    b=np.full(sh,np.inf)
    # alpha a may be scalar or array; arrays need extra axis
    for mask in range(1,1<<(m-1)):
        I=[j for j in range(m-1) if (mask>>j)&1]
        q=w[...,np.array(I)+1].sum(axis=-1)
        z1=-ndtri(.5*q*np.squeeze(alpha,axis=-1)) if np.ndim(alpha)>0 else z(q)
        cut=np.max(u[...,I]*np.asarray(z1)[...,None]-y[...,I],axis=-1)
        b=np.minimum(b,cut)
    F=2*ndtr(-b)
    idx=np.argsort(-v,axis=-1)
    v=np.take_along_axis(v,idx,axis=-1)
    sw=np.take_along_axis(np.broadcast_to(w[...,1:],idx.shape),idx,axis=-1)
    rem=w[...,0,None]+np.cumsum(sw[...,::-1],axis=-1)[...,::-1]-sw
    # With v in decreasing order, interval [v_(j+1),v_j] gets denominator 1-cum_j.
    share=1-v[...,0]+np.sum((v-np.maximum(np.concatenate([v[...,1:],np.zeros_like(v[...,0:1])],axis=-1),F[...,None])).clip(min=0)/rem,axis=-1)
    return (share,F,v,b,rem) if details else share
if __name__=='__main__':
    rng=np.random.default_rng(9853)
    for m in [2,3,4,5]:
        for scale in [.3,1,3]:
            n=12000
            r=rng.normal(size=(n,m-1))*scale
            w=rng.dirichlet(np.full(m,.65),size=n)
            a=rng.random(size=(n,1))*.994+.002
            x=-rng.random(n)*ndtri(a[:,0]/2)
            L=fiber(x,r,w,a);R=fiber(-x,r,w,a)
            y=(L+R)/2
            k=np.argmin(y)
            print(m,scale,'bad',sum(y<1-1e-7),y[k],x[k],r[k],w[k],a[k],flush=True)
