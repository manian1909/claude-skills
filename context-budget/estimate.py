"""Estimate token cost of reading files or folders. Usage: estimate.py <path>..."""
import os
import sys

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".next", "target", ".mypy_cache"}


def is_binary(path):
    try:
        with open(path, "rb") as f:
            return b"\0" in f.read(4096)
    except OSError:
        return True


def files_under(path):
    if os.path.isfile(path):
        yield path
        return
    for root, dirs, names in os.walk(path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            yield os.path.join(root, n)


def estimate(paths):
    rows = []
    for p in paths:
        for f in files_under(p):
            if not is_binary(f):
                rows.append((os.path.getsize(f) // 4, f))
    return sorted(rows, reverse=True)


def main(argv):
    if not argv:
        sys.exit(__doc__)
    rows = estimate(argv)
    total = sum(t for t, _ in rows)
    print(f"~{total:,} tokens in {len(rows)} text files")
    for t, f in rows[:10]:
        print(f"{t:>10,}  {f}")


if __name__ == "__main__":
    main(sys.argv[1:])
