"""Rank-two Simes with positive masses. Floating angular quadrature only."""
import numpy as np
from scipy.special import ndtri
from math import pi

def integrator(angles,n):
    # phase jitter can be changed by rotating all angles
    theta=(np.arange(n)+.5)*pi/n
    c=np.cos(theta[:,None]-np.asarray(angles))**2
    j=(-c).argsort(axis=1)
    d=-0.5/np.maximum(np.take_along_axis(c,j,axis=1),1e-250)
    def evaluate(w):
        s=np.cumsum(w[j],axis=1)
        return np.exp(np.max(d*ndtri(.5*s)**2,axis=1)).mean()
    return evaluate

def probe(x,w,n=1024,h=.002):
    m=len(w)
    F=integrator(x,n)
    f=F(w)
    h=min(h,w.min()*.2)
    curvature=[]
    grad=[]
    err=0
    for i in range(m):
        for j in range(i+1,m):
            v=np.zeros(m)
            v[i]=h
            v[j]=-h
            l,r=F(w-v),F(w+v)
            cur=(r+l-2*f)/h**2
            curvature.append(cur)
            grad.append((r-l)/(2*h))
            err+=w[i]*w[j]*cur
    return f,np.array(curvature),np.array(grad),err

if __name__=='__main__':
    rng=np.random.default_rng(38161)
    for m in [3,4,5]:
        seen=set()
        for k in range(2000):
            x=rng.uniform(0,pi,size=m)
            w=rng.dirichlet(2*np.ones(m))*rng.uniform(.05,.995)
            f,c,g,e=probe(x,w,768,h=.01)
            if c.min()<-.03 and 'min' not in seen or e<-.001 and 'trace' not in seen or c.max()<-.03:
                f,c,g,e=probe(x,w,8192,h=.003)
                tags={name for name,yes in [('min',c.min()<-.03),('trace',e<-.001),('max',c.max()<-.03)] if yes}
                if tags-seen:
                    print(m,k,tags,x/pi,w,f,c,g,e,flush=True)
                    seen|=tags
                    if 'max' in seen:
                        break
        print('done',m,seen,flush=True)
