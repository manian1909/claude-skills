"""Lint SKILL.md files. Usage: lint.py [dir]"""
import os
import re
import sys

STOP = set("a an and or the to of for in on with when use user asks is it this that be by as at from runs".split())
REF = re.compile(r"<skill dir>/([\w./-]+)")


def parse(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n?(.*)", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip("'\"")
    return meta, m.group(2)


def words(s):
    return {w for w in re.findall(r"[a-z]{3,}", s.lower()) if w not in STOP}


def lint(root):
    issues, skills = [], []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules"}]
        if "SKILL.md" not in files:
            continue
        path = os.path.join(dirpath, "SKILL.md")
        with open(path, encoding="utf-8") as f:
            meta, body = parse(f.read())
        if meta is None:
            issues.append(("error", path, "no frontmatter block"))
            continue
        name, desc = meta.get("name", ""), meta.get("description", "")
        if not name:
            issues.append(("error", path, "missing name"))
        elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            issues.append(("error", path, f"name '{name}' is not lowercase-kebab"))
        if not desc:
            issues.append(("error", path, "missing description"))
        elif len(desc) > 1024:
            issues.append(("error", path, "description over 1024 chars"))
        else:
            if len(desc) < 60:
                issues.append(("warn", path, "description under 60 chars"))
            if not re.search(r"(?i)use (it )?(when|for|before|after)|when the user", desc):
                issues.append(("warn", path, "description has no trigger phrasing ('Use when ...')"))
        if body.count("\n") > 500:
            issues.append(("warn", path, "body over 500 lines"))
        for ref in REF.findall(body):
            if not os.path.exists(os.path.join(dirpath, ref)):
                issues.append(("error", path, f"references missing file {ref}"))
        skills.append((name, path, words(desc)))
    seen = {}
    for name, path, _ in skills:
        if name and name in seen:
            issues.append(("error", path, f"duplicate name '{name}' (also {seen[name]})"))
        seen.setdefault(name, path)
    for i, (n1, p1, w1) in enumerate(skills):
        for n2, p2, w2 in skills[i + 1:]:
            if w1 and w2 and len(w1 & w2) / min(len(w1), len(w2)) > 0.6:
                issues.append(("warn", p1, f"description overlaps heavily with {n2}"))
    return issues, len(skills)


def main(argv):
    issues, n = lint(argv[0] if argv else ".")
    for level, path, msg in issues:
        print(f"{level:5} {path}: {msg}")
    errors = sum(1 for i in issues if i[0] == "error")
    print(f"{n} skill(s), {errors} error(s), {len(issues) - errors} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
