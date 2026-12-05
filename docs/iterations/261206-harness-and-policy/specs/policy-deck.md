# Policy deck

File: `1 - Operations/personal_policy/personal_policy.html`. The name is my choice and overrides html-deck's `YYMMDD_` naming. Built by copying the html-deck template and following every html-deck rule (cover, 9 main slides, 2 to 5 chunks per slide, a visual per slide, appendix, `?check`, screenshots, photos inlined and credited).

## Audience and voice

Public: anyone who asks how I use AI. First person. My first name on the cover. Must still make sense after my current job and study end.

**Never named:** a university, a PhD or thesis, an employer, a client or a customer. Use "papers and reports", "my reviewers and supervisors", "confidential client or employer data". Check: `grep -i -E "phd|unsw|ausgrid|thesis|university"` on the deck finds nothing.

## Sources of content

- `3 - Reference/Claude/Configs/ai-delegation-map.md`: the split, red lines, verification protocol, disclosure position. Generalise its PhD and industry-partner wording.
- `3 - Reference/Claude/Configs/ai-declaration-templates.md`: disclosure wording.
- Research facts: [Appendix: sources](#appendix-sources) below. Only those facts may appear.

## Cover

Kicker "AI policy", claim title "How I work with AI", project line "What I delegate, what I keep, how I check", name, December 2026. One of the template's licensed photos.

## Main slides

| # | Section | Headline (draft) | Chunks |
|---|---|---|---|
| 1 | Background | AI went from autocomplete to agents | Timeline (line-draw) with 8 to 12 dated points; inflection point marked; big-tech share of AI-written code; job-ad trend. Each fact sourced. |
| 2 | My split | AI is my partner, not my author or judge | What AI does; what stays mine; four red lines (original prose, confidential data, method and judgement, the final human read); checks scale with consequence. |
| 3 | Decision flow | Every idea goes through three questions | Flowchart: Idea. Do I need to do it? No: drop it. Yes: can AI do it end to end with checks I trust? Yes: delegate with checks. No: can AI make me faster? Yes: AI assists, I own it. No: I do it myself. |
| 4 | Who I follow | Trust first, then parallel | Simon Willison (main): prove the code works before trusting it, then run agents in parallel. Matt Pocock: skills and grilling. Lauren Tan: per research. Each with one sourced line. |
| 5 | Pyramid of trust | Machines check first, people check last | Base, deterministic: tests first (TDD), gitleaks, ruff, hooks, least privilege, git worktrees, ADRs. Middle, AI rules and independent checks: alignment through grilling, written rules, an independent model checking with Playwright. Top, human: spot checks and pull request approval. Draws bottom-up. |
| 6 | Coding | AI writes the code; I own the spec and the checks | Design (grill, intent, spec, plan, rubber duck), Build (tests first, guardrails, ADRs, build), Review (fresh independent AI, Playwright, human spot check). "Adapted from Anthropic's guidance" with link. |
| 7 | Writing | I write every original sentence | I draft. AI does prewriting (outline, structure, pressure-test), editing, manual jobs (formatting, references, cross-references). AI reviews against a checklist built from a log of past reviewer and supervisor feedback. |
| 8 | Slides | I give a template and an intent; AI builds | Template plus intent in; AI drafts and lays out; I check every number and claim. |
| 9 | Disclosure | I say what AI did before anyone asks | Disclose specifically; standing wording; venue rules checked each time; repositories get an "AI use" section. |

FAQ cover: how I use AI and what I delegate (2, 3); how I verify (5); my workflow (6); coding, writing, slides (6, 7, 8).

## Appendix slides

1. Full delegation table: writing, coding, slides (from the delegation map, generalised).
2. Verification by output type (from the delegation map §5).
3. Declaration wording (generic, repository).
4. Sources: every fact on slides 1, 4 and 6 with title, date and link.
5. Photo credits.

## Appendix: sources

Filled from the research step. Facts not listed here do not go in the deck.
