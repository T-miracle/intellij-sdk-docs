<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 验证输入

<link-summary>UI guidelines on displaying and writing texts of validation errors.</link-summary>

验证是检查用户指定的值并提示错误的过程。

错误可以在**工具提示**中显示

![](example_tooltip.png){width=235}

或**内联显示**在确认按钮之上：

![](example_inline.png){width=358}

## 原则

<p>
永远不要让用户输入非法的数据。为了达到这点，你可以：
</p>

使用限制为有效值的控件。例如，使用组合框或滑块而不是输入框。

限制用户可以输入的字符。例如，如果一个字段仅支持数字，并且这对用户来说是显而易见的，请忽略输入的字母，而不是显示错误：

![](port_correct.png){width=188}

如果只能输入数字并不显然，则应允许输入任何符号并执行验证。

![](font_error.png){width=301}

请尽量提供默认值。这样，即使用户决定更改默认值，它也会提示预期的输入格式。

请使用[](context_help.md)编写填写表单的说明和示例。

如果无法限制输入，请尽快显示错误，以便用户可以快速修复。

## 验证方式和用法

<table style="both">

<tr>
  <td> </td>
  <td> 验证的内容 </td>
  <td> 验证方式 </td>
  <td> 提示方式 </td>
</tr>
<tr>
    <td><p>1</p></td>
    <td> <a href="#1-non-allowed-characters-or-too-big-values">不允许的字符或太大、太长的值</a>
    </td>
    <td> 输入时立刻验证 </td>
    <td> 工具提示 </td>
</tr>
<tr>
    <td><p>2</p></td>
    <td> <a href="#2-non-allowed-values-in-dialogs">对话框中不允许的值</a>
         <p>例如，现有的文件名或值与模式不匹配，或值太小</p>
    </td>
    <td> 提交表格或失去焦点时 </td>
    <td> 工具提示 </td>
</tr>
<tr>
    <td><p>3</p></td>
    <td> <a href="#3-empty-required-fields-in-dialogs">对话框中的必填字段为空</a> </td>
    <td> 禁用确认按钮或在发送表单时检查 </td>
    <td> 工具提示 </td>
</tr>
<tr>
    <td><p>4</p></td>
    <td> <a href="#4-non-allowed-or-empty-values-in-the-main-window">主窗口中不允许的值或空值</a> </td>
    <td> 获得焦点或失去焦点时 </td>
    <td> 工具提示 </td>
</tr>
<tr>
    <td><p>5</p></td>
    <td> <a href="#5-remote-connection">远程连接</a> </td>
    <td> 提交表格时 </td>
    <td> 工具提示或内联 </td>
</tr>
<tr>
    <td><p>6</p></td>
    <td> <a href="#6-complex-values-in-multi-page-dialogs">多页对话框中的复杂值</a> </td>
    <td> 重新打开表单或使用值时 </td>
    <td> 工具提示，内联或消息 </td>
</tr>
</table>

### 1. 不允许的字符或太大、太长的值 {id="1-non-allowed-characters-or-too-big-values"}

如果输入了不允许的字符，或者输入大小或值超过了最大值，请在输入时立即验证它。

#### 如何工作 {id="how-it-works_1"}

该字段以红色高亮显示，并在工具提示显示错误中。

![](create_class.png){width=373}

如果超过最大值，请指出允许的值（例如，数值范围或符号数量）：

![](port_error.png){width=461}

在删除不正确的符号后隐藏错误。

#### 实现方式 {id="implementation_1"}

<tabs group="languages">
<tab title="Kotlin UI DSL" group-key="kotlin">

```kotlin
val MESSAGE =
    "The port number must be between 0 and 65535";
textField()
  .validationOnInput {
    val portString = it.text
    if (portString.isNotEmpty()) {
      try {
        val portValue = portString.toInt()
        if (portValue < 0 || portValue > 65535) {
          error(MESSAGE)
        } else {
          null
        }
      } catch (_: NumberFormatException) {
        error(MESSAGE)
      }
    } else {
      null
    }
  }
```

</tab>
<tab title="Java" group-key="java">

