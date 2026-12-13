"""Exact rational rectangles for the local positive-neighbor rule, Notes 240-243."""
from fractions import Fraction as Q

U=Q(41,20)
d=Q(3,1000)
h=Q(3,40)
eta=Q(1,500)
B=Q(116,1000)
cut=Q(515,1000)
floor=Q(1,1000)
K=12
# correlation range and loss exponent (closed endpoints in both intervals).
bands=[
    (Q(0),Q('.20'),eta),
    (Q('.20'),Q('.245'),Q('.031')),
    (Q('.245'),Q('.28'),Q('.058')),
    (Q('.28'),Q('.312'),Q('.076')),
    (Q('.312'),Q('.35'),Q('.087')),
    (Q('.35'),Q(1),B),
]

def lam(r):return (1-r)/(1+r)
def f(r):return (1-2*r)**2/(1-2*r*r) if 2*r<1 else 0

def grid(ra,rb,w,mode):
    stack=[(ra,rb,d if mode!='weak' else Q(0),Q(1) if mode!='weak' else d)]
    count=0
    while stack:
        r,R,t,T=stack.pop()
        if 2*r*r>1+T:
            count+=1
            continue
        a=lam(R)*(1-T)/max(floor,1+T-2*r*r)
        if mode=='base':
            ok=1/(1+t)-a<=cut
        elif mode=='weak':
            ok=1-a<=Q(2,5)
        else:
            # C=1+X(a-1/(1+t)), D=1+X(lam(r)+a-2/(1+t)).
            C=1+min(0,U*(a-1/(1+t)))
            D=1+min(0,U*(lam(R)+a-2/(1+t)))
            ok=C>=eta+B/2-w or D>=eta+B-2*w
        if ok:
            count+=1
            continue
        if max(R-r,T-t)<Q(1,10**7):
            raise ArithmeticError((mode,r,R,t,T,a))
        if R-r>=T-t:
            m=(r+R)/2
            stack.extend([(r,m,t,T),(m,R,t,T)])
        else:
            m=(t+T)/2
            stack.extend([(r,R,t,m),(r,R,m,T)])
    print(mode,ra,rb,'loss',w,'boxes',count)

def gaps(ra,rb,w):
    # First round uses u >= min(X,1+X*h/(1+h)-B/2).
    # For the second round use the separate bound min(X,1+9/100).
    stack=[(ra,rb)]
    count=0
    least=10
    while stack:
        r,R=stack.pop()
        values=[]
        for X in (Q(1),U):
            for u in (X,1+X*h/(1+h)-B/2,1+Q(9,100)):
                values.append(1-X*lam(r)+u*f(R)-2*d*X-w)
        g=min(values)
        if g>=Q(1,200):
            least=min(least,g)
            count+=1
            continue
        if R-r<Q(1,10**7):raise ArithmeticError((r,R,g))
        m=(r+R)/2
        stack.extend([(r,m),(m,R)])
    # For strong edges, J=2X/(1+r). Compare X*2-J against loss.
    m=max(d,ra)
    gain=2*m/(1+m)-w
    assert gain>Q(1,500)
    print('mixed',ra,rb,'intervals',count,'floor ppm',int(least*10**6),'pair gain ppm',int(gain*10**6))

def scalar():
    assert 2*(eta+U*cut-1)<B
    assert 1-6*U*h/(1+2*h)>Q('.19')
    assert -Q('.19')+eta<-Q('.18') and -Q('.38')+B<-Q('.18')
    assert eta+max(0,cut*U-1-Q('.09'))<=eta
    assert Q(3,2)**2>U
    print('first count exponent <',B,'coarse margin',1-6*U*h/(1+2*h))
    for k in range(3,K):
        theta=1-(k-1)*d-Q(1,1000)
        signed=k-2-k*U*(1-theta)
        outside=k-2*(U-1)-d*(k*(k-1)*U+4*k*Q(3,2))-B
        # If r <= 1/10, the extra tilt is max(0,1-k*r*sqrt(X)).
        near=k-1-U-k*(k-1)*U*d+max(0,1-Q(3*k,20))**2-B
        far=k-1-U*lam(Q(1,10))-k*(k-1)*U*d-B
        assert min(signed,outside,near,far)>Q(9,100)
        print('order',k,'minimum ppm',int(min(signed,outside,near,far)*10**6))
    quad=2-d*(2*U+8*U)-B
    tail=K-U*K*(K-1)*d/(1+(K-1)*d)
    assert quad>1 and tail-2*(U-1)-2*U-B>1
    assert Q(99,100)*K-(4+Q(K,100))*(U-1)-2*U>1
    assert tail>2*U+4
    print('tail exponent',tail,'quad gap',quad)

if __name__=='__main__':
    scalar()
    grid(Q(0),Q(1),None,'weak')
    grid(Q(0),Q(1),None,'base')
    for r,R,w in bands:
        if w<B:grid(r,R,w,'local')
        gaps(r,R,w)
    print('all exact comparisons passed')
