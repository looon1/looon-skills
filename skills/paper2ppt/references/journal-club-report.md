# Literature-report deck

Use this for a full-paper 文献汇报, 文献精讲, journal club, or lab-meeting talk under `academic_plain`. It records the sequence that was accepted after review of one full main-figure deck. Copy the sequence. Do not copy that paper's sentences, statistics, or figure crops into another talk.

Visual sizes, the black bar, and figure placement are in [academic-typography.md](academic-typography.md). Spoken Results text is in [results-narration.md](results-narration.md). Panel coverage is in [precision-journal-club.md](precision-journal-club.md).

A named colored preset is opt-in. Do not switch to it because a reference image used navy or a colored wave. When the user says to follow a cover's form, follow the text hierarchy and placement, and keep this file's white page.

## 1. Work in this order

Run [SKILL.md](../SKILL.md) steps 1–8 to freeze the PDF, write `narration_zh`, and crop panels. This file decides which pages exist and what is printed on them. Where it disagrees with an older sentence about deck order, visible statistics, or embedded JPEG crops, follow this file.

1. Freeze the PDF: path, title, DOI, year, and whether a publication month is printed. An acceptance date is not a publication month. A supplement that is not in the file is out of scope.
2. Classify the paper. Write `narration_zh` for each in-scope claim display before any slide title.
3. Inventory main-text panels. Crop from a high-DPI page render. Do not crop from embedded preview JPEGs.
4. Plan pages only in the order in section 2. Do not insert a slide to fill a section that this file omits.
5. For each Results subsection, reuse one bar on every page of that subsection. Each page title is the conclusion of the panels on that page. Notes are only the matching clauses of `narration_zh`.
6. Render, rewrite OOXML faces as in [academic-typography.md](academic-typography.md), then read the cover, the background slide, one results figure, and the mechanism slide at full size before delivery.

## 2. Deck order

Default `full_main_figures` order:

1. Cover.
2. One background slide.
3. Results, in the paper's subsection order. Each subsection starts on its first figure.
4. At most one reconstructed evidence-route slide, only when no single figure already shows that route. It has no black bar. It may close with one sentence stating the paper's own limit. Do not split that sentence onto another slide.
5. Last slide: the author's mechanism or visual-abstract figure, when the paper has one.

Do not add these unless the user explicitly asks for them:

- a contents or agenda slide;
- a separate 研究设计 slide;
- a 总述 slide at the start of a Results subsection;
- a row of every Results label above the title;
- tabs named 研究背景, 研究设计, or 路线;
- a limitations slide and a conclusions slide as the ending.

Design facts stay in the speaker notes of the background slide or of the first figure that shows the design.

## 3. Cover

Three centered blocks, and no other text in the middle of the page:

1. Chinese title, 32 pt bold. If the PDF has no Chinese title, translate the full English title. Break only at a phrase boundary. Do not replace it with a shorter topic label.
2. English title, 18 pt, not bold. Break so the last line contains more than one word.
3. Year, then the journal name, each on its own 18 pt centered line. The year is `YYYY年`. Add `M月` only when the PDF header prints a publication month. A Received or Accepted date is not that month.

No author cards, no DOI line, no black bar, and no colored wave. The cover footer is the page number only.

## 4. Background slide

The bar text is exactly `背景`. The 24 pt title is one conclusion about the open question, with no colon. Under it, place two to four rows. Each row is a white rectangle with a 1.25 pt black stroke and a black strip on its left edge. The label is `01`, `02`, `03`, or `04`, at 20 pt bold. The sentence is 18 pt and comes from the introduction: what the disease or problem is, what is already known, and what evidence is missing. Do not put Results numbers in these rows. Center the row group between the title and the footer.

## 5. Results slides

The bar is one centered line. Its text matches this pattern and no other:

`结果` + a Chinese numeral (`一` `二` `三` `四` `五` `六` `七` `八` `九` `十`) + the fullwidth colon `：` + the heading.

Do not write `结果1` or a halfwidth colon. The heading translates that subsection heading. Keep its gene symbols, numbers, and verb. Do not add a mechanism the heading does not name, and do not drop the heading. Copy that exact string onto every slide of the subsection. The first slide of the subsection is a figure.

The 24 pt title is one line. If it wraps, shorten it until it fits. It states the outcome on that page. It contains no colon. Reject `对象：结论`, a keyword list, a question, and `作者把……画成`. The same title may repeat on the next slide of the same local claim. Do not reuse a title from another paper.

No subtitle and no caption. Printed n, P, r, intervals, and effect sizes stay in the notes.

Write `reading_zh` first, one paragraph per figure, as in [results-narration.md](results-narration.md). Then write `script_zh` for each page: first person, read aloud as written, more explicit than the figure paragraph, and limited to the panels on that page. The notes pane contains `script_zh` only.

## 6. Route and mechanism

The route slide, when used, has a 24 pt title and centered 18 pt lines. It has no bar. It may end with one sentence of the limit the paper itself states. Do not add a second slide for that sentence.

When the paper draws a mechanism or visual abstract, it is the last slide. The bar text is exactly `机制图`. There is no 24 pt title under the bar. The crop passes the mechanism test in [academic-typography.md](academic-typography.md).

## 7. Accept the deck only when all of these hold

Fail the delivery if any item fails. Check the PPTX, not the plan alone.

- Slide 1 has the Chinese title, the English title, the year, and the journal, and its first text run is not a bar.
- Slide 2 begins with exactly `背景`, then one conclusion, then numbered rows.
- No slide uses `研究设计`, `研究背景`, or `路线` as a bar, and no Results subsection opens on a text-only overview.
- Every Results bar matches the pattern in section 5, and consecutive slides of one subsection repeat that bar unchanged.
- Result page titles contain no `：`.
- The last slide begins with exactly `机制图` when the paper has a mechanism drawing, and that drawing includes its own labels.
- East-Asian face is `Heiti SC`, Latin face is `Arial`, language is `zh-CN`, and no run has `charset` or `pitchFamily`.
- The only font sizes are 32, 24, 20, 18, and 11 pt.
- A supplement absent from the supplied PDF is not stated as a result.

## 8. Review corrections that stay rejected

These were tried and then rejected. Do not restore them on a later paper:

- PingFang SC, or a `charset` / `pitchFamily` attribute on the Latin or East-Asian face;
- a directory line, a 20 pt subtitle, or a `对象：结论` title;
- a design slide as a default third page;
- a Results overview slide before the first figure of that result;
- a top row that lists 结果一 through the last result;
- a black bar that omits the Results heading;
- a sentence that explains why a panel exists;
- outer white left on a figure so the drawing sits high or to one side;
- a mechanism crop that clips the author's labels;
- a colored conference template used as the default academic page.
