---
name: pr-story
description: Turn a branch's commits and diff into a reviewer-friendly pull request title and description. Use when opening a PR, when the user asks to "write the PR description", "summarize this branch", or runs /pr-story.
---

# PR story

1. Find the base: `git merge-base HEAD origin/HEAD` (fall back to `origin/main`, then `main`/`master`).
2. Read `git log --format="%h %s%n%b" <base>..HEAD` and `git diff --stat <base>...HEAD`, then the diff of the files that carry the change (skip lockfiles, generated files, snapshots - just mention them).
3. Write, following the repo's PR template if `.github/pull_request_template.md` exists:
```
<title: imperative, under 70 chars, what changes for the user/system>

## Why
<the problem or goal, 1-3 lines; link the issue if a commit mentions one>

## What changed
- <grouped by intent, not by file; the main change first>

## How to test
<exact commands or click-path; what you should see>

## Risk / notes
<migrations, config/env changes, breaking changes, follow-ups; "none" if none>
```
4. Describe what the code does, not what the commits were called; noisy commits ("wip", "fix") are folded in.
5. Never add AI attribution lines, co-author trailers or "generated with" footers unless the user asks for them.
6. Show it to the user. Open the PR (`gh pr create`) only if they ask.
