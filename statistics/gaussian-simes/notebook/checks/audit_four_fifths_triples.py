"""Continuous box certificate for the triple estimate. All arithmetic is integer.
Endpoints and exponent bounds are in units of 1/S, including all split points.
"""
from math import isqrt

S = 10**7
DELTA = S//100000
G = 4*S//5
RMAX = 81*S//100
SLACK = S//100
INFTY = 20*S

def up(n, d):
    assert d>0
    return -((-n)//d)

def r_upper(x,y):
    # y+x*(1-r)/(1+r)>=2 and x<=y.
    return up((x+y-2*S)*S, 2*S+x-y)

def e_upper(x,y,r):
    return y+up(x*(S-r),S+r)

def j_upper(x,y,r):
    # J=y+(sqrt(x)-r*sqrt(y))_+^2/(1-r^2). x<=y.
    if x*S*S<=r*r*y:
        return y
    return y+up(x*S*S+r*r*y-2*r*S*isqrt(x*y),S*S-r*r)

def certify(mask):
    a,b,c = [bool(mask & (1<<i)) for i in range(3)]
    low=(S,)*3+tuple(DELTA if bit else 0 for bit in (a,b,c))
    high=(S+G,)*3+tuple(RMAX if bit else DELTA for bit in (a,b,c))
    todo=[(low,high,0)]
    kept=discard=deep=geometric=0
    floor=10*S
    while todo:
        lo,hi,d=todo.pop()
        deep=max(deep,d)
        x,y,z,r,s,t=lo
        X,Y,Z,R,U,T=hi
        y=max(x,y)
        z=max(y,z)
        Y=min(Y,Z)
        X=min(X,Y)
        if x>X or y>Y or z>Z:
            discard+=1
            continue
        if a: R=min(R,r_upper(X,Y))
        if b: U=min(U,r_upper(X,Z))
        if c: T=min(T,r_upper(Y,Z))
        if r>R or s>U or t>T:
            discard+=1
            continue
        e=e_upper(X,Y,r) if a else INFTY
        f=e_upper(X,Z,s) if b else INFTY
        g=e_upper(Y,Z,t) if c else INFTY
        if min(e,f,g)<2*S:
            discard+=1
            continue
        j=j_upper(X,Y,r) if a else INFTY
        k=j_upper(X,Z,s) if b else INFTY
        l=j_upper(Y,Z,t) if c else INFTY
        anchored=min(j+min(Z-S,f-2*S,g-2*S),
                     k+min(Y-S,e-2*S,g-2*S),
                     l+min(X-S,e-2*S,f-2*S))
        triangle=up(min(j+k+(g if c else Y+Z),
                        k+l+(e if a else X+Y),
                        j+l+(f if b else X+Z)),2)-S
        target=min(anchored,triangle)
        # Row-sum quadratic bound, lower endpoints for the tail exponents.
        A=S*S//(S+R+U)
        B=S*S//(S+R+T)
        C=S*S//(S+U+T)
        assert A+B+C>S
        singles=(A*x+B*y+C*z)//S
        leader=(A+B+C-S)*x//S+z
        gap=min(singles,leader)-target
        if gap>=SLACK:
            kept+=1
            geometric+=int(min(singles,leader)-anchored<SLACK)
            floor=min(floor,gap)
            continue
        lo=(x,y,z,r,s,t)
        hi=(X,Y,Z,R,U,T)
        span=[q-p for p,q in zip(lo,hi)]
        i=span.index(max(span))
        mid=(lo[i]+hi[i])//2
        if mid<=lo[i] or d>160:
            raise ArithmeticError((mask,lo,hi,singles,leader,anchored,triangle))
        todo.append((lo[:i]+(mid,)+lo[i+1:],hi,d+1))
        todo.append((lo,hi[:i]+(mid,)+hi[i+1:],d+1))
    print('mask',mask,'accepted',kept,'excluded',discard,'using triangle',geometric,'depth',deep,'gap units',floor,flush=True)
    return kept,discard,geometric

if __name__=='__main__':
    print('scale',S,'cutoff',DELTA,'weight exponent',G,'correlation cap',RMAX,'gap',SLACK)
    counts=[certify(mask) for mask in range(1,8)]
    print('totals',*(sum(xs) for xs in zip(*counts)))
