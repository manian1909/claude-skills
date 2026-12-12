import importlib.util
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    spec = importlib.util.spec_from_file_location(rel.replace("/", "_"), os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


scan = load("secret-sweep/scan.py")
lint = load("skill-linter/lint.py")
est = load("context-budget/estimate.py")
rerun = load("flaky-hunter/rerun.py")


class SecretSweep(unittest.TestCase):
    def diff(self, path, *lines):
        return f"+++ b/{path}\n@@ -0,0 +1,{len(lines)} @@\n" + "\n".join("+" + l for l in lines)

    def test_finds_keys_and_lines(self):
        hits = scan.scan_diff(self.diff("a.py", "x = 1", 'key = "AKIAABCDEFGHIJKLMNOP"'), set())
        self.assertEqual([(h[0], h[1]) for h in hits], [("a.py:2", "aws-key")])

    def test_assigned_secret_and_private_key(self):
        kinds = {h[1] for h in scan.scan_diff(self.diff("c.py", 'password = "hunter2hunter2"', "-----BEGIN RSA PRIVATE KEY-----"), set())}
        self.assertEqual(kinds, {"assigned-secret", "private-key"})

    def test_email_allow_and_safe(self):
        d = self.diff("r.md", "me@college.edu x@users.noreply.github.com a@example.com")
        self.assertEqual([h[2] for h in scan.scan_diff(d, set())], ["me@college.edu"])
        self.assertEqual(scan.scan_diff(d, {"me@college.edu"}), [])

    def test_env_file_flagged(self):
        self.assertIn("secret-file", {h[1] for h in scan.scan_diff(self.diff(".env", "A=1"), set())})

    def test_clean(self):
        self.assertEqual(scan.scan_diff(self.diff("ok.py", "print('hi')"), set()), [])

    def test_mask(self):
        self.assertEqual(scan.mask("AKIA1234"), "AKIA****")


class SkillLinter(unittest.TestCase):
    def write(self, root, d, text):
        os.makedirs(os.path.join(root, d))
        with open(os.path.join(root, d, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(text)

    def test_repo_skills_have_no_errors(self):
        issues, n = lint.lint(ROOT)
        self.assertGreaterEqual(n, 15)
        self.assertEqual([i for i in issues if i[0] == "error"], [])

    def test_detects_problems(self):
        with tempfile.TemporaryDirectory() as t:
            self.write(t, "a", "no frontmatter")
            self.write(t, "b", "---\nname: Bad Name\ndescription: short\n---\nRun <skill dir>/missing.py\n")
            self.write(t, "c", "---\nname: dup\ndescription: Use when the user wants to format python code files nicely\n---\n")
            self.write(t, "d", "---\nname: dup\ndescription: Use when the user wants to format python code files nicely\n---\n")
            msgs = " | ".join(m for _, _, m in lint.lint(t)[0])
            for needle in ["no frontmatter", "not lowercase-kebab", "under 60", "no trigger", "missing file", "duplicate name", "overlaps"]:
                self.assertIn(needle, msgs)


class Estimate(unittest.TestCase):
    def test_skips_binary_and_git(self):
        with tempfile.TemporaryDirectory() as t:
            open(os.path.join(t, "a.txt"), "w").write("x" * 400)
            open(os.path.join(t, "b.bin"), "wb").write(b"\0" * 400)
            os.makedirs(os.path.join(t, ".git"))
            open(os.path.join(t, ".git", "c.txt"), "w").write("x" * 4000)
            self.assertEqual([r[0] for r in est.estimate([t])], [100])


class Rerun(unittest.TestCase):
    def test_counts(self):
        ok = [sys.executable, "-c", "pass"]
        bad = [sys.executable, "-c", "raise SystemExit(1)"]
        self.assertEqual(rerun.main(["-n", "2", "--", *ok]), 0)
        self.assertEqual(rerun.main(["-n", "2", "--", *bad]), 1)


if __name__ == "__main__":
    unittest.main()
