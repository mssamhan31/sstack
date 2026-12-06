---
name: rubberduck
description: Called by /design. Challenge intent.md, spec.md and plan.md with read-only agents from model families other than the planner's - one duck, one pass, for a medium change; two in parallel, at most 2 rounds, for a big one; they report, the planner fixes. Can also be called directly when asked to rubberduck, pressure-test or challenge a written design before Build.
---

# Rubberduck

Grilling settles open decisions before the docs are written. Rubberducking challenges the docs once they exist. Do not repeat the grilling interview. You are the planner: the ducks report, you fix.

## Inputs

`intent.md`, `spec.md`, `specs/` and `plan.md` in the iteration folder `docs/iterations/YYMMDD-<slug>/`.

## Size

By the iteration's size ([ADR 0006](../../../docs/adr/0006-iteration-size-classes.md)):

- **Small:** no rubberduck. Say so and return.
- **Medium:** one duck, one pass.
- **Big:** two ducks in parallel, at most 2 rounds.

Called directly with no size: ask.

## Pick the ducks

Read-only agents that follow the model rule ([ADR 0005](../../../docs/adr/0005-harness-neutral-model-rule.md)):

- Each runs on a model family other than yours (the planner's).
- If the harness has only one family, use other classes in it, for example Fable and Sonnet when you are Opus. Never the smallest class (for example Haiku). This is the **fallback**: say in the result that it was used.

Examples:

- **Copilot:** the `duck-sol` and `duck-neon` custom agents (one of them for medium).
- **Claude Code:** read your own model from the system prompt and start subagents on other Claude classes, as in the fallback above.
- **Other harnesses:** any two models that meet the rule (one for medium).

Each duck names its model at the start of its reply. A duck that fails to start, cannot name its model, or names a model that breaks the rule (your own class; your family when another family is available; the smallest class) is a **failed start**. Continue with what did start and mark that round **not cross-family**. If no duck that meets the rule can start, run one default subagent, mark the round not cross-family and say why. Never skip the round.

## Brief each duck

Give each duck the same brief: read the docs above, report only, never edit. Ask them to look for:

- missing inputs, hidden state, failure paths;
- contradictions between the files;
- definition-of-done items with no test or check;
- steps that add overhead or will be a bottleneck;
- anything irreversible without a safeguard.

Ask them to separate definite defects from uncertainties, skip matters of taste, and give each finding a file, a line or quote, and a suggested fix.

## Rounds

1. Start the ducks (in parallel for big).
2. Merge their findings. Drop duplicates and matters of taste.
3. Fix definite defects in the docs yourself. Reject a finding only with a reason.
4. If a round has no definite defects, stop early: it is a clean round.
5. Medium: stop after this one pass. Big: otherwise start the next round on the fixed docs, at most 2 rounds.
6. After the last round, list each remaining item as a decision for me, with your recommendation. Under `/design`, these go on the explainer's priorities slide for the one approval; called directly, give them to me now.

Do not write code during rubberducking.

## Output

```text
Ducks: <model 1>[, <model 2>] (cross-family: yes | no, why; fallback: yes | no)
Rounds: <n>, clean at round <n> | not clean
Fixed in the docs:
Rejected, with reason:
Decisions for me (each with a recommendation):
Remaining risks:
```

## Stop

Stop after the output. Return to the caller.
