<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 布局

<link-summary>关于对话框中控件布局的UI指南</link-summary>

根据如下提及的规则来管理对话框中的控件布局，以便使用者能快速定位必要的设置项，并理解相互之间的关系。<br/>

独立控件：

- [带标签的输入控件](#labeled-input-controls)：框，组合框，文本域等
- [单选、复选按钮](#checkboxes-and-radio-buttons)
- [按钮和链接](#buttons-and-links)
- [列表，树，表格](#lists-trees-and-tables)

[从属控件](#dependent-controls) — 依赖于父容器的控件<br/><br/>

请配合[垂直、水平间距](#organize-with-insets)将控件放入易辨别的分类中。

[//]: # (TODO: See [Dialog window]&#40;dialog_window.md&#41; for buttons and other controls at the bottom of a dialog.)

## 独立控件

### 带标签的输入控件 {id="labeled-input-controls"}

带标签的输入控件包括：[输入框](input_field.md)，[组合框](combo_box.md)，[下拉列表](drop_down.md)，[文本域](text_area.md)以及微调按钮。

一般情况下，请将带标签的输入控件放在不同的行上，标签内容长度应差不多一样长，并且控件输入框左端对齐。

![](1_01_input_similar_labels.png){width=391}

如果一个标签是其它标签的两倍长或者更长，请**不要**将输入框对齐到左端。

![](1_02_input_different_labels_incorrect.png){width=391}

![](1_02_input_different_labels_correct.png){width=391}

如果几个相关的输入控件都只拥有最多10个字符，且输入框都比较短，请将他们组织成两列。请**不要**超过两列。

![](1_03_short_inputs.png){width=391}

如果输入框很长，但水平空间有限，请将其标签置于上方。反之，请始终把标签和输入框置于同一行。

![](1_04_input_top_label.png){width=412}

#### 被其它控件隔开

如果两个输入控件的标签差不多长，又被另一个控件分隔开，请将它们的输入框左端对齐。

![](1_05_separated_by_one.png){width=452}

仅需要对其相邻的控件。如果同一页上的几个控件被两个或更多其它UI元素隔开，请**不要**对齐它们。

![](1_06_separated_by_two.png){width=452}

如果几组输入控件被其它控件组隔开，仅需要对齐同一组中的控件。

![](1_07_separated_groups.png){width=616}

#### 标签和右边界

请始终将标签左对齐

> 这条对齐规则与MacOS指南并不一致，但其目的在于维持所有JetBrains IDE在受支持的平台上的一致性。
>
{style="note"}

![](1_08_label_alignment.png){width=464}

请将长度相当的输入框右端对齐。为了整齐，请使用[内联图标](built_in_button.md)。请**不要**使用按钮。

![](1_09_built_in_button.png){width=302}

### 单选、复选按钮 {id="checkboxes-and-radio-buttons"}

一般情况下，请将相互独立的单选、复选按钮放置在不同的行上。

![](2_01_checkbox_radio_column.png){width=358}

如果一组复选框只有2-3个选项，每个选项的标签只有1-3个词，请将他们置于同一行；单选按钮同理。
在这种布局下，控件形成一个短句，会比它们分散在不同行时更易读。

![](2_02_checkbox_radio_line.png){width=358}

当一行有一个输入控件，下一行有一组复选或单选按钮，并且它们的标签长度相当（一个标签的长度不超过5个字符），请将输入框与复选/单选按钮对齐。

如果一个标签比另一个长很多，请**不要**对齐这些元素。

![](2_03_align_group_labels.png){width=461}

如果一组复选框没有标签，请将其与另一个无关的控件左对齐。

![](2_03_align_without_group_labels.png){width=417}

4个或者更多的复选框可以排成列：

* 将总标签词数少于30的复选框组排成两列。

![](2_04_checkbox_2_columns.png){width=417}

* 将总标签词数少于15的复选框组排成三列。

![](2_05_checkbox_3_columns.png){width=417}

请**不要**同一组的单选按钮排列成几列。将一组单选按钮拆分为两列或多列后，会让人分不清这些按钮是否属于同一设置。

![](2_06_radio_columns_incorrect.png){width=417}

### 按钮和链接 {id="buttons-and-links"}

将独立的按钮和链接与其它控件向左对齐。

![](3_01_button_column.png){width=361}

![](3_01_link_column.png){width=361}

如果有2-3个按钮或链接，每个按钮和链接的标签不超过30个字符，请将它们放在一行中。

![](3_02_button_line.png){width=361}

请**不要**将按钮和链接放在多个列中，这样的布局需要更多的时间来直观地理解。

![](3_03_button_columns.png){width=361}

### 列表，树，表格 {id="lists-trees-and-tables"}

调整控件宽度，使得大多数常用值都可见。如有必要，请利用整个对话框的宽度。

![](4_01_table_full_width.png){width=638}

如果包含控件的对话框明显比控件本身宽，请缩短控件的长度。

请**不要**将其它独立控件放在列表、树或表的右侧，这样会看起来像master-detail布局中的从属控件。

![](4_02_table_fixed_width.png){width=638}

如果对话框中有多个列表、树或表格，请使它们一样宽。

![](4_03_aligned_lists.png){width=452}

## 从属控件 {id="dependent-controls"}

<p>根据以下规则对齐控件，以表示它们是相关的。</p>

如果每个控件最多占用30个字符，则请将2-3个相关的UI控件放在同一行上。这样，用户只用看一行就能很快意识到它们是相关的。

![](5_01_dependent_one_line.png){width=497}

<p>其它情况下，请将相关的控件放在不同的行上：</p>

主控件：**带标签的输入控件**

* 请将其他非独立元素对齐到输入框的左边。

![](5_03_dependent_on_field_checkbox.png){width=281}

![](5_03_dependent_on_field_button.png){width=281}

* 如果输入框的标签很长或输入框很短，请按标签对齐并插入水平间距。

![](5_04_dependent_on_field_long_label.png){width=489}

主控件：**复选按钮**或**单选按钮**。从属控件请按标签对齐。

![](5_02_dependent_on_checkbox.png){width=342}

当主控件或一个从属控件占据面板的整个宽度时，请将所有元素左对齐。

![](5_05_whole_width_text_area.png){width=475 style=block}
*文本域是主控件，按钮是从属控件*

![](5_06_whole_width_checkbox.png){width=475 style=block}
*复选框是主控件，表格是从属控件*

当主控件占据面板的整个宽度，且有一个小的从属控件（例如下拉列表）时，请将此从属控件放在主控件的右上角。

![](5_07_whole_width_top_right_corner.png){width=475}

[//]: # (TODO: See [Master-detail layout]&#40;masterdetail_layout.md&#41; for more information on how to lay out controls if they depend on lists or trees.)

关于如何在对话框中排列帮助信息，请参阅[](inline_help_text.md#placement)和[](tooltip.md#question-mark-icon-for-help-tooltips)。

如果控件彼此**不**依赖，请将它们左对齐。否则，用户可能会认为控件之间有联系。

![](5_09_incorrect_alignment.png){width=517 style=block}
*微调按钮不依赖于顶部的复选框*

## 使用间距 {id="organize-with-insets"}

使用垂直间距将控件列表分为易读的组。对比：

<format color="Red" style="bold">错误</format>

![](6_02_group_insets_incorrect.png){width=396 style=block}
*控件很难快速辨认，因为控件都“粘”在一起*

<format color="Green" style="bold">正确</format>

![](6_02_group_insets_correct.png){width=396 style=block}
*在控件组之间添加垂直间距时，辨认控件会更加容易*

处理间距时要留意，并确保分组中的元素确实是相关的。不必要的间距可能造成控件已分组的错觉。这会使界面复杂化，也可能导致混淆。

<format color="Red" style="bold">错误</format>

![](6_04_inset_incorrect.png){width=396 style=block}
*第一个复选框从属于与水平间距一起显示的组合框。然而，两个复选框似乎是同一组，因为它们更接近。*

<format color="Green" style="bold">正确</format>

![](6_04_inset_correct.png){width=396 style=block}
*第一个复选框更靠近其主控件，这样更容易看出组合框和复选框是相关的。*

水平间距对于控件分组也很重要。

<format color="Red" style="bold">错误</format>

![](6_05_hor_inset_incorrect.png){width=396 style=block}
*复选框和“Length”字段看起来是无关的，因为它们之间的水平间距大于第二个复选框下方的垂直间距。*

<format color="DarkOrange" style="bold">好一些</format>

![](6_05_hor_inset_better.png){width=396 style=block}
*使用较小的水平间距和较大的垂直间距，复选框和“Length”字段看起来就相关了。如果重复的单词“Separator”只出现一次就更好了。*

<format color="Green" style="bold">正确</format>

![](6_05_hor_inset_correct.png){width=396 style=block}
*正确的分组和不重复有助于更快地理解界面。*

关于如何组织更大的控件组，请参考[](groups_of_controls.md)。
