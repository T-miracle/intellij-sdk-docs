<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 表格

<link-summary>使用表格的用户界面指南。</link-summary>

<tldr>

**实现**：[`JBTable`](%gh-ic%/platform/platform-api/src/com/intellij/ui/table/JBTable.java)

</tldr>

![](table_table.png){width=448}

## 何时使用 {id="when-to-use"}

使用表格，以便用户可以查看、输入或编辑一组统一的数据或选项。
例如：

* <ui-path>Git | Show Git Log</ui-path>
* <ui-path>Settings | Appearance & Behavior | Path Variables</ui-path>
* <ui-path>Settings | Appearance & Behavior | File Colors</ui-path>

使用表格：

* 用于比较一组数据，例如在 <control>File Colors</control> 表格中，可以方便地比较文件颜色，并确保它们具有可区分性：

* ![](fileColors.png){width=350}

* 用于通过数据集中的所有参数进行搜索，例如在 <control>File History</control> 表格中，可以快速通过日期、作者或提交信息对表格进行过滤。

![](table_history.png){width=488}

请勿使用表格：

* 用于层级结构时。
  请改用树形视图。

* 当每项选项超过 4 个时。
  请改用主-详情布局。

* 当至少一个选项需要多行控件时，例如 <ui-path>Settings | Editor | Copyright | Copyright Profiles</ui-path> 中的文本区域。
  请改用主-详情布局：

  ![](master-detail.png){width=709}

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

表格的标签是可选的。

如果表格内容无法从对话框标题或表格表头明显看出，则应添加标签。
例如，在允许用户为作用域配置导入和补全过滤器的表格中：

![](table_label.png){width=448}

如果标签内容与对话框标题或表格表头重复，则请避免添加标签。
例如，<ui-path>JavaScript | Libraries</ui-path> 表格无需标签，因为设置页面标题和表格上下文已明确说明表格内容：

![](label-header.png){width=424}

如果上方的控件可能被误认为是表格标题，则添加一个标签：

![](bytecode-version.png){width=350}

不要添加标签来解释表格的行为。
使用上下文帮助代替：

<format color="Red" style="bold">错误</format>

![](label-help-header.png){width=448}

<format color="Green" style="bold">正确</format>

![](label-help.png){width=448}

遵循 [输入字段](input_field.md) 中的规则：

* 标签应简短且具有描述性。
* 标签必须是名词短语，并以冒号结尾。
* 使用句子式大写格式。
* 如果表格被禁用，则禁用标签。
* 使标签文本可选择。

标签始终应放置在表格上方。

不要使用分组分隔符代替表格标签。
这里水平线是多余的：

<format color="Red" style="bold">错误</format>

![](label-group-incorrect.png){width=448}

<format color="Green" style="bold">正确</format>

![](table_label.png){width=448}

### 标题 {id="header"}

表格标题是表格顶部的一行，用于识别下方各列的列项。
遵循以下规则：

如果表格数据不明确或含糊，应为表格添加标题。
例如，在环境变量表中需要一个表头，因为各列的内容并不明确：

<format color="Green" style="bold">正确</format>

![](header-needed-correct.png){width=350}

<format color="Red" style="bold">错误</format>

![](header-needed-incorrect.png){width=350}

如果表中所有列的内容具有自描述性（例如名称、日期、颜色预览等），请**不要**使用表头。
例如，文件历史记录中的表头是多余的：

<format color="Green" style="bold">正确</format>

![](table_history.png){width=488}

<format color="Red" style="bold">错误</format>

![](history-header-redundant.png){width=488}

表头中的标签应简短且具有描述性。
尽量避免表头过长，以至于超出下方行内容的显示空间。
[如何编写文本](writing_short.md).

使用名词或名词短语。

使用标题大小写格式。

当滚动表格时，应固定表头。
表头提供了有用的上下文，不应被隐藏。

表头应与下方列中的内容对齐：

![](fileColorsAlignment.png){width=350}

### 占位符 {id="placeholder"}

当尚未有数据时，会显示一个表格占位符。
这里始终应填写有意义的文本，**不要**写“没有可显示的内容”。

![](empty-incorrect.png){width=226}

建议为表格为空的情况添加原因说明，并提供一个操作链接以填充表格内容：

![](empty-correct.png){width=226}

关于空表格的更多详情请参阅 [此处](empty_state.md)。

### 工具栏 {id="toolbar"}

添加一个工具栏，提供有助于操作表格数据的操作（如添加、删除、导入等）：

