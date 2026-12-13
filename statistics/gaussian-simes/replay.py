"""Compare selected deterministic checks against the stored UTF-8 logs."""
import argparse
import difflib
import os
from pathlib import Path
import shutil
import subprocess
import sys

BOOK = Path(__file__).resolve().parent / 'notebook'
CORE = [
    ('audit_halfplus_triples.py', 'halfplus-triples-checks.txt'),
    ('audit_halfplus.py', 'halfplus-checks.txt'),
    ('audit_selective_triples.py', 'selective-triples-checks.txt'),
]
EXTRA = [
    ('audit_global_triples.py', 'global-triples-checks.txt'),
    ('audit_cluster_range.py', 'cluster-range-checks.txt'),
    ('audit_neighbor_range.py', 'neighbor-range-checks.txt'),
    ('audit_polynomial_range.py', 'polynomial-range-checks.txt'),
    ('certify_cone.py', 'cone-checks.txt'),
    ('check_planar_order.py', 'planar-order-checks.txt'),
    ('check_uniform_bound.py', 'uniform-bound-checks.txt'),
    ('check_moving_tilt.py', 'moving-tilt-checks.txt'),
]
FORMAL = [('halfplus-lemmas.smt2', 'halfplus-lemmas-checks.txt')]

def replay(program, log):
    if program.endswith('.smt2'):
        exe = shutil.which('z3')
        if not exe:
            raise SystemExit('Missing z3. Activate the project environment.')
    else:
        exe = sys.executable
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
    run = subprocess.run([exe, program], cwd=BOOK if program.endswith('.smt2') else BOOK / 'checks', env=env, check=True,
                         text=True, encoding='utf-8', stdout=subprocess.PIPE)
    expected = (BOOK / 'results' / log).read_text(encoding='utf-8')
    if run.stdout != expected:
        delta = difflib.unified_diff(expected.splitlines(True), run.stdout.splitlines(True),
                                     fromfile=log, tofile=program)
        sys.stderr.writelines(delta)
        raise SystemExit('Output differs. Inspect the diff before relying on this result.')
    if program.endswith('.smt2') and run.stdout.splitlines() != ['unsat']*7:
        raise SystemExit('Expected seven unsatisfiable formulas.')
    print('PASS', program, flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all',action='store_true',help='include Z3 and historical checks')
    parser.add_argument('--z3',action='store_true',help='include seven real-algebra checks')
    args=parser.parse_args()
    tasks=CORE.copy()
    if args.z3 or args.all:
        tasks.extend(FORMAL)
    if args.all:
        tasks.extend(EXTRA)
    for item in tasks:
        replay(*item)
    print(len(tasks),'outputs matched. The Gaussian argument still requires independent review.')

if __name__ == '__main__':
    main()
