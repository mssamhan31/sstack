---
name: mockup
description: Called by /design. Make two HTML files for the approval step - an html-deck that explains the outcome, definition of done, priorities to check, spec and plan, and a standalone clickable prototype in the product's own look (skipped when there is no user interface). Can also be called directly when asked for a mockup, prototype or explainer of a design.
---

# Mockup

Make the files I read before my one approval. Save them in the iteration folder `docs/iterations/YYMMDD-<slug>/`. Run once, after the last rubberduck round.

## Inputs

`intent.md`, `spec.md`, `specs/` and `plan.md` in the same folder.

## File 1: explainer deck

Build `YYMMDD_explainer.html` with [html-deck](../html-deck/SKILL.md), following all of its rules. Main slides:

1. **Outcome:** the one-sentence outcome and why it matters.
2. **Definition of done:** the items, grouped if there are many.
3. **Spec summary:** the areas and the behaviour in one view.
4. **Plan summary:** lanes, checks and review.
5. **Priorities to check (the Decision slide):** the few things I should look at hardest before approving: risky choices, assumptions, defaults that need my confirmation, and any items left open by the rubberduck.

Put detail that does not change the big picture in the appendix. If there is no user interface, say so on the spec slide: "No user interface, so no prototype."

## File 2: product prototype

Only if the product has a user interface. Build `YYMMDD_prototype.html`:

- One self-contained file: inline CSS, JS and images (`data:` URIs). No external links or CDNs.
- In the product's own look: its colours, fonts, layout and wording. Copy them from the existing product if there is one. It is not a deck and does not use the html-deck look.
- Clickable where it helps: the main flow from the spec, with fake sample data. No real customer or network data.
- Show only what the spec describes. No extra screens.

## Checks

- Open both files in a browser and look at each slide and screen. Nothing wraps, overlaps or overflows.
- The deck's `?check` banner says "no issues".

## Stop

Stop when the files are saved and checked. Return their paths to the caller.
