---
name: flaky-hunter
description: Decide whether a failing test is flaky or really broken by rerunning it in isolation before anyone fixes it. Use when a test fails intermittently, passes locally but fails in CI, the user says "flaky", or runs /flaky-hunter <test>.
---

# Flaky hunter

1. Get the narrowest command that runs only the failing test (e.g. `pytest path::test -x`, `npx jest -t "name"`, `go test -run '^TestX$' ./pkg`).
2. Run `python <skill dir>/rerun.py -n 10 -- <command>`. It reports pass/fail counts and saves the first failing output.
3. Verdict:
   - 10/10 fail: real failure, not flaky. Debug normally.
   - 10/10 pass but it failed before: order- or environment-dependent. Rerun with the whole file/suite (`-n 5`), then with random order if the runner supports it (`pytest -p random_order`, `jest --randomize`), and compare env with CI (timezone, locale, CPU count, parallelism).
   - mixed: flaky. Look for: sleeps/timeouts, wall-clock or date use, unordered collections compared as ordered, shared state/files/ports between tests, network calls, race conditions, unseeded randomness.
4. Report: verdict, pass rate, the suspected cause with file:line, and a proposed fix. Do not mark a test skip/retry as the fix unless the user asks; fix the cause.
