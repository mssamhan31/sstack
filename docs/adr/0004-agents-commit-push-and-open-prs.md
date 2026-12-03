# 0004: Agents commit, push and open pull requests; I merge

**Status:** Accepted, 2026-12-04

## Context
"Do not commit unless I ask" made me a bottleneck in autopilot builds.

## Decision
Agents work on a feature branch, commit small and often, push and open a pull request. They never push to main, merge or force-push.

## Alternatives considered
- **Keep asking before commits.** Safe but slow, and big commits are hard to review.
- **Let agents merge after review passes.** Removes my final gate.

## Why
The pull request is a single, reversible review point for me, and small commits make the history readable.

## Consequences
`/build` runs gitleaks before every push and stops if it is missing. In sstack, the pre-push hook adds a check for private names and paths.
