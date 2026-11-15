# Arial、整段文本框与原生静态图

新建静态 Illustrator 图优先使用 `prepare_native_scene.py`。它直接创建原生框、曲线、箭头和 **AREA 文本**，不经过 Image Trace，不将文字转曲。一个节点的标题、数字、说明及换行属于一个 TextFrame；不要把每行、每词或每字分成对象。不同坐标轴刻度、独立原子标注仍各自独立。

## 约定

- 默认标准 Arial，常规 `ArialMT`，粗体 `Arial-BoldMT`，斜体 `Arial-ItalicMT`，粗斜体 `Arial-BoldItalicMT`。Arial Narrow 不是标准 Arial。缺少字体时报错，不静默替换、不伪粗体、不压扁字形。用户指定其他字体时可通过 `fonts` 显式覆盖。
- 沿用参考图的字重层级；同一框可标题粗体、正文常规。历史入口的“全部粗体”不覆盖本约定和当前用户指令。
- H₂O₂、O₂、CHRM2± 等简单上下标使用同一文本框的字符字号和 baseline shift，正文存储普通字符。`runs` 的索引为左闭右开，换行也计一个字符。当前脚本拒绝非 BMP 字符，避免 Python 与 JSX 的字符偏移不一致。
- 分式、矩阵等超出原生字符排版能力的复杂公式可另走 TeX 链路，但须说明它是轮廓对象并保留源码；不能宣称其中所有内容均为活文字。用户要求全部可直接改字时，不能未经说明回退为 TeX 轮廓。
- 照原图逐字登记数值和单位；两张图的不同分组、模态明细分别保留。合计核对用于发现问题，不据此静默修正用户数据。
- `bounds` 表示文字的可用区域，预留边距。工具拒绝溢出和非预期自动换行，不自动缩字或拆框掩盖问题。根据原版面调整清单并在新输出目录重建；文字字号或框尺寸变化应在交付说明中记录。

## 清单与执行

坐标原点为左上，1 个原图像素对应 1 pt。`elements` 按从后到前顺序创建，文字在独立的上层。该入口是新建静态图，不能用于直接覆盖用户已有文档。

```json
{
  "width": 600, "height": 240,
  "preview_scale": 200,
  "elements": [
    {"name":"Node", "type":"roundrect", "bounds":[20,20,310,180], "radius":8,
     "fill":[232,242,250], "stroke":[170,190,210], "stroke_width":1.2},
    {"name":"Arrow", "type":"path", "points":[[[310,100]],[[380,100]]],
     "stroke":[95,110,120], "stroke_width":1.5, "arrow":[8,7]}
  ],
  "labels": [
    {"name":"Node paragraph", "text":"Included\nPatients: 42\nImages: 84",
     "bounds":[32,32,298,168], "size":22, "leading":28,
     "bold_lines":[0], "align":"center", "valign":"center"},
    {"name":"Oxygen", "text":"O2", "bounds":[390,65,460,120], "size":28,
     "runs":[{"start":1,"end":2,"size":19.6,"baseline_shift":-6}]}
  ]
}
```

- `elements.type`: `rect`, `roundrect`, `ellipse`, `path`。路径点是 `[[x,y]]` 或 `[[x,y],[leftHandleX,leftHandleY],[rightHandleX,rightHandleY]]`，支持 `closed`、RGB `fill/stroke`、`stroke_width`、`dashes`；箭头是独立头部与描边曲线的分组。
- `labels`: `name/text/bounds` 必填；`size/leading/color/align/valign/bold/italic/bold_lines/runs` 控制同一框中的格式。`runs` 可覆写 `style`（regular/bold/italic/bold_italic）、`size`、`baseline_shift`，不能相互重叠。
- 此入口目前仅覆盖清单声明的原生几何和区域文字，不自动导入 SVG 插画、蒙版、渐变或用户任意 AI。需要这些对象时扩展并现场验证对应对象模型；不能退回贴图。

```bash
python scripts/prepare_native_scene.py /absolute/scene.json \
  --job-dir /absolute/new-job --output-dir /absolute/new-output
python scripts/run-illustrator-mac.py --job-dir /absolute/new-job --stage compose
python scripts/run-illustrator-mac.py --job-dir /absolute/new-job --stage verify
```

`compose` 不覆盖已存在的 AI；失败时关闭本次创建的未保存文档。`verify` 重新打开确定路径，拒绝同路径未保存修改；检查全文、行数、可见文字、AREA 类型、每个字符的字体/字号/上下标、无非等比缩放、墨迹不越界及零位图。几何按 1e-4 pt 容差比较，避免存储时浮点尾数变化误报。

## 视觉验收与交付

检查整图和由 Illustrator 直接高倍率导出的局部：文字是否截断或碰边、标题正文是否同框、上下标能否编辑、曲线是否平滑、连接是否对应原图。将 `preview.png` 与 `preview-reopened.png` 做像素比较，并人工对照原图；保存一致不代表内容转录或原图保真已通过。

主文件为 PDF-compatible `figure.ai`，另含预览和 `verification.json`。SVG 可选；不要承诺 SVG 或 PDF 再导入会保留 Illustrator AREA 文本框。用户要单张包就只放该图；多图可分别提供子目录和一个 ZIP。不得将含私有参考图/研究数据的任务目录随 skill 源码发布。

旧 `prepare_job.py` / `native.jsx` / 实时 codec 仍是点文字和轮廓公式的兼容链路，**不等于区域文字能力已经迁移到实时播放**。新静态成品走本入口。用户要求 AREA 文字实时播放时，先适配并实测 codec，不得转换回点文字冒充支持；未实测的平台/模式如实注明。
