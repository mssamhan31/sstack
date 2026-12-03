---
name: handoff
description: Create a compact continuation document. Use when context is heavy, work is paused, or a fresh agent must continue the current task.
---

# Handoff

Write a handoff that contains only what a fresh agent needs next.

## Include

- objective and current status
- completed work
- durable decisions and their locations
- unresolved blockers
- exact verification already performed
- the next concrete action
- suggested skills for the next session

Do not duplicate plans, issues, diffs or specifications. Link or point to them instead.

Redact credentials, personal information, private links, local paths and employer or university-sensitive material.

Save the handoff using [session-handoff.md](./session-handoff.md) as the format.

When handing off from Design to Build, save it as `docs/iterations/YYMMDD-<slug>/handoff.md`, point to `intent.md`, `spec.md` and `plan.md` in that folder, and name `/build` (the [build](../build/SKILL.md) skill). Restate: tests are written first by a fresh agent with [tdd](../tdd/SKILL.md), and two reviewers from other model families review the build before mine.

Adapted from Matt Pocock's `handoff` skill; see [THIRD_PARTY_NOTICES.md](../../../THIRD_PARTY_NOTICES.md).
