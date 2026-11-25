# Academic slide chrome

Apply this to every paper type and every preset. A colored preset, a reference deck, or a dense Figure does not change the typeface, the three sizes, the white page, or the three text roles. The only exception is a user sentence that explicitly replaces one of these rules.

## 1. Typefaces

Chinese characters use 黑体. English words, numbers, units, and gene symbols written in Latin letters use Arial. Do not assign one face to a whole text run when the run mixes both scripts.

Do not use 宋体, 微软雅黑, 楷体, PingFang SC, Calibri, Times, or a serif display face.

In OOXML and pptxgenjs:

- `latin` and `cs`: `Arial`
- `ea`: `黑体`
- On macOS, the installed 黑体 face is `Heiti SC`. Use `Heiti SC` for `ea` only. Do not substitute PingFang SC. PowerPoint on Mac renders PingFang SC from pptxgenjs charset attributes as mojibake.
- Do not write `pitchFamily` or `charset` on these faces.
- Set the run language to `zh-CN`.

## 2. Three sizes for the whole deck

The deck uses only these sizes. Do not pick another size inside or outside this set. Titles stay in the 20–28 pt band by using the two locked title sizes; nothing is larger than 24 pt.

| Role | Size | Use |
| --- | --- | --- |
| 大标题 | 24 pt | The one-line title on every slide, including the cover |
| 小标题 | 20 pt | The one-line subtitle on every slide |
| 正文 | 18 pt | Directory, body, figure notes, takeaway, footer, page number, and source line |

Bold is allowed. A second size is not. Shorten the sentence before shrinking the type. Do not enlarge a cover, a section number, or a divider above 24 pt.

## 3. White page, black type

Canvas is `#FFFFFF`. Text, directory, title, subtitle, and rules are `#000000`.

Do not add a template, background image, gradient, texture, colored sidebar, tinted card, or decorative header bar. Academic slides are a white page with black type and the paper's own figures. Leave figure pixels in their source colors. Do not recolor a plot to match a theme.

`branding` stays `none` unless the user supplies a logo and asks for it. A logo does not add a background.

## 4. Every slide has a directory, a title, and a subtitle

This includes the cover, section transitions, evidence slides, and the closing slide. A single contents slide does not replace the directory on later slides.

Place them in this order, all left-aligned on the white page:

1. Directory, 18 pt. One line listing the talk's sections in argument order. Set the current section in bold. Keep the other sections in regular type. No color chip, pill, or underline bar.
2. Title, 24 pt. One sentence that summarizes this page.
3. Subtitle, 20 pt. One sentence that says where this page sits in the argument: the Figure, comparison, method step, or subsection. The audience should be able to follow the talk from the subtitle alone.

Then the evidence or body at 18 pt.

The title is the page summary. The subtitle is the local step. Do not repeat the title in the subtitle, and do not use either line for a slogan.

## 5. What still belongs to the preset

A preset may change Figure placement and how many panels share a slide. It may not change the typefaces, the three sizes, the white canvas, the black type, or the directory–title–subtitle stack. If the user explicitly asks for `nature_green_journal_club` or another colored preset, keep that preset's layout rules and still apply this file to type and chrome.
