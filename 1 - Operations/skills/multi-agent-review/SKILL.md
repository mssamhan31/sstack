---
name: multi-agent-review
description: Called by /build. Review a high-risk change with independent reviewers from other model families, split by concern, their number set by the iteration size; reviewers never edit but may run checks. Use as the review step of the build skill when a change touches security, data, publication boundaries or many files. Can also be called directly when asked for a thorough multi-agent review.
---

# Multi-agent review

This replaces the build skill's reviewers for high-risk changes. It is not an extra review stage. The size sets the reviewers and rounds ([ADR 0006](../../../docs/adr/0006-iteration-size-classes.md)): small and medium get 1 reviewer, one pass, no re-review; big gets 2 reviewers, at most 2 rounds. When there are more concerns than reviewers, give a reviewer more than one concern.

1. Define the scope: the diff, plus intent, spec and plan.
2. Split only by independent concerns, for example:
   - correctness and regressions;
   - security and data boundaries;
   - tests against the definition of done;
   - user interface and accessibility. Medium and big: for anything with a page (HTML decks, user interfaces), an independent agent opens it in a browser with Playwright and checks it.
3. Pick reviewers under the model rule ([ADR 0005](../../../docs/adr/0005-harness-neutral-model-rule.md)): a model family other than the builder's; if the harness has only one family, other classes in it, never the smallest (for example Haiku). Every reviewer is a class other than the main agent's, in every size.
   - Copilot example: `review-astra` and `review-carbon`.
   - Claude Code example: Fable and Sonnet when you are Opus.
   - Other harnesses: any models that meet the rule.
   - Each reviewer names its model at the start of its reply. One that fails to start, cannot name its model, or names a model that breaks the rule (the builder's class; the builder's family when another family is available; the smallest class) is a failed start: continue with the others and mark that review not cross-family in the report. If none that meets the rule can start, run one default subagent, mark it not cross-family and say why. Never skip the review.
4. Reviewers never edit files. They may run checks. Each gets the same shared context.
5. Required output from each reviewer: findings with file and line evidence, severity, confidence, and obstacles.
6. Merge duplicate findings. Order by impact.
7. Reproduce high-risk defects before fixing them.
8. Stop when each finding is fixed, rejected with evidence, or listed as unresolved in the report.

No style findings unless the project has a written rule for it. Do not split one continuous trace across reviewers.
