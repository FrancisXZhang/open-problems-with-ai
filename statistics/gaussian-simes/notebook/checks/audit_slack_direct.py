"""Second certificate for Note 249. Rational precomputation then direct interval evaluation.
All arrays of lower bounds are signed 64-bit integers scaled by 10^9.
"""
from math import isqrt, floor
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
F=10**9
G=Q(14,15)
U=1+G
Y=Q(7,4)
D=Q(1,300000)
N=9000

def d(x,r):
    low=Q(isqrt(floor(U*F*F)),F)
    high=Q(1+isqrt(floor(x*F*F)),F)
    return x-max(0,high-r*low)**2/(1-r*r)

def make():
    for j in range(N*95//100):
        r,R=Q(j,N),Q(j+1,N)
        p=d(1+r*r,r)-R*R
        a=d(1,r)
        body=[p,a]
        for x in (U,Y):
            c=min(G/3,x*r*r/(1+r*r)+(U-x)/3)
            b=min(a+G/3,d(x,r)+(U-x)/3)
            body.extend((c,b))
        yield [floor(w*F) for w in body]
P,A,C,B,C0,B0=np.array(list(make()),dtype=np.int64).T
I=np.arange(len(P),dtype=np.int64)
improved=(I>=N*3//1000)&(I+1<=4*N//5)
paired=improved&(I+1<=N//5)

@lru_cache(None)
def tilt(v):
    v=Q(v,100)
    def row(j):
        r=Q(j+1,N)
        u=max(Q(4,5),1-v*r)
        return floor((2*u-u*u-1-2*r*u*v)*F)
    return np.array([row(j) for j in range(len(P))],dtype=np.int64)

@lru_cache(None)
def extra(h,b):
    if b==0 or h<=1:return np.zeros(len(P),dtype=np.int64),0
    # Tangent term at hb. Grid denominators are handled with rational arithmetic.
    b=Q(b,100)
    f=lambda j:3*Q(j,N)*(2*h*b-Q(j,N))/(2*(h-1))
    u=[floor(f(j)*F) for j in range(len(P)+1)]
    return np.minimum(u[:-1],u[1:]),3*h*h*b*b/(2*(h-1))+3*h*D/2

def low(k,v,w,b,weak,z,Z):
    assert not weak or w==b==0
    a,c=extra(k-1,b)
    assert k==3 or b==0
    tau=Q(65,1000) if k==3 else Q(12,100)
    bias=(k-2)*(1-G)-G-(k*(k-1)+2*k+4*(k-1))*D+Q(2*v,100)-Q(v*v,10000)
    const=floor((bias-Q(w,100)*c)*F)
    mask=P<=Z
    H=tilt(v)
    if weak:
        lead=z
    else:
        lead=int((H+((100-w)*np.maximum(z,A)+w*A)//100)[mask].min())
    # This uses max(z,d), with z the lower endpoint, and Z for eligibility.
    cost0=np.maximum(C0,B0-Z)
    cost=np.maximum(C,B-Z)
    def tail(marked):
        bonus=int(tau*F//2)
        joint=bonus+np.where(paired,a,0)
        fixed=0 if marked else bonus
        shift=(w*joint+(100-w)*fixed)//100
        l=np.where(improved,np.minimum(cost0,cost+shift),cost)
        return int((l+H)[mask].min())
    left=tail(True)
    rest=tail(False)
    return const+lead+left+(k-2)*rest

def check(k,weak,params):
    todo=[(Q(0),G)]
    leaves=0;least=F
    while todo:
        u,v=todo.pop()
        lo=floor(u*F);hi=-floor(-v*F)
        q=max(low(k,*p,weak,lo,hi) for p in params)
        if q<F//1000:
            if hi-lo<300:raise ArithmeticError((k,weak,lo,hi,q))
            t=(u+v)/2
            todo.extend([(u,t),(t,v)])
        else:
            leaves+=1;least=min(least,q)
    print('order',k,'weak only' if weak else 'general grid','intervals',leaves,'floor',least,flush=True)

if __name__=='__main__':
    print('scale',F,'r boxes',len(P))
    for k,w0 in enumerate([68,60,52,48,44,36,32,28,24,20,16,12,12,8,4],start=3):
        cfg=[(0,0,0),(w0,0,0)]
        if k<=5:check(k,True,cfg)
        if k==3:
            cfg += [(v,w,10) for v,w in [(73,56),(70,55),(67,53),(65,52),(62,50),
                     (60,49),(58,48),(55,45),(50,42),(45,35),(40,30),(40,20)]]
            cfg += [(40,0,0),(32,0,0)]
        if k==4: cfg += [(56,44,0),(49,40,0),(42,36,0),(32,0,0)]
        if k==5: cfg += [(45,20,0),(16,0,0)]
        if k==6: cfg.append((40,0,0))
        check(k,False,cfg)
