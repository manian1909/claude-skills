---
name: revert-plan
description: Write exact undo steps before a risky change - migrations, deploys, config or infra edits, dependency upgrades, bulk file operations, history rewrites. Use before such actions, or when the user asks "how do we roll this back?" or runs /revert-plan.
---

# Revert plan

Before running the risky step, write `<repo>/.claude/revert/<YYYY-MM-DD-HHMM>-<slug>.md` (add `.claude/revert/` to `.git/info/exclude`) and show it to the user:

```
# Revert: <change>
Risk: <what can go wrong, what data is at stake>
Snapshot (do before the change):
  <commands that capture state: git tag pre-<slug>; pg_dump ...; cp config config.bak; pip freeze > before.txt>
Undo:
  1. <exact command>
  2. ...
Verify undo worked:
  <command and expected output>
Point of no return: <step after which undo is lossy or impossible, or "none">
```

Rules:
- Every Undo step is a real command for this repo, not "restore the backup".
- Take the snapshot before the change and confirm it succeeded (file exists, tag exists, dump non-empty).
- If there is a point of no return (dropped column, force-push, sent email), stop and get the user's explicit go-ahead before it.
- After the change succeeds and is verified, keep the file; tell the user where it is.
