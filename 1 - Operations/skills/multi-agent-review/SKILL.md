---
name: multi-agent-review
description: Review a high-risk change with several independent read-only reviewers, each on one concern. Use as the review step of the build skill when a change touches security, data, publication boundaries or many files, or when asked for a thorough multi-agent review.
---

# Multi-agent review

This replaces the build skill's single reviewer for high-risk changes. It is not an extra review stage.

1. Define the scope: the diff, plus intent, spec and plan.
2. Split only by independent concerns, for example:
   - correctness and regressions;
   - security and data boundaries;
   - tests against the definition of done;
   - user interface and accessibility.
3. Each reviewer is read-only, gets the same shared context, and uses a model from a different family from the builder where available.
4. Required output from each reviewer: findings with file and line evidence, severity, confidence, and obstacles.
5. Merge duplicate findings. Order by impact.
6. Reproduce high-risk defects before fixing them.
7. Stop when each finding is fixed, rejected with evidence, or listed as unresolved in the report.

No style findings unless the project has a written rule for it. Do not split one continuous trace across reviewers.
