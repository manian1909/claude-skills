---
name: context-budget
description: Estimate how many tokens reading a file or folder would cost before reading it, and pick a cheaper route. Use before reading large files, whole directories, logs, lockfiles, data files or generated code, or when the user asks about context/token cost or runs /context-budget.
---

# Context budget

Run `python <skill dir>/estimate.py <path> [<path>...]` (it skips .git, node_modules, venvs, build output and binaries; tokens ~ bytes/4).

Rules of thumb on the result:
- under 5k tokens: read it.
- 5k-30k: read only the parts you need: `Grep` for the symbol, then `Read` with offset/limit.
- over 30k, or a lockfile/log/minified/generated file: never read whole. Use grep, `head`/`tail`, `wc -l`, `jq`/`python` to extract the fields, or ask the user which part matters.
- Folder: read the top few files the task actually touches; use the estimate's largest-files list to know what to avoid.

Tell the user the estimate in one line when you choose a cheaper route ("app.log is ~180k tokens; grepping for the error instead").
