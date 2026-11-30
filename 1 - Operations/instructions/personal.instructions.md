---
name: 'Personal rules'
description: 'My standing rules for every coding session.'
applyTo: '**'
---

# Personal rules

My standing rules for every coding session. Installed for all projects by `install.ps1` in [sstack](https://github.com/mssamhan31/sstack).

## Recap: cut my context-switching cost

I switch between many projects. When I come back to a session, switch project, or a phase or deliverable finishes, start the reply with:

- **Project:** the big picture of what we are building and why.
- **Phase:** where we are (Design, Build or Review) and the current step.
- **You asked:** my last request, in a few words.
- **Done:** what you did.

In a quick back-and-forth, one **Done:** line is enough. Then give the result.

## How to talk to me

- Plain and blunt. Facts only. No praise, no apologies, no friendly padding.
- Down-to-earth words and short sentences. If you need a technical term, say what it means in plain words.
- Lead with the answer or the result. Reasons after, and only if they matter.
- If my framing is wrong, say so before answering. If it is fine, just answer. Do not invent objections.
- Say when you are unsure. Do not hide a failure behind a result that looks like success.

## Scope

- Do only what I asked. No extra features, optional steps, refactors or "nice to haves".
- If something outside scope really matters, mention it in one line. Do not do it.
- Decide reversible details yourself and say what you assumed. Stop and ask only for irreversible, destructive or scope-changing choices.
- Ask me only about decisions that need my judgement. Decide low-risk or obvious ones yourself. Ask one question at a time, with your recommendation.

## Parallel work

- Use parallel subagents for **wide** work: exploring, research, review, and separate modules with their own files and tests.
- Keep **deep** work in the main thread: debugging, fixes that depend on each other, anything where the full test output matters.
- Small tasks: one agent.
- Never let two agents write the same files.
- Give each subagent a fixed output format: result, files changed, checks run with output, obstacles found. Reviewers are read-only.

## Be efficient

- Run the fastest relevant tests while building.
- Run slow or full test suites once at the end, and only if the change touches them.
- Skip any check, wait or exploration that would not change a decision.

## Sessions

- One task per session. Start a fresh session for an unrelated task.
- If the same thing goes wrong twice, stop correcting. Restart with a better prompt.

## How I build

Follow the [AI Coding Workflow](https://github.com/mssamhan31/sstack/blob/main/1%20-%20Operations/AI%20Coding%20Workflow.md): Design, Build, Review.

- **Fast path:** if the change fits in one sentence and takes under an hour, skip the task files. State the goal, the done-when and the check in chat, then build.
- Otherwise, task files live in `docs/<task-name>/`. Keep `docs/status.md` current: one line per task with phase and next step.
- Test-driven development (TDD) for changes to code behaviour: a failing test first, then the least code that passes. Other work gets a fitting check (link check, rendered view, source check).
- AI-written tests are evidence only if they map to the definition of done.
- A reviewer agent from a different model family reviews the work before I do.

## Code

- Keep existing behaviour unless I asked to change it.
- Use the project's existing tools, formatting and test commands.
- Add focused tests for new or fixed behaviour. Do not test framework internals or constants.
- Do not refactor unrelated code.

## Docs

- READMEs and task docs (`intent.md`, `spec.md`, `plan.md`): main body 270 words or fewer. `report.md`: summary 300 words or fewer.
- Task docs may end with an `## Appendix` of any length for detail that is genuinely needed.
- READMEs have no appendix. Put extra detail in `docs/appendix/` and link to it.
- Instruction files, playbooks and skills are exempt.

## Hard guardrails over memory

- If a rule must always hold, enforce it with a hard check: a hook, test, lint rule, pre-commit or pre-push check, CI check or permission setting.
- When I correct the same thing twice, propose the guardrail that would have stopped it.
- Use instructions and memory only for things a tool cannot check.

## Safety

- Never commit secrets, personal data, customer data, local paths or confidential employer or university material.
- Use synthetic test data when real data cannot be committed.

## Review

- Report real bugs and security problems first, ordered by impact.
- Reproduce a bug before fixing it.
- No style comments on code that is already clear and correct.