```java
// Fields initializers
private JTextField myPort = new JTextField();
private static final String MESSAGE =
    "The port number must be between 0 and 65535";

// Components initialization
new ComponentValidator(parentDisposable).withValidator(() -> {
  String pt = myPort.getText();
  if (StringUtil.isNotEmpty(pt)) {
    try {
      int portValue = Integer.parseInt(pt);
      if (portValue >= 0 && portValue <= 65535) {
        return null;
      } else {
        return new ValidationInfo(MESSAGE, myPort);
      }
    } catch (NumberFormatException nfe) {
      return new ValidationInfo(MESSAGE, myPort);
    }
  } else {
    return null;
  }
}).installOn(myPort);
myPort.getDocument().addDocumentListener(new DocumentAdapter() {
  @Override
  protected void textChanged(@NotNull DocumentEvent e) {
    ComponentValidator.getInstance(myPort)
        .ifPresent(v -> v.revalidate());
  }
});
```

另请参阅：[](disposers.md#choosing-a-disposable-parent).

</tab>
</tabs>

### 2. 对话框中不允许的值{id="2-non-allowed-values-in-dialogs"}

不允许的值是只有在完全输入后才能检查的值。例如，现有的文件名或值与模式不匹配，或值太小、太短。

如果输入了不允许的值，请根据不同方式的快慢，选择在失去焦点或发送表单时对其进行验证。

请**不要**在输入时验证，这会打断用户。

请**不要**在失去焦点时验证空字段。用户应该能够按随机顺序填写表格，因此请勿打断他们。

#### 如何工作 {id="how-it-works_2"}

提交表单时，字段以红色高亮显示，并显示错误提示。

![](exesting_name.png){width=257}

如果在失去焦点时验证，请以浅红色高亮显示。不要自动将焦点返回到出现错误的字段。

![](focus_loss.png){width=169}

当无效字段获得焦点或将鼠标悬停在该字段上时，应显示错误提示。

当用户更改值时，错误提示应消失，高亮会替换为常规焦点：

![](fix_error.png){width=480}

当焦点返回到有错误的字段时，请对输入进行验证。否则，用户可能不知道如何进行验证。

#### 实现方式 {id="implementation_2"}

当发生错误时，请从[`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java)面板的`apply()`中抛出[`ConfigurationException`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/ConfigurationException.java)。

非配置项的面板：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
textField()
  .validationOnApply { ... }
```

</tab>
<tab title="Java" group-key="java">

在将[`ComponentValidator`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/ComponentValidator.java)安装到组件之前，请先调用`andStartOnFocusLost()`：

```java
new ComponentValidator(parentDisposable)
    .withValidator(...)
    .andStartOnFocusLost()
    .installOn(textField);
```

</tab>
</tabs>

### 3. 对话框中的必填字段为空{id="3-empty-required-fields-in-dialogs"}

#### 简易表单

如果表单简单，请将焦点移至第一个必填字段并禁用确认按钮，直到填写完所有必填字段。从表单行为中可以显然看出，输入是必需的，因此显示验证消息是多余的。

![](simple_dialog.png){width=373}

#### 复杂表单

如果表单很复杂，请始终启用确认按钮。否则，可能很难理解应该怎样完成表单。

复杂表单包括：

* 具有3个以上输入字段或组合框的表单。
* 除了输入字段和组合框之外，至少包含一个控件（复选框、表格等）的表单。

**永远不要**在输入或失去焦点时验证空的必填字段。用户应该能够按随机顺序填写表格，因此请勿打断他们。

#### 如何使用

在用户单击确认按钮（例如，“Add”按钮）时执行验证。

高亮所有无效字段，将焦点移至第一个无效字段并显示工具提示。

![](complex_dialog.png){width=912}

当用户开始编辑无效值或在空的必填字段中输入符号时，隐藏工具提示和红色高亮。

当用户进入或悬停在下一个字段，或用户再次单击“Add”按钮时，显示下一个字段的错误提示。

#### 实现方式 {id="implementation_3"}

[`DialogWrapper`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java)默认会禁用<control>确定</control>按钮，直到所有无效字段均有效。

为每个输入框显式启用<control>确定</control>按钮：
<tabs group="languages">
<tab title="Kotlin UI DSL" group-key="kotlin">

```kotlin
error("The host cannot be reached")
    .withOkEnabled()
```

</tab>
<tab title="Java" group-key="java">

```java
new ValidationInfo("The host cannot be reached", myHostField)
    .withOkEnabled();
```

</tab>
</tabs>

### 4. 主窗口中不允许的值或空值 {id="4-non-allowed-or-empty-values-in-the-main-window"}

如果在属性视图中的字段中输入了不允许的值或空值，比如在Android Studio布局编辑器等界面设计器中，请在回车或失去焦点时对其进行验证。

#### 如何工作

回车时，高亮该字段并显示错误提示。

![](main_window.png){width=379}

如果在失去焦点时验证，则该区域应以浅红色高亮。焦点不应自动返回到该字段。

当用户处理无效值时，取消高亮并隐藏工具提示。

### 5. 远程连接 {id="5-remote-connection"}

如果验证速度较慢或尝试次数有限（例如连接到远程服务器时），请在发送表单时验证值。

如果无法检测到有错误的字段，请在下方内联显示错误消息：

![](example_inline.png){width=358}

内联错误仅在单击确认按钮时显示。对话框的大小将调整至适应错误消息。请**不要**提前为错误留出空白处。

编辑与错误相关的任何字段后，应隐藏错误消息并将对话框设置为其原始大小。

#### 实现方式 {id="implementation_4"}

[`ValidationInfo`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/ui/ValidationInfo.java)内联消息由`null`组件创建：

```java
new ValidationInfo(
    "The host cannot be reached. Check the address and credentials.");
```

### 6. 多页对话框中的复杂值 {id="6-complex-values-in-multi-page-dialogs"}

如果一个值很复杂，比如值列表、正则表达式或从其他位置复制的值，并且它出现在多页对话框（如设置、项目结构或运行配置）中，则应显示一个对话框，告知用户在单击确认按钮时出现错误。

例如，在复杂的Resource patterns字段中

![](comlex_field.png){width=694}

在按下确认按钮时应显示以下对话框：

![](confirmation_dialog.png){width=409}

如果用户想稍后修复值或需要在模态设置对话框之外的其他数据，应能够关闭设置对话框并保存输入的数据。

如果无效字段不为空，请在重新打开设置对话框时高亮该字段，或者在使用输入的数据时显示错误。

## 工具提示

<p>
错误提示在两种情况下出现：
</p>

当有错误的字段获得焦点时：

![](example_tooltip.png){width=235}

该字段失去焦点后，应隐藏提示并以浅红色高亮：

![](incorrect_symbol_non_focused.png){width=206}

当鼠标悬停在有错误的字段或元素上时：

![](incorrect_symbol_hover.png){width=235}

![](validation_table_hover.png){width=429}

在字段上方显示提示，并将其向右移动40px，确保不会与其上方的控件重叠。
如果字段上方有重要信息，则提示可以显示在右侧。

## 错误信息文本

错误消息应描述问题；如果问题描述不清楚，则应提供解决问题的方法。

![](message_short.png){width=319 style=block}
*从错误描述中可以清楚地了解如何修复*

![](message_long.png){width=456 style=block}
*提供了解决问题的方法*

根据目标用户的行为或目的来描述问题，而不是从程序的架构来描述问题。

<table style="header-column">
    <tr>
        <td width="15%"> <format color="Red" style="bold">错误</format> </td>
        <td width="85%"> Invalid Git Executable. Error running "git.exe". File not found: "git.exe". </td>
    </tr>
    <tr>
        <td> <format color="Green" style="bold">正确</format> </td>
        <td> Cannot run "git.exe". The file is not found.</td>
    </tr>
</table>

提供所涉及对象的具体名称、位置和值：

<table style="header-column">
    <tr>
        <td width="15%"> <format color="Red" style="bold">错误</format> </td>
        <td width="85%"> <img src="message_unclear.png" width="343"/> </td>
    </tr>
    <tr>
        <td> <format color="Green" style="bold">正确</format> </td>
        <td> <img src="message_clear.png" width="277"/> </td>
    </tr>
</table>



有关错误消息末尾的句点，请参阅[标点符号](punctuation.md#period)。

错误消息应言简意赅，请参阅[](writing_short.md)。

常见错误和相应错误消息的示例：

<table>
<tr>
    <td width="25%"> 错误 </td>
    <td width="75%"> 错误消息 </td>
</tr>
<tr>
    <td> 必需字段为空 </td>
    <td> 请指定端口号 </td>
</tr>
<tr>
    <td> 错误的符号 </td>
    <td> 不能包含“/” </td>
</tr>
<tr>
    <td> 错误的值 </td>
    <td> <p>端口号应在XXX和XXXX之间</p>
         <p>文件名应至少有4个字符</p>
         <p>该名称已被使用</p>
         <p>用户名或密码不正确</p>
    </td>
</tr>
<tr>
    <td> 格式错误 </td>
    <td> 邮箱的格式应为xxx@xxx.com </td>
</tr>
<tr>
    <td> 文件不存在 </td>
    <td> 文件不存在 </td>
</tr>
</table>

使用鼓励的语气：

<table>
<tr>
  <td width="50%"> <format color="Red" style="bold">不要使用</format> </td>
  <td width="50%"> <format color="Green" style="bold">使用</format> </td>
</tr>
<tr>
    <td> Error, failure </td>
    <td> Problem </td>
</tr>
<tr>
    <td> Failed to </td>
    <td> Unable </td>
</tr>
<tr>
    <td> Illegal, invalid, bad </td>
    <td> Incorrect </td>
</tr>
<tr>
    <td> Must </td>
    <td> Should be </td>
</tr>
<tr>
    <td> 非法，无效 </td>
    <td> 错误 </td>
</tr>
<tr>
    <td> 必须 </td>
    <td> 应该 </td>
</tr>
</table>

## 警告

![](validation_warning.png){width=336}

警告会通知用户某些配置不正确，但不会阻止他们应用更改。

在输入、失去焦点或重新打开已填写的表单时，可能会出现警告。例如，空字段<control>Target name</control>在重新打开时会显示警告：

![](warning_dialog.png){width=580}

警告可以在这些地方显示：

在某个特定字段的工具提示中。请遵循[错误提示](tooltip.md)的规则。
<tabs group="languages">
<tab title="Kotlin UI DSL" group-key="kotlin">

```kotlin
warning("Target name is not specified")
```

</tab>
<tab title="Java" group-key="java">

```java
new ValidationInfo("Target name is not specified", myNameField)
    .asWarning();
```

</tab>
</tabs>


在控件下方。请同时显示一个黄色的警告图标。

![](warning_inline.png){width=303}

对于复杂的多页对话框，可以显示在“问题”（Problems）页上。请一同显示警告和修复建议：

![](problems.png){width=418 style=block}
*项目结构对话框中的问题页面*

用黄色图标标记包含警告的所有导航栏元素。

在检测到问题时更新问题计数器。修复所有问题后，请不要显示问题选项。

在特定页面上，用黄色高亮包含警告的元素，或在它旁边添加警告图标。

## 存在验证错误的UI元素

### 输入框

![](example_tooltip.png){width=235}

如果有修复建议可用，请在输入框的右侧添加一个红色灯泡：

![](input_field_bulb.png){width=729}

### 组合框

![](combo_box.png){width=235}

### 表格和列表

![](table_error.png){width=429}

当表中的字段失去焦点时，应显示错误图标。鼠标悬停或特定行获得焦点时，应显示错误提示：

![](validation_table_hover.png){width=429}

警告应使用警告图标：

![](table_warning.png){width=429}

#### 实现方法

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val cellEditor = JTextField()
cellEditor.putClientProperty(DarculaUIUtil.COMPACT_PROPERTY, true)
cellEditor.document.addDocumentListener(object : DocumentAdapter() {
  override fun textChanged(e: DocumentEvent) {
    val outline =
      if (cellEditor.text.contains(".")) "error" else null
    cellEditor.putClientProperty("JComponent.outline", outline)
  }
})
val firstColumn = table.columnModel.getColumn(0)
firstColumn.cellEditor = DefaultCellEditor(cellEditor)
firstColumn.cellRenderer = object : DefaultTableCellRenderer() {
  override fun getPreferredSize(): Dimension {
    val size = super.preferredSize
    val editorSize = cellEditor.preferredSize
    size.height = max(size.height, editorSize.height)
    return size
  }
}
```

</tab>
<tab title="Java" group-key="java">

```java
JTextField cellEditor = new JTextField();
cellEditor.putClientProperty(
    DarculaUIUtil.COMPACT_PROPERTY, Boolean.TRUE);
cellEditor.getDocument().addDocumentListener(new DocumentAdapter() {
    @Override
    protected void textChanged(@NotNull DocumentEvent e) {
      Object outline = cellEditor.getText().contains(".") ?
          "error" : null;
      cellEditor.putClientProperty("JComponent.outline", outline);
    }
});
TableColumn firstColumn = table.getColumnModel().getColumn(0);
firstColumn.setCellEditor(new DefaultCellEditor(cellEditor));
firstColumn.setCellRenderer(new DefaultTableCellRenderer() {
    @Override
    public Dimension getPreferredSize() {
      Dimension size = super.getPreferredSize();
      Dimension editorSize = cellEditor.getPreferredSize();
      size.height = Math.max(size.height, editorSize.height);
      return size;
    }
});
```

</tab>
</tabs>

### 树和列表

在无效行的右侧添加错误或警告图标。

![](list.png){width=647}

### 多页对话框

如果多页表单中的验证只能在单击确认按钮后执行，则：

* 对包含错误的导航元素（如选项卡、菜单和列表项）使用红色高亮，以便用户可以快速找到错误。
* 打开有错误的第一页，或者停留在打开的页面上。

![](multipage1.png){width=1014}

## 避免错误

请不要在消息框中显示错误。用户被迫脱离上下文，他们需要关闭对话框并重新找到无效字段。

![](message_box.png){width=472}

如果表单包含空的必填字段，则不应允许单击“确定”按钮。为此，应启用取消按钮，并禁用确定按钮。否则，如果用户不小心将字段留空，他们会认为输入的值是正确的。

![](wildcard.png){width=521}

请不要在空的必填字段中显示错误消息。这会看起来像一个预填充的字段，而不是一条错误消息。

![](goto_line.png){width=438}

请不要为字段标签添加下划线。这会看起来像一个拼写错误，而且不清楚。

![](underline.png){width=278}

请不要摇晃表单并延迟显示错误。晃动的表单会分散注意力，消耗更多时间。

![](new_class.png){width=445}

打开表单后请不要立即显示错误。这会分散用户填写表单的注意力。

![](add_tfs.png){width=350}

请不要允许提交包含错误的表单。
再次打开表单时，该值将被重置，这样用户不知道他们的输入是否正确。

![](save.png){width=471}

## 间距及颜色

![](tooltip_insets.png){width=534}

![](dialog_insets.png){width=354}

<!--
### Error colors
<table>
<col width="20%">
<col width="20%">
<col width="20%">
<col width="20%">
<td> </td>
<td> macOS </td>
<td> Windows </td>
<td> IntelliJ </td>
<td> Darcula </td>
<tr>
    <td> Tooltip background </td>
    <td> #F5E6E7 </td>
    <td> #F5E6E7 </td>
    <td> #F5E6E7 </td>
    <td> #593D41 </td>
</tr>
<tr>
    <td> Tooltip border </td>
    <td> #E0A8A9 </td>
    <td> #E0A8A9 </td>
    <td> #E0A8A9 </td>
    <td> #73454B </td>
</tr>
<tr>
    <td> Focused field highlighting </td>
    <td> #F53B3B, op. 50% </td>
    <td> #F57D7D </td>
    <td> #E53E4D </td>
    <td> #8B3C3C </td>
</tr>
<tr>
    <td> Not focused field highlighting </td>
    <td> #F7BCBC, op. 50% </td>
    <td> #EECACA </td>
    <td> #EBBCBC </td>
    <td> #725252 </td>
</tr>
<tr>
    <td> Error text color </td>
    <td> #FF0000 </td>
    <td> #FF0000 </td>
    <td> #FF0000 </td>
    <td> #FF5261 </td>
</tr>
</table>



### Warning colors

<table>
<col width="20%">
<col width="20%">
<col width="20%">
<col width="20%">
<td> </td>
<td> macOS </td>
<td> Windows, IntelliJ </td>
<td> Darcula </td>
<tr>
    <td> Tooltip background </td>
    <td> #F5F0E6 </td>
    <td> #F5F0E6 </td>
    <td> #594E32 </td>
</tr>
<tr>
    <td> Tooltip border </td>
    <td> #E0CEA8 </td>
    <td> #E0CEA8 </td>
    <td> #78550B </td>
</tr>
<tr>
    <td> Focused field highlighting </td>
    <td> #EEB23E, op. 50% </td>
    <td> #E1A336 </td>
    <td> #AD7A0F </td>
</tr>
<tr>
    <td> Not focused field highlighting </td>
    <td> #FFDC92, op. 50% </td>
    <td> #EAD2A1 </td>
    <td> #6F531F </td>
</tr>
<tr>
    <td> Warning text color </td>
    <td> #E77D00 </td>
    <td> #E77D00 </td>
    <td> #DC9B2F </td>
</tr>
</table>
-->
