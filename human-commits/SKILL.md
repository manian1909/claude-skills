---
name: human-commits
description: Write commits the way experienced developers do - small, focused, terse - instead of the verbose agent style. Use when making any git commit or writing a commit message.
---

# Human-style commits

Agent commits tend to look alike: one large commit per task, a long templated
message, bullet lists that repeat the diff, and words like "comprehensive" or
"enhance". Experienced developers commit small and write little.

## Shape of the history
- One logical change per commit. Split "add feature + fix typo + reformat" into separate commits.
- Commit while working, not one big commit at the end. A feature is usually 2-6 commits.
- It's fine to have small follow-ups like `fix test`, `typo`, `address review`.
- Don't reformat or touch files the change doesn't need.

## Message
- Subject: imperative, ~50 chars, no trailing period. `Fix crash on empty config`, not `Fixed`/`Fixes`/`This commit fixes`.
- Match the repo: read `git log --oneline -20` first and copy its case, prefixes (`feat:`, `area:`), and length. Use Conventional Commits only if the repo already does.
- Most commits are a subject line only. Add a body only to explain *why*, in 1-3 plain sentences, wrapped at 72.
- Don't use: bullet lists that restate the diff, headings, emoji, "This commit/PR...", "comprehensive", "robust", "enhance", "streamline", "ensure", "various improvements", or lists of test results.
- Lowercase or sentence case, whichever the repo uses. Contractions are fine.

## Examples
Agent style:
```
feat: Implement comprehensive user authentication system

- Added login endpoint with robust validation
- Enhanced error handling across modules
- Updated tests to ensure full coverage
```
Human style (3 commits):
```
Add login endpoint
Return 401 instead of 500 on bad password
Test expired token path
```

## Limits
Commits still use the user's real git identity and real timestamps. Don't fake dates, invent typos, or rewrite history to hide how the work was done.
