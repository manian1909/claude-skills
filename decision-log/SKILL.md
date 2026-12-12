---
name: decision-log
description: Record and recall project decisions in DECISIONS.md. Use when the user settles a choice ("let's use X", "we'll go with Y", "decided"), runs /decision-log, or asks "why did we pick X?" or "what did we decide about Y?".
---

# Decision log

File: `<repo root>/DECISIONS.md` (create it if missing, with the header `# Decisions`).

## Record (when a choice is settled in chat or the user runs `/decision-log <text>`)
Append one entry, newest at the bottom:
```
## D-<n>: <short title>  (<YYYY-MM-DD>)
- Decision: <what was chosen>
- Why: <the reason given, in one or two lines>
- Rejected: <alternatives and why not>
- Revisit if: <condition that would reopen it, or "n/a">
```
`<n>` = last id + 1. Write the user's reason, not one you invent; if no reason was stated, ask once.
If the new decision replaces an old one, add `- Supersedes: D-<old>` and append `(superseded by D-<n>)` to the old title. Never delete old entries.

## Recall (questions like "why X?" or before proposing a change)
1. Grep DECISIONS.md for the topic. Quote the entry id and its Why.
2. If a proposal contradicts a live decision, say so and cite it before going on; only reopen it if the user agrees or its "Revisit if" condition is met.

## Rules
- One decision per entry. Terse. No secrets.
- Only settled choices, not open ideas (those belong in a handoff's Open work).
