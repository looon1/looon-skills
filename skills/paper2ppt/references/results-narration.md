# Results figure narration

Write this before Results slide titles, visible copy, or speaker notes. It is the figure-level source text. Slide scripts are cuts of it, not a second explanation.

Use it for every main-text Results Figure in `full_main_figures` and `all_figures`. In `selective` mode, use it for each Results Figure that the deck actually presents.

## 1. Understand the Figure before marking panels

Read that Figure's Results subsection, caption, and the claim it supports in `argument_map.json`. Mark panels only after that reading. Do not treat a low letter as setup or a late letter as the result.

- `setup_panels`: schematic, cohort cartoon, atlas or UMAP, marker dot plot, QC, model timeline, or other panel that only names the material. Mention them once inside the procedure sentence.
- `key_panels`: comparisons that carry the Figure's claim, including a negative result the paper uses to drop a candidate. These are the only panels that receive a result sentence.

A panel's job is the fact it reports. Do not write why the authors included it, why the audience needs it, or why a later experiment follows. The reader infers that from the sequence of facts.

## 2. Write one continuous narration per Figure

Store it on the Figure record in `figure_claims.json` as `narration_zh`, with `setup_panels` and `key_panels`.

One Figure is one connected Chinese paragraph, spoken in order. Do not write a glossary (`图 1A 是……，图 1B 是……`) and do not write a lecture on the slide's purpose.

Spine:

1. `首先作者` — material: cohort, model, species, time point, and n when the paper gives them. Name setup panels here in one clause.
2. `然后` — the analysis or comparison actually performed. Name the assay and the groups. Do not explain the motive.
3. `发现` — key panels only. For each, state the comparison, the direction, and the statistic that carries it: n, P, r, SMD, or the interval printed in the paper. Keep a negative or null result when it decides the claim.
4. Closing sentence — what this Figure shows, at the strength of the source. Use `显示` or `放在一起` when the paper shows association. Use `证明` only when the displayed experiment supports that verb.

Density is a short paragraph, not a caption and not a panel-by-panel tour. Setup panels stay inside the opening clause. Key panels carry the comparison and the source number. Drop axes, color keys, and non-significant cells that do not decide the claim.

Calibrated shape:

```text
首先作者用[队列或模型，n]建立比较，示意图和分群只交代对象（图 1A–C）。然后在[已定义的细胞]中计算[读出]（图 1D–H）。发现[疾病组]的[读出]高于对照（图 1I，P=0.0001），并与[表型]正相关（图 1J，r=0.73，P=0.025）。另一套[独立材料]方向相同（图 1M，P=0.0001）。这些结果把升高的[读出]和[表型]放在一起。
```

Match this density. A line that only says "内皮机械应力升高" is too short. A sentence that explains "所以后面只盯内皮" is the wrong kind of addition: it states a motive instead of the next fact.

## 3. Facts stay at source strength

Every cohort, direction, n, and statistic in `narration_zh` must appear in the paper or its caption. Do not add a mechanism, clinical recommendation, or cause the experiment was run.

Record the evidence limit in `presenter_boundary`. Do not append a teaching sentence such as `该结果仍属于相关性证据` to the narration, and do not put `解释边界` on the slide. The closing sentence itself must not be stronger than the displayed result.

## 4. Derive the deck from the narration

- The assertion title of an evidence slide is the result on that slide, not the opening `首先作者` clause.
- Visible Chinese on the slide stays inside the layout budget. When the paragraph is too long for the slide, keep the key-panel facts in the visible copy and the full paragraph in the notes.
- When one Figure occupies one slide, `script_zh` is `narration_zh`.
- When one Figure is split, each slide's `script_zh` keeps only the clauses for `covered_panels`. Keep the same factual register. Do not paste the whole Figure paragraph onto every slide, and do not rewrite the cut as a reading guide (`先看坐标轴……`).
- Still end every notes block with `[Sources]`.
- Background, design, route, and closing slides are not Figure narrations. They keep the ordinary speaker-note contract in [paper-interpretation.md](paper-interpretation.md).

## 5. Reject these drafts

- Panel glossary with no comparison and no statistic.
- Setup panels each given their own "作用" sentence.
- Motive or audience-purpose sentences: `作者做这一步是为了……`, `这个 panel 用来帮助听众理解……`.
- A closing sentence that upgrades association to mechanism or causation.
- The same full Figure paragraph copied onto adjacent slides.
