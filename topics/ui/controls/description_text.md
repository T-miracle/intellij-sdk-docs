<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 控件说明文本

<link-summary>UI指南关于描述文本。</link-summary>

描述文本为一组设置或列表/树中单个项提供解释性信息。

![](01_description_text_example.png){width=715}

## 何时使用 {id="when-to-use"}

使用描述文本来：

* 展示列表或树中项的详细信息：

![](02_use_in_tree.png){width=665}

* 描述一组设置：

![](03_use_in_settings.png){width=1012}

## 如何使用 {id="how-to-use"}

### 文本 {id="text"}

遵循 [编写简短且清晰的](writing_short.md) 和 [标点符号](punctuation.md) 中的一般规则。

普通文本使用默认文本样式。
行高比默认值增加 3px。

使用 [H4 加粗](typography.md)（默认粗体）用于标题或突出重要词语：

![](04_bold_header.png){width=320}

使用编辑器字体高亮代码片段：

![](05_editor_font.png){width=283}

使用项目符号列表：

![](06_bullets.png){width=283}

将行宽限制在 70–80 个符号以内，因为过长的行不易阅读：

<format color="Red" style="bold">错误</format>

![](07_width_incorrect.png){width=878}

<format color="Green" style="bold">正确</format>

![](07_width_correct.png){width=878}

如果文本无法显示，添加滚动条：

![](08_scroll.png){width=333}

### 外观 {id="appearance"}

不要在描述文本周围添加边框。
背景使用面板颜色。

| <format color="Red" style="bold">错误</format> | <format color="Green" style="bold">正确</format> |
|-----------------------------------------------------|-----------------------------------------------------|
| ![](09_frame_incorrect.png){width="302"}            | ![](09_frame_correct.png){width="302"}              |

对于 [链接](link.md)，使用默认链接颜色：`Link.activeForeground`。
鼠标悬停时对链接进行下划线：

![](10_link.png){width=283}

### 内边距 {id="insets"}

使用内边距将文本与周围环境分隔开。

如果描述文本区域包含其他元素，请使用 12px 的水平内边距：

![](11_insets_12.png){width=586}

如果描述文本是唯一元素，请将内边距增加到最多 20px：

![](11_insets_20.png){width=571}

