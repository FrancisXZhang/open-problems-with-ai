"""Rational checks for the mixed-angle expansion and short rectangular sums."""
from itertools import product, combinations_with_replacement
from fractions import Fraction as F
from math import factorial as fac, comb, isqrt
from audit_pair_rotations import direct
from audit_star_bridge import add,down,product as multiply
from check_star_bernstein import tensor
import check_pair_two_angles as c
from check_pair_two_angles import P,V,scale,unit,need,tempfile


def circle(h,l,m,x):
    # Integer exponents label basis monomials in the two circular variables.
    a,b=(1+x)/2,(1-x)/2
    i,j=h+2*l,h+2*m
    return sum(comb(j,k)*comb(2*h-j,i-k)*a**(2*h-i-j+2*k)*b**(j+i-2*k)
               for k in range(max(0,i+j-2*h),min(i,j)+1))


def wick(h,i,j,A,B,C,D):
    total=F(0)
    for a in range(max(0,2*(i+j-h)),2*min(i,j)+1):
        b,c1,d=2*i-a,2*j-a,2*h-2*i-2*j+a
        total+=A**a*B**b*C**c1*D**d/(fac(a)*fac(b)*fac(c1)*fac(d))
    for t in (i,h-i,j,h-j):
        total*=F(fac(2*t),2**t*fac(t))
    return total


def phase(u,v,l):
    r,s=F(1),F(0)
    for _ in range(4*abs(l)):
        r,s=u*r-v*s,v*r+u*s
    return r,s if l>=0 else -s


def phases():
    count=0
    for h in range(1,10):
        K=h//2
        all_modes=list(range(-K,K+1))
        bp=[direct(h,abs(l))[0] for l in range(K+1)]
        for (a,b),(u,v),x in product([(F(3,5),F(4,5)),(F(1),F(0))],
                                   [(F(5,13),F(-12,13)),(F(21,29),F(20,29))],
                                   [F(0),F(3,8),F(30,49),F(1)]):
            C=a*u+x*b*v,a*v-x*b*u,b*u-x*a*v,b*v+x*a*u
            X={l:phase(a,b,l) for l in all_modes}
            Y={l:phase(u,v,l) for l in all_modes}
            W={}
            for l,m in product(all_modes,repeat=2):
                co=X[l][0]*Y[m][0]+X[l][1]*Y[m][1]
                W[l,m]=co*circle(h,l,m,x)/(16**h*fac(h+2*m)*fac(h-2*m))
            val=[[F(0)]*(K+1) for _ in range(K+1)]
            for i,j in product(range(h+1),repeat=2):
                val[min(i,h-i)][min(j,h-j)]+=wick(h,i,j,*C)
            for i,j in product(range(K+1),repeat=2):
                z=sum(bp[abs(l)][i]*bp[abs(m)][j]*W[l,m] for l,m in W)
                need(z==val[i][j],h,i,j,C,z,val[i][j])
                count+=1
    print('two-angle expansion versus edge counts',count)


def cosine_weights():
    count=0
    for h in range(1,c.limit+1):
        for l in range(h//2+1):
            row,d=direct(h,l)
            for i,(v,(a,b,p,q)) in enumerate(zip(row,c.weights(h,l),strict=True)):
                w=v*v*d
                t=1 if h==2*i else 2
                if v<0:
                    a,b,p,q=-b,-a,-q,-p
                f=w*4**h/(t*t*comb(2*i,i)*comb(2*h-2*i,h-i))
                need(0<=a<=b and a*a<=w*scale**2<=b*b)
                need(0<=p<=q and p*p<=f*scale**2<=q*q)
                count+=1
    print('pairs of integer enclosures for angle weights',count)


labels=list(combinations_with_replacement(range(4),2))
Q={(s,t):tensor(s+t) for s in labels for t in labels}


def plus(items):
    seq=list(items)
    return sum(x for x,y in seq),sum(y for x,y in seq)


def dot(p,q):
    return plus(multiply(p[x],plus(multiply(q[y],(Q[x,y],)*2)
                                 for y in labels if Q[x,y])) for x in labels)


def finite(proc,l,r):
    # Tail and coefficient tables are shared. Reconstruct the prefix tests.
    n,H=c.n,c.limit
    got=c.test(proc,l,r)
    values=list(zip(*(c.column(l,r,j,n)[0] for j in (4,3,2,1))))
    U=2**50
    power=U,U
    totals=[[0]*(H+1) for _ in range(2)]
    low=P
    penalty=0
    for h in range(1,n+1):
        m=h//2+1
        box=[]
        for i in range(m):
            t={}
            for a,b in labels:
                corners=set(((a,b),(b,a)))
                t[a,b]=down(plus(multiply(values[i][x],values[h-i][y])
                                  for x,y in corners),V)
            box.append(t)
        if h<=H:
            z=[list(c.weights(h,k)) for k in range(m)]
            B=[{s:down(plus(multiply(row[i][:2],box[i][s]) for i in range(m)),
                       scale) for s in labels} for row in z]
            M={(j,k):down(multiply(dot(B[k],B[j]),power),2**62)
               for j,k in combinations_with_replacement(range(m),2)}
            for side in range(2):
                for i in range(h+1):
                    j=min(i,h-i)
                    value=0
                    for (a,b),(x,y) in M.items():
                        if (a,b)==(0,0):
                            t=x
                        elif (a,b)==(0,1):
                            t=x if side==0 else -y
                        else:
                            t=min(x,-y)
                        mul=1 if a==b else 2
                        K=down(tuple(mul*u for u in multiply(z[a][j][2:],z[b][j][2:])),scale)
                        value+=min(u*t for u in K)
                    totals[side][i]+=value//scale
            last=min([P]+[sum(row[:j+1]) for row in totals for j in range(h+1)])
            low=min(low,last)
        else:
            mass=0
            for i,j in product(range(m),repeat=2):
                p,q=dot(box[max(i,j)],box[min(i,j)])
                z=max(-p,q)*c.mag(h,i)*c.mag(h,j)
                mass+=(-(-z//(2**76)))**2
            penalty+=-(-(1+isqrt(6*mass))*power[1]//U)
        power=down(tuple(x*c.q.numerator for x in power),c.q.denominator)
    tail=got[-1]
    expect=(n,min(low,last-penalty-tail),last,penalty,tail)
    need(got==expect,got,expect)


def main():
    phases()
    cosine_weights()
    c.n,c.limit=30,17
    c.q=F(1,2)
    with tempfile.TemporaryDirectory() as d,c.begin(c.compile_cpp(d),c.header()) as p:
        for l,r in [(50000,50030),(231000,231520),(600000,601600),(999895,999900)]:
            finite(p,l,r)
        p.stdin.close()
        need(p.wait()==0)
    print('rectangular sums and later layers, inputs',4)
    print('OK')


if __name__=='__main__':
    main()
