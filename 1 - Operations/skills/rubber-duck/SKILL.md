---
name: rubber-duck
description: Challenge a written design by reviewing intent.md, spec.md and plan.md together for gaps, contradictions and bottlenecks. Use at the end of Design, before handoff to Build, or when asked to rubber-duck or pressure-test a plan.
---

# Rubber duck

Grilling settles open decisions before the docs are written. Rubber-ducking challenges the docs once they exist. Do not repeat the grilling interview.

## Steps

1. Read `intent.md`, `spec.md` and `plan.md` together.
2. Restate the goal, boundaries and flow in a few lines.
3. Look for:
   - missing inputs, hidden state, failure paths;
   - contradictions between the three files;
   - definition-of-done items with no test or check;
   - steps that add overhead or will be a bottleneck;
   - anything irreversible without a safeguard.
4. Separate definite defects from uncertainties. Skip matters of taste.
5. Fix obvious gaps in the docs yourself and list what you changed.
6. Ask me only about decisions that need my judgement, one at a time, each with your recommendation.
7. Stop when every definition-of-done item has a check and no material question is open. Then ask for my one approval to close Design.

## Output

```text
Restated:
Fixed in the docs:
Decisions for me (one at a time):
Remaining risks:
```

Do not write code during rubber-ducking.
