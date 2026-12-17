<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 输入字段

<link-summary>关于使用输入字段的UI指南。</link-summary>

<tldr>

**实现**：[`JBTextField`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBTextField.java)

</tldr>

输入框允许用户使用键盘输入或编辑一行文本。

![](input.png){width=706}

## 何时使用 {id="when-to-use"}

如果无法枚举最可能的值时，请使用输入字段。
否则，请使用一个 [组合框](combo_box.md) 或一个 [下拉列表](drop_down.md)。

<table border="false" style="none">
    <tr>
        <td width="50%"><format color="Green" style="bold">正确</format></td>
        <td width="50%"><format color="Red" style="bold">错误</format></td>
    </tr>
    <tr>
        <td><img src="input_when_to_correct.png" alt=""/></td>
        <td><img src="input_when_to_incorrect.png" alt=""/></td>
    </tr>
</table>

## 不适用的情况 {id="when-not-to-use"}

### 前一次输入会被保存 {id="previous-input-is-saved"}

如果必须保留前一次用户输入，请使用一个 [组合框](combo_box.md)。

![](combobox_when_to_use_1.png){width=706}

### 大量输入 {id="large-input"}

对于长输入或多行输入，请使用一个 [文本区域](text_area.md)。

![](input_text_area.png){width=706}

### 空间有限 {id="space-is-limited"}

