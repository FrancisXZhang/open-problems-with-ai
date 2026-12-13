"""Exact checks for the 0.505 draft. Python standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import comb

def verify(ok,reason):
    if not ok: raise ArithmeticError(reason)
def gap(reason,v):
    verify(v>0,reason)
    print(reason,v)

def constants():
    G=Q('0.505')
    R=Q('0.51')
    delta=Q('0.001')
    q0=Q('0.012')
    eps=Q('0.47')
    threshold=Q('0.51')
    weak=Q('0.02')
    cap=Q('0.22')
    gap('quantile',Q('1.23')**2-1-G)
    gap('pair tilt',1-R*Q('1.3'))
    gap('small pair',1-weak*(1+Q('1.3')))
    gap('second moment derivative',1-4*R**2+Q(2,5)-Q('.35'))
    gap('second moment bound',min(Q('.04')/Q('1.2'),Q('.048')/Q(16,9),
        (Q('.048')+Q('.35')*(Q(1,3)-Q(1,5)))/(1+R)**2)-Q(1,40))
    gap('degree gap',Q(1,40)-2*(R-Q(1,2)))
    gap('outsider below .2',(1-Q('1.23')/5)**2-R)
    for r in (Q('.2'),R):
        gap('outsider numerator '+str(r),(1-Q('1.23')*r)**2-2*(1+R)*(1-r)+2*(1-r*r))
    gap('small distance',threshold-G)
    gap('lost mass',q0-(2*G-1))
    gap('projection range',1-G-eps)
    gap('cluster weight',1-threshold-eps)
    target=1+G+threshold
    gap('two narrow bands',2/(1+R)+2*eps-3*q0-target)
    # Check the polynomial identity by four evaluations, both sides degree <=3.
    c=Q('2.055')
    for v in (Q(0),Q(1,2),Q(1),Q(3,2)):
        a=2-R+v/2
        b=2-v
        h=9*a*b-(c-v)*(3*a*b+4*(R+v/2)*b+2*v*a)
        verify(h==(-50000*v**3+82150*v**2+29583*v+1278)/20000,'outlier polynomial')
    gap('polynomial leading terms',82150-50000*2*R)
    gap('weighted outlier comparison',c-2*delta-2*q0-target)
    theta=lambda k: 1/(1+(k-1)*weak)-Q(1,1000)
    gap('weak triple',3*theta(3)-2-G*(2-theta(3)))
    gap('weak 4 to 15',min(k*theta(k)-2-G*(k-theta(k)) for k in range(4,16)))
    gap('weak tail',min(16/(1+15*weak)-16*G-2-2*G,16-16*G-6-2*G,16*Q('.99')-20*G-2-2*G))
    gap('tiny triple',3/(1+2*delta)-G-2*(1+G)/(1+cap))
    nu=1/(1+3*delta)
    gap('weak quadruple',4*nu-G*(3-nu)-2*(1+G)/(1+weak))
    slope=Q(7,4)
    nu=1/(1+2*delta+slope*cap)
    gap('star spectrum',1-2*delta-slope*cap)
    gap('star weights',min(3*nu-2,2*nu-1))
    gap('star derivative',(4+G)*slope*nu**2-2)
    gap('star quadruple',4*nu-G*(3-nu)-2/(1+cap))

def check_loss(w,groups):
    # p-values and weights in the same integral units. Merge the first group
    # into its first representative; all other groups keep their own members.
    n=len(w)
    W=sum(w)
    C=groups[0]
    mass=[sum(w[i] for i in B) for B in groups]
    left=[i for i in range(n) if i not in C]
    counts=[0]*3
    total=0
    def biggest(pairs):
        good=0
        current=0
        for v,m in sorted(pairs):
            current+=m
            if v<=current:
                good=current
        return good
    for p in product(range(1,W+2),repeat=n):
        total+=1
        q=biggest(zip(p,w))
        if not q or biggest([(p[i],w[i]) for i in left]+[(p[C[0]],mass[0])]):
            continue
        eps=max(abs(p[B[0]]-p[i]) for B in groups for i in B)
        J=[j for j,B in enumerate(groups) if j and any(p[i]<=q for i in B)]
        verify(q+min(w)<p[C[0]]<=q+eps,'cluster inequality')
        verify(all(mass[j]-eps<p[groups[j][0]]<=q+eps for j in J),'outside inequality')
        V=sum(mass[j] for j in J)
        verify(V>=q-mass[0],'total weight')
        if not J or q<=2*mass[0]: continue
        j=max(J,key=mass.__getitem__)
        L=mass[j]
        if 2*L<=V:
            verify(2*sum(mass[j]*mass[k] for j in J for k in J if j!=k)>=V*V,'spread')
            counts[0]+=1
        else:
            u=V-L
            verify(4*L>=q and L-2*eps<q<=L+u+mass[0],'leader')
            counts[1+int(u>eps)]+=1
    print('loss input',w,'cells',total,'spread, narrow, other',counts)
if __name__=='__main__':
    constants()
    check_loss((1,1,2,2,2),[(0,1),(2,),(3,),(4,)])
    check_loss((1,1,4,1,2),[(0,1),(2,),(3,4)])
