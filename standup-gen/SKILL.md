---
name: standup-gen
description: Write a daily standup (yesterday / today / blockers) from git history and session handoffs across the user's repos. Use when the user asks for a standup, status update, "what did I do yesterday", weekly summary, or runs /standup-gen.
---

# Standup gen

1. Window: since the previous working day 00:00 (Monday -> since Friday), or what the user says ("this week", "since Tuesday").
2. Repos: those listed in `~/.claude/handoffs/INDEX.md` within the window, plus the current repo, plus any the user names. Skip folders without `.git`.
3. Per repo, collect:
   - `git -C <repo> log --all --since="<start>" --author="$(git -C <repo> config user.email)" --format="%ad %s" --date=short` (if empty, retry with `--author="$(git config user.name)"`)
   - handoff files in `<repo>/.claude/handoffs/` dated in the window: take Goal, Done, Open work.
   - open PRs, if `gh` is available: `gh pr list --author @me --state open`
4. Write:
```
**Yesterday**
- <repo>: <outcome, not commit names; merge related commits>
**Today**
- <from handoff Open work / next steps, and open PRs>
**Blockers**
- <from handoff Gotchas/failed attempts, failing CI; "none">
```
Under 10 bullets, plain words, no hashes. Mark anything inferred with "(?)". Nothing private (paths, emails) unless the user wants it.