![](too-long-line.png){width=370}

使用 [`ToolbarDecorator`](%gh-ic%/platform/platform-api/src/com/intellij/ui/ToolbarDecorator.java) 来实现此类工具栏。
关于工具栏的更多详情请参阅 [此处](toolbar.md)。

### 交错条纹和内部边框 {id="zebra-striping-and-inner-borders"}

交错条纹是指在数据表格或表单中交替高亮行或行。

使用条纹帮助用户区分不同的数据集。
例如，当前分支的样式与其他分支不同：

![](history-zebra.png){width=488}

不要在简单的数据集中使用条纹作为列间内容的追踪指引。
交替背景会形成两个独立的视觉焦点层，而不同行中的数据类型实际上是一致的。

<format color="Red" style="bold">错误</format>

![](table-zebra-incorrect.png){width=448}

默认行高，[合适的列宽](table.md#sizes-and-placement) 以及鼠标悬停时高亮行，应能为用户追踪内容提供足够指导。
例如，查看一个没有条纹、行高更大且列宽调整后的表格：

<format color="Green" style="bold">正确</format>

![](table_table.png){width=448}

相关信息组之间的间距加大，也有助于内容的追踪。
每个组层级之间的行高应增加 4px。

例如，查看按提交、作者和日期分组的文件历史表：

![](history-grouped.png){width=488}

**不要**在行或列之间添加边框，它们会为表格带来不必要的干扰：

<format color="Red" style="bold">错误</format>

![](inner-borders-incorrect.png){width=493}

<format color="Green" style="bold">正确</format>

![](inner-borders.png){width=493}

### 交互 {id="interaction"}

高亮悬停的行，以帮助用户在列之间追踪内容：

![](table_hover.png){width=448}

当表格获得焦点时，为选中行更改背景为活动选择色：

![](selection-active.png){width=448}

以及当焦点在另一个元素上时取消选中选择：

![](selection-inactive.png){width=448}

请不要在焦点切换到其他元素时，保留表格中活动选择的颜色。
否则会让人不清楚当前哪个元素处于激活状态。

表格中的列应可调整大小，以允许用户设置舒适的列宽。
当鼠标悬停在列之间的矩形区域时，应将鼠标指针更改为“水平调整”样式。
该区域由表格高度和列分隔线周围 2px 的内边距定义。
这样即使在没有表头的表格中，也能清楚地表明列可以被调整大小：

![](resize.png){width=448}

当“水平调整”指针被激活时，双击应自动将列调整为适应内容的宽度。

如果支持列排序，则应在列标题中显示排序状态。
如果用户点击已排序的列，则反转排序顺序并旋转排序图标：

![](sorting.png){width=350}

如果默认仅按一列排序可能不足以遍历数据集，则为表格添加排序功能。
例如，在上述表格中，能够按路径和编码分别排序，有助于快速查找具有特定编码的所有路径，
或在已排序的列表中查找特定路径。

如果列可以重新排序，则当鼠标悬停在表格表头时，将光标更改为“手形”，并允许通过拖动表头来调整列的顺序。

在没有表头的表格中，当鼠标悬停在列上时，在该列上显示拖动图标：

![](history-drag.png){width=488}

当悬停在图标上时，将光标更改为“手形”：

![](history-drag-cursor.png){width=488}

允许当鼠标放置在该列的任意位置时拖动该列。
这表明即使没有表格标题，列也可以被拖动。

在禁用的表格中灰色文本，禁用控件以及任何交互：

![](table_disabled.png){width=448}

### 编辑值 {id="editing-values"}

如果单元格中的数据是可编辑或可配置的：

允许对文本数据进行原地编辑。
应该能够在鼠标点击时激活编辑：

![](inline-edit.png){width=448}

被编辑的单元格所在的行应被选中。
编辑的单元格应有边框，其颜色应与 [输入字段](input_field.md) 边框的颜色相同。

允许对路径进行原地编辑，并在单元格中添加“浏览”按钮：

![](inline-edit-path.png){width=448}

对于非文本数据，应显示独立的对话框，例如颜色选择器用于颜色。

不应为没有复合预览的简单数据行显示独立的编辑对话框（复合预览的一个示例可在 <ui-path>Settings | Editor | Language Injections</ui-path> 中找到）。
例如，在 <ui-path>Settings | Appearance & Behavior | Path Variables</ui-path> 表中无需单独的对话框，所有编辑操作均可在原地完成。

如果可以枚举少于15个最可能或有效的变体，显示一个类似下拉组合框的可配置控件，并带有向下箭头图标，点击时弹出下拉菜单：

![](combo.png){width=115}

只在悬停或对应行被选中时显示组合图标。
一列中过多的箭头会形成独立的信息层级，并吸引过多注意力。

如果变体数量超过15个，显示补全弹窗。

不要在表格中使用全尺寸的组合框。
这看起来不一致，且细节过多，对于表格而言过于复杂；一个简单的下拉图标配合变体弹窗就足够了。

<format color="Red" style="bold">错误</format>

![](combo-incorrect.png){width=115}

## 尺寸和位置 {id="sizes-and-placement"}

### 尺寸 {id="sizes"}

选择一个适合常见值的列宽，但不得少于 **65px**。
列过宽会使数据阅读变得困难。

<format color="Green" style="bold">正确</format>

![](fileColors.png){width=350}

<format color="Red" style="bold">错误</format>

![](fileColorsTooWide.png){width=592}

表格的最小宽度为 **350px**。
如果调整列宽后表格过窄，应为最右侧列增加空间。

如果需要与同一窗口中的其他表格对齐，应为最右侧列增加空间。

如果内容无法容纳在单元格宽度内，应通过右侧边框截断文本：

![](too-long-line.png){width=370}

请勿在截断的行末添加省略号，因为这可能与内容混淆。
此外，当某一列中多数单元格内容无法容纳时，省略号可能形成一个独立冗余的列。

请勿为截断的文本添加渐变淡出效果，因为这会为表格文本增加过多层次，且会分散用户注意力。

### 位置 {id="placement"}

请勿在表格中间放置垂直元素（例如图表），因为这会妨碍用户轻松扫描数据：

<format color="Red" style="bold">错误</format>

![](history-graph-incorrect.png){width=488}

请将它们更靠近边侧：

<format color="Green" style="bold">正确</format>

![](table_history.png){width=488}

当需要根据长度比较数字时，将数字右对齐。
其他内容全部左对齐。

![](rightAlignNumbers.png){width=350}

在对话框中与其他控件对齐，请参阅 [布局](layout.md)。

<!--
### Sizes

<table>
<col width="176.25 px">
  <tr>
    <td>
        <p style="color: #999999; margin-left: 20px;">Column width (not including scrollbar)</p>
    </td>
    <td>
        min 65
    </td>
  </tr>
  <tr>
    <td>
        <p style="color: #999999; margin-left: 20px;">Table width</p>
    </td>
    <td>
        min 350
    </td>
  </tr>
  <tr>
    <td>
        <p style="color: #999999; margin-left: 20px;">Row height</p>
    </td>
    <td>
        font size * 1,8
        (default: 22)
    </td>
  </tr>
  <tr>
    <td>
        <p style="color: #999999; margin-left: 20px;">Header height</p>
    </td>
    <td>
        font size * 2,1
        (default: 25)
    </td>
  </tr>
</table>

### Spacing

<table>
<col width="159 px">
  <tr>
    <td>
        <p style="margin-left: 20px; margin-top: 30px"><span style="color: #999999">Label</span></p>
    </td>
    <td>
        <p style="margin-left:20px">          <img src="bytecode-version-mes.png" style="margin-bottom: 9px; margin-left: 40px;" /></p>
    </td>
  </tr>
  <tr>
    <td>
        <p style="margin-left: 20px; margin-top: 30px"><span style="color: #999999">Column content</span></p>
    </td>
    <td>
        <p style="margin-left:20px">          <img src="columnMes.png" style="margin-bottom: 9px; margin-left: 40px;" /></p>
    </td>
  </tr>
  <tr>
    <td>
        <p style="margin-left: 20px; margin-top: 30px"><span style="color: #999999">Combo icon</span></p>
    </td>
    <td>
        <p style="margin-left:20px">          <img src="combo-mes.png" style="margin-bottom: 9px; margin-left: 40px;" /></p>
    </td>
  </tr>
  <tr>
    <td>
        <p style="margin-left: 20px; margin-top: 30px"><span style="color: #999999">Sorted column</span></p>
    </td>
    <td>
        <p style="margin-left:20px">          <img src="sorted-mes.png" style="margin-bottom: 9px; margin-left: 40px;" /></p>
    </td>
  </tr>
</table>
-->

## 样式 {id="style"}

| IntelliJ | ![](table_intellij.png){width=350} |
|----------|------------------------------------|
| Darcula  | ![](table_darcula.png){width=350}  |

{style=none}
