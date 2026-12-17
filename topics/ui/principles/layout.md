<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 布局

<link-summary>对话框中控件布局的 UI 指南。</link-summary>

根据以下规则排列对话框中的 UI 控件，以帮助用户更快找到所需设置，并理解它们之间的关系。<br/>

独立控件：

- [带标签的输入控件](#labeled-input-controls): 字段、组合框、文本区域等。
- [复选框和单选按钮](#checkboxes-and-radio-buttons)
- [按钮和链接](#buttons-and-links)
- [列表、树形结构、表格](#lists-trees-and-tables)

[依赖控件](#dependent-controls)— 依赖于父控件的控件。<br/><br/>

使用 [垂直和水平内边距](layout.md#organize-with-insets) 将控件组织成易于阅读的组。

[//]: # (TODO: See [Dialog window]&#40;dialog_window.md&#41; for buttons and other controls at the bottom of a dialog.)

## 独立控件 {id="independent-controls"}

### 带标签的输入控件 {id="labeled-input-controls"}

带标签的输入控件包括：[输入字段](input_field.md)、[组合框](combo_box.md)、[下拉列表](drop_down.md)、[文本区域](text_area.md) 和微调框。

默认情况下，将标签长度相似的输入控件放在不同行，并将输入框左对齐。

![](1_01_input_similar_labels.png){width=391}

如果一个标签长度是另一个的两倍甚至更长，请**不要**将输入框左对齐。

![](1_02_input_different_labels_incorrect.png){width=391}

![](1_02_input_different_labels_correct.png){width=391}

如果多个相关输入控件的标签长度不超过10个字符，且输入框较短，应将其组织成两列。
**不要**使用超过两列。

![](1_03_short_inputs.png){width=391}

如果输入框较长且水平空间有限，请将标签置于输入框上方。
否则，始终将标签和输入框放在同一行。

![](1_04_input_top_label.png){width=412}

#### 与其他控件分隔开 {id="separated-by-other-controls"}

如果有两个输入控件，其标签长度相似，并且之间仅由一个控件分隔，则将它们的输入框对齐到左侧。

![](1_05_separated_by_one.png){width=452}

仅对相邻输入控件的输入框进行对齐。
如果页面上有多个输入控件，并且它们之间由两个或更多其他 UI 元素分隔，则不要对齐它们的输入框。

![](1_06_separated_by_two.png){width=452}

如果输入组之间由一组其他 UI 控件分隔，则仅对齐同一组内的输入框。

![](1_07_separated_groups.png){width=616}

#### 标签和右边界 {id="labels-and-right-borders"}

标签始终左对齐。

> 此对齐方式与 macOS 指南不一致，但目的是在所有 JetBrainsIDE 上保持所有支持平台的一致性。
>
{style="note"}

![](1_08_label_alignment.png){width=464}

将长度相似的输入框右边界对齐。
对齐时使用 [内置图标](built_in_button.md)。
请勿使用按钮。

![](1_09_built_in_button.png){width=302}

### 复选框和单选按钮 {id="checkboxes-and-radio-buttons"}

默认情况下，将独立的复选框和单选按钮组放在不同的行上。

![](2_01_checkbox_radio_column.png){width=358}

如果有 2–3 个带有短标签（1–3 个词）的复选框，将它们放在同一行。
单选按钮也遵循相同的规则。
通过这种对齐方式，控件形成一个简短的句子，相比被拆分成多行时，更易于理解其含义。

![](2_02_checkbox_radio_line.png){width=358}

当一行有输入控件，下一行有复选框或单选按钮组，且它们的标签长度相似
（一个标签不超过另一个标签多出 5 个字符），将输入框与复选框/单选按钮对齐。

如果其中一个标签明显比另一个长，请不要对齐这些 UI 元素。

![](2_03_align_group_labels.png){width=461}

如果复选框组没有标签，请将其与其它独立控件左对齐。

![](2_03_align_without_group_labels.png){width=417}

4 个或更多复选框可以排列成列：

* 标签长度不超过 30 个字符的复选框可排列为 2 列。

![](2_04_checkbox_2_columns.png){width=417}

* 标签长度不超过 15 个字符的复选框可排列为 3 列。

![](2_05_checkbox_3_columns.png){width=417}

请不要将同一组的单选按钮排列在多个列中。
将单选按钮组拆分为两列或更多列会使这些单选按钮属于同一设置的关联关系变得不明确。

![](2_06_radio_columns_incorrect.png){width=417}

### 按钮和链接 {id="buttons-and-links"}

将独立的按钮或链接与其它控件左对齐。

![](3_01_button_column.png){width=361}

![](3_01_link_column.png){width=361}

如果有 2–3 个按钮或链接，每个标签长度不超过 30 个字符，可将它们放在同一行。

![](3_02_button_line.png){width=361}

请不要将按钮或链接排列在多个列中。
这样的布局在视觉解析上需要更多时间。

![](3_03_button_columns.png){width=361}

### 列表、树形结构和表格 {id="lists-trees-and-tables"}

选择一个控件宽度，使得大多数常见值都能可见。
如有必要，使用对话框的全部宽度。

![](4_01_table_full_width.png){width=638}

如果包含该控件的对话框明显比控件本身更宽，则缩短控件的长度。

**不要**将其他独立控件放置在列表、树形结构或表格的右侧。
否则它们会看起来像依赖控件，类似主-详情布局。

![](4_02_table_fixed_width.png){width=638}

如果对话框中包含多个列表、树形结构或表格，应使它们宽度相同。

![](4_03_aligned_lists.png){width=452}

## 依赖控件 {id="dependent-controls"}

<p>根据以下规则对齐控件，以表明它们之间存在关联。</p>

如果每个控件占用不超过30个字符，将2到3个相关的UI控件放在同一行上。
这样用户只需阅读一行内容，就能更快地看出控件之间的相互依赖关系。

![](5_01_dependent_one_line.png){width=497}

<p>在其他所有情况下，将相互关联的控件放在不同的行上：</p>

主控件：**带标签的输入控件**。

* 将其他依赖的元素对齐到输入框的左侧边框。

![](5_03_dependent_on_field_checkbox.png){width=281}

![](5_03_dependent_on_field_button.png){width=281}

* 如果输入控件的标签较长或输入框非常短，应以标签为对齐基准，并添加水平内边距。

![](5_04_dependent_on_field_long_label.png){width=489}

主控件：**复选框** 或 **单选按钮**。
将依赖的控件对齐到标签的位置。

![](5_02_dependent_on_checkbox.png){width=342}

当主控件或其中一个依赖控件占据面板的整个宽度时，将所有元素左对齐。

![](5_05_whole_width_text_area.png){width=475 style=block}
*文本区域是主控件，按钮是依赖控件。*

![](5_06_whole_width_checkbox.png){width=475 style=block}
*复选选框是主控件，表格是依赖控件。*

当主控件占据面板的全部宽度，且存在一个较小的从属控件（例如下拉列表）时，请将该从属控件放置在右上角，位于主控件之上。

![](5_07_whole_width_top_right_corner.png){width=475}

[//]: # (TODO: See [Master-detail layout]&#40;masterdetail_layout.md&#41; for more information on how to lay out controls if they depend on lists or trees.)

请参阅 [内联帮助文本](inline_help_text.md#placement) 和 [提示文本](tooltip.md#question-mark-icon-for-help-tooltips) 文章，了解如何在对话框中布局帮助信息。

如果控件之间**不相互依赖**，请将所有控件左对齐。
否则，用户可能会误以为这些控件是关联的。

![](5_09_incorrect_alignment.png){width=517 style=block}
*微调框与顶部复选框之间没有依赖关系。*

## 使用内边距进行布局组织 {id="organize-with-insets"}

使用垂直内边距将一组控件划分为易于阅读的组。
对比：

<format color="Red" style="bold">错误</format>

![](6_02_group_insets_incorrect.png){width=396 style=block}
*由于控件“粘连”在一起，控件列表难以快速扫描。*

<format color="Green" style="bold">正确</format>

![](6_02_group_insets_correct.png){width=396 style=block}
*当在控件组之间添加垂直内边距时，扫描控件列表变得更加容易。*

请特别注意内边距，并确保组内元素确实具有关联性。
一个不必要的内边距可能会产生控件被分组的错误印象。
这会复杂化用户界面，可能导致混淆。

<format color="Red" style="bold">错误</format>

![](6_04_inset_incorrect.png){width=396 style=block}
*第一个复选框依赖于带有水平内边距的组合框。*。
然而，复选框看起来被分组了，因为它们彼此距离较近。

<format color="Green" style="bold">正确</format>

![](6_04_inset_correct.png){width=396 style=block}
*第一个复选框更靠近其主控件，更容易看出组合框和复选框之间的关联性。*

水平内边距在控件分组中也起重要作用。

<format color="Red" style="bold">错误</format>

![](6_05_hor_inset_incorrect.png){width=396 style=block}
*复选框和“长度”字段看起来是独立的，因为它们之间的水平内边距大于第二个复选框下方的垂直内边距。*

<format color="DarkOrange" style="bold">更好</format>

![](6_05_hor_inset_better.png){width=396 style=block}
*水平方向的内边距更小、垂直方向的内边距更大时，复选框和“长度”字段看起来更相关。*。
然而，如果“分隔符”这个词仅出现一次，界面会更清晰。*

<format color="Green" style="bold">正确</format>

![](6_05_hor_inset_correct.png){width=396 style=block}
*正确的分组且无重复项有助于更快理解界面。*

请参阅 [控件组](groups_of_controls.md) 了解如何组织一组较大的控件。
