# Redline mechanics

How to put real Word tracked changes and comments into a `.docx`. Helper scripts live at `<local path removed>`; read `<local path removed>` for the general document-editing guidance this file assumes.

## The cycle

```bash
sha256sum in.docx                                  # record before archiving
python <local path removed> in.docx -o merged.docx
mkdir unpacked && (cd unpacked && unzip -q ../merged.docx)
# edit unpacked/word/document.xml with a script - never reformat or pretty-print it
(cd unpacked && rm -f ../out.docx && zip -Xqr ../out.docx .)
python <local path removed> out.docx \
  --original in.docx --author "Claude (AI reviewer)"
```

`merge_runs.py` first, always. Word splits a visible phrase across many `<w:r>` runs carrying revision ids and spell-check markers, so a phrase you can see in the document usually does not exist as a contiguous string in the XML. Merging adjacent identically-formatted runs makes text matching possible without changing content or rendering.

## Tracked changes

An insertion:

```xml
<w:ins w:id="9001" w:author="Claude (AI reviewer)" w:date="2026-08-30T10:00:00Z">
  <w:r><w:t xml:space="preserve">corrected text</w:t></w:r>
</w:ins>
```

A deletion - note `<w:delText>`, not `<w:t>`:

```xml
<w:del w:id="9002" w:author="Claude (AI reviewer)" w:date="2026-08-30T10:00:00Z">
  <w:r><w:delText xml:space="preserve">old text</w:delText></w:r>
</w:del>
```

A replacement is a `<w:del>` immediately followed by a `<w:ins>`. `w:id` must be unique across the document; start high, above anything Word has used.

**Preserve run properties.** When splitting a run to wrap part of its text, copy that run's `<w:rPr>` into every fragment. Dropping it silently changes formatting - italics, subscripts and symbol fonts vanish.

**Deleting a whole paragraph** is a `<w:del>` around every run *plus* a deleted paragraph mark:

```xml
<w:pPr><w:rPr><w:del w:id="9003" w:author="..." w:date="..."/></w:rPr></w:pPr>
```

The `<w:del/>` must come before the other children of `<w:rPr>`; the order is schema-enforced.

## Comments

Comments need six cross-linked files. Use the helper rather than writing them by hand:

```bash
python <local path removed> unpacked/ "Comment text here"
python <local path removed> unpacked/ "Reply text" --parent 0
```

Directory mode is right when also editing `document.xml`, since it saves an unzip and rezip cycle. Place the comment anchor on the specific text the comment is about, not on the whole paragraph.

## Traps

- **Do not trust a pandoc view for numbering or cross-references.** `SEQ` and `REF` field codes render as empty text or as stray literals, so `Figure .` in a markdown conversion is almost always a healthy field, not a defect. Check `document.xml`.
- Never re-type file content from tool output; output can be truncated. Edit with a script that reads the file itself.
- Do not pretty-print `document.xml`. Whitespace between elements becomes document content.
- Check `xml:space="preserve"` on any run whose text has a leading or trailing space.
- Verify the accepted view: `python <local path removed> out.docx accepted.docx`. A paragraph whose runs are all deleted can leave an empty stub in this view; that is an artefact of the tool, not a document defect - confirm in the XML.
