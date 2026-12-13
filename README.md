# claude-skills

A collection of Claude Code skills. Each folder holds one skill (`SKILL.md`, plus a script where a deterministic check beats instructions).

| Skill | What it does |
|---|---|
| [session-handoff](session-handoff) | Writes a handoff note when a session ends, and resumes from it (submodule) |
| [decision-log](decision-log) | Records settled decisions and their reasons in `DECISIONS.md`; cites them later |
| [dead-ends](dead-ends) | Logs failed approaches so later sessions don't repeat them |
| [handoff-diff](handoff-diff) | Shows what changed in the repo since the last handoff |
| [context-budget](context-budget) | Estimates token cost before reading files and picks a cheaper route |
| [prompt-replay](prompt-replay) | Saves prompts that worked and replays them in any repo |
| [blast-radius](blast-radius) | Lists everything a change can reach, then checks each was handled |
| [revert-plan](revert-plan) | Writes exact undo steps and snapshots before risky changes |
| [secret-sweep](secret-sweep) | Scans staged changes, unpushed commits or history for secrets and private emails |
| [flaky-hunter](flaky-hunter) | Reruns a failing test to tell flaky from broken, then hunts the cause |
| [onboard-me](onboard-me) | 10-minute guide to an unfamiliar repo: run it, map, main flow, traps |
| [dependency-why](dependency-why) | Explains each dependency; flags unused, thin, duplicate ones |
| [pr-story](pr-story) | Turns a branch into a clear PR title and description |
| [skill-linter](skill-linter) | Lints SKILL.md files for broken frontmatter and vague/overlapping triggers |
| [explain-back](explain-back) | Quizzes you on freshly written code so you understand it |
| [standup-gen](standup-gen) | Writes a standup from git history and handoffs across repos |
| [no-claude-credit](no-claude-credit) | Keeps Claude out of commits, PRs, author fields and docs as a contributor |
| [human-commits](human-commits) | Small, terse, repo-matching commits instead of verbose agent-style ones |
| [human-writing](human-writing) | Prose without AI tells (puffery, AI vocabulary, "not X but Y", chatbot residue), from Wikipedia's Signs of AI writing |

## Install

Copy (or symlink) a skill folder into `~/.claude/skills/`:

```sh
git clone --recurse-submodules https://github.com/manian1909/claude-skills.git
cp -r claude-skills/decision-log ~/.claude/skills/
```

session-handoff has its own installer: see [session-handoff/README.md](session-handoff/README.md).

## Test

```sh
python -m unittest discover tests
python skill-linter/lint.py .
```

Scripts use only the Python 3 standard library.
