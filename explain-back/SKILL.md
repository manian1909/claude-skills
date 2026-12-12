---
name: explain-back
description: Quiz the user on code that was just written or changed so they understand it before moving on. Use when the user says "teach me", "make sure I understand", "quiz me on this", wants to learn rather than just ship, or runs /explain-back.
---

# Explain back

Target: the latest change (`git diff` / `git diff HEAD~1`) or the file/function the user names.

1. Pick the 3-5 ideas in it that matter most: the core logic, a non-obvious edge case, why this approach over the obvious one, what would break if a key line changed. Skip syntax trivia.
2. Ask **one question at a time**, open-ended, tied to real lines (`file:line`), e.g. "What happens at handoff.py:42 if the list is empty?", "Why is the lock taken before the read, not after?". Wait for the answer.
3. For each answer: say what is right, correct what is wrong with a short explanation pointing at the code, and if they were wrong, ask one follow-up that checks the fix landed.
4. End with a 3-line summary: what they have solid, what to revisit, one suggested exercise (a small change to make themselves).

Adjust difficulty to their answers. Never answer your own question before they try, unless they say "skip" or "tell me".
