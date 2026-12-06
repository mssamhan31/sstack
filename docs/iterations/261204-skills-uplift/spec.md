# Spec: skills uplift

Short index. Read a detail file only when you work on that part.

| Area | What it covers | Detail |
|---|---|---|
| Skill levels | Level 1 and level 2 skills, what each does, who calls whom | [specs/skills.md](specs/skills.md) |
| Design flow | `/design` steps, outputs, approval gate | [specs/design-flow.md](specs/design-flow.md) |
| Build flow | `/build`, `/tdd`, commits, review, `/built-report` | [specs/build-flow.md](specs/build-flow.md) |
| Agents and models | Copilot custom agents, model per phase, Claude Code fallback | [specs/models-and-agents.md](specs/models-and-agents.md) |
| Docs layout and instructions | Default `docs/` layout, personal instructions, install | [specs/layout-and-install.md](specs/layout-and-install.md) |

## Behaviour in one paragraph

I type a level-1 skill. `/design` interviews me, writes the iteration docs, logs big decisions as ADRs, makes two HTML files, gets two cross-family rubber ducks to challenge the plan, and stops for my one approval. `/build` has a fresh agent write failing tests, other agents build in parallel, commits small on a feature branch, opens a PR, gets two cross-family reviewers, merges the iteration into the live docs, and hands me an HTML built report. I review the report and the PR, then merge.

## Rules that apply everywhere

- Every skill keeps one job and a clear stopping point.
- Every HTML output follows `/html-deck`, except the product mockup.
- Task docs keep a main body of 270 words or fewer, with an optional appendix. Detail files in `specs/` are exempt.
