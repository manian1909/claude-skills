---
name: secret-sweep
description: Scan staged changes, unpushed commits or full git history for secrets and private emails before pushing. Use before git push, before making a repo public, when the user asks to check for leaked keys/emails, or runs /secret-sweep.
---

# Secret sweep

`python <skill dir>/scan.py [--staged | --unpushed | --history] [--allow-email <addr>]...`
Default is `--staged`. Exit code 1 means findings.

It checks added lines for: AWS/GitHub/Slack/Stripe/Google keys, LLM API keys (`sk-...`), private key blocks, JWTs, `password=`/`secret=`/`token=` assignments with literal values, `.env`-style files being added, and email addresses. With `--unpushed`/`--history` it also checks commit author/committer emails and message trailers.

On findings:
1. Show each (file:line or commit, kind, the value masked to first 4 chars).
2. Staged: unstage/fix before committing. Unpushed: amend or rebase before push. Already pushed: the secret is exposed: tell the user to rotate it first; rewriting history (git filter-repo) only hides it, and needs a force-push the user must approve.
3. Emails: ask whether each is meant to be public; add allowed ones with `--allow-email`. For author emails, suggest `git config user.email <id>+<user>@users.noreply.github.com`.

Treat matches as candidates; check false positives (test fixtures, placeholders like `xxxx`) before alarming the user.
