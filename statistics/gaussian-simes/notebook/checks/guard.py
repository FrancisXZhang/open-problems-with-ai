"""Local free-space preflight and watchdog for the Simes project. Linux, stdlib only."""
import os, shutil, signal, subprocess, sys, time
from pathlib import Path

LIMIT = 30_000_000_000
ROOT = Path(__file__).resolve().parent
def free():
    paths = {ROOT, Path.cwd(), Path(os.environ.get("TMPDIR", "/tmp")), Path("/tmp")}
    return min(shutil.disk_usage(p).free for p in paths)
def preflight():
    n = free()
    if n <= LIMIT:
        print(f"PAUSE: {n:,} bytes available (at most 30 GB).", file=sys.stderr, flush=True)
        return False
    return True
def run(argv):
    if not preflight():
        return 75
    print(f"Free space: {free()/1e9:.3f} GB. Pause at 30 GB.", file=sys.stderr, flush=True)
    if not argv:
        return 0
    env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    job=subprocess.Popen(argv, start_new_session=True,env=env)
    try:
        while job.poll() is None:
            try:
                job.wait(timeout=1)
            except subprocess.TimeoutExpired:
                if not preflight():
                    return 75
        return job.returncode if preflight() else 75
    finally:
        if job.poll() is None:
            try:
                os.killpg(job.pid,signal.SIGTERM)
                job.wait(timeout=2)
            except subprocess.TimeoutExpired:
                os.killpg(job.pid,signal.SIGKILL)
                job.wait()
            except ProcessLookupError:
                pass
if __name__=='__main__':
    raise SystemExit(run(sys.argv[2:] if sys.argv[1:2]==['--'] else sys.argv[1:]))
