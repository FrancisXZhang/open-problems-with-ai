"""Floating cross-check for note 84. The collapsed value comes from a bivariate integral."""
from math import pi,exp,sqrt,cos,sin
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr, ndtri
from boundary_probe import incoming


def both(u,v,r):
    x=-ndtri(u/2)
    y=-ndtri(v/2)
    d=sqrt(1-r*r)
    def f(z):
        return sqrt(2/pi)*exp(-z*z/2)*(ndtr((r*z-y)/d)+ndtr((-r*z-y)/d))
    return quad(f,x,np.inf,epsabs=1e-14,epsrel=1e-13,limit=200)[0]


def test():
    # angles 0,delta will be replaced by angle 0, direction theta is unchanged
    n=0
    largest=0
    print('Floating only. alpha, last weight, theta, collapsed target, largest |difference|/sin(delta)')
    for alpha in (.05,.5,.998):
        for last,theta in ((.4,pi*.75),(.02,.35),(.93,1.01)):
            t=alpha*np.array([[.35*(1-last),.65*(1-last),last]])
            u=alpha*last
            target=both(u,alpha,cos(theta))-last*both(alpha,alpha,cos(theta))
            d=np.array([.001,.0002,.00004,.000008])
            r1=incoming(t.repeat(len(d),axis=0),np.c_[d,0*d+theta],64)
            r2=incoming(t[:,[1,0,2]].repeat(len(d),axis=0),np.c_[pi-d,theta-d],64)
            errors=abs(r1+r2-target)
            ratio=(errors/np.sin(d)).max()
            print(alpha,last,round(theta,5),round(target,11),round(ratio,10))
            largest=max(largest,ratio)
            n+=len(d)
    print("instances",n,"maximum normalized discrepancy",largest)
    assert largest<10

if __name__=="__main__":test()
