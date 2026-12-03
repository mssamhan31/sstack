---
name: built-report
description: Called by /build. Write the built report after a build as one html-deck in the iteration folder, named YYMMDD_built-report.html, based on intent, spec and plan - what was asked and built, checks with proof, key decisions, open decisions and manual checks for me, and the status with the PR link. Can also be called directly when asked for a built report or a build report deck.
---

# Built report

One [html-deck](../html-deck/SKILL.md), copied from its [template](../html-deck/template.html). Follow every html-deck rule, including its page limit: 3, 5 or 9 main slides, plus cover and appendix.

## Inputs

From `docs/iterations/YYMMDD-<slug>/`: `intent.md`, `spec.md`, `plan.md`. From the build: commits, PR link, check output, screenshots, review rounds, ADRs written, fallbacks used, lane obstacles.

## Output

`docs/iterations/YYMMDD-<slug>/YYMMDD_built-report.html` (today's date).

## Main slides (5)

1. **Asked and built.** What I asked (the outcome) beside what was built.
2. **Checks with proof.** Test output, key screenshots, review rounds, and a definition-of-done trace: item, file, evidence. Embed screenshots as `data:` URIs.
3. **Decisions and assumptions.** Key ones made during the build, each linked to its ADR where there is one.
4. **Status.** Complete or Incomplete, the reason, and the PR link.
5. **For me (the Decision slide, last).** Open decisions and manual checks, both ranked by MoSCoW (Must, Should, Could, Won't).

## Appendix

- Definition of done, item by item: met or not, with evidence.
- Files changed.
- All checks run, with commands and results.
- Reviewer models, rounds, findings and how each was settled. Flag any fallback or not-cross-family review.
- Lane obstacles.

## Status rule

**Complete** only if every definition-of-done item is met and no blocking defect remains. Otherwise **Incomplete**, with the reason.

## Before handing over

Run the html-deck checks: the `?check` banner says "no issues", and you have looked at a screenshot of every slide at its last step. Give the plain file path, without `?check`.
