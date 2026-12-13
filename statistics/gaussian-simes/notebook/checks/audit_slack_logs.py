"""Check all log enclosures in Note 248 via a telescoping sum with integer bounds."""
import os
from pathlib import Path
import subprocess
import tempfile

S=300_000
F=10**9
K=10**21

def step(i):
    # log((i+1)/i) = 2 atanh(1/(2i+1)).
    D=2*i+1
    terms=17 if i<=16 else 6 if i<=1024 else 3
    low=0
    for k in range(terms):
        j=2*k+1
        low+=2*K//(j*D**j)
    j=2*terms+1
    # The omitted odd powers have a geometric tail with ratio <= D^-2.
    denom=j*D**(j-2)*(D*D-1)
    return low,low+terms+(2*K+denom-1)//denom

def run():
    source=Path(__file__).resolve().with_name('audit_slack_triples.cpp')
    with tempfile.TemporaryDirectory(prefix='simes-log-') as tmp:
        binary=Path(tmp)/'test'
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2',str(source),'-o',str(binary)],check=True)
        with subprocess.Popen([binary,'--logs'],stdout=subprocess.PIPE,text=True) as job:
            lo=hi=maxwidth=0
            for i in range(S,0,-1):
                if i<S:
                    u,v=step(i)
                    lo+=u
                    hi+=v
                n,L,H=map(int,job.stdout.readline().split())
                if not (n==i and L*K<=-hi*F<=-lo*F<=H*K):
                    raise ArithmeticError((i,n,L,H,-hi,-lo))
                maxwidth=max(maxwidth,H-L)
            if job.stdout.readline() or job.wait()!=0:
                raise RuntimeError('log table output error')
        print('verified logarithm intervals',S)
        print('largest table width in units of 1e-9',maxwidth)
        print('largest check width in units of 1e-21',hi-lo)

if __name__=='__main__':
    run()
