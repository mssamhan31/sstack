---
name: multi-agent-review
description: Called by /build. Review a high-risk change with several independent reviewers from other model families, each on one concern; reviewers never edit but may run checks. Use as the review step of the build skill when a change touches security, data, publication boundaries or many files. Can also be called directly when asked for a thorough multi-agent review.
---

# Multi-agent review

This replaces the build skill's two reviewers for high-risk changes. It is not an extra review stage.

1. Define the scope: the diff, plus intent, spec and plan.
2. Split only by independent concerns, for example:
   - correctness and regressions;
   - security and data boundaries;
   - tests against the definition of done;
   - user interface and accessibility.
3. Pick reviewers from model families other than the builder's.
   - Copilot: `review-astra` and `review-carbon`. If you need more reviewers, start the same agents again, each with another concern.
   - Claude Code: two other Claude classes from your own (for example Fable and Sonnet when you are Opus). Never Haiku.
   - An agent that fails to start, or names a model from the builder's family, is a failed start: continue with the others or a default subagent, and mark that review as not cross-family in the report.
4. Reviewers never edit files. They may run checks. Each gets the same shared context.
5. Required output from each reviewer: findings with file and line evidence, severity, confidence, and obstacles.
6. Merge duplicate findings. Order by impact.
7. Reproduce high-risk defects before fixing them.
8. Stop when each finding is fixed, rejected with evidence, or listed as unresolved in the report.

No style findings unless the project has a written rule for it. Do not split one continuous trace across reviewers.
