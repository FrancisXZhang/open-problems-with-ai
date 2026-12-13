"""Rank-two weighted Gaussian Simes shares and size, angular quadrature."""
import numpy as np
from scipy.special import ndtri
from math import pi

def point_shares(angles,masses,theta):
    w=np.array(masses)
    c=np.maximum(np.cos(theta[:,None]-np.array(angles))**2,1e-220)
    s=np.argsort(-c,axis=1)
    sortedc=np.take_along_axis(c,s,axis=1)
    cum=w[s].cumsum(axis=1)
    vals=np.exp(-ndtri(cum*.5)**2/(2*sortedc))
    b=np.maximum.accumulate(vals[:,::-1],axis=1)[:,::-1]
    cuts=np.c_[b,np.zeros(len(s))]
    pieces=(cuts[:,:-1]-cuts[:,1:])/cum
    f=np.cumsum(pieces[:,::-1],axis=1)[:,::-1]
    scaled=np.empty_like(f)
    np.put_along_axis(scaled,s,f,axis=1)
    return scaled
def shares(x,w,n=2048):
    theta=pi*(np.arange(n)+.5)/n
    return point_shares(x,w,theta).mean(axis=0)
if __name__=='__main__':
    rng=np.random.default_rng(27761)
    for m in range(3,8):
        for equal in [True,False]:
            best=-1
            for k in range(1000):
                x=rng.random(m)*pi
                a=rng.uniform(.03,.985)
                w=a*(np.ones(m)/m if equal else rng.dirichlet(np.ones(m)))
                sh=shares(x,w,480)
                if sh.max()-1>best:
                    sh=shares(x,w,8000)
                    if sh.max()-1>best:
                        best=sh.max()-1
                        z=x/pi,w,sh
            print(m,equal,best,z,flush=True)
