"""Small levels, five or six tests with spectral deviation at most 3/4."""
from check_small_bipartite import a,b,A,tail,need,cap,mass,event,L3,floor,S,ctx
from functools import lru_cache
ctx.prec=160
radius=A(3)/4
M=48


def main_gain(H):
    d=a-2*H*(a+L3/a)-H*A(8).log()/((1-H)*b)
    return 2*b*b*(A(2).log()-A(1)/8)*(1-4*event(d))


def weak():
    for j in range(M+1):
        for k in range(2,7):
            x=k*(-A(j)/4).exp()
            need(x<1 or x>=1)
    need(2*tail(a)>A(1)/1000 and 2*tail(b)>A(1)/2500)
    H=A(1)/100
    loss=2*(A(968)/1000)*H*(b*b+1)*S/((1-H)**2*(1-5*H)*(1-H**2).sqrt())
    margin=main_gain(H)-loss
    need(margin>0)
    print('weak margin in millionths',floor(margin*10**6))


@lru_cache(None)
def weights(j):
    return tuple(k*(mass(k,j)-mass(k,j+1)) for k in range(2,7))


def loss(H,r,R):
    # Divide by the focal absolute correlation.
    total=0
    for j in range(M):
        u=A(j+1)/4
        e=event(a-2*H*(a+L3/a)/(1+r)-H*u/((1-R)*b))
        f=event(a*(1-2*H/(1-R))-H*u/((1-R)*a))
        p=cap(4*e,A(1))
        total+=weights(j)[0]*p
        for k in range(3,7):
            total+=weights(j)[k-2]*cap(4*f/(k-2),A(1))
    total+=sum(k*mass(k,M) for k in range(2,7))
    return total*(-a*a*r/(1-r)).exp()/(2*(1-R*R).sqrt())


def largest(h,H):
    v=cap(2*H,(2*radius*(radius-h)).sqrt())
    gain=0
    for j in range(M):
        u=A(j+1)/4
        X=1+u/(b*b)
        L=2*X/(1+h)+(X-1)**2/(1-H*H)
        bound=v/(1+h)+H*(X-1)/(1-H)
        if H*X<=1:
            bound=cap(bound,H*(1+X)/(1+h))
        gap=a-bound*(a+L3/a)
        if not gap>0:
            continue
        need(bound<1 and L>1)
        good=1-4*event(gap/(1-bound**2/L).sqrt())
        if not good>0:
            continue
        density=h/(1-h*h).sqrt()*(b*b*h/(1+h)-H**2*(u/b)**2/(2*(1-H*H))).exp()/X
        gain+=good*density*weights(j)[0]/2
    return gain


def cases():
    least=[10**12]*3
    counts=[0]*3
    for i in range(2,150):
        h,H=A(i)/200,A(i+1)/200
        if i>=90:
            cost=15*S/(2*a*a*A(1).exp())
            margin=largest(h,H)-cost
            need(margin>0,i,margin)
            least[2]=min(least[2],floor(margin*10**6))
            counts[2]+=1
            continue
        if i<36:
            leading=main_gain(H)
        else:
            leading=largest(h,H)-S*H*(-a*a*h/(1-h)).exp()/(2*(1-H*H).sqrt())
        for j in range(i+1):
            r,R=A(j)/200,A(j+1)/200
            u=loss(H,r,R)
            if i<36:
                margin=leading-5*u/(2*h)
                slot=0
            else:
                margin=leading-14*R*u
                slot=1
            need(margin>0,i,j,margin)
            least[slot]=min(least[slot],floor(margin*10**6))
            counts[slot]+=1
    for c,v in zip(counts,least):
        print('boxes',c,'margin in millionths',v)


if __name__=='__main__':
    weak()
    cases()
