---
name: multi-agent-review
description: Review a meaningful diff through independent specialists. Use after implementation when correctness, security, usability or compatibility risks warrant more than one perspective.
---

# Multi-agent review

1. Define the review scope and the specification the change should satisfy.
2. Split reviews only by genuinely independent concerns, such as:
   - correctness and regression risk;
   - security and publication boundaries;
   - tests and verification;
   - user interface and accessibility.
3. Give each agent the same shared context and a bounded read-only objective.
4. Require file-level evidence and a confidence level for each finding.
5. Exclude style suggestions unless the project has a directly applicable rule.
6. De-duplicate equivalent findings.
7. Order findings by impact and reproduce high-risk defects before fixing them.
8. Stop when each reported issue is confirmed, rejected with evidence, or labelled uncertain.

Do not delegate a single continuous trace across multiple agents. Do not have an agent review the same area already reviewed by another agent unless the first result is unusable.
