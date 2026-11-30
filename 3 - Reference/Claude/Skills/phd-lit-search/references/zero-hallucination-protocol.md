# Zero-hallucination protocol

Shared reference for `phd-lit-search`, `phd-prewriting` and `phd-paper-editing`. Where this file and a skill body disagree, this file wins.

## 1. The citation gate

A citation may appear in output only if, during this run, it was resolved against Crossref and a matching record came back.

```
https://api.crossref.org/works?query.bibliographic=<title>&rows=5&select=DOI,title,author,issued,container-title,type
https://api.crossref.org/works/<doi>
```

Fetch these as URLs. Direct API calls from a shell are blocked by egress policy on both the cloud container and the local machine; URL fetching works. OpenAlex and Semantic Scholar rate-limit the shared address and are unreliable; the arXiv API is disallowed by robots. Use web search for discovery and Crossref for authentication.

Rules that follow from the gate:

- Never construct, infer, complete or recall a DOI. A DOI appears in output only if a Crossref response in this run contained it.
- Never cite from memory. A paper you are confident exists still goes through Crossref.
- If Crossref returns no match, the source is either dropped, or listed under a separate heading `Unverified - do not cite`. It is never promoted into the main table.
- Preprints without a DOI are cited by arXiv identifier, verified by fetching the `arxiv.org/abs/<id>` page. Grey literature without a DOI is cited by the publisher's own URL, verified by fetching it.

## 2. The quotation rule

An exact quotation may appear only if its text was retrieved in this run.

Before writing output, check every quotation by literal substring match against the retrieved text, in a script, not by eye:

```python
assert quote.strip() in retrieved_text, f"UNVERIFIED QUOTE: {quote[:60]}"
```

Normalise whitespace and Unicode quotation marks on both sides before comparing; change nothing else. A quotation that fails the match is deleted, not repaired. Never lightly edit a quotation to fit a sentence - if it does not fit, paraphrase outside the quotation marks and cite.

## 3. The retrieval ladder

Try in order until full text is obtained:

1. Open-access copy located via Unpaywall: `https://api.unpaywall.org/v2/<doi>?email=<email removed>`, then fetch `best_oa_location.url_for_pdf`.
2. Publisher HTML fetched directly.
3. **university library proxy**, in the browser pane: navigate to `<university-library-proxy>?url=<target url or doi link>`. This resolves Samhan's Shibboleth and Microsoft single sign-on session and returns full text for subscribed content, including Elsevier and IEEE. Constraints: one page load per source, so run it only on the post-screening shortlist, never during discovery; a new publisher domain may need a one-time browser approval; if the session is not live, say so and fall back to step 4 rather than stalling. **Never enter a credential.** Ride the existing session or report that you cannot.
4. Crossref abstract.

Steps 1 to 3 yield `FULL TEXT`. Step 4 yields `ABSTRACT ONLY`. Nothing retrieved yields `METADATA ONLY`.

## 4. Status and tier labels

Every source carries a full-text status - `FULL TEXT`, `ABSTRACT ONLY`, `METADATA ONLY` - and a tier:

| Tier | Meaning |
|---|---|
| T1 | Peer-reviewed journal article |
| T2 | Conference paper |
| T3 | Preprint: arXiv, SSRN, TechRxiv |
| T4 | Industry or government report: AEMO, AER, CSIRO, IEA, industry partner, network service providers |
| T5 | Everything else |

Prefer lower tier numbers. Within a tier prefer recent and well-cited work, but never at the cost of relevance. An `ABSTRACT ONLY` source may support claims traceable to its abstract and may not be quoted beyond it.

## 5. The provenance ledger

Keep this table through the run and verify it before writing anything out:

| key | title | DOI | Crossref resolved | retrieval step | full-text status | quotes verified |
|---|---|---|---|---|---|---|

The verification pass re-resolves every DOI and re-runs every quotation match. Any row that fails is removed from the output, and the failure is reported.

## 6. Honest failure

"I could not find work that supports this claim" is a correct and preferred answer. Do not fill a table to make it look complete, do not soften a gap into a vague sentence, and do not cite a tangential paper as though it were on point. Say what was searched, what was found, and what was not.

## 7. Bibliography export

Generate `.ris` and `.bib` from the verified Crossref records programmatically. Never type a bibliography entry by hand - hand-typed entries drift from the verified record, which is the exact failure this protocol exists to prevent. Citation style is IEEE numeric unless told otherwise.
