# Operational skills

Level 1 calls level 2, which I can also call by name. See the [AI Coding Workflow](../AI%20Coding%20Workflow.md).

## Level 1: what I type

- [samhan-mode](./samhan-mode/SKILL.md): start a sized iteration
- [design](./design/SKILL.md): run the Design phase to one approval
- [grilling](./grilling/SKILL.md): interview me until no decision is assumed
- [build](./build/SKILL.md): build an approved plan in autopilot, to a PR and built report
- [handoff](./handoff/SKILL.md): hand work to a fresh agent
- [html-deck](./html-deck/SKILL.md): one-file animated HTML deck for every HTML output
- [paper-figure](./paper-figure/SKILL.md): publication-grade matplotlib figure with a caption file
- [tutor](./tutor/SKILL.md): teach a topic in small chunks

## Level 2: called by level 1

| Skill | Called by | Job |
|---|---|---|
| [intent](./intent/SKILL.md) | design | outcome, definition of done, out of scope |
| [spec](./spec/SKILL.md) | design | short index plus `specs/` files |
| [planning](./planning/SKILL.md) | design | lanes and mandatory checks |
| [adr](./adr/SKILL.md) | grilling, design, build | record a big decision |
| [mockup](./mockup/SKILL.md) | design | explainer deck and product prototype |
| [rubberduck](./rubberduck/SKILL.md) | design | cross-family challengers |
| [tdd](./tdd/SKILL.md) | build | red, green, refactor |
| [multi-agent-review](./multi-agent-review/SKILL.md) | build | reviewers for high-risk changes |
| [built-report](./built-report/SKILL.md) | build | HTML report after a build |

Other: [phd-deck](./phd-deck/SKILL.md) builds a PhD progress deck in PowerPoint.

Copilot cross-family steps: [agents](../agents/).

## Install

`install.ps1` at the repo root links skills and agents into the Copilot and Claude Code folders, so edits here are live. It never replaces a real folder.

## New skill check

Try 3–4 real phrasings in a fresh chat. If one fails to load the skill, add those words to its `description`.
