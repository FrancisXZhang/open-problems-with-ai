"""Angular quadrature for level derivative of weighted Simes acceptance ratio."""
from math import pi
import numpy as np
from scipy.special import ndtri,gammaincc,gammaln
def hazard(v,w,a):
    m,d=v.shape
    c=(v[:,0])**2 if d==1 else None
def integrand(c,w,a,d=2):
    order=np.argsort(-c,axis=1)
    v=np.take_along_axis(c,order,axis=1)
    s=w[order].cumsum(axis=1)
    z=-ndtri(.5*a*s)
    q=z**2/(2*np.maximum(v,1e-200))
    ix=np.argmin(q,axis=1)
    j=(np.arange(len(q)),ix)
    y=q[j]
    prob=gammaincc(d/2,y)
    deriv=np.exp((d/2)*np.log(y)-y-gammaln(d/2)+.5*np.log(2*pi)+.5*z[j]**2)*s[j]/z[j]
    return prob,deriv,1-prob-(1-a)*deriv
def rank2(x,w,a,n=2048):
    c=np.cos((pi*(np.arange(n)+.5)/n)[:,None]-x)**2
    return np.mean(integrand(c,w,a),axis=1)
if __name__=='__main__':
    rng=np.random.default_rng(6801)
    for m in [2,3,4,5,6,7,10,15]:
        for equal in [True,False]:
            best=2
            for i in range(1000):
                x=pi*rng.random(m)
                w=np.ones(m)/m if equal else rng.dirichlet(np.ones(m))
                a=rng.uniform(.01,.999)
                if rank2(x,w,a,768)[2]<min(best,0):
                    z=rank2(x,w,a,16384)
                    if z[2]<best:
                        best=z[2]
                        record=(x/pi,w,a,z)
                        if z[2]<-.001:break
            print(m,equal,best,record if best<-.00001 else '',flush=True)
