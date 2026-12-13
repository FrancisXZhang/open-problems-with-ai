"""Integer interval checks for the exponent 14/15. Endpoints and costs are scaled by S, except grid indices."""
from heapq import heappush, heappop
from math import isqrt
from functools import lru_cache

S = 360_000_000
G = S*14//15
U = S+G
CAP = S*95//100
DELTA = S//300_000
K = 240
STEP = S//6000
assert STEP*6000 == S and G%3==0 and CAP%STEP==0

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
        if gap>=S//1800:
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

def tilt_loss(R,v):
    # u=max(4/5,1-rv) at the upper endpoint R, in units S^2.
    u=max(4*S*S//5,S*S-R*v)
    return (2*u*S*S-u*u-2*R*u*v-S**4)//(S**3)

def other():
    # Using theta=1-(k-1)delta-1/1000 below the density exponent.
    def signed(k):
        theta=S-(k-1)*DELTA-S//1000
        return k*theta-2*S-(k-2)*G-up(2*G*(S-theta),S)
    for name,fn,start in [
        ('signed',signed,3),
        ('separate',lambda k:k*(S-G)-k*(k+3)*DELTA,3),
        ('adjacent large',lambda k:(k-2)*(S-G)-G-k*(k-1)*DELTA,18),
        ('relaxed',lambda k:(k-1)*(S-G)-k*(k-1)*DELTA,3)]:
        v,k=min((fn(k),k) for k in range(start,K))
        assert v>S//1000
        print(name,'gap units',v,'at',k)
    tail1=K*S*S//(S+(K-1)*DELTA)-K*G-6*S-2*G
    tail2=K*99*S//100-(K+4)*G-2*S-2*G
    assert min(tail1,tail2)>S
    print('tail gap units',tail1,tail2)
    assert U*S<(7*S//5)**2
    assert 3*4*S//5>=S+7*S//5
    assert (S-DELTA)*S>G*(S+DELTA)
    for k in range(3,18):
        tau=65*S//1000 if k==3 else 12*S//100
        assert (k-2)*(S-G)-k*(k-1)*DELTA-tau>S//1000
        # 7/(4(1+0.8^2))-1 > tau/2
        assert 7*25*S > 4*41*(S+tau//2)
    # The modified diagonal check for the two neighbors at k=3.
    assert Y*25//26-S-65*S//2000 > Y*34//100
    assert 3**2*S>1000**2*DELTA
    assert S*S+CAP**2<S*U
    print('all scalar comparisons passed')


# z grid and r grid. Integer values representing lower bounds have scale S.
Y=7*S//4
N=G//STEP
assert N*STEP==G and (U-Y)%3==0

def reduced():
    for r in range(0,CAP,STEP):
        R=r+STEP
        p=max(0,d_low(S+r*r//S,r)-up(R*R,S))
        d=d_low(S,r)
        a=min(G//3,U*r*r//(S*S+r*r))
        b=min(d+G//3,d_low(U,r))
        aa=min(G//3,Y*r*r//(S*S+r*r)+(U-Y)//3)
        bb=min(d+G//3,d_low(Y,r)+(U-Y)//3)
        yield r,R,max(1,up(p,STEP)),d,a,b,aa,bb

DATA=list(reduced())

def penalty(h,b,r,R):
    # h positions, tangent at h*b. Concave in r.
    if h<=1 or b==0:return 0
    return 3*min(2*h*b*r-r*r,2*h*b*R-R*R)//(2*(h-1)*S)

def intercept(h,b):
    if h<=1 or b==0:return 0
    return up(3*h*h*b*b,2*(h-1)*S)+up(3*h*DELTA,2)

def blend(w,x,y):
    return (w*x+(S-w)*y)//S

def lower_envelope(parts):
    # Min over boxes of max(a,b-Z) with start <= index of Z
    active=[]
    events=[[] for _ in range(N+1)]
    flat=[10*S]*(N+1)
    for start,a,b in parts:
        stop=max(start,up(b-a,STEP))
        if start<stop and start<=N:events[start].append((b,stop))
        if stop<=N:flat[stop]=min(flat[stop],a)
    f=10*S
    for j in range(1,N+1):
        f=min(f,flat[j])
        for item in events[j]:heappush(active,item)
        while active and active[0][1]<=j:heappop(active)
        yield min(f,active[0][0]-j*STEP if active else 10*S)

@lru_cache(50)
def front(v,w):
    # (1-w)(l+z)+w*d >= (1-w)max(z,d)+w*d.
    assert w<S
    lines=[]
    for r,R,start,d,*_ in DATA:
        h=tilt_loss(R,v)
        base=blend(w,d,0)+h
        # scale by 1/(1-w) before taking the lower envelope
        a=base*S//(S-w)
        lines.append((start,a,a+d))
    return [blend(w,0,t+j*STEP) for j,t in enumerate(lower_envelope(lines))]

@lru_cache(32)
def light(v,w,b,h,left):
    lines=[]
    for r,R,start,d,a,B,aa,BB in DATA:
        base=tilt_loss(R,v)
        if r>=3*S//1000 and R<=4*S//5:
            # x <= 7/4 can instead pay the stronger support factor and no penalty.
            lines.append((start,base+aa,base+BB))
            g=penalty(h,b,r,R) if R<=S//5 else 0
            tau=65*S//1000 if h==2 else 12*S//100
            base+=blend(w,g+tau//2,0 if left else tau//2)
        lines.append((start,base+a,base+B))
    return list(lower_envelope(lines))

def certify_case(k,v0,w0=0,b0=0,weak=False):
    v,w,b=(p*S//100 for p in (v0,w0,b0))
    assert (k==3 or b==0) and 0<=v<=S and 0<=w<S and b>=0 and (not weak or not w)
    h=k-1
    const=(k-2)*(S-G)-G-(k*(k-1)+2*k+4*(k-1))*DELTA+2*v-up(v*v,S)
    const-=up(w*intercept(h,b)+(S-w)*intercept(h-1,b),S)
    a=range(0,G,STEP) if weak else front(v,w)
    B=light(v,w,b,h,True)
    C=light(v,w,b,h,False)
    return [const+x+y+(k-2)*z for x,y,z in zip(a,B,C)]

def adjacent():
    # All parameters in hundredths. A weak leader requires w=0.
    for k in range(3,18):
        basic={3:68,4:60,5:52,6:48,7:44,8:36,9:32,10:28,11:24,12:20,13:16,14:12,15:12,16:8,17:4}
        tilts=[(0,), (basic[k],)]
        if k==3:
            tilts.extend([(73,56,10),(70,55,10),(67,53,10),(65,52,10),
                          (62,50,10),(60,49,10),(58,48,10),(55,45,10),
                          (50,42,10),(45,35,10),(40,30,10),(40,20,10),(40,),(32,)])
        if k==4:
            tilts.extend([(56,44),(49,40),(42,36),(32,)])
        if k==5:tilts.extend([(45,20),(16,)])
        if k==6:tilts.append((40,))
        if k<=5:
            low=min(map(max,zip(certify_case(k,basic[k],weak=True),certify_case(k,0,weak=True))))
            assert low>S//1000
        else:
            low=None
        vals=[certify_case(k,*params) for params in tilts]
        gaps=list(map(max,zip(*vals)))
        worst=min(gaps)
        print('order',k,'weak leader',low,'strong or unrestricted gap',worst,'first minimum',gaps.index(worst))
        if worst<S//1000:raise ArithmeticError((k,worst))

if __name__=='__main__':
    print('scale',S,'delta',DELTA,'step',STEP,'cutoff',K,'z bins',N,'r bins',len(DATA))
    occupancy()
    adjacent()
    other()
