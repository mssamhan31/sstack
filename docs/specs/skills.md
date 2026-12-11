# Skill levels

Every skill is its own folder under `1 - Operations/skills/` and can be called by name. A level-2 description starts with "Called by /design." or "Called by /build." so it seldom triggers by itself.

## Level 1: what I type

| Skill | Job | Calls |
|---|---|---|
| samhan-mode | Start an iteration from a size and an intent | design |
| design | Run the whole Design phase to one approval | grilling, intent, adr, spec, planning, mockup, rubberduck, handoff |
| grilling | Interview me in rounds until no decision is assumed | adr |
| build | Build an approved plan in autopilot | tdd, adr, multi-agent-review, built-report |
| handoff | Write a continuation doc for a fresh agent | none |
| html-deck | One-file animated HTML deck | none |
| paper-figure | Publication-grade matplotlib figure plus caption file | none |
| tutor | Teach a topic in small chunks | none |

## Level 2: called by level 1

| Skill | Job | Output |
|---|---|---|
| intent | Outcome, definition of done, out of scope | `intent.md` |
| spec | Short index plus detail files | `spec.md`, `specs/*.md` |
| planning | Lanes, tests, mandatory checks, review | `plan.md` |
| adr | Record a big, non-obvious decision | `docs/adr/NNNN-title.md` |
| mockup | Explainer deck plus product prototype | two HTML files |
| rubberduck | Cross-family read-only challengers, per the size | findings to the planner |
| tdd | Red, green, refactor; bug reproduction | failing tests |
| built-report | HTML report after a build | one html-deck |
| multi-agent-review | Several reviewers for high-risk changes | findings |

## Per-skill rules

- **spec:** `spec.md` is an index of at most one screen. Each `specs/<area>.md` covers one area.
- **mockup:** File 1 is an html-deck: outcome, definition of done, spec summary, plan summary, then my priorities to check as the last (Decision) slide, including items the rubberduck left open. File 2 is a standalone HTML prototype in the product's own look, clickable where it helps. It is not a deck. If there is no user interface, file 2 is skipped and file 1 says so.
- **html-deck:** 3, 5 or 9 main slides, never more than 9. Cover, agenda, section dividers and appendix do not count. An agenda slide (3–5 points, the current one highlighted) follows the cover, and a divider opens each section. Pages are light grey by default, with `white`, `dark` (navy) and `orange` (navy text) pages for contrast; a deck has at least one navy and one orange slide and never repeats a layout twice in a row. The template's slides are an example catalogue, not a running order. Detail that does not change the big picture goes in the appendix. Add a general running order (Cover, Agenda, Context, Body, Decision, Appendix) beside the PhD one. Every main slide has a visual. Chunks appear crisply; diagrams and charts may still draw and grow, and perpetual loops may run. Decks carry no photo captions or credits slide, so only photos that need no on-slide credit are used.
- **paper-figure:** one shared matplotlib style in the html-deck palette (`scripts/style.py`), Arial or sans-serif, 1–3 key messages per figure, orange for the focus only. Every figure is saved with a `<stem>_caption.txt` beside it by `save_figure_with_caption()`. 18 synthetic examples in `examples/` show the figure types; `build_all.py` re-renders them.
- **planning:** gitleaks is mandatory in every repo. ruff and pytest are mandatory when the repo has Python. The plan adds a `.pre-commit-config.yaml` that runs them, if the repo has none.
- **rubberduck:** read-only agents that follow the model rule ([models-and-agents.md](models-and-agents.md)) run in parallel: none for small, 1 duck for one pass for medium, 2 ducks for at most 2 rounds for big ([ADR 0006](../adr/0006-iteration-size-classes.md)). They report. The planner fixes. Remaining items go to me.
- **tdd:** red, green, refactor. Every new feature and every bug fix starts with a failing test. A bug gets a test that reproduces it. About 70% coverage of what matters is a rule of thumb, not a gate. Every test maps to a definition-of-done item or a bug. No tautological tests. Work with no code behaviour gets a fitting check instead of tests.
- **adr:** context, decision, alternatives considered, why this one, consequences. Only for big, non-obvious, hard-to-reverse decisions. Used during grilling and by build agents that decide something in autopilot.
- **built-report:** see [build-flow.md](build-flow.md).
- **grilling:** stays general. Writing `intent.md` moves to the intent skill.
- **tutor:** copied in from my claude.ai skills, unchanged.
- **samhan-mode:** asks for a missing size or intent, checks the branch, records the size at the top of `grilling.md`, then runs `/design` at that size.
