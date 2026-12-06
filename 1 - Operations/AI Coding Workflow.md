# AI Coding Workflow

My playbook for coding with AI agents. Three phases: Design, Build, Review. I mostly type two skills: [/design](./skills/design/SKILL.md) and [/build](./skills/build/SKILL.md). They call the level-2 skills for me. See the [skills README](./skills/README.md) for both levels.

## Fast path

If the change fits in one sentence: skip the iteration folder. State the goal, the done-when and the check in chat, build it, check it, done. ADRs still apply to big decisions.

Everything else goes through the three phases.

## Size

Every iteration is small, medium or big, and the size sets the ceremony ([ADR 0006](../docs/adr/0006-iteration-size-classes.md)). Start one with [/samhan-mode](./skills/samhan-mode/SKILL.md), which records the size. If no size is given, the agent asks; it never assumes one.

| Size | Grilling | Rubberduck | Reviewers | Rounds | Effort |
|---|---|---|---|---|---|
| Small | ≤3 questions | skip | 1 | 1, no re-review | medium |
| Medium | ≤6 questions | 1 duck | 1 | 1, no re-review | medium |
| Big | as needed | 2 ducks | 2 | ≤2 | high |

- Every size keeps the fresh test writer, the model rule below, and a reviewer from a class other than the main agent's.
- Small skips the explainer deck: I approve from a short chat summary of the definition of done and the plan.
- Medium and big add a Playwright review of anything with a page, and git worktrees as an option for parallel lanes.
- Effort is a stated default where the harness cannot set it.

## Docs layout (every repo)

```text
docs/
  status.md            live: one line per iteration, phase and next step
  intent.md            live: what the product is for, as it is now
  spec.md              live: short index of specs/
  specs/               live: one file per area
  adr/                 NNNN-title.md, one per big, non-obvious decision
  iterations/
    YYMMDD-<slug>/     intent, grilling notes, spec, specs/, plan, handoff, HTML files, assets/
```

Main body limit: 270 words for intent, spec, plan and handoff. Detail goes in an `## Appendix` or in `specs/`.

## Models

The rule ([ADR 0005](../docs/adr/0005-harness-neutral-model-rule.md)): ducks, reviewers and the test writer run on a model family other than the planner's or builder's; if the harness has only one family, other classes in it, never the smallest. The names below are examples.

### Example defaults

| Phase | Model | Effort |
|---|---|---|
| Design, up to the end of grilling | Opus | medium |
| Design, after grilling | Opus | by size |
| Rubber ducks | GPT-6.2 Sol and Gemini 4 Neon | high |
| Build, orchestrator and builders | Opus | by size |
| Test writer | GPT-6.2 Sol | high |
| Review | GPT-6.2 Astra and Gemini 4 Carbon | high |

I switch the main chat model myself. In Copilot, the [custom agents](./agents/) pin the subagent models; `install.ps1` links them. In Claude Code, which runs only Claude models, skills use other Claude classes instead (for example Fable and Sonnet when I am on Opus) and the report says so.

## Agents

I work in the Agents window. Use subagents for independent work, in parallel. Level-2 skills run inline. Nested subagents are optional: in VS Code's older local agent mode they need the `chat.subagents.allowInvocationsFromSubagents` setting.

## Design: `/design`

1. **Grill** me in rounds with [grilling](./skills/grilling/SKILL.md), within the size's question cap. Big decisions go to [adr](./skills/adr/SKILL.md). Answers are saved to `grilling.md`.
2. **Pause** so I can switch model and effort (for example Opus high for a big change).
3. **Write** [intent](./skills/intent/SKILL.md), [spec](./skills/spec/SKILL.md) (index plus `specs/`) and [planning](./skills/planning/SKILL.md). The plan makes gitleaks mandatory, plus ruff and pytest in Python repos.
4. **Challenge** with [rubberduck](./skills/rubberduck/SKILL.md): skipped for small; 1 cross-family duck, one pass, for medium; 2 ducks, at most 2 rounds, for big. The planner fixes.
5. **Show** with [mockup](./skills/mockup/SKILL.md): an explainer deck with the definition of done and what I should check (not for small), plus a product prototype if there is a user interface.
6. **One approval** from me, then [handoff](./skills/handoff/SKILL.md).

## Build: `/build`

1. A fresh test writer writes failing tests with [tdd](./skills/tdd/SKILL.md): red, green, refactor; a reproducing test per bug; about 70% coverage as a rule of thumb. No tests for work with no code behaviour.
2. Other agents build in parallel lanes (medium and big: git worktrees as an option). The orchestrator commits small and often on a feature branch.
3. Live docs are updated, gitleaks runs, the branch is pushed and a PR opened. Agents never push to main or merge.
4. Reviewers from other families review, by size: 1 reviewer, one pass, for small and medium; 2 reviewers, at most 2 rounds, for big (Copilot example: Astra and Carbon). Medium and big: an independent agent opens anything with a page in a browser with Playwright and checks it. [multi-agent-review](./skills/multi-agent-review/SKILL.md) for high-risk changes.
5. [built-report](./skills/built-report/SKILL.md) gives me an HTML report: what I asked, what was built, checks with proof, decisions made, and open decisions and manual checks ranked by MoSCoW.

Every activity is judged on output for effort: skip checks or features that serve no definition-of-done item.

## Review

1. **I read the built report and the PR**, check the tests actually test the definition of done, then merge.
2. **Weekly, not per task:** run `/chronicle` in Copilot, or a manual retro. Turn a repeated problem into a hard check first (hook, test, lint), and into an instruction only if no tool can check it.
3. **Next iteration** if needed: back to `/design`.

## Sessions

- One task per session. Fresh session for an unrelated task.
- If the same thing goes wrong twice, stop correcting. Restart with a better prompt.
- Coming back after a break: read `docs/status.md`, then the latest iteration's built report or `handoff.md`.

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
4. I review at two gates: the design before Build, and the built report and PR after.
5. When output is bad, fix the instruction, spec or check that allowed it.
6. Verification before autonomy: widen parallel and unattended work only as far as the checks reliably catch mistakes.

## Sources

- [Harness Engineering](https://martinfowler.com/articles/harness-engineering.html)
- [Humans and Agents in Software Engineering Loops](https://martinfowler.com/articles/2025-09-18-human-agents-loop.html)
