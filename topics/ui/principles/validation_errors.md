<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 验证错误

<link-summary>关于显示和书写验证错误文本的 UI 指南。</link-summary>

验证是检查用户指定的值，并显示发现的错误的过程。

错误可能出现在 **tooltip** 中：

![](example_tooltip.png){width=235}

或者 **inline**，出现在确认按钮上方：

![](example_inline.png){width=358}

## 原则 {id="principles"}

<p>
尽量避免让用户输入无效数据。
为实现这一点：
</p>

使用限制为有效值的控件。
例如，使用组合框或滑块代替输入字段。

限制用户可输入的字符。
例如，如果字段仅支持数字，且这一点对用户显而易见，则无需显示错误，直接忽略字母输入：

![](port_correct.png){width=188}

如果用户无法明确知道仅能输入数字，则允许输入任意符号，并在输入后进行验证。

![](font_error.png){width=301}

如果可能，请提供默认值。
即使用户决定更改默认值，也能为用户提示预期的输入格式。

说明如何使用 [上下文帮助](context_help.md) 填写表单，包括具体指导和示例。

如果无法限制输入，尝试在输入时立即显示错误，以便用户快速返回并修正。

## 验证类型及其使用方式 {id="validation-types-and-usage"}

<table style="both">

<tr>
  <td> </td>
  <td> 需要验证的内容 </td>
  <td> 验证类型 </td>
  <td> 格式 </td>
</tr>
<tr>
    <td><p>1</p></td>
    <td> <a href="#1-non-allowed-characters-or-too-big-values"> 不允许的字符或值过大/过长</a>
    </td>
    <td> 输入时立即触发 </td>
    <td> 提示文本 </td>
</tr>
<tr>
    <td><p>2</p></td>
    <td> <a href="#2-non-allowed-values-in-dialogs"> 对话框中不允许的值。</a>
         <p>例如，已存在的文件名、不符合模式的值，或过小的值</p>
    </td>
    <td> 提交表单或失去焦点时 </td>
    <td> 提示文本 </td>
</tr>
<tr>
    <td><p>3</p></td>
    <td> <a href="#3-empty-required-fields-in-dialogs"> 对话框中的必填空字段</a> </td>
    <td> 禁用确认按钮或在提交表单时进行校验 </td>
    <td> 提示文本 </td>
</tr>
<tr>
    <td><p>4</p></td>
    <td> <a href="#4-non-allowed-or-empty-values-in-the-main-window"> 主窗口中不允许或为空的值</a> </td>
    <td> 按 Enter 或失去焦点时 </td>
    <td> 提示文本 </td>
</tr>
<tr>
    <td><p>5</p></td>
    <td> <a href="#5-remote-connection"> 远程连接</a> </td>
    <td> 提交表单时 </td>
    <td> 提示框或内联提示 </td>
</tr>
<tr>
    <td><p>6</p></td>
    <td> <a href="#6-complex-values-in-multi-page-dialogs"> 多页对话框中的复杂值</a> </td>
    <td> 重新打开表单或使用值时 </td>
    <td> 提示框、内联提示或通知 </td>
</tr>
</table>

### 1. 不允许的字符或值过大 {id="1-non-allowed-characters-or-too-big-values"}

当输入了不允许的字符，或超出最大输入大小或值时，立即在输入时进行校验。

#### 它是如何工作的 {id="how-it-works_1"}

字段以红色高亮显示，错误信息出现在工具提示中。

![](create_class.png){width=373}

如果超过最大值，请指定允许的值（例如 数值的范围，或符号的数量）：

![](port_error.png){width=461}

当错误的符号被删除时，隐藏错误。

#### 实现 {id="implementation_1"}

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

