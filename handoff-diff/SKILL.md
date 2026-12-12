---
name: handoff-diff
description: Show what changed in a repo since the last session handoff - commits, files, new TODOs, test status. Use when resuming work, after /handoff, or when the user asks "what changed since last time" or runs /handoff-diff.
---

# Handoff diff

Pairs with the `handoff` skill. Baseline = the time of the newest handoff.

1. Find the baseline: first line of `<cwd>/.claude/handoffs/latest.md` holds `ended YYYY-MM-DD HH:MM`; if absent use the file's mtime. If there is no handoff, say so and use `git log -1 --format=%ci HEAD~10` as a fallback baseline, and say which you used.
2. Collect (skip any step whose tool is missing, say so):
   - `git log --since="<baseline>" --format="%h %an %ad %s" --date=short`
   - `git diff --stat $(git rev-list -1 --before="<baseline>" HEAD) HEAD` (if that rev is empty, the repo is newer than the baseline: use the first commit)
   - `git status --short` (uncommitted work)
   - TODO/FIXME lines added since baseline: `git diff <base> HEAD -U0 | grep -E '^\+.*(TODO|FIXME|HACK)'`
   - Branches created or moved: `git for-each-ref --sort=-committerdate --format="%(refname:short) %(committerdate:short)" refs/heads | head`
3. Compare with the handoff's "Open work" list: mark each item done / touched / untouched based on the commits and files.
4. Reply in under 15 lines: commits (count + notable), files changed, open-work status, uncommitted changes, new TODOs. Do not run tests unless asked; if the handoff named a test command, offer to run it.
