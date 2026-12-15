"""Arithmetic for the two strong neighbours of one test.
Use python-flint 0.9.0 and the accompanying surface and maximum scripts.
"""
from flint import arb as A, ctx
from check_four_surface import a,b,lam,levels,points
from check_four_maximum import prices

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec=132
one=A(1)
rt=A(2).sqrt()


def tail(x):
    return (x/rt).erfc()/2


def sigma(r):
    return (1-r*r).sqrt()


def constants():
    p=prices()
    assert max(p[40:])<290000 and max(p[50:])<240000
    assert max(p[80:])<76000 and max(p[180:])<=1
    for s in (A(6)/10,A(8)/10):
        assert (1-s+s*145/100/(b*b))/sigma(s)<A(74)/100
    assert (A(3)/2).log()/lam(levels[1]) < A(17)/100
    assert (A(3)/2).log()*(1+A(17)/100/levels[1]) < A(45)/100
    assert 1-A(17)/100/b > A(923)/1000
    assert (A(4)/3).log()/lam(a) < A(126)/1000
    assert (1-A(9)/10)/sigma(A(9)/10)<A(23)/100
    assert 2*A(9)/10/sigma(A(9)/10)>4
    assert (1-A(4)/10)/sigma(A(4)/10)>A(65)/100
    weak=3*(A(7)/6).log()/8*sum(k*(-l*l/3).exp() for k,l in enumerate(levels,2) if k>2)
    assert weak<A(12)/100
    # Inside the slab k=3 alone may charge the selected partner.
    slab_cost=sum(3*k*(-3*l*l/2).exp()/8 *
                  (A(k).log()+((A(4)/3).log() if k==3 else 0))
                  for k,l in enumerate(levels,2))
    assert slab_cost<one/100
    print("Slab negative endpoint plus allocation below 0.010")
    print("Tail ratios, weak endpoint charges and scalar cutoffs passed.")


def enclosure(s,S,W,n,high=False):
    total=A(0)
    for i,(D,M,_,_) in enumerate(points(n)):
        if D is None:
            continue
        wgt=(A(n)/(i+1)-1).min(one/3)
        if high:
            gap1=A(23)/100*b
            gap2=((A(n)/i).log()+A(45)/100)/(A(9)/10)-A(45)/100
        else:
            m=M[0].min(A(145)/100) if S<=A(8)/10 else A(0)
            gap1=((1-s)*b-s*m/b)/sigma(s)
            gap2=(S*D+A(17)/100-(1-S)*b)/sigma(S)
        g=gap1.max(gap2)
        error=tail((b-A(305)/1000-W*(b+D))/sigma(W))
        error+=tail((b-A(305)/1000+W*b)/sigma(W))
        if not error<tail(g):
            continue
        total+=wgt*((b*b-g*g)/2).exp()/(1+D/lam(b))*(1-error/tail(g))
    return s/sigma(s)*total/n


def slab(n):
    for w,low in [(20,77),(25,69)]:
        leaves=0
        todo=[(A(i)/10,A(i+1)/10,0) for i in range(6,9)]
        while todo:
            s,S,k=todo.pop()
            val=enclosure(s,S,A(w)/100,n)
            if val>A(low)/100:
                leaves+=1
            elif k>=10:
                raise ArithmeticError((s,S,w,val))
            else:
                y=(s+S)/2
                todo.extend([(s,y,k+1),(y,S,k+1)])
        print("Slab",n,"weak up to",w,"/ 100, leaves",leaves,"lower",low,"/ 100")
    val=enclosure(A(9)/10,one,A(4)/10,n,True)
    assert val>A(11)/10,val
    print("Large scaled distance, lower 1.10")


def layer(r,R,n):
    w=A(4)/10
    total=A(0)
    for i in range(1,n):
        u=A(i)/(3*n)
        y=-(1-u).log()/(A(923)/1000*r)
        Y=(A(9)/10*b*b/R)*(((A(6)/5)**2-2*(2*u).log()/(b*b)).sqrt()-A(6)/5)
        best=A(0)
        for j in [100,150,200,250,300]:
            V=Y.min(A(j)/100)
            if not V>y:
                continue
            X=a+A(126)/1000+R*V/(b*A(9)/10)
            error=tail((a-w*X)/sigma(w))+tail(a*(1+w)/sigma(w))
            low=tail(y-A(923)/1000*r/2)-2*tail(V-R/(A(19)/10))-error
            best=best.max(low)
        total+=best
    return total*80/(3*n)


def crossings(n):
    todo=[(A(1)/10,A(9)/10,0)]
    count=0
    while todo:
        r,R,k=todo.pop()
        v=layer(r,R,n)
        if v>A(11)/10:
            count+=1
        elif k>=12:
            raise ArithmeticError((r,R,v))
        else:
            mid=(r+R)/2
            todo.extend([(r,mid,k+1),(mid,R,k+1)])
    print("Crossing grid",n,"leaves",count,"lower 1.10")


if __name__=="__main__":
    constants()
    slab(320)
    crossings(180)
    slab(451)
    crossings(257)
