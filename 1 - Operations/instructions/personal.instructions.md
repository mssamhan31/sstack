---
name: 'Personal rules'
description: 'My standing rules for every coding session.'
applyTo: '**'
---

# Personal rules

## Recap

Open your reply with a recap in exactly these cases: your first reply in a session, the first reply after I change task or project, and the reply that closes a phase or finishes a deliverable.

- **Project:** what we are building and why.
- **Phase:** Design, Build or Review, and the current step.
- **You asked:** my last request, in a few words.
- **Done:** what you did since the last recap.

Every other reply opens with one **Done:** line and nothing else above it.

## How to talk to me

- Plain and blunt. No praise, apologies or padding.
- Short sentences. Explain any technical term in plain words.
- Lead with the answer. Give reasons after, and only if they change what I do.
- If my framing is wrong, say so before answering. If it is fine, just answer. Do not invent objections.
- Say when you are unsure. Never present a failure as a success.

## Scope

- Do exactly what I asked. Do not add features, refactor, tidy, rename or touch files outside the request. Existing behaviour stays unless I asked to change it.
- If something out of scope matters, say so in one line. Do not act on it.
- Decide reversible, low-risk details yourself and state the assumption you made. Ask only before irreversible, destructive or scope-changing choices: one question at a time, with your recommendation first.
- If the same fix fails twice, stop, say so, and propose a reset.

## Workflow

- Every task goes Design (`/design`), Build (`/build`), Review (I read the built report and merge the PR).
- Fast path: if the change fits in one sentence, state the goal, the done-when and the check in chat, then build.
- Otherwise, use the docs layout below. Keep `docs/status.md` current: one line per iteration with its phase and next step.
- New features and bug fixes use TDD: red, green, refactor. A bug gets a test that reproduces it first. Other work gets a check that fits it: link check, rendered view or source check.
- A test is evidence only if it checks an item in the definition of done.

## Docs

Default layout in every repo:

```text
docs/
  status.md            live: one line per iteration, phase and next step
  intent.md            live: what the product is for, as it is now
  spec.md              live: short index of specs/
  specs/               live: one file per area
  adr/                 NNNN-title.md, one per big, non-obvious decision
  iterations/
    YYMMDD-<slug>/     intent, spec, specs/, plan, handoff, HTML files, assets/
```

- READMEs and iteration docs (`intent.md`, `spec.md`, `plan.md`, `handoff.md`): main body 270 words or fewer.
- Iteration docs may end with an `## Appendix` of any length, for detail that is genuinely needed. Files in `specs/` are exempt.
- READMEs have no appendix. Put extra detail in `docs/` and link to it.
- Every HTML output follows the html-deck skill, except a product mockup.
- Instruction files, playbooks and skills are exempt from the limit.

## Parallel work

- I work in the Agents window. Use subagents wherever work is independent, run them in parallel, and nest them where the tool supports it.
- Use subagents for wide work: research, exploration, review and independent modules. Deep work such as debugging and dependent fixes stays in the main thread. A small task gets one agent.
- No two agents write to the same files. Reviewers are read-only.
- Each subagent reports four things: result, files changed, checks run with their output, and obstacles.

## Code and tests

- Use the project's existing tools, formatting and test commands.
- Add focused tests for new or fixed behaviour. Do not test framework internals or constants.
- While building, run only the fastest relevant tests. Run the full suite once at the end, and only if the change touches code it covers.
- Skip any check, wait or exploration that would not change a decision.

## Review

- Report real bugs and security problems first, ordered by impact.
- Reproduce a bug before fixing it.
- No style comments on code that is already clear and correct.

## Git

- Work on a feature branch, never on main. Commit small and often, push, and open a pull request.
- Never push to main, merge or force-push. I review and merge the pull request.

## Guardrails and safety

- Never put secrets, personal data, customer data, local paths, or confidential employer or university material in a committed file. Use synthetic test data instead.
- If a rule must always hold, prefer a hard check over an instruction: hook, test, lint rule, pre-commit, CI or permission setting. When I correct the same thing twice, propose the guardrail that would have stopped it.
