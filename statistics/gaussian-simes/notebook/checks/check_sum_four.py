"""Lower bound on four-test acceptance at the standardized sum. Python + Arb."""
from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial
from flint import arb as A,ctx

ctx.prec = 128
Q = 1<<26
S = 1<<48
R = A(2).sqrt()
norm = (A(2)*A.pi()).sqrt()
den = 6*Q**3
scale = den*S**3


def need(ok,*data):
    if not ok:
        raise ArithmeticError(data)


def down(x):
    a = x.floor().unique_fmpz()
    if a is None:
        raise ArithmeticError(x)
    return int(a)


def cube(x):
    return x**3 if x>0 else 0


def below(t,x,y,z):
    return (cube(t)-cube(t-x)-cube(t-y)-cube(t-z)
            +cube(t-x-y)+cube(t-y-z)+cube(t-x-z)-cube(t-x-y-z))


def build(nlo,nhi,pitch):
    n = (nhi-nlo+pitch-1)//pitch
    e = [nlo+(nhi-nlo)*j//n for j in range(n+1)]
    cells = []
    pre = [0]
    def f(x):
        v = A(x)/Q
        cdf = ((v/R).erf()+1)/2
        density = (-(v*v)/2).exp()/norm
        return down(cdf*S),down(density*S)
    c,g=f(e[0])
    for a,b in zip(e,e[1:]):
        h,k=f(b)
        p=h-c-1
        need(p>=0)
        cells.append((a,b,p,min(g,k),max(g,k)+1))
        pre.append(pre[-1]+p)
        c,g=h,k
    return (e,pre,cells)


def box(ix,iy,iz,h):
    ex,px,xs=ix
    ey,py,ys=iy
    ez,pz,zs=iz
    if ex[0]+ey[0]+ez[0]>=h or ex[-1]+ey[-1]+ez[-1]<=-h:
        return 0
    if ex[0]+ey[0]+ez[0]>=-h and ex[-1]+ey[-1]+ez[-1]<=h:
        return den*px[-1]*py[-1]*pz[-1]
    if len(zs)<max(len(xs),len(ys)):
        return box(*sorted((ix,iy,iz),key=lambda b:len(b[2])),h)
    tot = 0
    for a,b,p,l,L in xs:
        for c,d,q,m,M in ys:
            left=max(0,bisect_right(ez,-h-b-d)-1)
            right=min(len(zs),bisect_left(ez,h-a-c))
            if left>=right:
                continue
            start=bisect_left(ez,-h-a-c)
            stop=bisect_right(ez,h-b-d)-1
            if start<stop:
                tot+=den*p*q*(pz[stop]-pz[start])
            for j in range(left,right):
                if start<=j<stop:
                    continue
                e,f,r,k,K=zs[j]
                x,y,z=b-a,d-c,f-e
                shift=a+c+e
                vol=below(h-shift,x,y,z)-below(-h-shift,x,y,z)
                allvol=6*x*y*z
                need(0<=vol<=allvol)
                tot+=max(vol*l*m*k,den*p*q*r-(allvol-vol)*L*M*K)
    return tot


def sorted_ok(seq):
    return all(j<=i for i,j in enumerate(sorted(seq)))


def bound(T,n):
    cuts=[R*(1-T*j/4).erfinv() for j in (4,3,2,1)]
    borders=[0]+[down(v*Q) for v in cuts]
    h=[down(v*A(3).sqrt()*Q) for v in cuts]
    pitch=Q//n
    blocks=[]
    for l,r in zip(borders,borders[1:]):
        need(0<=l<r)
        blocks.append((build(l,r,pitch),build(-r,-l,pitch)))
    total=0
    for seq in combinations_with_replacement(range(4),3):
        valid=[j for j in range(4) if sorted_ok(seq+(j,))]
        if not valid:
            continue
        mult=12
        for k in Counter(seq).values():
            mult//=factorial(k)
        i,j,k=seq
        for t,u in product((0,1),repeat=2):
            total+=mult*box(blocks[i][0],blocks[j][t],blocks[k][u],h[max(valid)])
    return A(total)/scale, sum((-(c*c)/2).exp() for c in cuts)



def middle():
    # alpha expressed in units of 1/100000. Acceptance is nonincreasing.
    verified=Counter()
    worst=10**6
    stack=[(5000,96000,0)]
    while stack:
        lo,hi,depth=stack.pop()
        H,cost=bound(A(hi)/100000,8)
        gap=H-4*cost/(3*249)-1+A(lo)/100000
        if gap>0:
            verified[depth]+=1
            worst=min(worst,down(gap*10**9))
        else:
            need(hi-lo>1,lo,hi,gap)
            mid=(lo+hi)//2
            stack.extend(((lo,mid,depth+1),(mid,hi,depth+1)))
    print("middle intervals",sum(verified.values()),"by depth",sorted(verified.items()))
    print("minimum certified surplus in billionths",worst)


def high(n=512):
    # Positive magnitudes of the two independent factors. Use only [0,2]^2.
    # Scale the linear forms by 10000*n. Everything in the double loop is integer.
    G=lambda x:(x/R).erfc()
    need(G(A(51)/1000)<A(96)/100)
    for q,t in ((3186,3),(6744,2),(11503,1)):
        need(G(A(q)/10000)>A(t)/4)
    need(1/A(3).sqrt()+A(8)/1000<A(586)/1000)
    for rho,cap in ((8,101),(586,125)):
        need((A(51)/1000)**2 < (A(cap)/100*(1-(A(rho)/1000)**2).sqrt()).log())
    need(G(A(7)/2)*3<A(15)/10000)
    need((A(7)/2+A(51)/1000)*2/250<A(29)/1000)
    need(A(51)/1000/A(3).sqrt()<A(3)/100)
    need(2*(A(1)/498).sin()>A(1)/250)
    need(3*578**2>10**6 and 3*817**2>2*10**6)
    need(6*408**2<10**6<6*409**2 and 2*707**2<10**6<2*708**2)
    def wins(x,y,z):
        return (min(x,y,z)<3186*n and max(x,y,z)<11503*n and
                ((x<6744*n)+(y<6744*n)+(z<6744*n))>=2)
    def gap(i,j,a,b,c,d):
        return max(b*(i+1)-c*j, d*(j+1)-a*i)
    masses=[]
    last=0
    for i in range(1,2*n+1):
        cur=down((A(i)/n/R).erf()*S)
        need(cur>last+1)
        masses.append(cur-last-1)
        last=cur
    p1=p4=0
    for i,x in enumerate(masses):
        for j,y in enumerate(masses):
            w=x*y
            a,b=10000*(i+1)+290*n,10000*(j+1)+290*n
            p1+=w*(wins(a,b,5780*(i+j+2)+590*n)
                   +wins(a,b,5780*(1+abs(i-j))+590*n))
            m=590*n
            p4+=w*wins(8170*(i+1)+m,4090*(i+1)+7080*(j+1)+m,
                        gap(i,j,4080,4090,7070,7080)+m)
    print("centered probabilities, lower bounds in millionths",
          10**6*p1//(2*S*S),10**6*p4//(S*S))
    need(p1*100>32*2*S*S and p4*100>33*S*S)
    need(3*3200+3300-4*15>10000+3*(101+125)*4)


def group_bounds():
    # Constants in Note 1186 for the comparison with group averages.
    G=lambda x:(x/R).erfc()
    g=lambda x:2*(-x*x/2).exp()/norm
    need(G(A(3))<A(1)/100)
    need(g(A(0))>A(79)/100 and g(A(0))<1)
    need(g(A(3))/G(A(3))<4 and g(A(2))/G(A(2))<A(5)/2)
    need(G(A(2))<A(1)/20)
    need(3/(1-A(1)/(2*300**2)).sqrt()<A(31)/10)
    need(20*A(4)/100+500/A(79)<8)
    need(10*A(-63).exp()+64*8*5*A(-39).exp()/12<A(1)/10**12)
    for cap,eps,net in ((9600,200,28),(9999,1,A(8)/10)):
        # cap / 10000, weight tolerance eps / 10^7, net gap times 10^6.
        upper=A(cap)/10000*(1+4*A(eps)/10**7)
        gap=4*A(eps)/10**7+A(1)/10**12+A(net)/10**6
        need(A(108729)/10**9>gap and A(128)/10**4*(1-upper)>gap)
    print("group error and net gaps passed")


if __name__=='__main__':
    middle()
    high()
    group_bounds()
