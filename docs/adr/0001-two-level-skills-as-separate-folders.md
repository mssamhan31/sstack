# 0001: Two-level skills as separate folders

**Status:** Accepted, 2026-12-04

## Context
I want to type a few level-1 skills and have them call level-2 skills, but still call any level-2 skill by name.

## Decision
Every skill is its own folder. Level-2 descriptions start with "Called by /design." or "Called by /build." The skills README groups them by level.

## Alternatives considered
- **Level 2 as files inside each level-1 folder.** Cleaner skill list, but level 2 could not be called by name, and shared skills such as adr would be copied twice.
- **Hide level 2 with `user-invocable: false`.** Blocks direct use, which I want.

## Why
It keeps direct calls and avoids duplication. The cost is a longer skill list.

## Consequences
Descriptions must be worded so level-2 skills seldom trigger alone.
