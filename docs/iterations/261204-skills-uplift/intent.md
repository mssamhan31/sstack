# Intent: skills uplift

## Outcome

Daily level-1 skills call level-2 skills and cross-family agents, so Design and Build need less of my attention.

## Definition of done

1. README lists both skill levels (appendix); level 2 stays callable by name.
2. `/design` runs grilling, intent, spec, plan, ADRs, mockup and rubberduck, then stops for one approval.
3. `/spec` writes a short `spec.md` index linking files in `specs/`.
4. `/mockup` writes an html-deck explaining intent, spec, plan, definition of done and my priorities to check, plus a standalone prototype in the product's own look.
5. `/html-deck` allows 3, 5 or 9 main slides plus cover and appendix, a general running order, and a visual on every main slide.
6. `/planning` makes gitleaks mandatory, plus ruff and pytest in Python repos.
7. `/rubberduck`: two read-only agents from families other than the planner's; the planner fixes; at most 3 rounds.
8. `/build`: a fresh agent writes tests first with `/tdd`; other agents build in parallel; small, frequent commits on a feature branch; opens a PR; Astra and Carbon review; then `/built-report`.
9. `/tdd`: red, green, refactor; a reproducing test per bug; 70% coverage as a rule of thumb; no tautological tests.
10. `/adr` writes `docs/adr/NNNN-title.md` with context, decision, alternatives and why, for big, non-obvious decisions only.
11. Copilot custom agents pin the duck, reviewer and test-writer models; `install.ps1` links them.
12. Personal instructions hold the docs layout, parallel-first agents and the feature-branch, PR-only Git rule.
13. Pre-push passes.

## Out of scope

- The sstack HTML guide and skill map (next iteration).
- Auto-editing VS Code settings.
- phd-deck and non-workflow skills.

## Appendix

**Level 1:** design, grilling, build, handoff, html-deck, tutor.
**Level 2:** intent, spec, planning, adr, mockup, rubberduck, tdd, built-report, multi-agent-review.

### Round 2 defaults (confirm or override)
- **R2.1** Also update my global CLAUDE.md Git rule to match: feature branch, commit, push and PR freely; never push to main, merge or force-push.
- **R2.2** Test writer runs on GPT-6.2 Sol, a different family from the Opus builder.
- **R2.3** `/design` pauses after grilling and tells you to switch to Opus high. It does not spawn a subagent for that.
- **R2.4** Nested subagents need a VS Code setting. The workflow doc names it, and install.ps1 does not change it.
- **R2.5** In Claude Code, ducks and reviewers use two Claude classes that differ from the main agent. Haiku is excluded as too weak for review.
