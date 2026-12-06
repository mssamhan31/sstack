# sstack

My personal toolkit for artificial intelligence (AI) agentic engineering: workflow, Copilot instructions and skills.

## Why

It keeps what I use every day in one place, above the notes I only need sometimes.

## Use it

```powershell
git clone https://github.com/mssamhan31/sstack.git
cd sstack
.\install.ps1
```

`install.ps1` links the skills, custom agents and personal instructions into the folders Copilot and Claude Code load from, and turns on the pre-push check. Edits in this repo are live everywhere.

Using an AI agent? Point it at [ADOPT.md](ADOPT.md).

1. Follow the [AI Coding Workflow](./1%20-%20Operations/AI%20Coding%20Workflow.md): fast path, or start with `/samhan-mode` plus a size (small, medium or big) and an intent, then `/build`, then review the PR. It also sets the default `docs/` layout for every repo.
2. The [personal instructions](./1%20-%20Operations/instructions/personal.instructions.md) apply to every project.
3. Use the [skills](./1%20-%20Operations/skills/README.md).

## Structure

```text
1 - Operations/    Daily workflow, Copilot instructions, skills, agents
2 - Exploration/   Not using now, want to try
3 - Reference/     Sanitised older notes
```

## Data and privacy

Documentation only. No credentials, personal information, local paths, or confidential employer or university material. Third-party notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Tests

A pre-push hook (`.githooks/pre-push`) blocks a push if any tracked file has secrets, local paths, private email addresses or banned names, or if a README is over 270 words. `install.ps1` turns it on.

## AI use

Written with generative AI tools. I set the direction, reviewed every change and own the content.

## Licence

MIT. See [LICENSE](LICENSE).

## Citation

Link to the repository or the file you used.
