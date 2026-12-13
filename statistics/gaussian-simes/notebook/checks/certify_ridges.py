"""Interval check for the 3x3 example in note 30. python-flint 0.9.0."""
from fractions import Fraction as F
from itertools import combinations
from flint import arb,ctx
ctx.prec=240
def ball(x):
    x=F(x)
    return arb(x.numerator)/x.denominator
rt=arb(2).sqrt()
pi=arb.pi()
def G(x):return (x/rt).erfc()
def z(q):return rt*(1-ball(q)).erfinv()
def Phi(x):return G(-x)/2
def phi(x):return (-x*x/2).exp()/(2*pi).sqrt()
def require(cond):
    if not cond:raise ArithmeticError('uncertified')
t=list(map(F,['.04','.90','.04']))
r=ball('.90'); s=ball('.621')
R=[[arb(1),r,s],[r,arb(1),r],[s,r,arb(1)]]
def det3(R):
    return sum(R[0][i]*(R[1][(i+1)%3]*R[2][(i+2)%3]-R[1][(i+2)%3]*R[2][(i+1)%3]) for i in range(3))
require(1-r*r>0 and det3(R)>0)
def compute():
    H=[[arb(0) for _ in range(3)] for _ in range(3)]
    B={}
    for i,j in combinations(range(3),2):
        k=3-i-j
        rho=R[i][j];D=1-rho**2
        ci=(R[i][k]-rho*R[j][k])/D
        cj=(R[j][k]-rho*R[i][k])/D
        sd=(det3(R)/D).sqrt()
        cuts=sorted({t[k],t[i]+t[k],t[j]+t[k],sum(t),F(1)})
        B[i,j]=arb(0)
        for l,u in zip(cuts,cuts[1:]):
            lo,hi=z(u),z(l)
            # Use upper endpoint of each left-open p interval.
            A={i,k} if u<=t[i]+t[k] else {i}
            C={j,k} if u<=t[j]+t[k] else {j}
            U={i,j,k} if u<=sum(t) else {i,j}
            for S,T,sgn in [(A,U,1),(U,C,1),(U,U,-1)]:
                a=z(sum(t[o] for o in S));b=z(sum(t[o] for o in T))
                h=[arb(int(o in S))/(2*phi(a)) for o in range(3)]
                g=[arb(int(o in T))/(2*phi(b)) for o in range(3)]
                for eps in (-1,1):
                    co=eps*rho
                    mean=ci*a+cj*b*eps
                    prob=Phi((hi-mean)/sd)-Phi((lo-mean)/sd)+Phi((-lo-mean)/sd)-Phi((-hi-mean)/sd)
                    L=sgn*prob*(-(a*a+b*b-2*co*a*b)/(2*D)).exp()/(pi*D.sqrt())
                    B[i,j]-=eps*L
                    for x in range(3):
                        for y in range(3):
                            H[x][y]+=L*(co*(h[x]*h[y]+g[x]*g[y])-h[x]*g[y]-g[x]*h[y])
    return H,B
def quadratic(H,v):
    return sum(H[i][j]*v[i]*v[j] for i in range(3) for j in range(3))
if __name__=='__main__':
    H,B=compute()
    print('determinant',det3(R).str(12))
    for row in H:print('H',*(x.str(12) for x in row))
    for key,val in B.items():print('dF/dR',key,val.str(12))
    # By exchange symmetry (+1,-2,+1) and (+1,0,-1) diagonalize
    # the restriction to zero-sum perturbations.
    for v in ([1,-2,1],[1,0,-1],[1,0,0]):
        q=quadratic(H,v)
        print('H quadratic',v,q.str(13))
        require(q<ball('-.08') if v[1] or v[2] else q>4)
    require(B[0,1]>ball('.07'))
    # A direct lower bound on acceptance, independent of the derivatives.
    b=z('.98');a=z('.94');d=z('.08');sd=(1-r*r).sqrt()
    lost=ball('.02')*2*G((d-r*b)/sd)
    require(b>ball('.02') and b<ball('.03') and a>ball('.075'))
    A=r*(1-s)/(1-r*r); C=(s-r*r)/(1-r*r)
    require(A>0 and C<0)
    require(A*ball('.03')+C*ball('.02')>ball('.03'))
    require(A*ball('.04')+C*ball('.005')<ball('.075'))
    sd3=(det3(R)/(1-r*r)).sqrt()
    # |z_1-.9 z_2| < .04 on the rectangle.
    gained=ball('.015')*ball('.01')*phi(ball('.04'))*phi(ball('.04')/sd)/sd*(Phi(ball('.03')/sd3)-ball('.5'))
    print('lost <=',lost.str(12),'gained >=',gained.str(12),'gap >=',(gained-lost).str(12))
    require(gained-lost>ball('.000009'))
