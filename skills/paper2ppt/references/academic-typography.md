# Academic slide chrome

This file is the default chrome for `academic_plain`. Read [journal-club-report.md](journal-club-report.md) for the slide order of a literature report.

A colored preset is used only when the user names it. It keeps 黑体 and Arial, and it follows its own color file. It does not import the black bar, the 32 pt cover, or the 11 pt footer from this file.

The only other exception is a user sentence that explicitly replaces one rule below.

## 1. Typefaces

Chinese characters use 黑体. English words, numbers, units, and gene symbols written in Latin letters use Arial. Do not assign one face to a whole text run when the run mixes both scripts.

Do not use 宋体, 微软雅黑, 楷体, PingFang SC, Calibri, Times, or a serif display face.

In OOXML and pptxgenjs:

- `latin` and `cs`: `Arial`
- `ea`: `黑体`
- On macOS, the installed 黑体 face is `Heiti SC`. Use `Heiti SC` for `ea` only. Do not substitute PingFang SC. PowerPoint on Mac renders PingFang SC from pptxgenjs charset attributes as mojibake.
- Do not write `pitchFamily` or `charset` on these faces.
- Set the run language to `zh-CN`.

After pptxgenjs writes the file, rewrite every `a:latin`, `a:ea`, and `a:cs` element to those faces and strip `charset` and `pitchFamily`. Replace `lang="en-US"` with `lang="zh-CN"`.

## 2. Sizes

| Role | Size | Use |
| --- | --- | --- |
| Cover Chinese title | 32 pt bold | The article's Chinese title only. Two lines are allowed. |
| Page title | 24 pt bold | The one conclusion under a bar, and any title on a slide that has no bar. |
| Black bar | 20 pt bold, white | `背景`, `结果N：…`, or `机制图`. A full-width bar at the top of the slide. Text centered. |
| Body | 18 pt | English cover title, background rows, route text. |
| Footer | 11 pt `#8A8A8A` | Citation at the lower left of content slides. Page number at the lower right. The cover has the page number only. |

Do not add a 20 pt subtitle. Do not use another size. Bold is allowed. Shorten a sentence before shrinking it.

## 3. White page, black type

Canvas is `#FFFFFF`. Titles, body, and rules are `#000000`. The results bar is `#000000` with white type. The footer is `#8A8A8A`.

Do not add a template, background image, gradient, texture, colored sidebar, or tinted card. A reference cover that uses a colored wave is a placement reference only. Leave figure pixels in their source colors.

`branding` stays `none` unless the user supplies a logo and asks for it.

## 4. What each slide carries

There is no directory line and no subtitle.

- Cover: 32 pt Chinese title, 18 pt English title, year and journal at the bottom. No bar.
- Background: bar `背景`, then a 24 pt conclusion, then ruled 18 pt rows.
- Each Results figure: bar `结果N：` plus that subsection's heading, then a 24 pt conclusion, then the figure.
- Mechanism figure: bar `机制图`, then the complete drawing. No second title.
- A reconstructed route, if kept: 24 pt title and centered 18 pt lines. No bar.

The page title is one short factual conclusion. Reject `对象：结论`, a keyword list, a question used as the only title, and `作者把…画成`.

## 5. Figure placement

Render the source page at 150 DPI or higher and crop the accepted panel box from that render.

Trim only the outer margin. A pixel is margin when every channel is at least 248. After the content box is found, add 16 px of padding and stop at the image edge. If the content box is already within 2 px of every edge, do not trim. Do not remove white that sits inside a plot, a gel, or a schematic.

Center the trimmed raster in the rectangle that starts 0.12 in under the page title, ends 0.20 in above the footer, and has equal left and right margins. Use contain. Do not align the image to the top of that rectangle. A short wide figure stays in the vertical center of the rectangle.

A mechanism crop passes only when every word drawn on that schematic is fully inside the image and no neighboring axis, blot, or panel letter remains.

## 6. What still belongs to a named preset

A named colored preset may change color and figure placement. It may not change the typefaces in section 1. It does not replace this file while `academic_plain` is selected.
