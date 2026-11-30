# AI Coding Workflow

My playbook for coding with AI agents. Three phases: Design, Build, Review.

Task files live in `docs/<task-name>/`:

| File | Made in | Holds |
|---|---|---|
| `intent.md` | Design 1 | Outcome, definition of done, out of scope |
| `spec.md` | Design 2 | Behaviour, plus mockups if there is a user interface |
| `plan.md` | Design 3 | Lanes, tests, checks, review |
| `handoff.md` | Design 5 | What the build orchestrator needs to start |
| `report.md` | Build | Summary (context, result, checks, gotchas), then appendix |

Docs keep the main body to 270 words or fewer; detail goes in an `## Appendix` at the end.

## Design

1. **Create `intent.md`.** Use [grilling](./skills/grilling/SKILL.md). It must have:
   - the outcome in one sentence;
   - an explicit, checkable definition of done;
   - what is out of scope.
2. **Create `spec.md` and mockups.** Quick HTML mockup only if the task has a user interface. Then review the spec.
3. **Create `plan.md`.** Use [planning](./skills/planning/SKILL.md). The plan must say:
   - TDD: a failing test first for every behaviour change;
   - an AI reviewer from a different model family reviews before I do;
   - the most efficient route to build: fastest relevant tests while building, slow suites once at the end only if touched, no long waits or checks that would not change a decision;
   - parallel lanes, each owning its own files.
4. **Rubber-duck intent, spec and plan.** Use [rubber-duck](./skills/rubber-duck/SKILL.md). Fix gaps before building.
5. **Hand off to the build orchestrator.** Use [handoff](./skills/handoff/SKILL.md) to write `handoff.md`. Restate: TDD, and AI review before my review.

## Build

1. **Run [build](./skills/build/SKILL.md) in autopilot.** The build skill:
   - uses TDD in every lane;
   - runs independent lanes in parallel as subagents (nested chats in VS Code), never two on the same files;
   - spawns a reviewer from a different model family when building is done, and goes back and forth with it until both agree, max 3 rounds;
   - replies in 300 words or fewer: context, result, checks (with screenshots or proof), gotchas for me to review;
   - writes the same summary to `report.md`, with all the details in an appendix at the end.

## Review

1. **I review `report.md`** against the definition of done in `intent.md`.
2. **Run `/chronicle`** in Copilot when available, otherwise a manual retro. Turn each finding into a rule in the instructions, a skill or a template, not a one-off fix.
3. **Next iteration** if needed: back to Design with a new intent.

## Adoption rule

Move a tool through three stages:

1. **Reference**: interesting, not tried.
2. **Exploration**: a bounded trial tied to a real bottleneck.
3. **Operations**: worked on a real task and now part of the routine.

Adopt one meaningful tool at a time. If an operational tool goes unused for a month, move it back to Exploration.

## Operating principle: human on the loop

I own the goal, the definition of done and the final call. The agent explores, plans, builds and checks inside that boundary.

| Mode | Result |
|---|---|
| In the loop | I inspect every output and become the bottleneck |
| Out of the loop | Fast, but nobody owns the result |
| On the loop | I set the specs, checks and gates; the agent works inside them |

Rules:

1. Every plan step has a "done when" line.
2. The agent decides reversible details and stops for irreversible, destructive or scope-changing choices.
3. Checks do the reviewing, not narration.
4. I review at two gates: the design before Build, and the report after.
5. When output is bad, fix the instruction, spec or check that allowed it.

## Sources

- [Harness Engineering](https://martinfowler.com/articles/harness-engineering.html)
- [Humans and Agents in Software Engineering Loops](https://martinfowler.com/articles/2025-09-18-human-agents-loop.html)
