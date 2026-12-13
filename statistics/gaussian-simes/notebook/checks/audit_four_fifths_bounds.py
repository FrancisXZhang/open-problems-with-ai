"""Rational checks for the growth exponent 4/5. Python standard library only."""
from fractions import Fraction as Q
from math import isqrt

g=Q(4,5)
delta=Q(1,100000)
cap=Q(81,100)
stop=60

def occupancy():
    # For any s in [r,R], t in [t,T], maximize the first term,
    # minimize the numerator of the second and maximize its denominator.
    stack=[(Q(0),cap,Q(0),cap)]
    worst=0
    count=0
    while stack:
        r,R,t,T=stack.pop()
        bound=1/(1+t)-(1-R)/(1+R)*(1-T)/max(Q(1,100),1+T-2*r*r)
        if bound<=Q(27,50):
            count+=1
            worst=max(worst,bound)
            continue
        assert max(R-r,T-t)>Q(1,10**6)
        if R-r>T-t:
            u=(R+r)/2
            stack.extend([(r,u,t,T),(u,R,t,T)])
        else:
            u=(t+T)/2
            stack.extend([(r,R,t,u),(r,R,u,T)])
    assert 1-(1+g)*(worst+delta)>Q(1,40)
    print('partner count boxes',count,'worst upper',worst,'gap > 1/40')

def star(k,r):
    return (1-k*r)**2/(1-k*r*r) if k*r<1 else Q(0)

def extra(k):
    # h_k and J(1,1+g,r) decrease in r. Use opposite endpoints.
    w=Q(isqrt(18*10**13),10**7)
    assert w*w<=1+g<(w+Q(1,10**7))**2
    stack=[(Q(0),cap)]
    count=0
    worst=10
    while stack:
        r,R=stack.pop()
        j=1+g+max(0,1-r*w)**2/(1-r*r)
        lower=k+star(k,R)-k*(k-1)*delta-g*(k-2)-j
        if lower>=Q(1,250):
            worst=min(worst,lower)
            count+=1
            continue
        assert R-r>Q(1,10**7)
        mid=(r+R)/2
        stack.extend([(r,mid),(mid,R)])
    print('adjacent k',k,'intervals',count,'floor in millionths',int(10**6*worst))

def verify():
    occupancy()
    for k in range(3,7):
        extra(k)
    assert 1+g < Q(27,20)**2
    assert Q(9,10) * 2/(1+Q(27,20)) > Q(2,3)
    assert 4*3*Q(9,10)*Q(1,10)>1
    # min(u)=min[(1-r)/(1-kr^2)] >=0.9 via discriminant.
    tests={
        'signed':lambda k:k*(1/(1+(k-1)*delta)-Q(1,1000))-2-g*(k-2+2*(1-1/(1+(k-1)*delta)+Q(1,1000))),
        'disjoint':lambda k:k*(1-g)-k*(k+3)*delta,
        'adjacent large':lambda k:k-k*(k-1)*delta-g*(k-2)-(2+g),
        'relaxed':lambda k:(k-1)*(1-g)-k*(k-1)*delta,
    }
    for name,fn in tests.items():
        start=7 if name=='adjacent large' else 3
        v=min((fn(k),k) for k in range(start,stop))
        assert v[0]>Q(1,10)
        print(name,'minimum',v[0],'at',v[1])
    tails=[stop/(1+(stop-1)*delta)-stop*g-(2+2*g+4),
           Q(99,100)*stop-(stop+4)*g-(2+2*g)]
    assert min(tails)>1
    print('tail margins',*tails)
    assert (1-delta)/(1+delta)>g
    print('all scalar comparisons passed')

if __name__=='__main__':
    verify()
