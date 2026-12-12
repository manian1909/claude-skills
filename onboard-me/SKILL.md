---
name: onboard-me
description: Produce a 10-minute onboarding guide for an unfamiliar repo - how to run it, the main flow, where things live and the traps. Use when the user opens a new codebase, asks "explain this repo", "where do I start", "how does this project work", or runs /onboard-me.
---

# Onboard me

Read cheaply (see context-budget): manifest files first (package.json, pyproject.toml, Cargo.toml, go.mod, Makefile, docker-compose, CI workflows), README, then entry points. Do not read the whole tree.

Write `ONBOARDING.md` in the repo only if the user wants it saved; otherwise reply. Sections, each short:
1. **What it is** - one paragraph, in plain words.
2. **Run it** - exact commands to install, run, test, build, taken from manifests/CI (CI is the most trustworthy source). Mark any command you did not verify.
3. **Map** - the 5-10 folders/files that matter, one line each. Skip the rest.
4. **Main flow** - follow one real request/command from entry point to output, with `file:line` for each hop.
5. **Data and state** - databases, schemas, caches, env vars and config files (names only, never values).
6. **Traps** - things a newcomer will trip on: generated code not to edit, unusual conventions, slow/flaky tests, required services, odd build steps, TODO/FIXME hot spots.
7. **First tasks** - 2-3 small, safe things to change to learn the codebase.

Offer to run the test command to confirm "Run it" works.
