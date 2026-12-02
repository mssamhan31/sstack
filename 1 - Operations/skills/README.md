# Operational skills

In [AI Coding Workflow](../AI%20Coding%20Workflow.md) order:

- [grilling](./grilling/SKILL.md): settle open decisions and write `intent.md`
- [planning](./planning/SKILL.md): write `plan.md` with TDD, lanes for wide work and the fastest route
- [rubber-duck](./rubber-duck/SKILL.md): challenge the written intent, spec and plan; ask me only for decisions
- [handoff](./handoff/SKILL.md): hand work to a fresh agent or the build orchestrator
- [build](./build/SKILL.md): build in autopilot with TDD, cross-family review and a report

Other:

- [multi-agent-review](./multi-agent-review/SKILL.md): the build review step for high-risk changes
- [phd-deck](./phd-deck/SKILL.md): build a consistent Doctor of Philosophy (PhD) progress deck
- [html-deck](./html-deck/SKILL.md): the phd-deck look as one HTML file, revealed chunk by chunk with motion

Each skill has one job and a bounded stopping point.

## Install

Run `install.ps1` at the repo root. It links each skill folder into `~/.agents/skills` (Copilot) and `~/.claude/skills` (Claude Code), so edits here are live. It skips any existing folder that is not a link and tells you.

## New skill check

Before relying on a new skill, try 3–4 real phrasings of a request in a fresh chat and confirm it loads each time. If one fails, add those words to the `description`.
