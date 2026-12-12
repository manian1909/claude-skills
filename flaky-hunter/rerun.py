"""Run a command N times and report pass/fail. Usage: rerun.py [-n N] -- <command...>"""
import subprocess
import sys


def main(argv):
    if "--" not in argv:
        sys.exit(__doc__)
    split = argv.index("--")
    opts, cmd = argv[:split], argv[split + 1:]
    n = int(opts[opts.index("-n") + 1]) if "-n" in opts else 10
    if not cmd:
        sys.exit(__doc__)
    passed, first_fail = 0, None
    for i in range(1, n + 1):
        r = subprocess.run(cmd, capture_output=True, text=True, errors="replace", shell=len(cmd) == 1)
        ok = r.returncode == 0
        passed += ok
        print(f"run {i}/{n}: {'pass' if ok else 'FAIL'}", flush=True)
        if not ok and first_fail is None:
            first_fail = (r.stdout + r.stderr)[-4000:]
    print(f"\n{passed}/{n} passed")
    if first_fail:
        print("--- first failure (tail) ---\n" + first_fail)
    return 0 if passed == n else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
