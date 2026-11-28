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

Three centered blocks on a white page, and nothing else in the middle:

1. Largest line: the article's Chinese title. If the PDF has no Chinese title, translate the English title and do not shorten it into a slogan.
2. Smaller line: the English title, unbroken as a slogan and not set in the title size.
3. Bottom: the publication year, plus the month only when the PDF prints a publication month, then the journal name.

No author cards, no DOI line, no black bar, and no colored footer wave. A page number may sit in the corner.

## 4. Background slide

The black bar reads `背景`. Under it, one short conclusion sentence is the page title. The body is a few factual sentences from the introduction, each in its own ruled row with a short label such as `01`. Do not leave the sentences floating in an empty page, and do not add a second subtitle.

## 5. Results slides

The black bar is one centered line:

`结果一：` plus a faithful academic Chinese rendering of that subsection's own heading.

Number with 结果一 through 结果六, or as many subsections as the paper has. Do not print the other subsections on the same bar. Do not replace the heading with a colloquial summary, and do not drop the heading and leave only `结果一`.

Under the bar, the page title is one short factual conclusion about the panels on that page. State the result in one sentence. Do not write `对象：结论`, a keyword list, a question, or `作者把……画成`. The same local conclusion may repeat when one claim continues onto the next slide. Do not reuse another paper's title sentence.

No subtitle. No caption under the figure. Printed statistics stay in the speaker notes.

The notes for that slide are only the clauses of `narration_zh` that match the panels on the page.

## 6. Last mechanism slide

When the paper draws a mechanism or visual abstract, the last slide's black bar is the word `机制图`. The crop includes every label on that drawing. Do not use the long conclusion as the bar, and do not leave a neighboring panel inside the crop.

## 7. Review corrections that stay rejected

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
