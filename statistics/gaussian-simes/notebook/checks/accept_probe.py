"""Rank-two angular integration of acceptance charges to the p-values above alpha.
Floating exploration with periodic quadrature, no rigorous enclosure.
"""
import numpy as np
from math import pi
from scipy.special import ndtri

def acc(x,w,a,n=1024):
    m=len(x);theta=(np.arange(n)+.5)*pi/n
    co=np.abs(np.cos(theta[:,None]-x))
    asc=co.argsort(axis=1)
    c=np.take_along_axis(co,asc,axis=1)
    mass=np.cumsum(w[asc],axis=1)
    z=-ndtri(.5*a*np.c_[np.ones(n),1-mass[:,:-1]])
    low=-ndtri(a*.5)
    boundary=np.max(np.exp(-.5*(z/np.maximum(c,1e-200))**2),axis=1)
    S=np.maximum(np.exp(-.5*(low/np.maximum(c,1e-200))**2),boundary[:,None])
    area=-np.diff(np.c_[np.ones(n),S[:,::-1]],axis=1)[:,::-1]
    vals=np.cumsum((area/mass)[:,::-1],axis=1)[:,::-1]
    Q=np.zeros_like(vals)
    np.put_along_axis(Q,asc,vals,axis=1)
    return Q.mean(axis=0)/(1-a)
if __name__=='__main__':
    rng=np.random.default_rng(771)
    for m in range(3,7):
        y=np.full(4,10.)
        for i in range(1500):
            x=rng.random(m)*pi
            w=rng.dirichlet(np.full(m,1.6))
            a=rng.uniform(.005,.98)
            j=int(a*4)
            v=acc(x,w,a,768)
            if v.min()<y[j]:
                v=acc(x,w,a,15000)
                if v.min()<y[j]:
                    y[j]=v.min()
                    if min(y)==y[j]:z=x/pi,w,a,v
        print(m,y,z,flush=True)
