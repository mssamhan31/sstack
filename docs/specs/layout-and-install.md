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

`personal.instructions.md` holds:

- the layout above;
- "I work in the Agents window. Use subagents for independent work, in parallel, and nested where supported";
- the Git rule: feature branch, commit small and often, push, open a PR; never push to main, merge or force-push.

## install.ps1

- Links each skill into `~/.agents/skills`, `~/.claude/skills` and `~/.copilot/skills`.
- Links `~/.copilot/agents` itself to `1 - Operations/agents/`, the same safe way as skills. It never replaces a real folder.
- Removes stale junctions for renamed skills (listed at the top of the script) only if they are junctions.

## Repo docs

- Skills README lists skills by level.
- AI Coding Workflow.md describes the new flow, the model table and the nested-agent setting.
- Repo README mentions agents and the docs layout in one line each, within 270 words.
- sstack uses this layout itself.
