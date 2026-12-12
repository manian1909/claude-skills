---
name: dependency-why
description: Explain why each dependency exists, and flag unused, duplicate, heavy or replaceable ones. Use when auditing dependencies, before adding a new package, when the user asks "why do we depend on X?", "can we drop X?", or runs /dependency-why.
---

# Dependency why

1. Read the manifest (package.json, pyproject.toml/requirements*.txt, Cargo.toml, go.mod, Gemfile, etc.). Separate runtime from dev deps.
2. For each direct dependency, Grep its import names across source, tests, config and scripts (watch for import names that differ from package names, e.g. `pyyaml` -> `yaml`, `beautifulsoup4` -> `bs4`, and for plugins loaded by config strings, e.g. babel/eslint/pytest plugins).
3. Classify:
   - **used** - list 1-3 `file:line` usages and what it is used for.
   - **unused** - no references anywhere (double-check config and CLI use in scripts before saying so).
   - **thin** - used in 1-2 places for something the stdlib or an existing dep already does (e.g. `left-pad`, `requests` only for one GET where `urllib` would do). Show the replacement in a few lines.
   - **duplicate** - two deps doing the same job (moment + dayjs, axios + fetch wrapper).
   - **dev in runtime** or **runtime in dev** - wrong section.
4. Output a table: package | section | verdict | evidence | suggestion. Do not uninstall anything; offer the exact removal commands for the user to approve, and say to run tests after.

Before adding a new dep: check whether the stdlib or an existing dep covers it, and its size/maintenance (last release, open issues) if network is available.