参阅：[](disposers.md#choosing-a-disposable-parent)。

</tab>
</tabs>

### 2. 对话框中不允许的值 {id="2-non-allowed-values-in-dialogs"}

不允许的值是指在完全输入后才能检查的值。
例如，已存在的文件名、不符合模式的值，或过小/过短的值。

如果输入了不允许的值，则在失去焦点或提交表单时进行验证，以选择其中更快发生的情况。

不要在输入时验证不允许的值，否则会中断用户操作。

不要在失去焦点时验证空字段。
用户应可以以任意顺序填写表单，因此不要中断他们的操作。

#### 它是如何工作的 {id="how-it-works_2"}

提交表单时，字段会变为红色，并显示错误提示。

![](exesting_name.png){width=257}

若在失去焦点时进行验证，字段将以浅红色高亮显示。
不应自动将焦点返回到带有错误的字段。

![](focus_loss.png){width=169}

当无效字段获得焦点或鼠标悬停在字段上时，错误提示会显示。

当用户更改值时，提示消失，错误高亮被替换为常规的焦点状态：

![](fix_error.png){width=480}

当焦点返回到带有错误的字段时，应使用输入时的验证。
否则，用户可能不清楚如何触发验证。

#### 实现 {id="implementation_2"}

在 [`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java) 面板中，若出现错误，则从 `apply()` 抛出 [`ConfigurationException`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/ConfigurationException.java)。

非可配置面板：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
textField()
  .validationOnApply { ... }
```

</tab>
<tab title="Java" group-key="java">

在将 [`ComponentValidator`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/ComponentValidator.java) 安装到组件之前，请添加 `andStartOnFocusLost()` 调用：

```java
new ComponentValidator(parentDisposable)
    .withValidator(...)
    .andStartOnFocusLost()
    .installOn(textField);
```

</tab>
</tabs>

### 3. 对话框中的必填字段保持为空 {id="3-empty-required-fields-in-dialogs"}

#### 简单表单 {id="simple-form"}

如果表单是简单的，将焦点移动到第一个必填字段，并在所有必填字段填写之前禁用确认按钮。
从表单行为可以看出输入是必需的，因此显示验证消息是多余的。

![](simple_dialog.png){width=373}

#### 复杂表单 {id="complex-form"}

如果表单是复杂的，始终启用确认按钮。
否则，用户可能难以理解需要完成哪些操作。

复杂表单包括：

* 包含超过 3 个输入字段或组合框的表单。
* 包含至少一个控件（如复选框、表格等）且除输入字段和组合框外的表型表单。

**绝不要**在输入或失去焦点时验证空的必填字段。
用户应可以以任意顺序填写表单，因此不要中断他们的操作。

#### 使用方法 {id="how-to-use"}

验证在用户点击确认按钮（例如“添加”按钮）时执行。

高亮所有无效字段，将焦点移至第一个无效字段，并显示工具提示。

![](complex_dialog.png){width=912}

当用户开始编辑无效值或在空的必填字段中输入符号时，隐藏工具提示和红色高亮。

当下一个字段获得焦点、悬停，或用户再次点击“添加”按钮时，显示该字段的错误工具提示。

#### 实现 {id="implementation_3"}

默认情况下，
[`DialogWrapper`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java)
在所有参与验证的字段均有效之前，禁用 <control>OK</control> 按钮。

显式为每个输入字段启用 <control>OK</control> 按钮：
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

### 4. 主窗口中不允许或为空的值 {id="4-non-allowed-or-empty-values-in-the-main-window"}

如果在属性视图中的字段（例如 Android Studio 布局编辑器等 UI 设计工具）中输入了不允许或为空的值，则在按下 Enter 或失去焦点时进行验证。

#### 它是如何工作的 {id="how-it-works"}

按 Enter 键时，字段会以红色高亮显示，并出现错误提示。

![](main_window.png){width=379}

若在失去焦点时进行验证，字段将以浅红色高亮显示。
焦点不会自动返回到该字段。

当用户修正无效值时，隐藏字段高亮和提示信息。

### 5. 远程连接 {id="5-remote-connection"}

如果验证较慢或尝试次数有限，例如由于连接远程服务器，应在提交表单时进行验证。

如果无法检测到有错误的字段，则在字段下方直接显示错误信息：

![](example_inline.png){width=358}

内联错误仅在点击确认按钮时出现。
对话框会根据错误信息的长度自动调整大小。
不要预先留出错误信息的空间。

一旦与错误相关的任意字段被编辑，立即隐藏错误信息。
当错误消失时，将对话框恢复到原始大小。

#### 实现 {id="implementation_4"}

[`ValidationInfo`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/ui/ValidationInfo.java) 在内联区域中创建的消息使用了 `null` 组件：

```java
new ValidationInfo(
    "The host cannot be reached. Check the address and credentials.");
```

### 6. 多页对话框中的复杂值 {id="6-complex-values-in-multi-page-dialogs"}

如果一个值是复杂的，例如值列表、正则表达式，或从其他位置复制的值，并且出现在多页对话框中，比如设置、项目结构或运行配置，那么在点击确认按钮时，应显示一个提示对话框告知用户存在错误。

例如，在一个复杂的资源模式字段中

![](comlex_field.png){width=694}

在按下确认按钮时显示以下对话框：

![](confirmation_dialog.png){width=409}

如果用户希望稍后修正值或需要在模态设置对话框之外获取额外数据，应允许关闭设置对话框并保存已输入的数据。

如果无效字段不为空，则在重新打开设置对话框时高亮显示该字段，或在使用输入数据时报告错误。

## 提示文本 {id="tooltip"}

<p>
错误提示框在以下两种情况下出现：
</p>

当包含错误的字段获得焦点时：

![](example_tooltip.png){width=235}

当字段失去焦点时，隐藏提示框并以浅红色高亮显示该字段：

![](incorrect_symbol_non_focused.png){width=206}

当将鼠标悬停在字段或包含错误的元素上时：

![](incorrect_symbol_hover.png){width=235}

![](validation_table_hover.png){width=429}

在字段上方显示提示框，并向右移动 40px，以避免其上方的控件被覆盖。
如果字段上方有重要信息，提示框可显示在右侧。

## 错误消息文本 {id="error-message-text"}

错误消息描述问题，并在问题描述不明确时提供解决方法。

![](message_short.png){width=319 style=block}
*从错误描述中可以清楚地知道如何修复错误。*

![](message_long.png){width=456 style=block}
*提供了解决问题的方法。*

以目标用户的行为或目标来描述问题，而不是以程序架构来描述。

<table style="header-column">
    <tr>
        <td width="15%"> <format color="Red" style="bold">错误</format> </td>
        <td width="85%"> 无效的 Git 可执行文件。运行“git.exe”时出错。文件未找到：“git.exe”。</td>
    </tr>
    <tr>
        <td> <format color="Green" style="bold">正确</format> </td>
        <td> 无法运行“git.exe”。文件未找到。</td>
    </tr>
</table>

提供涉及对象的具体名称、位置和值：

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



错误消息末尾的说明，请参阅 [标点符号](punctuation.md#period)。

错误消息应简短且描述性强。
请参阅 [编写简短且清晰的](writing_short.md)。

常见错误及其对应的错误消息示例：

<table>
<tr>
    <td width="25%"> 错误类型 </td>
    <td width="75%"> 错误消息 </td>
</tr>
<tr>
    <td> 必填字段为空 </td>
    <td> 请指定端口号 </td>
</tr>
<tr>
    <td> 符号错误 </td>
    <td> “/” 不是允许的符号 </td>
</tr>
<tr>
    <td> 值错误 </td>
    <td> <p>端口号应在 XXX 到 XXXX 之间</p>
         <p>文件名应至少包含 4 个字符</p>
         <p>名称已被使用</p>
         <p>用户名或密码错误</p>
    </td>
</tr>
<tr>
    <td> 格式不正确 </td>
    <td> 电子邮件地址应采用 xxx@xxx.com 格式 </td>
</tr>
<tr>
    <td> 文件缺失 </td>
    <td> 未找到文件 </td>
</tr>
</table>

请使用鼓励性的语气：

<table>
<tr>
  <td width="50%"> <format color="Red" style="bold">不要使用</format> </td>
  <td width="50%"> <format color="Green" style="bold">使用</format> </td>
</tr>
<tr>
    <td> 错误，失败 </td>
    <td> 问题 </td>
</tr>
<tr>
    <td> 无法 </td>
    <td> 无法 </td>
</tr>
<tr>
    <td> 非法、无效、错误 </td>
    <td> 错误 </td>
</tr>
<tr>
    <td> 必须 </td>
    <td> 应改为 </td>
</tr>
</table>

## 警告 {id="warning"}

![](validation_warning.png){width=336}

一个警告提示用户某些配置有误，但不会阻止他们应用更改。

在输入、失去焦点或重新打开已填充表单时，可能会出现警告。
例如，使空字段 <control>Target name</control> 在重新打开时显示警告：

![](warning_dialog.png){width=580}

警告可以显示为：

在特定字段的工具提示中。
遵循 [错误提示框](tooltip.md) 的规则。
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


在表单控件下方的界面中。
使用黄色警告图标显示消息。

![](warning_inline.png){width=303}

在复杂多页对话框的“问题”页面中。
显示警告及修复选项：

![](problems.png){width=418 style=block}
*在“项目结构”对话框的“问题”页面中。*

为包含警告的区域的所有导航元素标记黄色图标。

检测到问题时更新问题计数器。
当所有问题均已修复时，不再显示“问题”标签页。

在特定页面上，将包含警告的元素高亮为黄色，或在其旁边添加警告图标。

## 包含验证错误的 UI 元素 {id="ui-elements-with-validation-errors"}

### 输入字段 {id="input-field"}

![](example_tooltip.png){width=235}

如果存在可以修复错误的操作，则在输入字段右侧添加一个红色感叹号：

![](input_field_bulb.png){width=729}

### 组合框 {id="combo-box"}

![](combo_box.png){width=235}

### 表格和列表 {id="tables-and-lists"}

![](table_error.png){width=429}

当表格中的字段失去焦点时，显示一个错误图标。
当鼠标悬停或行获得焦点时，显示一个错误提示：

![](validation_table_hover.png){width=429}

使用警告图标表示警告：

![](table_warning.png){width=429}

#### 实现 {id="implementation"}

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

### 树形结构和列表 {id="trees-and-lists"}

在无效行右侧添加错误或警告图标。

![](list.png){width=647}

### 多页对话框 {id="multi-page-dialog"}

如果多页表单中的验证只能通过点击确认按钮才能执行，则：

* 使用红色高亮显示包含错误区域的导航元素（如标签页、菜单项和列表项），以便用户快速定位错误。
* 点击确认按钮时，打开包含错误的第一个页面，或保持在当前已打开的有错误的页面上。

![](multipage1.png){width=1014}

## 避免错误 {id="avoid-mistakes"}

不要在消息框中显示错误信息。
用户会脱离当前上下文，需要关闭对话框并手动找到无效字段。

![](message_box.png){width=472}

如果表单包含空的必填字段，不应允许点击“OK”按钮。
此时应使用“取消”按钮，且“OK”按钮应被禁用。
否则，如果用户误将字段留空，他们应预期该值已被正确输入。

![](wildcard.png){width=521}

不要在空的必填字段内显示错误消息。
这看起来像是预填充字段，而非错误提示。

![](goto_line.png){width=438}

不要下划字段标签。
这看起来像拼写错误，且可视性差。

![](underline.png){width=278}

不要晃动表单并在延迟后显示错误。
晃动表单会分散注意力且耗时。

![](new_class.png){width=445}

不应在打开表单后立即显示错误信息。
它会分散用户填写表单的注意力。

![](add_tfs.png){width=350}

不应允许在存在错误的情况下提交表单。
当表单再次打开时，值会被重置，因此用户无法判断是否输入了错误数据。

![](save.png){width=471}

## 内边距和颜色 {id="insets-and-colors"}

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
