"""Floating rank-two exploration: attribute first successful rank to its last member."""
import numpy as np
from scipy.special import ndtri
from math import pi
def first(x,alpha,n=1024):
    m=len(x)
    theta=pi*(np.arange(n)+.5)/n
    c=np.maximum(np.cos(theta[:,None]-x)**2,1e-250)
    idx=np.argsort(-c,axis=1)
    z=ndtri((np.arange(m)+1)*(alpha/(2*m)))
    vals=np.exp(-.5*z**2/np.take_along_axis(c,idx,axis=1))
    running=np.maximum.accumulate(vals,axis=1)
    p=np.diff(running,axis=1,prepend=0)
    return np.bincount(idx.ravel(),p.ravel(),minlength=m)/n-alpha/m
if __name__=='__main__':
    rng=np.random.default_rng(442)
    for m in range(3,9):
        best=-np.inf
        for _ in range(500):
            x=rng.random(m)*pi
            a=rng.uniform(.02,.99)
            v=first(x,a,512)
            if v.max()>best:
                v=first(x,a,18000)
                if v.max()>best:
                    best=v.max()
                    z=x/pi,a,v
        print(m,best,z,flush=True)
