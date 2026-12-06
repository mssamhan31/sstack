# Policy deck

File: `1 - Operations/personal_policy/personal_policy.html`. Built by copying the html-deck template and following its rules (cover, 9 main slides, 2 to 5 chunks per slide, a visual per slide, headlines about 45 characters, appendix, `?check`, screenshots, photos inlined and credited), with these stated overrides:

- **File name** `personal_policy.html`, not `YYMMDD_`, by my choice.
- **Running order**: a reference deck, not a decision deck. Sections are Context, Policy, Trust, Workflow, Disclosure; no Decision slide.
- **Links**: the sources slide may carry plain hyperlinks (no loaded external resources), split over "Sources 1 of n" slides if needed.
- **Template text**: in the copy only, set the `<title>` to "How I work with AI", rewrite the cover kicker and project line, and delete the CSS comment that names the other deck.

## Audience and voice

Public: anyone who asks how I use AI. First person. My first name on the cover. Must still make sense after my current job and study end.

**Never named:** a university or a degree, a thesis, an employer, a client or a customer. Use "papers and reports", "reviewers and supervisors", "confidential client or employer data".

**Name check (after inlining):** `sh .githooks/pre-push` passes, and a whole-word grep on the deck with `data:` URIs stripped finds nothing: `sed -E 's#data:[^"]+##g' personal_policy.html | grep -i -w -E 'phd|thesis|doctoral|university|degree'`. The hook holds the other banned names.

## Sources of content

