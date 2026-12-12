---
name: blast-radius
description: Before changing a function, file, API, schema or config, list everything the change can reach and check afterwards that each item was handled. Use for refactors, renames, signature changes, deletions, schema/config changes, or when the user asks "what will this break?" or runs /blast-radius.
---

# Blast radius

## Before the edit
1. Name the target precisely (symbol, file, endpoint, column, env var, CLI flag).
2. Find every reach, with Grep over the whole repo (not just src):
   - direct callers / importers / references (search the name, and string forms used in reflection, routes, templates, YAML)
   - tests and fixtures, mocks, snapshots
   - config, env files, CI workflows, Dockerfiles, infra
   - docs, README, examples, changelog
   - public surface: exports, API schemas, DB migrations, serialized data, other repos/consumers (say you cannot see those)
3. Print a checklist: `- [ ] path:line - why it is affected`. Flag data risks (destructive migrations, cache/key format changes) separately.

## After the edit
Go through the list; tick each item as changed, verified unaffected, or left (with reason). Run the narrowest tests covering the ticked items. Report anything left unticked.

Keep it proportionate: for a private helper with two callers, three lines are enough.
