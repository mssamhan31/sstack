# Spec: harness and policy

Short index. Read a detail file only when you work on that part.

| Area | What it covers | Detail |
|---|---|---|
| Harness | Model rule wording in the workflow and skills; `ADOPT.md` | [specs/harness.md](specs/harness.md) |
| Coding standards | The new instructions file | [specs/coding-standards.md](specs/coding-standards.md) |
| Policy deck | Slide-by-slide content, sources, naming rules | [specs/policy-deck.md](specs/policy-deck.md) |

## Behaviour in one paragraph

An AI in any harness reads `ADOPT.md`, links or loads sstack's skills and instructions, and follows the workflow. Wherever a step needs an independent model, the skills state the rule and give model names only as examples ([ADR 0005](../../adr/0005-harness-neutral-model-rule.md)). Coding sessions also follow the new coding standards. Separately, a public deck explains how I use AI, what I keep, how I verify, and my workflow for coding, writing and slides.

## Rules that apply everywhere

- Australian spelling. Plain words.
- No university, employer or customer names in any new or changed file (the hook's list). The deck has a stricter name check: see [specs/policy-deck.md](specs/policy-deck.md).
- No facts from memory in the deck: each background claim is sourced.
- Change only the files the plan lists.

## Mockups

No product user interface, so no prototype. The deck itself is a deliverable, built in Build.
