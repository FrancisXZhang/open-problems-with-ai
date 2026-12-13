"""Notes 188-191. Exact finite combinatorics and directed ball enclosures.
Run with python-flint 0.9.0. These examples do not prove the limiting bounds.
"""
from fractions import Fraction as Q
from itertools import product
from flint import arb as A, ctx
from math import comb

def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)

def records(n, D):
    # Columns hold earlier scores clipped to [0,D], evaluated at x_k.
    # Count first hits of each unit-height strip, without differencing maxima.
    tuples = [list(product(range(D+1), repeat=k+1)) for k in range(n)]
    counts = [0]*(n*D+1)
    for table in product(*tuples):
        winners = []
        total = 0
        for k, col in enumerate(table):
            hits = 0
            for level in range(1,D+1):
                first = next((j for j,h in enumerate(col) if h>=level), None)
                hits += first == k
            total += hits
            if hits:
                winners.append(k)
        loss = sum(max(0,table[j][j]-table[k][j]) for j,k in zip(winners,winners[1:]))
        require(total<=D+loss, "record inequality")
        counts[total]+=1
    require(sum(counts)==(1+D)**comb(n+1,2), "enumeration")
    print("records n,D",n,D,"tables",sum(counts),"total>D",sum(counts[D+1:]))

def hybrid(m):
    # For a fixed anchor, coupled integer levels and an arbitrary increasing local mass.
    # q(x) is any mass >= the local mass. Pay the largest permitted large-event
    # fraction, and check how often the small event can charge this same anchor.
    n = 0
    for p in product(range(m+1),repeat=m):
        if any(x>y for x,y in zip(p,p[1:])):
            continue
        # x increases with j, nominal minimum mass m-j in units of 1/m
        first = next((j for j in range(m) if p[j]>=m-j),m)
        local = [0 if j<first else p[j] for j in range(m)]
        delta=1-sum((Q(1,k) for k in local if k),Q(0))
        require(delta>=0,"local saving")
        for u in range(m):
            q0=m-u
            # Integral at x>=X with q>=q0, without assuming monotonicity of q.
            paid=sum((Q(1,max(q0,k)) for k in local if k),Q(0))
            bound=1-delta if first<=u else Q(m-first,q0)
            require(paid<=bound,"large-event comparison")
            for j in range(m):
                for q in range(local[j],q0):
                    if q>0:
                        require(first>u or j<u,"small-event gate")
                        n+=1
    print("hybrid m",m,"small-event cases",n)

def stress(bits):
    ctx.prec=bits
    sq2=A(2).sqrt()
    G=lambda y:(y/sq2).erfc()
    z=[A(41)/20,A(13)/4,A(22)/5]
    w=[A(1)/10**7,A(95)/100,A(495)/10000,A(4999)/10**7]
    vs=[-3*x/2-A(1)/4 for x in z]
    total=A(0)
    upper=[]
    for k,x in enumerate(z):
        require(w[k+1]/G(x)>20,"current rank")
        for l in range(k):
            y=z[l]
            R=(-(y*y)/2).exp()*(2/A.pi()).sqrt()/G(y)
            worst=w[0]
            for j,v in enumerate(vs):
                # Throughout [x,x+.5] the following magnitude is decreasing.
                require(v+(x+A(1)/2)/2<0,"orientation")
                top=-v-x/2
                require(top<y or top>y, "boundary")
                f=(10*R*(top-y)).exp() if top<y else A(1)
                worst+=w[j+1]*f
            require(worst/G(y)<17,"earlier rank")
            upper.append(worst/G(y))
        total+=1-G(x+A(1)/2)/G(x)
    require(total>A("2.4"),"conditional stress")
    print("bits",bits,"earlier scores bounded by",max(upper,key=float))
    print("conditional integral lower bound",total)
    e=A(1).exp()
    for m,r in [(10**6,6),(10**50,12),(10**100,20)]:
        B=A(10)**r
        L=(B*m).log()
        # Use directed comparisons to verify the integer ceiling.
        N=2
        while 2**(N-1)<2*(1+L):
            N+=1
        require(2**(N-2)<2*(1+L)<2**(N-1),"N")
        S=2+B.log()+A(N).log()
        h=(4*e*S/B).root(3)
        require(h<A(1)/2,"smoothing width")
        bound=(1+2*e*S/(B*h*h*(1-h)))/((1-h)*(1-h/2))
        print("m=10^",len(str(m))-1,"alpha=10^-",r,"N",N,"ratio",bound)

if __name__=="__main__":
    records(4,2)
    records(3,5)
    hybrid(7)
    for prec in (144,224):
        stress(prec)
