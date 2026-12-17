<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 内联帮助文本

<link-summary>关于使用内联提示文本的 UI 规范。</link-summary>

内联提示文本为设置提供了有用的信息：

<img src="context_help_inline_text.png" width="706" alt="内联帮助文本"/>

<chapter title="何时使用" id="when-to-use">
<p>遵循 <a href="context_help.md"> 上下文帮助 </a> 的规则。</p>
</chapter>

<chapter title="使用方法" id="how_to_use">

<chapter title="文本长度" id="text_length">
提示文本显示不超过五行，以免干扰屏幕显示。
文本宽度限制为 70 个字符。

![](inline_text_height.png){width=706}

仅在因法律原因无法缩短文本时，才显示超过五行。

![](inline_text_legal.png){width=706}

<chapter title="实现"  id="implementation_legal" collapsible="true" default-state="collapsed">

```kotlin
panel {
  row {
    checkBox("Send usage statistics when using EAP versions")
      .comment("""
        <p>Help JetBrains improve its products by sending anonymous
        data about features and plugins used, hardware and software
        configuration, statistics on types of files, number of files
        per project, etc.</p>
        <br/>
        <p>Please note that this will not include personal data or
        any sensitive information, such as source code, file names,
        etc. The data sent complies with the
        <a href=\"https://www.jetbrains.com\">
        JetBrains Privacy Policy</a></p>
        """.trimIndent()
      )
  }
}
```
</chapter>

</chapter>
<chapter title="链接" id="links">

提供 [链接](link.md) 到相应帮助文章或 IDE 中相关设置位置的链接。
尽可能将链接置于文本末尾，以免打断阅读。

<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <control>Internal link</control>
      <img src="inline_text_internal_link.png" alt="内部链接"/>
    </td>
    <td width="378">
      <control>External link</control>
      <img src="inline_text_external_link.png" alt="外部链接"/>
    </td>
  </tr>
</table>
</chapter>

<chapter title="文本样式格式化" id="text_style_formatting">

<chapter title="避免高亮显示" id="avoid_highlighting">
避免文本高亮。
通常提示文本较短，无需加粗或斜体高亮：
<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="inline_text_formatting_correct.png" alt="避免高亮显示：正确"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="inline_text_formatting_incorrect.png" alt="避免高亮显示：错误"/>
    </td>
  </tr>
</table>
</chapter>

