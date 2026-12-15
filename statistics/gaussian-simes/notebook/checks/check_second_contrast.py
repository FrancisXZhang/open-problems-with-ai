"""Exact comparisons for a second cross correlation in the pair model."""
from fractions import Fraction as F
from pathlib import Path
import math

def need(test):
    if not test:
        raise ArithmeticError("bound not met")


def check(rows):
    unit=10**8
    q=F(9,500)
    need(F(3,4)+F(7,4)*q < F(17,20))
    data=[tuple(map(int,line.split())) for line in rows if line[:1].isdigit()]
    need(data[0][0]==unit//20 and data[-1][1]==unit-unit//10000)
    need(sum(c for _,_,c,_ in data)==320)
    need(all(x[1]==y[0] for x,y in zip(data,data[1:])))
    lows=[]
    for l,r,c,g in data:
        need(l<r and c>0)
        a=F(r,unit)
        mu=F(g,unit)
        if r<=76000000:
            v=a*(1-a) if a<=F(1,2) else F(1,4)
            squared=v*q**4/(1-q**4)
            radius=math.isqrt((squared*unit**4)//1)+1
            loss=F(radius,unit**2)/(1-a)
        else:
            need(l>=76000000)
            loss=4*q**2/(1-q**2)
        need(mu-loss>F(1,10**6))
        lows.append(((mu-loss)*unit//1,l,r))
    print("Rows",len(data),"minimum normalized surplus in units of 1e-8 and its level band",*min(lows))
    print("PASS")


if __name__=="__main__":
    source=Path(__file__).resolve().with_name('shared-pairs.txt')
    if not source.exists():
        source=source.parent.parent/'results'/source.name
    check(source.read_text().splitlines())
