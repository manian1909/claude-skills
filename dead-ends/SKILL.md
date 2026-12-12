---
name: dead-ends
description: Keep a log of approaches that were tried and failed, so later sessions do not repeat them. Use when a fix or approach is abandoned, the user says "that didn't work" or "dead end", runs /dead-ends, or before attempting a fix for a bug that has a history.
---

# Dead ends

File: `<repo root>/.claude/dead-ends.md`. If the repo has `.git`, add `.claude/dead-ends.md` to `.git/info/exclude` unless the user wants it committed.

## Log (when an approach is abandoned)
```
## <problem, as a grep-able phrase>  (<YYYY-MM-DD>)
- Tried: <exact approach: command, flag, code change>
- Result: <the error or behaviour, one line, quote the key error text>
- Why it fails: <root cause if known, else "unknown">
- Instead: <what worked, or "unsolved">
```
Log only after the attempt actually ran and failed. Record facts seen, not guesses; mark guesses as "suspected".

## Check (before working on a bug or picking an approach)
1. Grep the file for the error text, file name and feature name.
2. If a match exists, tell the user in one line ("tried X on <date>, failed because Y") and do not repeat it unless something it depended on has changed (version bump, different OS, code rewritten). Say what changed if you retry.

## `/dead-ends`
List the problem headings with dates; `/dead-ends <term>` shows matching entries in full.
