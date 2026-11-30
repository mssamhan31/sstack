# Claude notes migration

## Goal

Make the GitHub repository the source of truth while retaining useful learning and historical notes outside the daily workflow.

## Retained

- 45 Markdown files migrated under `Claude/`.
- Course notes and exploration notes.
- Public-safe configuration and delegation notes.
- Planning notes and skill reference material.

## Migrated to a canonical operational location

The following source notes are represented in `1 - Operations/` rather than duplicated in Reference:

- `AI Coding Workflow.md`
- `Skills/mattpocock/grilling/SKILL.md`
- `Skills/mattpocock/handoff/SKILL.md`
- `Skills/phd-deck/SKILL.md`

The operational versions are shorter and have local paths and deployment details removed.

## Transformed

- Absolute local drive paths replaced with `<local path removed>`.
- Local identifiers and email addresses removed.
- A line containing personal family information removed.
- UTF-8 Markdown preserved.

## Excluded

| Source | Reason |
|---|---|
| `Configs/custom-instructions.md` | Contains personal, family and deadline information. A public-safe Copilot version is maintained in Operations. |
| `Configs/cowork-global-instructions.md` | Contains personal and private work-context deployment details. |
| `Configs/Claude Code Personal CLAUDE md.md` | Personal machine and account-specific configuration. |
| `.zip` skill archives | Duplicate packaged copies of source files; keeping unpacked Markdown avoids hidden and stale content. |
| `.pptx` reference decks | Binary content requires a separate visible-content and metadata review; Operations retains the public deck specification. |
| `.py` helper files | Added only when a skill is actively made operational and the script is reviewed and tested. |
| Obsidian cache, settings and hidden files | Tool metadata, not durable repository content. |

## Publication check

Excluded means excluded from the public working tree, not silently deleted from the original Obsidian source. Before the repository is pushed, review the source inventory, staged files and red-flag scan together.
