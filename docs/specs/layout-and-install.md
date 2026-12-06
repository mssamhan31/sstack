# Docs layout, instructions and install

## Default docs layout for every repo

```text
docs/
  status.md            live: one line per iteration, phase and next step
  intent.md            live: what the product is for, as it is now
  spec.md              live: short index of specs/
  specs/               live: one file per area
  adr/                 NNNN-title.md, one per big decision
  iterations/
    YYMMDD-<slug>/     intent, spec, specs/, plan, handoff, HTML files, assets/
```

## Instructions

`coding-standards.instructions.md` holds 10 rules for modular, easy-to-debug code. Copilot loads it through the instructions junction; Claude Code and other harnesses load it as [ADOPT.md](../../ADOPT.md) says.

### Personal instructions

`personal.instructions.md` holds:

- the layout above;
- "I work in the Agents window. Use subagents for independent work, in parallel, and nested where supported";
- the Git rule: feature branch, commit small and often, push, open a PR; never push to main, merge or force-push.

## Install

An AI agent in any harness follows the root [ADOPT.md](../../ADOPT.md). On Windows it runs `install.ps1`:

- Links each skill into `~/.agents/skills`, `~/.claude/skills` and `~/.copilot/skills`.
- Links `~/.copilot/agents` itself to `1 - Operations/agents/`, the same safe way as skills. It never replaces a real folder.
- Removes stale junctions for renamed skills (listed at the top of the script) only if they are junctions.

## Repo docs

- Skills README lists skills by level.
- AI Coding Workflow.md describes the flow, the size table, the example model defaults and the nested-agent setting.
- Repo README mentions agents, the docs layout, `ADOPT.md` and `/samhan-mode` in one line each, and has an "AI use" line, within 270 words.
- `1 - Operations/personal_policy/personal_policy.html` is a public html-deck on how I use AI.
- sstack uses this layout itself.
