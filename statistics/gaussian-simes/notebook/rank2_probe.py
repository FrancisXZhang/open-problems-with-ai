"""Exploratory polar quadrature of Simes rank increments in rank two.
Large arrays are chunked by configuration. No sampled rejection decisions.
"""
import numpy as np
from scipy.special import ndtri
from math import pi

def parts(angles,alpha,n=4096):
    m=len(angles)
    theta=pi*(np.arange(n)+0.5)/n
    c=np.maximum(np.cos(theta[:,None]-np.asarray(angles))**2,1e-200)
    c.sort(axis=1)
    c=c[:,::-1]
    k=np.arange(1,m+1)
    z2=ndtri(alpha*k/(2*m))**2
    ranks=np.exp(-z2/(2*c))
    B=np.maximum.accumulate(ranks[:,::-1],axis=1)[:,::-1]
    def shares(j):
        return np.mean(np.sum(np.minimum(B[:,j,None],np.exp(-.5*z2[j-1]/c))/(j)-
                              np.minimum(B[:,j,None],np.exp(-.5*z2[j]/c))/(j+1),axis=1))
    return np.mean(B[:,0]),np.array([shares(j) for j in k[1:]-1])

if __name__=='__main__':
    rng=np.random.default_rng(3816)
    for m in [3,4,5,6,8]:
        lo=1
        for trial in range(420):
            a=rng.uniform(.015,.995)
            x=pi*rng.random(m)
            rate,d=parts(x,a,400)
            if d.min()<lo and d.min()<-1e-5:
                rate,d=parts(x,a,3200)
                if d.min()<lo:
                    lo=d.min()
                    rec=[x/pi,a,rate,d,a-rate-d.sum()]
        print(m,lo,rec if lo<0 else 'none',flush=True)
