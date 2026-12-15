"""Small levels with five or six tests, independent within each of two groups."""
from check_star_bernstein import A,ctx,need,cap,floor
from functools import lru_cache
ctx.prec=128
a=A(329)/100
b=A(354)/100
half=A(1)/2
L3=A(3).log()
S=sum(k*A(k).log() for k in range(2,7))


def tail(x):
    return (x/A(2).sqrt()).erfc()/2


def event(d):
    return tail(d)+tail(a) if d>0 else A(1)


def main_gain(H):
    gap=a-H/(1-H**2)*(a+(L3+A(8).log())/a)
    return 2*(A(2).log()-A(1)/8)*(1-4*event(gap))


def weak():
    need(2*tail(a)>A(1)/1000 and 2*tail(b)>A(1)/2500)
    h=A(1)/50
    sigma=(1-h*h).sqrt()
    loss=(A(968)/1000)*h*(1+1/b**2)*S/((1-h)**2*(1-3*h)*sigma)
    margin=main_gain(h)-loss
    need(margin>A(1)/4)
    print('weak margin in millionths',floor(margin*10**6))


@lru_cache(None)
def mass(k,j):
    # Integral over 0 < p <= exp(-j/4).
    p=(-A(j)/4).exp()
    return (k-1)*p if k*p<1 else (k*p).log()+1-p


def loss(H,R,r):
    small=a*(1-H/(1-R))
    total=0
    last=48
    for j in range(last):
        u=A(j+1)/4
        common=small-H*u/(a*(1-R*R))
        t2=event(common-H*L3/(a*(1-R)))
        t3=event(common)
        for k in range(2,7):
            p=cap(4*(t2 if k==2 else t3)/max(1,k-2),A(1))
            total+=k*(mass(k,j)-mass(k,j+1))*p
    total+=sum(k*mass(k,last) for k in range(2,7))
    return total*(-a*a*r/(1-r)).exp()/(2*b*b*(1-R*R).sqrt())


def medium():
    least=10**12
    cells=0
    for i in range(2,40):
        low=A(i)/100
        H=A(i+1)/100
        gain=main_gain(H)
        need(gain>0)
        for j in range(0,i+1,2):
            r,R=A(j)/100,A(min(j+2,i+1))/100
            margin=gain-2*loss(H,R,r)/low
            need(margin>0,i,j,margin)
            least=min(least,floor(margin*10**6))
            cells+=1
    print('medium boxes',cells,'margin in millionths',least)


def strong():
    upper=9*S/(2*a*a*A(1).exp())
    least=10**12
    for j in range(400,999):
        h,H=A(j)/1000,A(j+1)/1000
        s=(1-h*h).sqrt()
        side=cap(H,s)
        u=A(4).log() if j<950 else A(2).log() if j<990 else (A(5)/4).log()
        gap=a-side*((a+L3/a)/(1+h)+u/(a*(1-H*H)))
        good=1-4*event(gap)
        integral=(A(2).log()-(-u).exp()) if j<990 else u+(-u).exp()-1
        gain=(h/s)*(b*b*h/(1+h)-H**2*(u/b)**2/(2*(1-H*H))).exp()/(1+u/b**2)
        margin=good*integral*gain-upper
        need(margin>0,j,gap,margin)
        least=min(least,floor(margin*10**6))
    print('strong boxes',599,'margin in millionths',least)


if __name__=='__main__':
    weak()
    medium()
    strong()
