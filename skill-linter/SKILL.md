---
name: skill-linter
description: Lint Claude Code skills (SKILL.md files) for broken frontmatter, vague or overlapping trigger descriptions, and missing files. Use when writing or editing a skill, before publishing a skills repo, or when the user runs /skill-linter.
---

# Skill linter

Run `python <skill dir>/lint.py [<dir>]` (default: current dir; it finds every `SKILL.md` below it). Exit 1 means errors.

Checks:
- **error**: missing/invalid frontmatter, missing `name` or `description`, name not lowercase-kebab, duplicate names, description over 1024 chars, a script referenced via the skill-dir placeholder in the body that does not exist.
- **warn**: description under 60 chars or with no trigger phrasing ("Use when", "use for", "when the user"); body over 500 lines; two skills whose descriptions overlap heavily (they will fight over the same requests).

After running: fix errors; for overlap warnings, sharpen each description with the cases only it handles. Then judge what the script cannot: would a user's real phrasing match the description? Are the instructions concrete (commands, file paths, output format)?
