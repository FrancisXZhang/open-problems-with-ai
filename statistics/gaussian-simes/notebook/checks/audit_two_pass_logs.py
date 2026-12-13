"""Independent rational enclosures for both log tables used in the two passes."""
from audit_slack_logs import S, F, K, step
from pathlib import Path
import os
import subprocess
import tempfile


def verify(name):
    source=Path(__file__).resolve().with_name(name)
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
    for name in ['audit_two_pass_triples.cpp','audit_two_pass_external.cpp']:
        print(name)
        verify(name)
