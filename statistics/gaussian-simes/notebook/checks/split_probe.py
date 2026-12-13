"""For rank-two designs, replace one component by an independent test."""
import numpy as np
from scipy.special import ndtri
from math import pi
def radii(x,w,n):
    theta=(np.arange(n)+.5)*pi/n
    c=np.cos(theta[:,None]-x)**2
    j=np.argsort(-c,axis=1)
    d=np.take_along_axis(c,j,axis=1)
    v=w[j]
    q=-.5/np.maximum(d,1e-80)
    return q,v
def ind_gaps(x,w,n=1024):
    q,v=radii(x,w,n)
    f=np.exp((q*ndtri(.5*v.cumsum(1))**2).max(1)).mean()
    ans=[]
    for i in range(len(w)):
        q,v=radii(np.delete(x,i),np.delete(w,i),n)
        cw=v.cumsum(1)
        p=np.exp((q*ndtri(.5*cw)**2).max(1))
        b=np.maximum.accumulate(np.exp(q*ndtri(.5*(cw+w[i]))**2)[:,::-1],axis=1)[:,::-1]
        ans.append(np.mean(p+(1-p)*w[i]+(v*np.maximum(b-p[:,None],0)).sum(1))-f)
    return f,np.array(ans)
if __name__=='__main__':
    rng=np.random.default_rng(1024)
    for m in range(3,9):
        for equal in [True,False]:
            minmax=2
            for i in range(400):
                angles=pi*rng.random(m)
                w=rng.uniform(.02,.995)*(np.ones(m)/m if equal else rng.dirichlet(np.ones(m)))
                f,g=ind_gaps(angles,w,384)
                if g.max()<minmax:
                    f,g=ind_gaps(angles,w,8000)
                    if g.max()<minmax:
                        minmax=g.max()
                        z=f,g,angles/pi,w
                        if minmax<-.00001:break
            print(m,equal,minmax,z,flush=True)