如果空间受限，请使用可扩展的输入字段 [`ExpandableTextField`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/fields/ExpandableTextField.java)。
详情请参阅 [展开按钮](built_in_button.md#expand-a-field)。

![](input_text_input_expand.png){width=706}

### 许多预定义值 {id="many-predefined-values"}

如果有大量预定义值（例如代码片段、提交作者），请为输入字段添加补全功能 [`TextFieldWithCompletion`](%gh-ic%/platform/platform-impl/src/com/intellij/util/textCompletion/TextFieldWithCompletion.java)。
当用户开始输入时，显示补全弹出窗口。

![](input_completion.png){width=706}

### 内置按钮 {id="built-in-buttons"}

使用 [内置按钮](built_in_button.md) 帮助用户输入数据。
例如，用于浏览磁盘。

### 搜索 {id="search"}

使用 [搜索字段](search_field.md) 输入搜索查询。

![](input_search.png){width="706"}

### 密码 {id="password"}

如果输入数据需要保密，请通过 [`JBPasswordField`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBPasswordField.java) 将其替换为点号。

![](input_password.png){width=706}

<!--
### Setting a date

Use calendar to set a date.

![](input_date_picker.png){width="706"} -->

### 选择颜色 {id="choosing-a-color"}

使用颜色框来选择颜色。

![](input_colour_box.png){width="706"}

## 使用方法 {id="how-to-use"}

### 标签 {id="label"}

每个输入字段旁边都有一个标签，用于指示信息类型。

#### 通用规则 {id="general-rules"}

* 标签应为 [简短且描述性](writing_short.md)。
* 标签应以名词形式书写，并以冒号结尾。
* 不要用标签来告诉用户该做什么。
* 使用 [句式大写风格](capitalization.md#sentence)。

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_label_1_correct.png" alt="" width="378"/></td>
        <td width="50%"><format color="Red" style="bold">错误 </format><img src="input_label_1_incorrect.png" alt="" width="378"/></td>
    </tr>
</table>

#### 标签作为短语 {id="label-as-a-phrase"}

当以短语形式书写标签时，不要使用冒号和结尾标点。

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_label_2_correct.png" alt="" width="378"/></td>
        <td width="50%"><format color="Red" style="bold">错误 </format><img src="input_label_2_incorrect.png" alt="" width="378"/></td>
    </tr>
</table>

#### 分组输入字段 {id="grouped-input-fields"}

如果表单中包含多个输入字段，应使标签长度大致相等，以避免标签与字段之间出现空隙。

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_label_3_correct.png" alt="" width="378"/></td>
        <td width="50%"><format color="Red" style="bold">错误 </format><img src="input_label_3_incorrect.png" alt="" width="378"/></td>
    </tr>
</table>

#### 禁用状态 {id="disabled-state"}

如果输入字段处于禁用状态，也应禁用对应的标签。

![](input_disabled.png){width=706}

#### 可选择的标签 {id="selectable-label"}

使标签文本可选中。
用户可能希望在互联网上搜索此选项，或向支持团队发送问题。

![](input_label_selected.png){width=706}

#### 标签的定位 {id="positioning-a-label"}

将标签放置在输入字段的左侧或上方。
有关更多详情，请参阅 [布局](layout.md) 主题。

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_positioning_label_1.png" alt="" width="378"/></td>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_positioning_label_2.png" alt="" width="378"/></td>
    </tr>
</table>

### 占位符 {id="placeholder"}

占位符是放置在输入字段内的灰色文本。
要显示占位符文本，请使用 `JBTextField.getEmptyText().setText(...)`。

#### 通用规则 {id="placeholder-general-rules"}
* 使用句子式大写格式。
* 不要使用句末标点或省略号。
* 当用户开始输入时隐藏占位符，而不是当输入字段获得焦点时。

#### 可选输入字段 {id="optional-input-field"}

使用占位符来表明输入字段是可选的。

![](input_placeholder_optional.png){width=706}

#### 默认值 {id="default-values"}

使用占位符来显示默认值。

![](input_placeholder_default.png){width=706}

如果用户覆盖了该值，可以通过从输入字段中删除新值或点击右侧的 <control>Reset to default</control> 链接来恢复。

![](input_placeholder_default_reset.png){width=706}

#### 显示示例 {id="showing-examples"}

不要使用占位符来展示示例，因为用户可能会误以为该字段已经填写。
在输入字段下方提供示例或说明（参见 [上下文帮助](context_help.md)）：

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_placeholder_example_correct.png" alt="" width="378"/></td>
        <td width="50%"><format color="Red" style="bold">错误 </format><img src="input_placeholder_example_incorrect.png" alt="" width="378"/></td>
    </tr>
</table>

#### 不要将占位符用作标签 {id="don-t-use-placeholders-as-labels"}

不要将占位符作为字段标签使用。
字段填写后，其用途难以理解。

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_placeholder_label_correct.png" alt="" width="378"/></td>
        <td width="50%"><format color="Red" style="bold">错误 </format><img src="input_placeholder_label_incorrect.png" alt="" width="378"/></td>
    </tr>
</table>

### 预填充值 {id="prefilled-value"}

如果字段具有默认值或常用值，应预先填充该字段。
预填充值应使用默认文本颜色：

![](input_prefilled.png){width=706}

<note>当命名一个默认实体（如 <code>scope</code> 或 <code>notebook</code>），该实体在一组中可能有多个时，应使用带序号的实体名称进行预填充：<code>scope-1</code>、<code>scope-2</code> 等。</note>

不要使用 <control>Unnamed</control> 作为预填充值。
阅读起来耗时，且无法帮助用户填写表单。

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_prefilled_unnamed_correct.png" alt="" width="378"/></td>
        <td width="50%"><format color="Red" style="bold">错误 </format><img src="input_prefilled_unnamed_incorrect.png" alt="" width="378"/></td>
    </tr>
</table>

### 字段获取焦点 {id="field-focus"}

当输入字段获得焦点时，将光标置于文本末尾：

![](input_focus.png){width=706}

如果用户更可能重新输入整个值，则在字段获得焦点时选择整个文本：

![](input_focus_selection.png){width=706}

### 验证 {id="validation"}

如果用户输入了无效值，用红色高亮字段，并在工具提示中显示错误消息。
详情请参阅 [验证错误](validation_errors.md)。

![](input_validation.png){width=706}

## 尺寸和位置 {id="sizes-and-placement"}

### 宽度 {id="width"}

选择适合最常见的值的宽度，但不得小于 65px。
字段宽度有助于用户理解预期的值，并确保他们正确填写字段。

<table style="none" border="false">
    <tr>
        <td width="50%"><format color="Green" style="bold">修正 </format><img src="input_width_1_correct.png" alt="" width="378"/></td>
        <td width="50%"><format color="Red" style="bold">错误 </format><img src="input_width_1_incorrect.png" alt="" width="378"/></td>
    </tr>
</table>

如果输入值超过字段宽度，在字段失去焦点时显示值的开头部分。

![](input_width_2.png){width=706}

### 布局方式 {id="how-to-layout"}

遵循 [标记输入控件](layout.md#labeled-input-controls) 的规范。
