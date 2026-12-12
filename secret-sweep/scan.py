"""Scan git changes for secrets and emails. Usage: scan.py [--staged|--unpushed|--history] [--allow-email ADDR]..."""
import re
import subprocess
import sys

PATTERNS = [
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{50,}")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("stripe-key", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{20,}")),
    ("google-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("llm-api-key", re.compile(r"\bsk-(ant-)?[A-Za-z0-9_-]{32,}")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("assigned-secret", re.compile(r"(?i)\b(password|passwd|secret|api_?key|token)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]")),
]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SAFE_EMAIL = re.compile(r"(@users\.noreply\.github\.com|@example\.(com|org)|^noreply@|^git@)", re.I)
ENV_FILE = re.compile(r"(^|/)\.env(\.[\w-]+)?$|(^|/)(id_rsa|id_ed25519|credentials\.json)$")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def scan_diff(diff, allowed, where=""):
    hits, path, line_no = [], "?", 0
    for raw in diff.splitlines():
        if raw.startswith("+++ "):
            path = raw[6:] if raw.startswith("+++ b/") else raw[4:]
            if ENV_FILE.search(path):
                hits.append((f"{where}{path}", "secret-file", path))
            continue
        if raw.startswith("@@"):
            m = re.search(r"\+(\d+)", raw)
            line_no = int(m.group(1)) - 1 if m else 0
            continue
        if raw.startswith("+"):
            line_no += 1
            hits += scan_line(raw[1:], allowed, f"{where}{path}:{line_no}")
        elif not raw.startswith("-"):
            line_no += 1
    return hits


def scan_line(text, allowed, loc):
    hits = [(loc, kind, m.group(0)) for kind, rx in PATTERNS for m in rx.finditer(text)]
    hits += [(loc, "email", e) for e in EMAIL.findall(text) if e.lower() not in allowed and not SAFE_EMAIL.search(e)]
    return hits


def scan_commits(rev_range, allowed):
    hits = []
    for sha in git("rev-list", *rev_range).split():
        meta = git("show", "-s", "--format=%ae%n%ce%n%B", sha)
        hits += scan_line(meta, allowed, f"commit {sha[:8]} metadata")
        hits += scan_diff(git("show", "--format=", "-U0", sha), allowed, f"{sha[:8]} ")
    return hits


def mask(v):
    return v if "@" in v else v[:4] + "*" * max(len(v) - 4, 0)


def main(argv):
    allowed = {argv[i + 1].lower() for i, a in enumerate(argv) if a == "--allow-email" and i + 1 < len(argv)}
    if "--history" in argv:
        hits = scan_commits(["--all"], allowed)
    elif "--unpushed" in argv:
        hits = scan_commits(["HEAD", "--not", "--remotes"], allowed)
    else:
        hits = scan_diff(git("diff", "--cached", "-U0"), allowed)
    seen = set()
    for loc, kind, val in hits:
        if (loc, kind, val) not in seen:
            seen.add((loc, kind, val))
            print(f"{kind:16} {loc}  {mask(val)}")
    print(f"{len(seen)} finding(s)" if seen else "clean")
    return 1 if seen else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
