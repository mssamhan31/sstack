# 0003: Live docs plus per-iteration folders

**Status:** Accepted, 2026-12-04

## Context
Task folders pile up and nobody can tell what the product is now without reading all of them.

## Decision
`docs/intent.md`, `docs/spec.md` and `docs/specs/` always describe the product now. Each change gets `docs/iterations/YYMMDD-<slug>/`. `/build` merges the iteration into the live docs at the end.

## Alternatives considered
- **Only task folders (the old layout).** No single current picture.
- **Only live docs.** Loses why and when each change was made.

## Why
Agents read the live docs to start; the iterations keep history.

## Consequences
`/build` has one more step. Date-first names sort in order.
