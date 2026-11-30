# AI Coding Workflow

My playbook for coding with AI agents. Three phases: Design, Build, Review.

## Fast path

If the change fits in one sentence and takes under an hour: skip the task files. State the goal, the done-when and the check in chat, build it, check it, done.

Everything else goes through the three phases.

## Task files

In `docs/<task-name>/`:

| File | Made in | Holds |
|---|---|---|
| `intent.md` | Design 1 | Outcome, definition of done, out of scope |
| `spec.md` | Design 2 | Behaviour, plus mockups if there is a user interface |
| `plan.md` | Design 3 | Lanes, tests, checks, review |
| `handoff.md` | Design 5 | What the build orchestrator needs to start |
| `report.md` | Build | Status, summary (context, result, checks, gotchas), then appendix |

`docs/status.md` holds one line per task: phase and next step. It is the first thing to read when I come back.

Main body limits: 270 words for intent, spec and plan; 300 for the report summary. Detail goes in an `## Appendix` at the end.

## Design

1. **Create `intent.md`.** Use [grilling](./skills/grilling/SKILL.md) to settle open decisions. It must have:
   - the outcome in one sentence;
   - an explicit, checkable definition of done;
   - what is out of scope.
2. **Create `spec.md` and mockups.** Quick HTML mockup only if the task has a user interface.
3. **Create `plan.md`.** Use [planning](./skills/planning/SKILL.md). The plan must say:
   - TDD for changes to code behaviour, a fitting check for other work;
   - an AI reviewer from a different model family reviews before I do;
   - the most efficient route: fastest relevant tests while building, slow suites once at the end only if touched, no waits or checks that would not change a decision;
   - parallel lanes only for wide work, each owning its own files. Deep, chained work stays with the orchestrator.
4. **Challenge the design.** A [rubber-duck](./skills/rubber-duck/SKILL.md) agent reviews intent, spec and plan together, fixes what it can, and asks me only for decisions. One approval from me closes Design.
5. **Hand off to the build orchestrator.** Use [handoff](./skills/handoff/SKILL.md) to write `handoff.md`. Restate: TDD, and AI review before my review.

## Build

1. **Run [build](./skills/build/SKILL.md) in autopilot**, on a branch. The build skill:
   - uses TDD for code behaviour in every lane;
   - runs wide, independent lanes as parallel subagents, never two on the same files;
   - spawns a reviewer from a different model family when building is done, up to 3 rounds; for high-risk changes it uses [multi-agent-review](./skills/multi-agent-review/SKILL.md) instead;
   - reruns checks after the last fix, so the proof matches the final code;
   - marks the report **Incomplete** if a definition-of-done item is unmet or a blocking defect remains;
   - replies in 300 words or fewer: context, result, checks (with screenshots or proof), gotchas;
   - writes the same summary to `report.md`, with all details in the appendix.

## Review

1. **I review `report.md`** against the definition of done in `intent.md`. Check that the tests actually test the definition of done: AI-written tests are not evidence on their own.
2. **Weekly, not per task:** run `/chronicle` in Copilot, or a manual retro. Turn a repeated problem into a hard check first (hook, test, lint), and into an instruction only if no tool can check it.
3. **Next iteration** if needed: back to Design with a new intent.

## Sessions

- One task per session. Fresh session for an unrelated task.
- If the same thing goes wrong twice, stop correcting. Restart with a better prompt.
- Coming back after a break: read `docs/status.md`, then the latest `report.md` or `handoff.md`.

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
6. Verification before autonomy: widen parallel and unattended work only as far as the checks reliably catch mistakes.

## Sources

- [Harness Engineering](https://martinfowler.com/articles/harness-engineering.html)
- [Humans and Agents in Software Engineering Loops](https://martinfowler.com/articles/2025-09-18-human-agents-loop.html)
