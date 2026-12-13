"""Second certificate for Note 237. Rational precomputation then direct interval evaluation.
All arrays of lower bounds are signed 64-bit integers scaled by 10^9.
"""
from math import isqrt, floor
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
F=10**9
G=Q(11,12)
U=1+G
Y=Q(7,4)
D=Q(1,300000)
N=9000

def d(x,r):
    low=Q(isqrt(floor(U*F*F)),F)
    high=Q(1+isqrt(floor(x*F*F)),F)
    return x-max(0,high-r*low)**2/(1-r*r)

def make():
    for j in range(N*92//100):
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
eligible=(I>=N*3//1000)&(I+1<=N//5)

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
    t,e=extra(k-2,b)
    bias=(k-2)*(1-G)-G-(k*(k-1)+2*k+4*(k-1))*D+Q(2*v,100)-Q(v*v,10000)
    const=floor((bias-Q(w,100)*c-Q(100-w,100)*e)*F)
    mask=P<=Z
    H=tilt(v)
    if weak:
        lead=z
    else:
        lead=int((H+((100-w)*np.maximum(z,A)+w*A)//100)[mask].min())
    # This uses max(z,d), with z the lower endpoint, and Z for eligibility.
    cost0=np.maximum(C0,B0-Z)
    cost=np.maximum(C,B-Z)
    def tail(shift):
        l=np.where(eligible,np.minimum(cost0,cost+shift),cost)
        return int((l+H)[mask].min())
    left=tail(w*a//100)
    rest=tail((w*a+(100-w)*t)//100)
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
    for k in range(3,14):
        if k<=6:check(k,True,[(v,0,0) for v in ([60,55],[50,55],[45,55],[40,55])[k-3]])
        params={3:[(66,50,12),(60,46,11),(44,30,12),(40,0,0),(30,0,0)],
                4:[(58,45,10),(52,40,10),(46,30,10),(30,0,0)],
                5:[(50,40,10),(35,0,0)],6:[(44,30,8),(35,0,0)],7:[(35,0,0),(30,0,0)]}.get(k,[(30,0,0)])
        check(k,False,params)
