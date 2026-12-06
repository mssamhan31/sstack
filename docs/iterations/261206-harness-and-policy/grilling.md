# Grilling: harness and policy

Agreed 2026-12-06, one round.

## Framing notes

- `rubberduck` already has a Claude Code fallback. The gap: the workflow's Models table and agent files read as mandatory GPT and Gemini, and there is no way to adopt sstack without `install.ps1`.
- Background facts (AI timeline, inflection point, big-tech coding, job ads) are time-sensitive: research and cite, drop anything unsourced.
- html-deck caps main slides at 9.

## Answers

1. **Iterations:** one, `261206-harness-and-policy`, three areas: harness-neutral wording and adopt doc, working standards, AI policy deck.
2. **Harnesses:** harness-neutral wording. Copilot and Claude Code are the named, tested examples. Others adopt via the adopt doc and `~/.agents/skills`.
3. **Models:** the Models table becomes "Example defaults". Rule: ducks and reviewers come from a family other than the planner's; with one family, use other classes (for example Fable, Opus, Sonnet), never the smallest. Copilot custom agents stay as the Copilot example. See [ADR 0005](../../adr/0005-harness-neutral-model-rule.md).
4. **Adopt:** root `ADOPT.md`, linked from README, written for an AI to follow: detect harness, run `install.ps1` on Windows or link by hand elsewhere, then read the workflow. User-level, not per project. No bash installer.
5. **Working standards:** new `1 - Operations/instructions/coding-standards.instructions.md`, about 10 rules: small single-purpose modules, pure logic with I/O at the edges, no hidden global state, config apart from code, fail loudly with clear errors, logging at boundaries, a test per module. Separate from `repo-standards.md`.
6. **Public:** sstack is public. Commit the deck file; GitHub Pages is a later iteration.
7. **Naming:** general document, usable after my current study and job. No university, degree or employer names. Use generic roles (for example "reviewer and supervisor feedback").
8. **Voice:** first person, name on the cover.
9. **Deck outline, 9 main slides:** background; summary of what I delegate and red lines; decision flowchart; who I follow (Simon Willison first, "trust, then parallel", plus Matt Pocock and Lauren Tan); pyramid of trust; coding (Design, Build, Review); writing; slides; disclosure. FAQs are answered across slides 2, 5 and 6. Appendix: full delegation table, declaration templates, sources.
10. **Inflection point:** chosen from cited sources and shown at the approval.
11. **People:** Lauren Tan is confirmed as one of the three. Verify each person's role. Research found the phrase "trust first, then parallel" comes from a write-up of Tan's talk, so the deck credits her for it; Willison stays the main influence.
12. **Coding loop:** "my Design, Build, Review loop, adapted from Anthropic's guidance", with a checked link.

## Out of scope

- `docs/status.md` stale uplift line (noted, not touched unless the status step rewrites it).
- GitHub Pages, bash installer, testing harnesses other than Copilot and Claude Code.

## Approval, 2026-12-06

All six Decision items accepted. Item 2 changed: Playwright and worktrees join the routine for medium and big changes (see [261206-iteration-size](../261206-iteration-size/grilling.md)), so the deck shows them as current practice, not "adding next".
