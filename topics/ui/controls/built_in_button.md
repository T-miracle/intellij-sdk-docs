<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 内置按钮

<link-summary>使用内置按钮的 UI 设计指南。</link-summary>

一个内置按钮是放置在输入控件内的图标。

![内置按钮](built_in_button.png){width=706}

<chapter level="3" title="实现" id="implenementation_expand" collapsible="true" default-state="collapsed">

要在文本字段中放置一个按钮，请使用 [`ExtendableTextField`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/fields/ExtendableTextField.java)
并调用其 `addExtension()` 方法。
</chapter>

## 何时使用 {id="when-to-use"}

尽可能使用内置按钮，而不是在右侧添加单独的 [按钮](button.topic)，以节省空间并简化界面：
<table style="none" border="false">
<tr>
<td><format color="369650" style="bold">正确</format>
<img src="built_in_button_browse_correct.png" alt="浏览按钮" width="378"/></td>
<td><format color="E55765" style="bold">错误</format>
<img src="built_in_button_browse_incorrect.png" alt="错误的浏览按钮" width="378"/></td>
</tr>
</table>


### 浏览 {id="browse"}
使用 **Browse** 图标从磁盘中选择单个文件或文件夹。

<img src="built_in_button_browse.png" alt="浏览" width="706"/>

<!-- 带浏览按钮的输入框：[`TextFieldWithBrowseButton`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/TextFieldWithBrowseButton.java) -->

<chapter collapsible="true" title="实现" id="implenementation_browse" default-state="collapsed">
<p>带有 <control>Browse</control> 按钮的组合框：</p>
<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val browseExtension = ExtendableTextComponent.Extension.create(
    AllIcons.General.OpenDisk,
    AllIcons.General.OpenDiskHover,
    "Open file",
    { System.out.println("Browse file clicked") }
)
val extComboBox = ComboBox<String>(STRING_VALUES)
extComboBox.setEditable(true)
extComboBox.setEditor(object : BasicComboBoxEditor() {
  override fun createEditorComponent(): JTextField {
    val ecbEditor = ExtendableTextField()
    ecbEditor.addExtension(browseExtension)
    ecbEditor.setBorder(null)
    return ecbEditor
  }
})
```

</tab>
<tab title="Java" group-key="java">

```java
ExtendableTextComponent.Extension browseExtension =
  ExtendableTextComponent.Extension.create(
    AllIcons.General.OpenDisk,
    AllIcons.General.OpenDiskHover,
    "Open file",
    () -> System.out.println("Browse file clicked")
  );
ComboBox<String> extComboBox = new ComboBox<>(STRING_VALUES);
extComboBox.setEditable(true);
extComboBox.setEditor(new BasicComboBoxEditor() {
  @Override
  protected JTextField createEditorComponent() {
    ExtendableTextField ecbEditor = new ExtendableTextField();
    ecbEditor.addExtension(browseExtension);
    ecbEditor.setBorder(null);
    return ecbEditor;
  }
});
```

</tab>
</tabs>
</chapter>


### 扩展字段 {id="expand-a-field"}

如果输入文本较长且空间受限，
使用带有 **Expand** 按钮的输入字段：

![缩缩的内置按钮](built_in_button_collapsed.png){width=706}

扩展字段：

![展开的内置按钮](built_in_button_expanded.png){width=706}

### 列出值 {id="list-values"}

使用 **List** 图标从类、方法或环境变量等对象列表中选择一个值：

![值的列表](built_in_button_list.png){width=706}

### 添加值 {id="add-value"}
使用 **Add** 按钮选择多个值，例如文件、变量或文件夹路径。
选中的值将被添加到现有列表中。

![向字段中添加一个值](built_in_button_add.png){width=706}


## 不适用的情况 {id="when-not-to-use"}

### 剪切、复制、粘贴 {id="cut-copy-paste"}
不要使用 **Copy**、**Paste** 或 **Cut** 按钮。
确保用户可以通过 <shortcut>Cmd/Ctrl+X</shortcut>、<shortcut>Cmd/Ctrl+C</shortcut> 和 <shortcut>Cmd/Ctrl+V</shortcut>，或通过上下文菜单执行这些操作。
<table style="none" border="false">
<tr>
<td>
    <format color="369650" style="bold">正确示例</format>
    <img src="built_in_button_copy_correct.png" alt="不显示复制按钮的正确示例" width="378"/>
</td>
<td>
    <format color="E55765" style="bold">错误示例</format>
    <img src="built_in_button_copy_incorrect.png" alt="使用复制按钮的错误示例" width="378"/>
</td>
</tr>
</table>

### 帮助和信息 {id="help-info"}
不要使用 **Help** 或 **Info** 按钮打开外部链接或显示提示。
请改用 [上下文帮助](context_help.md)。

<table style="none" border="false">
<tr>
<td><format color="369650" style="bold">正确示例</format>
<img src="built_in_button_help_correct.png" alt="上下文帮助" width="378"/></td>
<td><format color="E55765" style="bold">错误示例</format>
<img src="built_in_button_help_incorrect.png" alt="使用帮助按钮的错误示例" width="378"/></td>
</tr>
</table>

## 快捷键 {id="shortcut"}
按 <shortcut>Shift+Enter</shortcut> 可触发内置按钮。
快捷键仅在包含该按钮的输入字段获得焦点时才生效。
