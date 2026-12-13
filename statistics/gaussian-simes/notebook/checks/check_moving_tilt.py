"""Finite deterministic tests for notes 202--204. Requires python-flint 0.9.0.
Rational coordinates for band membership, Arb for tilted likelihoods.
"""
from fractions import Fraction as Q
from flint import arb, ctx

def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)

def ball(r):
    return arb(r.numerator)/r.denominator

def tail(x):
    return (ball(x)/arb(2).sqrt()).erfc()

def dot(u,v):
    return u[0]*v[0]+u[1]*v[1]

def path_test(a,n):
    # Duplicate, opposite, non-axis and nearly aligned directions.
    t=Q(1,a**2)
    v=((Q(1),Q(0)),(Q(1),Q(0)),(Q(-1),Q(0)),(Q(0),Q(1)),
       (Q(3,5),Q(4,5)),(Q(4,5),Q(-3,5)),((1-t*t)/(1+t*t),2*t/(1+t*t)))
    roots=(Q(1,2),Q(1,2),Q(1,2),Q(1,4),Q(1,3),Q(1,a),Q(1,2))
    weights=tuple(Q(x,100) for x in (3,11,18,9,27,17,15))
    check(sum(weights)==1 and all(dot(u,u)==1 for u in v),"inputs")
    d=tuple((u[0]*r,u[1]*r) for u,r in zip(v,roots))
    h=Q(1,a**3)
    xs=[a+Q(k,a) for k in range(n+1)]
    q=[tail(x)/tail(Q(a)) for x in xs]
    check(n+1<=9*a**2 and xs[-1]<=8*a,"grid")
    S=sum(ball(w)*ball(-r*r*a*a/2).exp() for w,r in zip(weights,roots))
    prior=[ball(w)*ball(-r*r*a*a/2).exp()/S for w,r in zip(weights,roots)]
    check(sum(prior).contains(1),"normalization")
    early=last=excluded=steps=0
    for j,u in enumerate(v):
        for offset in (Q(-5,3),Q(1,3),Q(3)):
            W=(-7*h*u[0]/2-offset*u[1],-7*h*u[1]/2+offset*u[0])
            prev=None
            hit=False
            admissible=True
            for m,x in enumerate(xs):
                z=(W[0]+x*d[j][0], W[1]+x*d[j][1])
                inside=[k for k,(r,p) in enumerate(zip(roots,v))
                        if -4*h<=dot(z,p)-r*x<=-3*h]
                check(j in inside,"selected direction persists")
                A=sum(weights[k] for k in inside)
                # Compute the actual density ratio from the two squared norms.
                probs=[]
                for k,dk in enumerate(d):
                    back=(z[0]-x*dk[0],z[1]-x*dk[1])
                    g=(dot(z,z)-dot(back,back))/2
                    check(g==x*dot(dk,z)-x*x*roots[k]**2/2,"shift identity")
                    probs.append(prior[k]*ball(g).exp())
                L=sum(probs)
                P=sum(probs[k] for k in inside)/L
                if P<ball(Q(1,a**6)):
                    admissible=False
                else:
                    check(P>ball(Q(1,a**6)),"ambiguous posterior")
                    check(ball(A)>=q[m]*L*S/a**6,"mass vs likelihood")
                    if m==0:
                        check(L*S<a**6,"starting log likelihood")
                    else:
                        check(L<arb(16).exp()*a**6*prev,"relative increment")
                    steps+=1
                if not hit and L*S>=a**8:
                    hit=True
                    if admissible:
                        check(ball(A)>2*q[m] and L*S<arb(16).exp()*a**14,
                              "early branch")
                prev=L
            if not admissible:
                excluded+=1
            elif hit:
                early+=1
            else:
                check(L*S<a**8 and ball(A)/q[-1]/L>S/a**8,"terminal branch")
                last+=1
    check(early>0 and last>0 and excluded>0,"both alternatives and posterior failure")
    return early,last,excluded,steps

def endpoint_test(a):
    h=Q(1,a**3)
    # Uniform comparisons in 203, using monotonicity of normal hazard.
    check(ball(4*(8*a+Q(1,a))/a**2).exp()<2,"earlier witness")
    check(ball(10*h*(8*a+1)).exp()<2,"extend by 10h")
    check(ball(Q(8*a+1,a**4)).exp()<2,"median ratio")
    check(tail(2*Q(a))<tail(Q(a))**2/2,"row mass")
    phi=ball(-8*h*h).exp()/(2*arb.pi()).sqrt()
    check(phi*ball(h)-ball(Q(9,a**4))>ball(h)/4,"posterior loss")
    for r in (Q(0),Q(1,2),Q(3,5),Q(3,4),Q(99,100),Q(1)):
        lam=(1-r)/(1+r)
        check((lam<Q(1,3))==(r>Q(1,2)),"exponent sign")
        check((1-r*r)*lam==(1-r)**2,"residual scale")
        if r==Q(3,5):
            check((Q(1,3)-lam)/2==Q(1,24),"example")
    check(-3-2-14==-19 and -19-4-2==-25 and -11-8==-19,"powers of a")

if __name__=="__main__":
    for prec in (144,224):
        ctx.prec=prec
        a=128
        endpoint_test(a)
        counts=path_test(a,256)
        print("prec",prec,"scalar checks OK. 21 paths of 257 points",
              "early %d terminal %d excluded %d verified points %d"%counts)
