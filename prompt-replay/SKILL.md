---
name: prompt-replay
description: Save prompts that worked well and replay them later in any repo. Use when the user says "save this prompt", "that worked, remember how", runs /prompt-replay save|list|run, or asks to redo something the way it was done before.
---

# Prompt replay

Library: `~/.claude/prompts/<slug>.md` (global, works across repos). One file per prompt.

## `/prompt-replay save [name]`
Take the user's prompt that produced the good result (ask which one if unclear) and write:
```
---
name: <slug>
saved: <YYYY-MM-DD>
from: <repo or folder>
---
# Prompt
<the prompt, with repo-specific values replaced by {{placeholders}}>

# Needs
<preconditions: tools, files, stack, e.g. "pytest installed", "monorepo with pnpm">

# Why it worked
<1-3 lines: what made it succeed, e.g. "asked for a failing test first">
```
Strip secrets, names and private paths. Confirm the placeholders with the user.

## `/prompt-replay list`
Print name, saved date and first line of each file.

## `/prompt-replay run <name>`
Read the file, check "Needs" against the current repo (say what is missing), fill placeholders from context or ask for them, then carry out the prompt as if the user had typed it.
