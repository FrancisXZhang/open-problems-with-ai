"""Direct floating integrations of the two directed terms in note 97 for two leaves.
The tested sizes are outside the large-m assumptions. They test the formula only."""
from math import exp,pi,sqrt
from scipy.special import ndtr,ndtri,erfcx
from scipy.integrate import quad
from ridge_probe import direct
import numpy as np

def phi(x):return exp(-x*x/2)/sqrt(2*pi)
def z(q):return -ndtri(q/2)
def make_density(r,s,a,b):
    v=1-r*r
    std=sqrt((v-s*s)/v)
    def f(y):
        mean=s*y/v
        prob=ndtr((b-mean)/std)-ndtr((a-mean)/std)+ndtr((-a-mean)/std)-ndtr((-b-mean)/std)
        return prob*phi(y/sqrt(v))/sqrt(v)
    return f

def integrate(r,s,t):
    total=[0.,0.]
    for lo,hi,u,w in [(0,z(3*t),t,2*t),(z(3*t),z(2*t),t,3*t),(z(2*t),np.inf,2*t,3*t)]:
        f=make_density(r,s,lo,hi)
        y=z(w)
        def term(x,which):
            p=2*ndtr(-x)
            c=max(0.,1/max(u,p)-1/w)
            if which==0:return p*c*(f(y-r*x)-f(y+r*x))
            return sqrt(2*pi)*erfcx(x/sqrt(2))*c*phi(y)*(f(x-r*y)-f(x+r*y))
        for side in range(2):
            for a,b in [(y,z(u)),(z(u),np.inf)]:
                total[side]+=quad(term,a,b,args=(side,),epsabs=1e-13,epsrel=1e-12)[0]*t*r
    return np.array(total)

if __name__=="__main__":
    for r,s,level in [(.3,.4,.05),(.7,.65,.8),(.65,.6,.9999),(.5,-.2,.2),(.02,.99,.95)]:
        res=integrate(r,s,level/3)+integrate(s,r,level/3)
        direct_gap=level-direct(np.array([[1,0,r],[0,1,s],[r,s,1.]]),np.full(3,level/3),100)
        error=abs(sum(res)-direct_gap)
        if error>1e-10:raise ArithmeticError((r,s,level,res,direct_gap))
        print("r=%g s=%g alpha=%g leaves=%.11g hub=%.11g direct gap=%.11g difference=%.3g"%
            (r,s,level,*res,direct_gap,error))
