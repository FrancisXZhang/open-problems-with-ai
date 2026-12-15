"""Finite bounds for the last range of correlations within Gaussian triples."""
from fractions import Fraction as F
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec=144
one=A(1)
two=A(2)
a=A(39)/20
rho=A(199)/200
L=A(11)/100
root=two.sqrt()


def Q(x):
    return (x/root).erfc()/2


def phi(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()


def stop(x):
    return phi(x)-x*Q(x)


def merge_error():
    p=F(1,20)
    v=36/(1-p)**2+54*p/(1-p)**3+9*p*(1+2*p)/(1-p)**4
    assert p*(v-18)<F(13,10)
    for k,B,C in [(A(3)/2,133,56),(A(3),150,64)]:
        y=(1+2*k.log()/(a*a)).sqrt()
        assert (y+(y*y+4/(a*a)).sqrt())/2 < A(B)/100
        assert y/(1+rho)<A(C)/100
    # An upper bound for the rare loss at either of the two thresholds.
    def bad(T):
        s=A(0)
        for j,B,C in [(1,133,56),(2,150,64)]:
            k=A(T-j)
            x=(1+one/k).log()/(L*B/100)-L*C/100
            s+=k*B/(100*rho)*stop(x)
        return s
    assert bad(3)<A(3)/1000
    for T in range(4,51):
        assert bad(T)<A(8)/100*(T-3)**2
    assert A(283)/100/rho*stop(-L*64/100) < A(8)/100*47**2/50
    assert F(3,1000)+F(8,100)*F(13,10)==F(107,1000)
    print("Copy comparison. Cost below 0.107, including the infinite tail.")


def copy_gain():
    assert (a*a+2*(A(3)/2).log()).sqrt() < a+one/5
    assert (a+one/5)/a < A(111)/100
    assert two.log()*2/3 > A(46)/100
    assert A(3).log()*2/3 > A(732)/1000
    assert (A(3)/2).log()*100/133>A(3)/10
    assert A(3)/4*L < A(46)/100
    assert Q(a*A(3).sqrt())<A(4)/10000
    assert Q((a-A(275)/1000)/A(3).sqrt())+Q(a)<A(21)/100
    assert Q(A(11)/10-A(49)/110/A(2))+Q(a*A(3).sqrt())<A(21)/100
    assert Q(19)<one/10**6
    assert (A(3)/2).log()+A(3)/4*L<A(49)/100
    assert Q(A(3)/4)>A(210001)/10**6
    # Integral of the conditional excess over a strip of width 0.75 sigma.
    q=A(3)/4
    g=2*(-A(111)/100*L*q-(L*q/a)**2/2).exp()
    assert g*(stop(A(0))-stop(q)-q*A(210001)/10**6)>A(18)/100
    # The merged pair. Two ranges of the conditional standard deviation.
    assert 1-(A(4)/10/a)**2>(A(978)/1000)**2
    assert A(978)/1000*A(732)/1000*5/2-A(4)/10/(1+A(978)/1000)>A(158)/100
    assert Q(A(6)/10)-Q(A(158)/100)-A(4)/10000>A(2)/10
    assert 3*(1-(-A(24)/100).exp())>A(16)/10*A(4)/10
    assert (A(732)/1000-A(3)/10)/3/(A(11)/10)>A(127)/1000
    assert 3*(1-(-A(3)/10).exp())*(A(127)/1000*phi(A(11)/10)-A(4)/10000)>A(18)/100*L
    assert F(675,1000)*F(18,100)-F(107,1000)>F(1,100)
    print("Either a crossing or the merged pair supplies coefficient 0.18.")


def direct():
    def cost(x):
        return x/(1-x*x).sqrt()*(-a*a*x/(1-x)).exp()
    assert A(262)/264 < one
    assert (a*a-1)*A(41)/59>1
    assert a-A(85)/100*(a+one/5)>0
    assert A(11)/100<A(195)/1000
    assert (A(7)/100 > one/10000 and A(44)/100 > one/10000
            and one/5000-one/100000 > one/10000)
    assert rho*A(5)/10-one/10*(1-one/4).sqrt()>A(41)/100
    assert rho*A(85)/100-one/10*(1-(A(85)/100)**2).sqrt()>A(79)/100
    for k,j,top in [(one/2,A(41)/100,A(32)/100),(A(85)/100,A(79)/100,one/100000)]:
        assert 2*(A(216)/100*(cost(rho)+cost(k))+A(371)/100*cost(j))<top
    assert 2*Q(A(216)/100)>A(3)/100
    assert a*a/10<two.log()
    assert (A(3)/2)**(5*rho/(3*(1+rho)))>A(139)/100
    assert rho/2*(1-(-2*rho*a*a/(1-rho*rho)).exp())>A(497)/1000
    assert rho/(1+rho)>A(498)/1000
    def lower(z):
        return A(497)/1000*(A(498)/1000*z*z).exp()
    # Riemann lower sum for the favorable y orientation.
    def calc(K,n):
        d=a/n
        val=A(0)
        for i in range(n):
            q=d*(i+1)
            g=(a-K*(a+one/5)).min(a-q)
            val+=2*d*(1-(-L*d*i).exp())*(-q*q/2).exp()*(1-Q(g)-Q(a))
        return val
    for n in [384,509]:
        for K in [one/2,A(85)/100]:
            b=calc(K,n)*a*A(139)/100
            limit=A(107)/100 if K==one/2 else A(76)/100
            assert b*lower(a)*A(95)/100 > limit
            assert b*lower(A(216)/100)*A(675)/1000 > limit
    c=lower(a)*10*(A(2)/3-A(65)/100)*A(5)/4*(-((A(20)/13).log()/L)**2/2).exp()*A(675)/1000
    assert c>one/5000
    assert (A(2)/3-A(65)/100)>0
    assert A(995)/1000*a*a/(1+A(995)/1000)>1
    print("Direct comparison. Two lower sums passed with 384 and 509 panels.")
    print("Gain above 1.07, 0.76 or 0.0002. Loss below 1, 0.32 or 0.00001.")


def states():
    from itertools import product
    def hit(x,y,z):
        return any(q<=i for i,q in enumerate(sorted((x,y,z)),1))
    for x,y,z in product(range(1,5),repeat=3):
        old=hit(x,y,z)
        new=hit(x,x,z)
        assert new==((x<=2) or (z==1) or (x<=3 and z<=3))
        loss=(x>3 and y<=2) or (x>2 and y==1)
        gain=x==2 and y>2 and z>3
        assert int(old)-int(new)<=int(loss)-int(gain)
        if gain:
            assert new and not old
    print("All 64 bin configurations passed the copy comparison.")


def ranks():
    # A separate calculation by sorting the complete vector. A bin i <= m
    # represents ((i-1)t, it]. Bin m+1 collects all values above mt.
    from itertools import combinations_with_replacement, product
    def success(vec):
        return max((i for i,x in enumerate(sorted(vec),1) if x<=i),default=0)
    count=0
    for m in range(3,8):
        bins=range(1,m+2)
        for ext in combinations_with_replacement(bins,m-3):
            def T(c):
                return c+max((j for j,p in enumerate(ext,1) if p<=c+j),default=0)
            zero,u,v,d=map(T,range(4))
            for x,y,z in product(bins,repeat=3):
                n=success(ext+(x,y,z))
                k=success(ext+(x,x,z))
                s=sorted((x,y,z))
                assert bool(n)==bool(zero or s[0]<=u or s[1]<=v or s[2]<=d)
                assert bool(k)==bool(zero or x<=v or z<=u or max(x,z)<=d)
                loss=(y<=v and x>d)+(y<=u and x>v)
                gain=d==3 and x==2 and y>2 and z>3
                assert int(n>0)-int(k>0)<=loss-int(gain)
                if d==3:
                    assert n==success((x,y,z)) and k==success((x,x,z))
                    assert all(p>max(n,k) for p in ext)
                count+=1
    print("Direct ranks with exterior labels, dimensions 3 through 7:",count)


if __name__=="__main__":
    states()
    ranks()
    merge_error()
    copy_gain()
    direct()
