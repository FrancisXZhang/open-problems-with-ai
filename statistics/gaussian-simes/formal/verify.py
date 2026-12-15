"""Recheck the Lean sources, exact axiom list, Z3 queries and planar data."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def run(*args):
    print("+", *args, flush=True)
    pr = subprocess.run(args, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                        text=True, encoding="utf-8")
    if pr.returncode:
        print(pr.stdout)
        raise SystemExit(pr.returncode)
    return pr.stdout


def main():
    version = run("lean", "--version").strip()
    if "version 4.24.0," not in version:
        raise SystemExit(version)
    print(version)
    run("lake", "build")
    declarations = []
    for mod in ["Simes", "Calibration", "Cover", "Grid"]:
        report = run("lake", "env", "lean", mod + ".lean")
        if "warning:" in report or "sorryAx" in report:
            raise SystemExit(report)
        declarations.extend(line.strip() for line in report.splitlines()
                            if re.match(r"^'Simes\.", line))
    expected = (ROOT / "axioms.txt").read_text(encoding="utf-8").splitlines()
    if sorted(declarations) != expected or len(declarations) != 19:
        raise SystemExit("Unexpected list of axioms\n" + "\n".join(sorted(declarations)))
    print("PASS 19 Lean declarations with recorded dependencies")
    print(run("z3", "-version").strip())
    if run("z3", "algebra.smt2").splitlines() != ["unsat"] * 5:
        raise SystemExit("Unexpected solver output")
    print("PASS 5 polynomial queries")
    print(run(sys.executable, "-B", "emit_grid.py").strip())


if __name__ == "__main__":
    main()
