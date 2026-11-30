---
name: phd-lit-search
description: Find and verify academic literature with zero fabricated citations, and report it as a synthesis plus an evidence table carrying an exact quotation and an openable link for every source, with .ris and .bib files ready to import into Zotero. Use when the user asks for a literature review, asks to find papers or prior work on a topic, asks what the literature says, asks for a citation or reference to support a claim, asks whether something has been done before, or asks to check a novelty or research-gap claim. Australian spelling, numeric citation style with grouped brackets.
---

# PhD literature search and citation finding

Two output modes over one search-and-verify engine. **Review mode** leads with a synthesis and follows with the evidence table. **Citation mode** returns the evidence table alone, for finding support for specific claims. Both always produce the table, the `.ris` and the `.bib`.

`references/zero-hallucination-protocol.md` is the binding constraint on this skill. Read it before searching. A fabricated citation in a PhD literature review is worse than no answer, because the author cannot tell it is wrong without redoing the work.

## 0. Ask first, once

Ask in a single round, then proceed:

1. The research question in one sentence.
2. Scope boundaries - what is deliberately out.
3. **Depth**: quick scan (8 to 12 sources) or systematic (30 to 50, with a screening log and stated inclusion criteria).
4. Date window.
5. Venue, domain or geographic constraints.
6. Known works that must be included.

Do not ask where to file the output. Literature notes are reading notes, so they go under `3 - References` in the Obsidian vault - but **never in its root**. Choose the topic subfolder:

1. List `3 - References` and look for a subfolder the topic already belongs to.
2. If one fits, search it for an existing note on the same question and extend that note rather than creating a new one.
3. If no subfolder fits, create one named for the research topic as a plain topic name, with no prefix - `Net Load Forecasting`, `Reverse Power Flow` - matching the existing folders such as `industry partner`, `Machine Learning` and `Energy Market`. One folder per research topic, not one per question, so several notes accumulate in each.
4. Fall back to `0 - Inbox` only when the topic does not clearly belong anywhere.

The `.ris` and `.bib` go in the same folder as the note, named to match it.

## 1. Build the query set

Write the keyword set out before searching, and include synonyms, hyphenation variants and both spellings:

- net load / netload / net-load; reverse power flow / RPF / back-feed / export
- behind-the-meter / BTM / distributed energy resources / DER / rooftop PV
- distribution network / feeder / substation / LV network
- data quality / measurement error / sign error / metering error / data cleaning

Domain vocabulary differs by community. Power-systems venues, machine-learning venues and utility reports name the same phenomenon differently, and a search that uses only one vocabulary will silently miss the others.

## 2. Search, then authenticate

Discovery is by web search across publisher sites, arXiv and grey-literature sources. **Nothing found by search may be cited on the strength of the search result.** Every candidate is resolved through Crossref before it can enter the output - see protocol section 1. Deduplicate by DOI.

Screen on title and abstract against the stated criteria. In systematic mode keep a screening log: query strings run, hits returned, and each exclusion with its reason.

Then retrieve full text for the shortlist only, using the retrieval ladder in protocol section 3 - open access first, publisher HTML next, the university library proxy third. The proxy is one page load per source; it is why the shortlist comes before retrieval and not after.

## 3. The evidence table

Every source, in both modes:

| # | Summary statement | Exact quote | Source (Author, Year, Title) | Tier | Full text | Link |
|---|---|---|---|---|---|---|

- **#**: the reference number. Number sources by order of first mention in the synthesis, then continue with any that appear only in the table. The synthesis cites these numbers numerically and **grouped in one bracket** - `[1]`, `[1, 2, 4]`, `[1-3]` for three or more consecutive - never `[1], [2], [4]`, never author-date, and never a bare author name where a number belongs. The number is the only handle the reader needs to move between the prose and the table, so it must be stable across both and must match the order of the `.ris` and `.bib` entries.
- **Summary statement**: what this source establishes, in the author's own analytical voice, one or two sentences.
- **Exact quote**: verbatim from retrieved text, verified by substring match in a script. Include a locator - section or page - where the retrieval gives one. Never a paraphrase inside quotation marks.
- **Source**: first author family name, year, and the full title.
- **Tier**: T1 to T5 per protocol section 4.
- **Full text**: `FULL TEXT`, `ABSTRACT ONLY` or `METADATA ONLY`. An abstract-only source may not be quoted beyond its abstract.
- **Link**: the resolving DOI URL, `https://doi.org/<doi>`. For sources without a DOI, the publisher's own URL. The link must open the source, not a search result.

## 4. Synthesis, in review mode

Cite numerically throughout, grouped as above, matching the numbers in the evidence table. Organise by theme, argument or method - never one paragraph per paper, which is a reading list rather than a review. Say what the literature agrees on, where it disagrees, and what it has not addressed. Name the disagreements explicitly; a review that reports only consensus is usually a review that did not read carefully.

**Gaps are findings.** When the search establishes that something has not been done, say so directly and describe what was searched to reach that conclusion. This is what makes a novelty claim defensible, and it is often the most valuable output of the whole exercise.

## 5. Bibliography export

Generate the `.ris` and `.bib` from the verified Crossref records with a script - never typed by hand, per protocol section 7. Emit entries in reference-number order so the export matches the table. Both files go in the same folder as the note, named after it. Check that the entry count matches the number of distinct sources before delivering - the table can hold more rows than sources, since one source may supply several quotations.

## 6. Before delivering

Run the verification pass in protocol section 5: re-resolve every DOI, re-run every quotation substring match, confirm every link resolves. Report what failed and what was dropped. State plainly what was searched and found nothing - an honest empty result is a correct answer.
