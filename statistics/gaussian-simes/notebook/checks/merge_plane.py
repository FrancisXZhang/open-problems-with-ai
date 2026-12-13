"""Exploratory only. Planar merge with arbitrary masses. No interval bounds."""
import numpy as np
from scipy.special import ndtri
from math import pi
def matrix(x,n):
    theta=(np.arange(n)+.5)*pi/n
    c=np.cos(theta[:,None]-x)**2
    idx=np.argsort(-c,axis=1)
    return idx, -.5/np.maximum(np.take_along_axis(c,idx,axis=1),1e-250)
def sizes(x,w,alpha,n,pairs=None):
    s,c=matrix(x,n)
    def f(z):
        # removed slots can stay in the sorted vector: their radii are smaller
        ps=np.minimum(alpha,z[s].cumsum(axis=1)*alpha)*.5
        return np.exp(np.max(c*ndtri(ps)**2,axis=1)).mean()
    orig=f(w)
    if pairs is None:pairs=[(i,j) for i in range(len(w)) for j in range(i)]
    ret=[]
    for i,j in pairs:
        p=w[i]/(w[i]+w[j])
        a=w.copy();a[i]+=w[j];a[j]=0
        b=w.copy();b[j]+=w[i];b[i]=0
        m1=f(a);m2=f(b)
        ret.append([p*m1+(1-p)*m2-orig,max(m1,m2)-orig])
    return orig,np.array(ret)
def samples(m,rng):
    x=rng.random(m)*pi
    w=rng.dirichlet(np.ones(m)*rng.uniform(.5,4))
    alpha=rng.uniform(.002,.998)
    return x,w,alpha
if __name__=='__main__':
    rng=np.random.default_rng(917)
    for m in [3,4,5,6]:
        best=np.ones(3)
        for _ in range(500):
            x,w,a=samples(m,rng)
            pairs=[(i,j) for i in range(m) for j in range(i)]
            d=[abs((x[i]-x[j]+pi/2)%pi-pi/2) for i,j in pairs]
            idx=np.argmin([r/(w[i]+w[j]) for r,(i,j) in zip(d,pairs)])
            for n in [400,6000]:
                f,v=sizes(x,w,a,n,pairs)
                h=np.r_[v.max(axis=0),v[idx,0]]
                if not np.any(h<best):break
            if np.any(h<best):
                if h[0]<best[0]:z=x/pi,w,a,f,v
                if h[2]<best[2]:z2=x/pi,w,a,f,pairs[idx],v[idx]
                best=np.minimum(h,best)
        print(m,best,'all avg',z,'closest avg',z2,flush=True)
