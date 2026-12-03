---
name: rubberduck
description: Called by /design. Challenge intent.md, spec.md and plan.md with two read-only agents from model families other than the planner's, running in parallel; they report, the planner fixes, at most 3 rounds. Can also be called directly when asked to rubberduck, pressure-test or challenge a written design before Build.
---

# Rubberduck

Grilling settles open decisions before the docs are written. Rubberducking challenges the docs once they exist. Do not repeat the grilling interview. You are the planner: the ducks report, you fix.

## Inputs

`intent.md`, `spec.md`, `specs/` and `plan.md` in the iteration folder `docs/iterations/YYMMDD-<slug>/`.

## Pick the ducks

Two read-only agents, each from a model family other than yours, started in parallel.

- **Copilot:** the `duck-sol` and `duck-neon` custom agents.
- **Claude Code:** read your own model from the system prompt and start two subagents on the two other Claude classes (for example Fable and Sonnet when you are Opus). Never Haiku. Say in the result that the fallback was used.
- Each duck names its model at the start of its reply. If a duck fails to start, or names a model from your family, treat it as a failed start. Continue with the duck that did start, or a default subagent, and mark that round as not cross-family.

## Brief each duck

Give both the same brief: read the docs above, report only, never edit. Ask them to look for:

- missing inputs, hidden state, failure paths;
- contradictions between the files;
- definition-of-done items with no test or check;
- steps that add overhead or will be a bottleneck;
- anything irreversible without a safeguard.

Ask them to separate definite defects from uncertainties, skip matters of taste, and give each finding a file, a line or quote, and a suggested fix.

## Rounds

1. Start both ducks in parallel.
2. Merge their findings. Drop duplicates and matters of taste.
3. Fix definite defects in the docs yourself. Reject a finding only with a reason.
4. If a round has no definite defects, stop early: it is a clean round.
5. Otherwise start the next round on the fixed docs. At most 3 rounds.
6. After the last round, list each remaining item as a decision for me, with your recommendation. Under `/design`, these go on the explainer's priorities slide for the one approval; called directly, give them to me now.

Do not write code during rubberducking.

## Output

```text
Ducks: <model 1>, <model 2> (cross-family: yes | no, why)
Rounds: <n>, clean at round <n> | not clean
Fixed in the docs:
Rejected, with reason:
Decisions for me (each with a recommendation):
Remaining risks:
```

## Stop

Stop after the output. Return to the caller.