[//]: # (* Use formatting for code, console commands, or parameters. Use HTML tags. Enclosing text in `<html></html>` tags is not needed.)

[//]: # (  ![]&#40;inline_text_parameter_styling.png&#41;{width=213})

<chapter title="避免使用括号" id="avoid_brackets">
避免在控件标签中使用括号，相关信息应放入内联文本中：
<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="inline_text_brackets_correct.png" alt="避免使用括号：正确"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="inline_text_brackets_incorrect.png" alt="避免使用括号：错误"/>
    </td>
  </tr>
</table>
</chapter>
</chapter>

<chapter title="编写指南" id="writing_guidelines">

- 使提示文本 [简短且描述性](writing_short.md)。

- 不要在帮助文本中重复设置名称：

<table style="none" border="false" column-width="fixed">
  <tr>
    <td width="378">
      <format color="369650" style="bold">正确</format>
      <img src="inline_text_repetition_correct.png" alt="避免使用括号：正确"/>
    </td>
    <td width="378">
      <format color="E55765" style="bold">错误</format>
      <img src="inline_text_repetition_incorrect.png" alt="避免使用括号：错误"/>
    </td>
  </tr>
</table>
</chapter>
</chapter>

<chapter title="位置" id="placement">

<chapter title="标注的输入框、复选框、单选按钮和按钮" id="small_ui_controls">

如果满足以下所有条件，将帮助文本放置在标记输入项（字段、组合框或文本区域）、复选框、按钮或单选按钮的右侧：
* 右侧空间为空。
* 帮助文本为1到5个词，不包括冠词和介词。
* 控件标签为1到5个词。
<tabs>
<tab title="标注的输入框" id="labeled_input_inline_text">
<img src="inline_text_on_the_right_input_field.png" width="706" alt="右侧带有内联文本的输入字段"/>
<chapter level="4" title="实现" id="labeled_input_inline_text_implementation" collapsible="true" default-state="collapsed">

```kotlin
panel {
  row("Plugin update policy:") {
      comboBox(listOf("Default", "Non default"))
      comment("Ignore by Maven 3+")
  }
  row("Thread count:") {
      textField()
      comment("-T option")
  }
}
```
</chapter>
</tab>

<tab title="复选框" id="checkboxes">

<img src="inline_text_on_the_right_checkbox.png" width="706" alt="带右侧内联文本的复选框"/>

<chapter level="4" collapsible="true" default-state="collapsed" title="实现">

```kotlin
panel {
  row {
    checkBox("Build project automatically")
    comment("Works while not running / debugging")
  }
  row {
    checkBox("Compile independent modules in parallel")
    comment("May require larger heap size")
  }
}
```
</chapter>
</tab>

<tab title="按钮" id="buttons">
 <img src="inline_text_on_the_right_button.png" width="706" alt="带右侧内联文本的按钮"/>
</tab>
</tabs>

在其他情况下，将帮助文本放置在UI控件下方：

<img src="inline_text_on_the_bottom.png" width="706" alt="带底部内联文本的输入字段"/>

<chapter level="4" title="实现" id="implementation_under_input_filed" collapsible="true" default-state="collapsed">

```kotlin
panel {
  row("Default directory:") {
    textFieldWithBrowseButton()
      .comment(
        "Preselected in Open and New | Project dialogs"
      )
  }
}
```
</chapter>

如果控件下方没有空间，则对标记输入项、复选框和单选按钮使用 [帮助提示工具提示](tooltip.md#question-mark-icon-for-help-tooltips) 并带有问号图标。
对按钮，使用帮助工具提示而不带图标。
</chapter>

<chapter title="树形控件、列表和表格" id="trees_lists_tables">
<chapter title="文本应用于整个组件" id="whole_component">
如果帮助文本适用于整个列表、树或表格，则将其放置在控件下方。

<img src="inline_text_under_table.png" width="706" alt="表格下方的内联文本"/>

<chapter title="实现" id="implementation_table" collapsible="true" default-state="collapsed">

```kotlin

import javax.swing.JTable

panel {
  row {
    cell(createTable()) // Actual table creation
      .align(Align.FILL)
      .comment("""
        &lt;Project> is content roots of all modules,
        all immediate descendants<br/>of the projects base
        directory, and .idea directory contents
        """.trimIndent()
      )
  }.resizableRow()
}
```
</chapter>
</chapter>
<chapter title="文本应用于单个项目" id="single_item">
如果帮助文本适用于单个列表、树或表格项，则其位置将取决于该项的长度。
<chapter title="短文本" id="short_texts">
将短文本（1–10个词）放置在项目右侧：

<img src="inline_text_on_the_right_tree.png" width="706" alt="表格下方的内联文本"/>
</chapter>
<chapter title="长文本" id="long_texts">

* 将较长文本（超过10个词）放入主从布局的详情部分：

<img src="inline_text_on_the_bottom_master_detail.png" width="706" alt="主详情布局底部的内联文本"/>

* 对于其他情况，使用 [帮助提示工具提示](tooltip.md#question-mark-icon-for-help-tooltips) 并搭配问号图标：

<img src="tooltip_list.png" width="706" alt="主详情布局底部的内联文本"/>

</chapter>
</chapter>
</chapter>

<chapter title="控件组" id="group_of_controls">

如果帮助文本适用于多个UI控件，请将其放置在组的底部：

<img src="inline_text_group.png" width="706" alt="控件组的内联文本"/>

<chapter title="实现" id="implementation_group" collapsible="true" default-state="collapsed">

使用 [`Panel.group()`](%gh-ic%/platform/platform-api/src/com/intellij/ui/dsl/builder/Panel.kt) 作为需要标题且可能带有标题右侧灰色线条的面板边框：

```kotlin
panel {
  group("Build and Run") {
    row("Build and run with:") {
      comboBox(listOf("IntelliJ IDEA", "Gradle"))
    }
    row("Run tests with:") {
      comboBox(listOf("IntelliJ IDEA", "Gradle"))
    }
    row {
      comment("""
        <p>By default IntelliJ IDEA uses Gradle to build the project
        and run the tasks.</p>
        <p>In a pure Java/Kotlin project, building and running
        by means of IDE might be faster, thanks to optimizations.
        Note, that the IDE doesn't support all Gradle plugins and
        the project might not be built correctly with some of them.</p>
        """.trimIndent()
      )
    }
  }
  group("Gradle") {
    row("Use Gradle from:") {
      comboBox(gradleModel)
    }
  }
}
```

通过调用 <ui-path>Tools | Internal Actions | UI | Kotlin UI DSL | UI DSL Showcase</ui-path> 操作（在 [内部模式](enabling_internal.md) 中可用）并点击特定页面上的 <control>View source</control> 链接来查找更多示例：

</chapter>
</chapter>
</chapter>

