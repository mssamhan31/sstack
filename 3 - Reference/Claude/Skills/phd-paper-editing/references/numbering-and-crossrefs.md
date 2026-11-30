# Numbering and cross-references

House rule: **the author never types a figure, table or equation number, and never types a cross-reference.** Every number is a Word `SEQ` field and every mention is a hyperlinked `REF` field, so numbering renumbers itself and every mention is clickable.

`scripts/xrefkit.py` implements everything below. Use it rather than writing the XML by hand.

## Bookmark naming

`_Reffig<n>`, `_Reftab<n>`, `_Refeq<n>`. Word's own convention is a random `_Ref` number; a readable name costs nothing and makes a broken reference diagnosable by reading `document.xml`.

## Field syntax

A complete field is five runs. The cached result between `separate` and `end` is what the reader sees before pressing F9, so it must be correct at write time.

```xml
<w:r><w:fldChar w:fldCharType="begin"/></w:r>
<w:r><w:instrText xml:space="preserve"> SEQ Figure \* ARABIC </w:instrText></w:r>
<w:r><w:fldChar w:fldCharType="separate"/></w:r>
<w:r><w:t>1</w:t></w:r>
<w:r><w:fldChar w:fldCharType="end"/></w:r>
```

| Object | Caption field | Mention field |
|---|---|---|
| Figure | `SEQ Figure \* ARABIC` | `REF _Reffig<n> \h` |
| Table | `SEQ Table \* ROMAN` | `REF _Reftab<n> \h` |
| Equation | `SEQ Equation \* ARABIC` | `REF _Refeq<n> \h` |

`\h` is what makes the mention a hyperlink. A `REF` without it renders the number but does not jump. Never omit it.

The caption field is wrapped in its bookmark:

```xml
<w:bookmarkStart w:id="91" w:name="_Reffig1"/>
  ...the five field runs...
<w:bookmarkEnd w:id="91"/>
```

Table numbering is Roman to match IEEE. If the venue uses Arabic tables, switch `\* ROMAN` to `\* ARABIC` and say so in the change log.

## Equation layout - fixed geometry

A display equation sits in a borderless three-cell table, one row. The left spacer cell is what puts the equation on the true centre of the text column; with two cells it lands about 0.27 in left of centre.

| Cell | Width | Contents | Alignment |
|---|---|---|---|
| 1 | 800 dxa (0.55 in) | empty | — |
| 2 | text width − 1600 dxa | the equation, OMML preserved as-is | centred |
| 3 | 800 dxa (0.55 in) | `(` + `SEQ Equation` + `)`, bookmarked | right |

`tblLayout` fixed, `tblW` the full text width, all six borders `none`, cells vertically centred. Do not set a `tblStyle` that carries borders.

## Tracked changes

Every conversion is tracked, authored `Samhan's AI - Claude`. A mention conversion is `<w:del>` of the typed number followed by `<w:ins>` of the field runs. A new equation table carries `<w:trPr><w:ins/></w:trPr>` on the row, and the original equation paragraph is deleted with a `<w:del/>` in its `pPr/rPr` as well as around its runs.

## Four traps, all found the hard way

1. **Row-level `w:ins` is not enough.** An inserted table row also needs run-level `<w:ins>` inside every cell. Without it the validator reports the equation text as an untracked insertion and the file is not deliverable.
2. **`tblBorders` must precede `tblLayout`** inside `tblPr`. The schema order is `tblW`, `jc`, `tblCellSpacing`, `tblInd`, `tblBorders`, `shd`, `tblLayout`, `tblCellMar`, `tblLook`. Out of order, Word refuses the file.
3. **`<w:tab/>` is an element, not a character.** Any regex matching an equation paragraph must flatten tabs itself, or `expr \t (1)` will never match.
4. **Do not judge fields from a pandoc view.** `SEQ` and `REF` render as empty or as stray literals after conversion, so a converted view invents defects. Read `document.xml`.

## Convert, or flag

Convert as a tracked change:

- a caption whose number is literal text and whose position matches that number
- an in-text `Fig. n`, `Figure n`, `Table N`, `Tables N and M`, `Eq. (n)`, `Equation (n)`, or a bare `(n)` where a matching object exists
- a display equation numbered with a literal `(n)` set off by a tab or by right alignment

Flag as a comment, convert nothing:

- a mention with no matching object, or a number out of range
- captions numbered out of order or with a duplicate number — silent renumbering would hide a real defect
- `the figure above`, `the previous table`, `the following equation`
- an equation already inside a table, frame or text box whose layout would have to be guessed
- anything inside another author's tracked change

That list is the whole of the difficulty judgement. Do not decide case by case in the moment.

## Citation grouping

Citations are live Zotero field codes. **Never edit inside one** — it breaks the link to the library and the next refresh silently reverts the edit.

Check and comment only. The target format is one bracket per citation group, comma separated with no space after the comma, with three or more consecutive numbers collapsed to a range: `[1,2,4]` and `[1-3]`, never `[1], [2], [4]` and never `[1, 2, 4]`.

Where the draft has separate brackets, raise one comment on the first instance, give the total count, and name the fix: switch the Zotero style to **Journal of Constructional Steel Research** and refresh the document. That is a one-minute job for the author and the only safe fix. That style groups the brackets correctly but emits a space after each comma, so the comma spacing is a separate defect — raise it as its own comment and leave the field codes untouched.

## Paragraph separation

One convention throughout — either first-line indent everywhere or a blank-line gap everywhere, whichever the venue template uses. Three defects, all tracked edits:

- a manual line break (`<w:br/>`, Shift+Enter) standing in for a paragraph mark
- an empty paragraph used as vertical spacing instead of paragraph spacing
- a mixed convention: some paragraphs indented, others separated by a gap

Take the convention from whichever form is in the majority in the body text, state that choice in the change log, and do not touch captions, table cells or the reference list.
