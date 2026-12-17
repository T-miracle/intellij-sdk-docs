<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 文本区域

<link-summary>在使用文本区域时的 UI 设计指南。</link-summary>

<tldr>

**实现**：[`JBTextArea`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBTextArea.java)

</tldr>

文本区域允许用户输入或编辑多行文本。

![](text_area_example.png){width=300}

## 何时使用 {id="when-to-use"}

如果输入无约束且较长，或者换行符是有效值时，请使用文本区域。
示例：提交信息或代码片段。

请**不要**在以下情况下使用文本区域：

* 输入由多个单词组成。
  请使用 [输入字段](input_field.md) 代替。
* 文本区域空间不足，或者输入通常较短但偶尔会很长或为多行。
  请使用 [可扩展输入框](input_field.md#when-not-to-use) 代替。
* 数据是逐个添加的。
  请使用 [表格](table.md) 代替。
* 文本为只读状态。
  请使用 [描述文本](description_text.md) 代替。

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

遵循 [输入字段](input_field.md) 的规则。

所有空的文本区域都需要一个标签。
如果文本区域已预填充，且从上下文可以明确其包含的数据，则可以省略标签。
例如，以下文本区域用于预览文件和代码模板：

![](no_label.png){width=584}

*如果新增文件模板且文本区域为空，则必须有标签。*

请不要在文本区域右侧添加单位。

请不要使用 [分组标题](group_header.md) 代替文本区域标签。
这里的水平线是多余的。
使用 [上下文帮助](context_help.md) 来说明字段的行为。

<format color="Red" style="bold">错误</format>

![](label_incorrect.png){width=598}

<format color="Green" style="bold">正确</format>

![](label_correct.png){width=598}

### 占位符、预填充值和字段聚焦 {id="placeholder-prefilled-values-and-field-focus"}

遵循输入字段的规则：[占位符](input_field.md#placeholder)，[预填值](input_field.md#prefilled-value)，[字段获取焦点状态](input_field.md#field-focus)。

### 历史记录 {id="history_1"}

如果需要保存之前的用户输入，请在 macOS 和 <shortcut>Alt+Up/Down</shortcut> 上使用 <shortcut>⌥↑</shortcut> 和 <shortcut>⌥↓</shortcut>
在 Windows 和 Linux 上通过历史记录进行导航。
如果历史记录可用，请在输入字段底部添加备注：

![](text_area_history.png){width=400}

保存当前值，以便用户在浏览历史记录时可以返回到该值。

### 验证 {id="validation"}

如果用户输入了无效值，请将文本区域高亮为红色，并在工具提示中显示错误消息。
详情请参阅 [验证错误](validation_errors.md)。

![](text_area_error.png){width=306}

## 尺寸和位置 {id="size-and-placement"}

推荐尺寸：

![](text_area_sizes.png){width=492}

这是默认大小，如果对话框被调整大小，则可以更改。
<br/>
**高度**。
文本区域的最小高度为 3 行 ~55px，以便用户理解其为多行输入。
最大高度没有限制，但应适合最常见的值。
<br/>
**宽度**。
文本区域的最小宽度为 270px。
由于频繁的换行，较窄的输入框使用起来不方便。
最大宽度为 80 个符号 ~600px，否则文本难以阅读。

将文本区域大小设置为显示整数行的文本：

| <format color="Red" style="bold">错误</format> | <format color="Green" style="bold">正确</format> |
|-----------------------------------------------------|-----------------------------------------------------|
| ![](text_area_size_2.png)                           | ![](text_area_size_3.png)                           |

不要在输入时调整文本区域大小。
这会改变其他控件的位置，导致它们变得难以发现。

如果文本较长且超出文本区域，添加 [滚动条](scrollbar.md)。

在布局时，请遵循 [输入字段](input_field.md) 的规则。

## 样式 {id="style"}

使用与 [输入字段](input_field.md) 相同的颜色。

仅在发生验证错误时才高亮文本区域，否则不要高亮。

### 历史记录 {id="history"}

背景：对话框默认主题颜色

字体：Windows，IntelliJ — 默认，macOS 比默认小 2px
