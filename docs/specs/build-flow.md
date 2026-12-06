# Build flow

`/build` runs in autopilot as the orchestrator, at the iteration's size ([ADR 0006](../adr/0006-iteration-size-classes.md)).

1. **Branch.** Switch to the Design branch, or create a feature branch. Never work on main. Commit any uncommitted Design outputs first.
2. **Tests first.** A fresh subagent (the test writer, see [models-and-agents.md](models-and-agents.md)) writes the failing tests with `/tdd`. It does not write product code. Commit. If the change has no code behaviour (docs, config, decks), skip this step and use the fitting checks from the plan instead.
3. **Build lanes.** Other subagents build, in parallel wherever lanes are independent, nested where the tool allows it, in worktrees if useful for medium and big iterations. No two lanes own the same file. The orchestrator commits each lane's owned paths, small and often, so lanes never commit each other's files.
4. **Decisions.** A big, non-obvious decision made in autopilot goes to `/adr`.
5. **Integrate and check.** Fastest relevant checks while building. Full suites once at the end, only if touched. Mandatory checks from the plan must pass.
6. **Live docs.** Merge the iteration's changes into `docs/intent.md`, `docs/spec.md` and `docs/specs/`. Create them if the repo has none.
7. **Leak check and push.** Run gitleaks before every push. If gitleaks is not installed, stop before the first push and tell me. Push and open a PR to main. Never merge, never force-push.
8. **Review.** Reviewers follow the model rule in [models-and-agents.md](models-and-agents.md) (Copilot example: Astra and Carbon), never the main agent's class. Small and medium: 1 reviewer, one pass, findings fixed without re-review. Big: 2 reviewers in parallel, at most 2 rounds; stop early at a clean round. Medium and big also get a Playwright review of any page. Reviewers never edit files; they may run checks. If an agent cannot start, use the fallback and flag it in the report. `/multi-agent-review` replaces them for high-risk changes. Builder fixes or rejects with evidence. Rerun checks after the last fix.
9. **Built report** with `/built-report`, saved in the iteration folder. Update `docs/status.md`. Push.

## Efficiency rule

Before building any check or feature, ask: does it serve a definition-of-done item, and is the return worth the effort? If not, skip it and say so in the report.

## Built report (an html-deck)

Based on intent, spec and plan. Main slides:

1. What I asked and what was built.
2. Checks done, with proof: test output, key screenshots, review rounds, and a definition-of-done trace (item, file, evidence).
3. Key decisions and assumptions made, with links to ADRs.
4. Status: Complete or Incomplete, with the reason, and the PR link.
5. Open decisions for me, and manual checks for me, both ranked by MoSCoW (the Decision slide, last).

Appendix: definition of done item by item, files changed, all checks with commands, reviewer findings and how each was settled.
