---
name: tdd
description: Called by /build. Write failing tests first, then the least code to pass, then refactor (red, green, refactor). Every new feature and every bug fix starts with a failing test; a bug gets a test that reproduces it. Every test maps to a definition-of-done item or a bug, with no tautological tests. Can also be called directly when asked for TDD, test-first work, or a test that reproduces a bug.
---

# TDD

Red, green, refactor. Use it for every new feature and every bug fix.

## Who does what

- In `/build`, the test writer is a fresh agent (Copilot: the `test-writer` custom agent). It writes tests only, never product code. Builders then make the tests pass.
- Called directly, write the test first and see it fail before any product code.

## Steps

1. **Map.** List the definition-of-done items (or the bug) that need tests. Every test maps to one of them. No mapping, no test.
2. **Red.** Write the failing test. Run it and check it fails for the right reason (the missing behaviour, not a typo or import error).
   - A bug gets a test that reproduces it first, using the smallest input that shows the bug.
3. **Green.** Write the least code that makes the test pass. Nothing extra.
4. **Refactor.** Tidy names and duplication while the tests stay green. Rerun the fast tests.
5. **Repeat** until every mapped item has a passing test.

## Good tests

- Few and fast. Prefer one clear test per behaviour over many near-copies.
- About 70% coverage of what matters is a rule of thumb, not a gate. Do not chase coverage numbers.
- Test behaviour through the public interface, not private details.
- Use small synthetic data. Never real customer or production data.

## No tautological tests

A test must be able to fail when the code is wrong. Do not write tests that:

- assert a constant equals itself, or check a value against the same expression that produced it;
- mock the unit under test, so only the mock is tested;
- test the framework or library (for example, that a dataclass stores its fields).

## No code behaviour

Docs, config and decks get a fitting check instead of tests: link check, lint, rendered view or screenshot, word count, source check. The plan names which.

## Output

```text
Tests written: <file>: <test name> -> <definition-of-done item or bug>
Red run: <command> and the failing output
Not tested, and why:
```
