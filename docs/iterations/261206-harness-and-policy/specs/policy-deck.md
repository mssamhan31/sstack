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
| 4 | Who I follow | Trust first, then parallel | Simon Willison (main): deliver code you have proven works; a strong test suite lets agents "fly"; review speed is the limit on parallel agents. Matt Pocock: everyday agent skills, grilling a plan until every branch is settled. Lauren Tan: turn each correction into a deterministic check, so trust comes from the environment. "Trust first, then parallel" is shown as my summary, drawing on Willison and Tan. Each person gets one sourced line; no employers named. |
| 5 | Pyramid of trust | Machines check first, people check last | Base, deterministic: tests first (TDD), gitleaks, ruff, hooks, least privilege, git worktrees, ADRs. Middle, AI rules and independent checks: alignment through grilling, written rules, an independent model checking with Playwright. Top, human: spot checks and pull request approval. Draws bottom-up. |
| 6 | Coding | AI writes the code; I own the spec and the checks | Design (grill, intent, spec, plan, rubber duck), Build (tests first, guardrails, ADRs, build), Review (fresh independent AI, Playwright, human spot check). "Adapted from Anthropic's Claude Code best practices" with link; may quote S12 to S14. |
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

Checked on the page on 2026-12-06 unless marked. Only these facts go in the deck. Unverified items (Karpathy's post, a Meta share, PwC figures, Lauren Tan's past employers and PR counts) stay out.

### Timeline (slide 1)

| Date | Event | Source |
|---|---|---|
| Jun 2017 | Transformer paper | https://arxiv.org/abs/1706.03762 |
| May 2020 | GPT-3 | https://arxiv.org/abs/2005.14165 |
| Jun 2021 | GitHub Copilot preview | https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/ |
| Nov 2022 | ChatGPT | https://openai.com/index/chatgpt/ |
| Mar 2023 | GPT-4 | https://openai.com/index/gpt-4-research/ |
| Jun 2024 | Claude 3.5 Sonnet: 64% on an internal agentic coding eval | https://www.anthropic.com/news/claude-3-5-sonnet |
| Nov 2024 | Model Context Protocol | https://www.anthropic.com/news/model-context-protocol |
| Feb 2025 | Claude Code preview | https://www.anthropic.com/news/claude-3-7-sonnet |
| May 2025 | Claude 4; Claude Code generally available | https://www.anthropic.com/news/claude-4 |
| Nov 2025 | Claude Opus 4.5 (inflection point) | https://www.anthropic.com/news/claude-opus-4-5 |
| Feb 2026 | Opus 4.6: agent teams working in parallel | https://www.anthropic.com/news/claude-opus-4-6 |
| Sep 2026 | Claude Opus 5.5 | https://www.anthropic.com/news/claude-opus-5-5 |

### Inflection point (slide 1)

- S1 Willison, 4 Jan 2026: "GPT-5.2 and Opus 4.5 in November represent an inflection point". https://simonwillison.net/2026/Jan/4/inflection/
- S2 Willison, 24 Nov 2026: "Opus 4.5 was the first model I had used with Claude Code where the default result was generally the right thing." https://simonwillison.net/2026/Nov/24/llm-inflection-points/
- S3 Fowler, 1 May 2026, "November Inflection". https://martinfowler.com/bliki/NovemberInflection.html

### Code written by AI (slide 1)

- S4 Google, 22 Apr 2026: "75% of all new code at Google is now AI-generated and approved by engineers". https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
- S5 Anthropic, 29 Jan 2026: company-wide "between 70% and 90%". https://fortune.com/2026/01/29/100-percent-of-code-at-anthropic-and-openai-is-now-ai-written-boris-cherny-roon/
- S6 Microsoft, 29 Apr 2025: "maybe 20%, 30%". https://www.cnbc.com/2025/04/29/satya-nadella-says-as-much-as-30percent-of-microsoft-code-is-written-by-ai.html

### Job ads (slide 1)

- S7 Indeed, 14 May 2026: over 47% of software development postings mention AI; software postings about 30% below Feb 2020. https://hiringlab.indeed.com/2026/05/14/us-labor-market-snapshot-april-2026/
- S8 Indeed, 23 Jul 2026: entry-level postings down 7.5% year on year; entry level is 4.5% of software development postings. https://hiringlab.indeed.com/2026/07/23/the-labor-market-is-tilting-toward-seniority/

### People (slide 4)

- S9 Willison: "Your job is to deliver code you have proven to work" https://simonwillison.net/2025/Dec/18/code-proven-to-work/ ; "robust, comprehensive and stable test suite agentic coding tools can fly with it" https://simonwillison.net/2025/Oct/7/vibe-engineering/ ; "the natural bottleneck on all of this is how fast I can review the results" https://simonwillison.net/2025/Oct/5/parallel-coding-agents/
- S10 Pocock: "agent skills that I use every day to do real engineering - not vibe coding"; grill-me interviews "until every branch of the design tree is resolved". https://github.com/mattpocock/skills
- S11 Tan, talk "All Code Is Slop (Except Mine)", around Nov 2026: corrections become deterministic checks; trust comes from investing in the agent's environment. Paraphrase only (auto transcript). https://www.youtube.com/watch?v=O_zcc6Xl12g

### Anthropic guidance (slide 6)

- S12 "Interview me until you could write the spec, then write it to SPEC.md."
- S13 "write a failing test that reproduces it, then fix it"
- S14 "A second session is also the easiest independent reviewer you can get."
- All from https://code.claude.com/docs/en/best-practices