- `3 - Reference/Claude/Configs/ai-delegation-map.md`: the split, red lines, verification protocol, disclosure position, generalised.
- `3 - Reference/Claude/Configs/ai-declaration-templates.md`: disclosure wording.
- Research facts: [Appendix: sources](#appendix-sources). Only those facts may appear.

## Cover

Kicker "AI policy", claim title "How I work with AI", project line "What I delegate, what I keep, how I check", name, December 2026. One of the template's licensed photos.

## Main slides

| # | Section | Headline (draft) | Chunks | Visual |
|---|---|---|---|---|
| 1 | Context | AI went from autocomplete to agents | Timeline of 8 points: T1, T3, T4, T6, T8, T10, T11, T12; inflection point (GPT-5.2 and Opus 4.5, late 2025) marked; share of new code written by AI; job ads, with the page's own qualifiers. If it does not fit, job ads move to an appendix slide. | Line-draw timeline, count-up numbers |
| 2 | Policy | AI is my partner, not my author or judge | What AI does; what stays mine: intent, judgement, taste, accountability; three red lines (original prose, confidential data, method and judgement); checks scale with consequence. Changed at my deck read, 2026-12-06: the human-check red line was dropped with the "read everything" wording; the human check stays on the pyramid. | Two-column split, icons |
| 3 | Policy | Every idea goes through three questions | Idea. Do I need to do it? No: drop it. Yes: can AI do it end to end with checks I trust? Yes: delegate with checks. No: can AI make me faster? Yes: AI assists, I own it. No: I do it myself. | Flowchart drawn step by step |
| 4 | Trust | Trust first, then parallel | Simon Willison (main): deliver code you have proven works; a strong test suite lets agents "fly"; review speed limits parallel agents. Matt Pocock: everyday agent skills; grilling a plan until every branch is settled. Lauren Tan: turn each correction into a deterministic check, so trust comes from the environment; the phrase "trust first, then parallel" is credited to her talk. One sourced role and line each; no employers. | Three person cards |
| 5 | Trust | Machines check first, people last | Base, deterministic guardrails: tests first, gitleaks, ruff, hooks, least privilege, git worktrees, ADRs. Middle, AI rules and independent checks: alignment through grilling, written rules, an independent model checking the result in a browser with Playwright (medium and big changes). Worktrees likewise marked "medium and big changes". Top, human: spot checks and pull request approval. | Pyramid drawn bottom-up |
| 6 | Workflow | AI writes code; I own spec and checks | Design (grill, intent, spec, plan, rubber duck), Build (tests first, guardrails, ADRs, build), Review (fresh independent AI, Playwright, human spot check, PR approval). "Adapted from Anthropic's Claude Code best practices", quoting S12 to S14. | Three-phase flow |
| 7 | Workflow | I write every sentence of my papers | I draft. AI does prewriting (outline, structure, pressure-test), editing, manual jobs (formatting, references, cross-references). AI reviews against a checklist built from a log of past reviewer and supervisor feedback. I read it front to back. | Who-does-what bar |
| 8 | Workflow | A template and an intent; AI builds | Template plus intent in; AI drafts and lays out; I check every number and claim. | Input, build, check flow |
| 9 | Disclosure | I say what AI did before anyone asks | Disclose specifically; standing wording; venue rules checked each time; repositories get an "AI use" section. | Quote card |

FAQ cover: how I use AI and what I delegate (2, 3); how I verify (5); my workflow (6); coding, writing, slides (6, 7, 8).

## Appendix slides

1. Full delegation table: writing, coding, slides (from the delegation map, generalised).
2. Verification by output type (from the delegation map section 5).
3. Declaration wording (generic, repository).
4. Sources: every fact on slides 1, 4 and 6 with its T-, R- or S-id, date and link. T2, T5, T7 and T9 are not used.
5. Photo credits, and one line: "Built with AI assistance; the content and claims are mine."

## Fact trace (check)

The built report lists each date, number and quote on slides 1, 4 and 6 against its T-, R- or S-id. Sources were checked on the page on 2026-12-06; news sites that block scripts are not re-fetched.

## Appendix: sources

Checked on the page on 2026-12-06 unless marked. Only these facts go in the deck. Unverified items (Karpathy's post, a Meta share, PwC figures, Lauren Tan's past employers and PR counts) stay out.

### Timeline (slide 1)

| Id | Date | Event | Source |
|---|---|---|---|
| T1 | Jun 2017 | Transformer paper | https://arxiv.org/abs/1706.03762 |
| T2 | May 2020 | GPT-3 | https://arxiv.org/abs/2005.14165 |
| T3 | Jun 2021 | GitHub Copilot preview | https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/ |
| T4 | Nov 2022 | ChatGPT | https://openai.com/index/chatgpt/ |
| T5 | Mar 2023 | GPT-4 | https://openai.com/index/gpt-4-research/ |
| T6 | Jun 2024 | Claude 3.5 Sonnet: 64% on an internal agentic coding eval | https://www.anthropic.com/news/claude-3-5-sonnet |
| T7 | Nov 2024 | Model Context Protocol | https://www.anthropic.com/news/model-context-protocol |
| T8 | Feb 2025 | Claude Code preview | https://www.anthropic.com/news/claude-3-7-sonnet |
| T9 | May 2025 | Claude 4; Claude Code generally available | https://www.anthropic.com/news/claude-4 |
| T10 | Nov 2025 | Claude Opus 4.5; with GPT-5.2, the late-2025 inflection point (S1 to S3) | https://www.anthropic.com/news/claude-opus-4-5 |
| T11 | Feb 2026 | Opus 4.6: agent teams working in parallel | https://www.anthropic.com/news/claude-opus-4-6 |
| T12 | Sep 2026 | Claude Opus 5.5 | https://www.anthropic.com/news/claude-opus-5-5 |

### Inflection point (slide 1)

- S1 Willison, 4 Jan 2026: "GPT-5.2 and Opus 4.5 in November represent an inflection point". https://simonwillison.net/2026/Jan/4/inflection/
- S2 Willison, 24 Nov 2026: "Opus 4.5 was the first model I had used with Claude Code where the default result was generally the right thing." https://simonwillison.net/2026/Nov/24/llm-inflection-points/
- S3 Fowler, 1 May 2026, "November Inflection". https://martinfowler.com/bliki/NovemberInflection.html

### Code written by AI (slide 1)

- S4 Google, 22 Apr 2026: "75% of all new code at Google is now AI-generated and approved by engineers". https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
- S5 Anthropic, 29 Jan 2026: company-wide "between 70% and 90%". https://fortune.com/2026/01/29/100-percent-of-code-at-anthropic-and-openai-is-now-ai-written-boris-cherny-roon/
- S6 Microsoft, 29 Apr 2025: "maybe 20%, 30%". https://www.cnbc.com/2025/04/29/satya-nadella-says-as-much-as-30percent-of-microsoft-code-is-written-by-ai.html

### Job ads (slide 1)

- S7 Indeed, 14 May 2026: over 47% of software development postings mention AI; software development and IT roles about 30% below Feb 2020. No cause is claimed. https://hiringlab.indeed.com/2026/05/14/us-labor-market-snapshot-april-2026/
- S8 Indeed, 23 Jul 2026: all entry-level postings down 7.5% year on year as of May 2026; entry level is 4.5% of software development postings. https://hiringlab.indeed.com/2026/07/23/the-labor-market-is-tilting-toward-seniority/

### People (slide 4)

- R1 Roles, checked on the page: Willison, "an independent open source developer who writes about LLMs, coding agents and AI security", co-creator of Django (https://simonwillison.net/about/). Pocock teaches AI engineering full-time (https://www.mattpocock.com/). Tan is on the React Compiler core team (https://github.com/poteto).

- S9 Willison: "Your job is to deliver code you have proven to work" https://simonwillison.net/2025/Dec/18/code-proven-to-work/ ; "robust, comprehensive and stable test suite agentic coding tools can fly with it" https://simonwillison.net/2025/Oct/7/vibe-engineering/ ; "the natural bottleneck on all of this is how fast I can review the results" https://simonwillison.net/2025/Oct/5/parallel-coding-agents/
- S10 Pocock: "agent skills that I use every day to do real engineering - not vibe coding"; grill-me interviews "until every branch of the design tree is resolved". https://github.com/mattpocock/skills
- S11 Tan, talk "All Code Is Slop (Except Mine)", around Nov 2026: corrections become deterministic checks; trust comes from investing in the agent's environment. Paraphrase only (auto transcript). https://www.youtube.com/watch?v=O_zcc6Xl12g
- S11b "Trust first, then parallel" as the summary of her talk: https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/ (a third-party write-up).

### Anthropic guidance (slide 6)

- S12 "Interview me until you could write the spec, then write it to SPEC.md."
- S13 "write a failing test that reproduces it, then fix it"
- S14 "A second session is also the easiest independent reviewer you can get."
- All from https://code.claude.com/docs/en/best-practices
