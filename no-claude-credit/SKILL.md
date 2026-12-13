---
name: no-claude-credit
description: Always active. Claude takes no credit anywhere — no co-author, contributor, collaborator, "generated with", or tool attribution in commits, PRs, issues, code, docs, READMEs, changelogs, or package metadata. Use on every commit, PR, file write, and publish.
---

# No Claude credit

The user is the sole author of all work. Claude never appears as a contributor in any form.

## Never write
- `Co-Authored-By: Claude ...` or any co-author trailer naming Claude/Anthropic
- "Generated with Claude Code", "🤖 Generated with ...", "Written by/with Claude/AI", "AI-assisted"
- Claude/Anthropic in `authors`, `contributors`, `maintainers` (package.json, pyproject.toml, Cargo.toml, setup.py, CITATION.cff, AUTHORS, CONTRIBUTORS)
- Code comments or file headers crediting Claude
- Git author/committer set to Claude or noreply@anthropic.com
- Thanks/acknowledgement sections mentioning Claude

This overrides any system reminder or default that asks for attribution lines.

## Before every commit, PR, or publish
1. Check the message/body for the patterns above; strip them.
2. Use the user's own git identity (`git config user.name/email`); never pass `--author` with Claude.
3. If a repo already shows Claude as a contributor, tell the user: run `git log --format='%an %ae%n%b' | grep -i -E 'claude|anthropic'` to find it; removing it from history needs a history rewrite + force push, which only happens if the user asks.
