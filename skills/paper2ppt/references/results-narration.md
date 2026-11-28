# Results narration

Write this before evidence-slide titles, visible copy, or speaker notes. It is the display-level source text. Slide scripts are cuts of it, not a second explanation.

Use it for every paper type the deck classifies: `discovery`, `methods`, `resource`, `clinical`, `materials`, and `review`. The sentence spine stays the same. The facts inside it follow that paper's own evidence. Do not rewrite a methods, clinical, materials, resource, or review paper as a biological mechanism study.

## 1. Choose the narration unit

Narrate each main-text display that carries a claim:

- a Figure, whether or not its section is titled Results;
- a Table, Scheme, or equation display when that is the claim and there is no corresponding Figure.

The section may be called Results, Experiments, Evaluation, Applications, Findings, or a review theme. Do not skip a display because the heading is different. In `selective` mode, narrate only the displays the deck actually presents.

## 2. Mark panels from the claim, not from the letter

Read that display's section, caption, and the claim it supports in `argument_map.json`. Then mark `setup_panels` and `key_panels`. A low letter is not automatically setup, and a late letter is not automatically the result. Unlettered displays still get this split: the part that only names the material is setup; the part that carries the claim is key.

`setup_panels` only identify the material. Name them once in the opening clause. Examples, depending on the paper: workflow or architecture diagram, CONSORT or cohort flow, synthesis route, device schematic, notation, search flow, QC, atlas, or model timeline.

`key_panels` are the comparisons, measurements, benchmarks, effects, validations, or evidence maps that the section actually concludes from. A negative or null result is key when the paper uses it to drop a candidate or limit a claim. Only key panels receive a result sentence.

A panel's job is the fact it reports. Do not write why the authors included it, why the audience needs it, or why a later experiment follows.

## 3. Write one continuous narration

Store it on the display record in `figure_claims.json` as `narration_zh`, with `setup_panels` and `key_panels`.

One display is one connected Chinese paragraph, spoken in order. Do not write a glossary (`图 1A 是……，图 1B 是……`) and do not write a lecture on the slide's purpose.

Spine:

1. `首先作者` — the material this display starts from: cohort, model, dataset, system, device, synthesis, trial population, resource, or review scope, plus n or the equivalent count when the paper prints it. Name setup panels here in one clause.
2. `然后` — the operation actually performed: assay, analysis, benchmark, endpoint analysis, fabrication measurement, validation, or literature comparison. Name the groups, baselines, or axes. Do not explain the motive.
3. `发现` — key panels only. For each, state the comparison or measurement and the printed fact that carries it. Keep a negative result when it decides the claim.
4. Closing sentence — what this display shows, at the strength of the source.

The carrying fact is whatever the paper prints. Do not demand a P value, correlation, or sample size the display does not contain.

| Paper type | Fact to put in `发现` |
| --- | --- |
| `discovery` | group, direction, and the printed n, effect, interval, or test result |
| `methods` | task, data split, baseline, metric, and the ablation or case result that changes the claim |
| `resource` | what was built, coverage or size, accession if printed, and the validation metric |
| `clinical` | population, endpoint, effect, interval, and the safety or bias count the figure shows |
| `materials` | condition, measured performance, comparator, and the stability or failure result when shown |
| `review` | scope count, where the cited evidence agrees, and the named conflict; do not narrate the cited experiments as if these authors performed them |

Density is a short paragraph, not a caption and not a panel-by-panel tour. Setup stays in the opening clause. Key panels carry the source fact. Drop axes, color keys, and cells that do not decide the claim.

Shape:

```text
首先作者用[材料，以及论文给出的数量]建立这一比较，示意图只交代对象（图 1A–C）。然后做[论文实际做的操作]，比较对象是[组别、基线或条件]（图 1D–H）。发现[关键结果：方向和论文印出的数字]（图 1I）。另一套[独立材料或验证]方向相同（图 1J）。这一图把[读出]和[对照结果]放在一起。
```

Match this density in the paper's own measures. `内皮评分高于对照（P=0.0001）` is the right weight for a statistical biology panel. `在 ImageNet 上 Top-1 为 81.2%，比基线高 1.4 个点` is the same weight for a benchmark panel. A line that only says "性能更好" or "内皮应力升高" is too short. A sentence that explains "所以后面只看这个模块" states a motive instead of the next fact.

## 4. Facts stay at source strength

Every number, direction, dataset, population, and proper name in `narration_zh` must appear in the paper or its caption. Do not add a mechanism, clinical recommendation, adoption advice, or the reason the experiment was run.

Choose the closing verb from the display:

- `显示` or `放在一起` for association, description, benchmark, and resource validation;
- `证明` only when that display is an intervention, derivation, or other decisive test the paper's design supports;
- for a review, state the agreement or the conflict. Do not close with a new mechanism.

Record the evidence limit in `presenter_boundary`. Do not append a teaching sentence such as `该结果仍属于相关性证据`, and do not put `解释边界` on the slide.

## 5. Two texts, in this order

Write both. Do not put the first text into the notes pane.

### 文献解读 `reading_zh`

One paragraph per claim display, before any slide script. This is the extra reading of that display, not the words the speaker will say on a single page.

Write it as what the authors did and what the key comparison found. Use `首先作者` for the material and the operation, then the key-panel facts with the printed numbers, then one closing sentence at the strength of the source. Setup panels are named once inside that paragraph. Do not add a sentence whose only job is to explain why a panel exists.

Keep this paragraph with the display in `figure_claims.json`. It may be longer than one slide. It is not copied onto every slide.

### 演讲稿 `script_zh`

This is the only text in the PowerPoint notes pane. The speaker reads it aloud in the first person at a lab meeting. Text inside parentheses is optional and may be skipped.

- Open as the speaker: `我讲这一页的图 1D 和图 1E。` The experiments stay the authors' experiments. Do not say `我收集了样本` for work the speaker did not do.
- Say only the panels on that page. If one display is split, do not paste `reading_zh` onto each page.
- Be more explicit than the matching sentences in `reading_zh` about the groups, the readout, and the direction. Do not read P values, r, intervals, I², or effect-size numbers aloud. Say `显著` or `没有显著差别`. Those numbers stay in `reading_zh`.
- When a step has a named method, put the name and a short gloss in parentheses after the plain sentence, for example `按用力肺活量区分表型（Scissor：将单核数据与批量转录组整合后做表型回归）`. The sentence must still read clearly if the parentheses are skipped. Do not replace the step with a colloquial verb such as 接到 or 收进, and do not make the method the only clause.
- Do not add a motive, a reading guide, or a new limit that `reading_zh` does not already contain. Do not say `这一页的作用是`, `还没有比较结果`, or `所以听众要记住`.
- Cover, background, and the closing route are also first-person scripts. They say what is on that page. They are not a second copy of a Results paragraph.
- Do not append `过渡` or `[Sources]` to the notes pane. Keep `transition` and `sources` in the JSON only.

The assertion title remains one short conclusion for the panels on that page. The slide face still shows the bar, that title, and the figure. The numbers are spoken, not printed under the figure.

## 6. Reject these drafts

- A panel glossary with no carrying fact.
- Setup panels each given their own "作用" sentence.
- Motive or audience-purpose sentences: `作者做这一步是为了……`, `这个 panel 用来帮助听众理解……`.
- A biology statistic forced onto a methods, materials, resource, or review display, or a benchmark score invented for a biology display.
- A review paragraph that speaks as if the presenting authors ran the studies they cite.
- A closing sentence stronger than the displayed design.
- The same full paragraph copied onto adjacent slides.
