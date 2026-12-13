"""Integer interval checks. Endpoints and costs are scaled by S, except grid indices."""
from heapq import heappush, heappop
from math import isqrt

S = 300_000_000
G = S*9//10
U = S+G
CAP = S*91//100
DELTA = S//200_000
K = 120
STEP = S//5000
assert STEP*5000 == S and G%3==0 and CAP%STEP==0

def up(n,d):
    return -((-n)//d)

def s_low(y,r):
    # ((sqrt(y)-r sqrt(U))_+)^2/(1-r^2)
    h=max(0,isqrt(y*S)*S-r*(isqrt(U*S)+1))
    return h*h//(S*(S*S-r*r))

def occupancy():
    todo=[((S,0,0),(U,CAP,CAP))]
    boxes=0
    least=10*S
    while todo:
        lo,hi=todo.pop()
        y,r,t=lo
        Y,R,T=hi
        s=max(2*S-U,s_low(y,R))
        denom=max(S//1000,S+T-2*r*r//S)
        gap=S-up(Y*S,S+t)+s*(S-T)//denom-2*DELTA
        if gap>=S//100:
            boxes+=1
            least=min(least,gap)
            continue
        i=max(range(3),key=lambda i:hi[i]-lo[i])
        m=(lo[i]+hi[i])//2
        if m<=lo[i]: raise ArithmeticError((lo,hi,gap))
        todo.extend([(lo,hi[:i]+(m,)+hi[i+1:]),(lo[:i]+(m,)+lo[i+1:],hi)])
    print('occupancy boxes',boxes,'gap units',least)

def d_low(x,r):
    # d=x-(sqrt(x)-r sqrt(U))_+^2/(1-r^2)
    h=max(0,(isqrt(x*S)+1)*S-r*isqrt(U*S))
    return x-up(h*h,S*(S*S-r*r))

def spoke_boxes():
    for r in range(0,CAP,STEP):
        R=r+STEP
        p=max(0,d_low(S+r*r//S,r)-up(R*R,S))
        a=min(G//3,U*r*r//(S*S+r*r))
        b=d_low(S,r)
        yield R,p,b,a,min(b+G//3,d_low(U,r))

def tilt_loss(R,v):
    # u=max(4/5,1-rv) at the upper endpoint R, in units S^2.
    u=max(4*S*S//5,S*S-R*v)
    return (2*u*S*S-u*u-2*R*u*v-S**4)//(S**3)

def envelope(data,v,light):
    # At Z=j*STEP find min h+max(a,b-Z) over intervals with p<=Z.
    # Each broken line contributes first a decreasing then a constant piece.
    n=G//STEP
    events=[[] for _ in range(n+1)]
    flat=[10*S]*(n+1)
    for R,p,b1,a2,b2 in data:
        h=tilt_loss(R,v)
        a,b=(a2,b2) if light else (0,b1)
        start=max(1,up(p,STEP))
        stop=max(start,up(b-a,STEP))
        if start<stop and start<=n:
            events[start].append((b+h,stop))
        if stop<=n:
            flat[stop]=min(flat[stop],a+h)
    active=[]
    floor=10*S
    out=[]
    for j in range(1,n+1):
        floor=min(floor,flat[j])
        for item in events[j]: heappush(active,item)
        while active and active[0][1]<=j: heappop(active)
        out.append(min(floor,active[0][0]-j*STEP if active else 10*S))
    return out

def adjacent():
    data=list(spoke_boxes())
    n=G//STEP
    best={k:[-100*S]*n for k in range(3,12)}
    for v in range(0,S+1,S//50):
        base=2*v-up(v*v,S)
        h=envelope(data,v,False)
        l=envelope(data,v,True)
        for k,arr in best.items():
            for j,(b,c) in enumerate(zip(h,l)):
                arr[j]=max(arr[j],base+b+(k-1)*c+j*STEP)
    for k,arr in best.items():
        value=min(arr)+(k-2)*(S-G)-G-(k*(k-1)+4*(k-1)+2*k)*DELTA
        if value<S//250: raise ArithmeticError((k,value))
        print('adjacent order',k,'intervals',n,'gap units',value)
    print('spoke intervals',len(data),'tilts',51)

def other():
    # Using theta=1-(k-1)delta-1/1000 below the density exponent.
    def signed(k):
        theta=S-(k-1)*DELTA-S//1000
        return k*theta-2*S-(k-2)*G-up(2*G*(S-theta),S)
    for name,fn,start in [
        ('signed',signed,3),
        ('separate',lambda k:k*(S-G)-k*(k+3)*DELTA,3),
        ('adjacent large',lambda k:(k-2)*(S-G)-G-k*(k-1)*DELTA,12),
        ('relaxed',lambda k:(k-1)*(S-G)-k*(k-1)*DELTA,3)]:
        v,k=min((fn(k),k) for k in range(start,K))
        assert v>S//12
        print(name,'gap units',v,'at',k)
    tail1=K*S*S//(S+(K-1)*DELTA)-K*G-6*S-2*G
    tail2=K*99*S//100-(K+4)*G-2*S-2*G
    assert min(tail1,tail2)>S
    print('tail gap units',tail1,tail2)
    assert U*S<(7*S//5)**2
    assert 3*4*S//5>=S+7*S//5
    assert (S-DELTA)*S>G*(S+DELTA)
    print('all scalar comparisons passed')

if __name__=='__main__':
    print('scale',S,'delta',DELTA,'step',STEP,'cutoff',K)
    occupancy()
    adjacent()
    other()
