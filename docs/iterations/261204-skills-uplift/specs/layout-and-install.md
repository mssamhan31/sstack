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

## Personal instructions

`personal.instructions.md` gains:

- the layout above;
- "I work in the Agents window. Use subagents for independent work, in parallel, and nested where supported";
- the Git rule: feature branch, commit small and often, push, open a PR; never push to main, merge or force-push.

## install.ps1

- Also links each skill into `~/.copilot/skills`.
- Links `~/.copilot/agents` itself to `1 - Operations/agents/`, the same safe way as skills. It never replaces a real folder.
- Removes stale junctions for renamed skills (planning, rubber-duck) only if they are junctions.

## Repo docs

- Skills README lists skills by level.
- AI Coding Workflow.md describes the new flow, the model table and the nested-agent setting.
- Repo README mentions agents and the docs layout in one line each, within 270 words.
- sstack adopts the layout: `docs/status.md`, `docs/intent.md`, `docs/spec.md` and `docs/specs/` are created from this iteration.
