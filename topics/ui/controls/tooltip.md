<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 提示文本

<link-summary>使用提示框的用户界面指南。</link-summary>

<tldr>

**实现**：[`HelpTooltip`](%gh-ic%/platform/platform-api/src/com/intellij/ide/HelpTooltip.kt)

</tldr>

当悬停在 UI 元素上时，提示框会显示操作名称，或提供有关操作或设置的有用信息。

<img src="tooltip_main.png" alt="提示文本" width="706"/>

## 何时使用 {id="when-to-use"}

提示框有三种类型：

<table border="false" column-width="fixed" style="none">
  <tr>
    <td>
        <img src="tooltip_action.png" alt="操作提示框" />
    </td>
    <td>
        <strong>操作 </strong>
        <p>为图标和无标签的控件（如主工具栏组件）显示操作名称或标签，并在可用时显示快捷键。</p>
        <p>必需：操作名称</p>
        <p>可选：快捷键</p>
    </td>
  </tr>
  <tr>
    <td>
        <img src="tooltip_help_action.png" alt="操作帮助提示框"/>
    </td>
    <td>
        <strong>操作帮助 </strong>
        <p>除了操作名称或标签外，为图标和无标签控件额外显示帮助文本。</p>
        <p>必需：操作名称、帮助文本</p>
        <p>可选：快捷键、链接</p>
    </td>
  </tr>
  <tr>
    <td>
        <img src="tooltip_help.png" alt="帮助提示框" />
    </td>
    <td>
        <strong>帮助</strong>
        <p>为所有其他控件显示帮助文本。
            在悬停 <a anchor="question-mark-icon-for-help-tooltips"> 问号图标 </a> 时显示。</p>
        <p>必需：帮助文本。
            操作名称或标签无需显示，因为已在 UI 中显示。</p>
        <p>可选：快捷键、链接。</p>
    </td>
  </tr>
</table>


所有图标和无标签控件都应具有 **操作** 或 **操作帮助** 提示。

根据 [上下文帮助](context_help.md) 规则使用 **操作帮助** 和 **帮助** 提示。

## 使用方法 {id="how-to-use"}

[//]: # (### Required and optional information)

[//]: # ()
[//]: # (Always show the required information in a tooltip:)

[//]: # ()
[//]: # (<table>)

[//]: # (  <tr>)

[//]: # (  <td width="40%"> Tooltip </td>)

[//]: # (  <td width="30%"> Required info </td>)

[//]: # (  <td width="30%"> Optional </td></tr>)

[//]: # (  <tr>)

[//]: # (    <td>)

[//]: # (        <p>Action</p>)

[//]: # (        <p><img src="08_regular_tooltip.png" width="126"/></p>)

[//]: # (    </td>)

[//]: # (    <td>)

[//]: # (        Action name)

[//]: # (    </td>)

[//]: # (    <td>)

[//]: # (        Shortcut)

[//]: # (    </td>)

[//]: # (  </tr>)

[//]: # (  <tr>)

[//]: # (    <td>)

[//]: # (        <p>Action help</p>)

[//]: # (        <p><img src="08_toolbar_help_tooltip.png" width="300"/></p>)

[//]: # (    </td>)

[//]: # (    <td>)

[//]: # (        <p>Action name</p>)

[//]: # (        <p>Help text</p>)

[//]: # (    </td>)

[//]: # (    <td>)

[//]: # (        <p>Shortcut</p>)

[//]: # (        <p>Link</p>)

[//]: # (    </td>)

[//]: # (  </tr>)

[//]: # (  <tr>)

[//]: # (    <td>)

[//]: # (        <p>Help</p>)

[//]: # (        <p><img src="08_help_tooltip.png" width="300"/></p>)

[//]: # (    </td>)

[//]: # (    <td>)

[//]: # (        <p>Help text</p>)

[//]: # (        <p><format color="#999999">No action name or label because it is already shown in the UI.</format></p>)

[//]: # (    </td>)

[//]: # (    <td>)

[//]: # (        <p>Shortcut</p>)

[//]: # (        <p>Link</p>)

[//]: # (    </td>)

[//]: # (  </tr>)

[//]: # (</table>)

### 快捷键 {id="shortcut"}
* 如果操作或设置有快捷键，始终显示快捷键。
* 不要在提示框中仅显示一个快捷键：

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="tooltip_shortcut_correct.png" alt="包含快捷键的提示框" width="378"/>
        </td>
         <td>
            <format color="E55765" style="bold">错误</format>
            <img src="tooltip_shortcut_incorrect.png" alt="包含快捷键但不显示操作名称的提示框" width="378"/></td>
    </tr>
</table>

### 链接 {id="link"}

* 提供一个可进一步解释该操作或设置的源链接。
  该链接可跳转至 IDE 内部的某个位置，或指向外部帮助文章：

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <strong>内部链接</strong>
            <img src="tooltip_internal_link.png" alt="包含内部链接的提示框" width="378"/>
        </td>
         <td>
            <strong>外部链接</strong>
            <img src="tooltip_external_link.png" alt="包含外部链接的提示框" width="378"/>
        </td>
    </tr>
</table>

* 不要仅显示操作名称和指向帮助文章的链接。
  提供帮助文本，使用户无需切换到网页浏览器：

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="tooltip_link_correct.png" alt="包含链接和帮助文本的提示框" width="378"/>
        </td>
         <td>
            <format color="E55765" style="bold">错误</format>
            <img src="tooltip_link_incorrect.png" alt="一个带有链接但没有帮助文本的提示框" width="378"/></td>
    </tr>
</table>

### 文本长度 {id="text-length"}

操作提示框中的文本宽度无限制。
帮助提示框中的文本宽度受限于 250px。

帮助文本显示行数不超过 10 行。
若文本无法完整显示，仅保留关键信息，并添加指向帮助文章的链接。

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="tooltip_text_length_correct.png" alt="一个带有长帮助文本的提示框" width="378"/>
        </td>
         <td>
            <format color="E55765" style="bold">错误</format>
            <img src="tooltip_text_length_incorrect.png" alt="一个带有过长帮助文本的提示框" width="378"/></td>
    </tr>
</table>


如果帮助文本超过 5 行，使用 `<p>` 标签将文本分段。
`<p>` 标签在段落之间添加垂直间距，以实现视觉上的分离。
不要使用 `<br/>` 标签，因为它不会增加间距。
<chapter collapsible="true" expanded="false" title="实现">
<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val LONG_TEXT = """A new overloading method will be created with
    the new parameter added to this method definition.<p>
    The method with the old signature will be kept and the call
    to the new method will be added to it. The necessary value
    or expression will be passed to the new method call."""
HelpTooltip().setDescription(LONG_TEXT).installOn(component)
```

</tab>
<tab title="Java" group-key="java">

```java
String LONG_TEXT = "A new overloading method will be created with " +
    "the new parameter added to this method definition.<p>" +
    "The method with the old signature will be kept and the call " +
    "to the new method will be added to it. The necessary value " +
    "or expression will be passed to the new method call.";
new HelpTooltip().setDescription(LONG_TEXT).installOn(component);
```

</tab>
</tabs>
</chapter>

### 文本样式格式化 {id="text-style-formatting"}

避免在帮助文本中使用样式格式化。
通常情况下，文本较短，无需加粗或斜体。
<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="tooltip_text_formatting_correct.png" alt="没有格式化的文本" width="378"/>
        </td>
         <td>
            <format color="E55765" style="bold">错误</format>
            <img src="tooltip_text_formatting_incorrect.png" alt="带有格式化的文本" width="378"/></td>
    </tr>
</table>

[//]: # ()
[//]: # (* Use formatting for code, console commands or parameters. Use HTML tags. Enclosing the text in `<html></html>` tags is not needed.)

[//]: # ()
[//]: # (  ![]&#40;tooltip_code_styling.png&#41;{width=407 style=block})

[//]: # (  *Editor breadcrumbs*)

[//]: # ()
[//]: # (* Action name, shortcut and link do not allow HTML tagging.)

### 编写指南 {id="writing-guidelines"}

* 帮助文本应为 [简短且描述性](writing_short.md)。

* 在帮助提示中，不要在文本中重复操作或设置名称：

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="tooltip_writing_correct.png" alt="文本不会重复" width="378"/>
        </td>
         <td>
            <format color="E55765" style="bold">错误</format>
            <img src="tooltip_writing_incorrect.png" alt="复选框和提示框中的文本重复" width="378"/></td>
    </tr>
</table>

### 帮助提示中的问号图标 {id="question-mark-icon-for-help-tooltips"}

始终使用带有问号图标的帮助提示。
没有图标时，不清楚是哪个组件提供了帮助信息。

始终将问号图标放置在相应 UI 组件的右侧。

不同控件的示例：

#### 复选框 {id="checkbox"}

<img src="tooltip_checkbox.png" alt="复选框" width="706"/>

#### 树形项 {id="tree-item"}

<img src="tooltip_tree.png" alt="树形项" width="706"/>

#### 带标签的输入框 {id="labeled-input"}

<img src="tooltip_labeled_input.png" alt="带标签的输入框" width="706"/>


#### 组标题 {id="group-header"}

<img src="tooltip_group_header.png" alt="组标题" width="706"/>


#### 设置的面包屑导航 {id="settings-breadcrumbs"}

<img src="tooltip_settings_header.png" alt="设置的面包屑导航" width="706"/>

#### 按钮 {id="button"}

<img src="tooltip_button.png" alt="按钮" width="706"/>


**例外**：不要在对话框底部使用按钮的帮助提示。
将相关信息放入通过左下角问号按钮打开的帮助文章中。

<table style="none" border="false" column-width="fixed">
    <tr>
        <td>
            <format color="369650" style="bold">正确</format>
            <img src="tooltip_footer_correct.png" alt="对话框底部的按钮" width="378"/>
        </td>
         <td>
            <format color="E55765" style="bold">错误</format>
            <img src="tooltip_footer_incorrect.png" alt="对话框底部的按钮带有错误的帮助图标" width="378"/></td>
    </tr>
</table>

[//]: # (## Style)

[//]: # ()
[//]: # (![]&#40;tooltip_style.png&#41;{width=723})

## 内置行为 {id="built-in-behavior"}

所有提示（包括带有问号图标的帮助提示）均在悬停时显示（而非点击时）。

当鼠标指针离开触发提示的区域时，所有提示都会隐藏。

如果鼠标光标停留在工具提示触发区域，工具提示将在下表中指定的超时时间后被隐藏。

<table>
  <tr>
    <td width="20%">
        <strong>提示文本</strong>
    </td>
    <td width="40%">
        <strong>出现后</strong>
    </td>
    <td width="40%">
        <p><strong>隐藏后</strong></p>
        <p><format color="#999999">如果光标位于工具提示触发区域</format></p>
    </td>
  </tr>
  <tr>
    <td>
        操作
    </td>
    <td>
        <p>500 毫秒</p>
        <p><format color="#999999">ide.tooltip.initialReshowDelay 注册表键</format></p>
    </td>
    <td>
        <p>10 秒</p>
        <p><format color="#999999">ide.helptooltip.regular.dismissDelay</format></p>
    </td>
  </tr>
  <tr>
    <td>
        操作帮助
    </td>
    <td>
    </td>
    <td>
        <p>30 秒</p>
        <p><format color="#999999">ide.helptooltip.full.dismissDelay</format></p>
    </td>
  </tr>
  <tr>
    <td>
        帮助
    </td>
    <td>
    </td>
    <td>
        从不隐藏
    </td>
  </tr>
</table>


如果工具提示包含链接，可以将鼠标光标移动到工具提示上。
当光标在工具提示上时，工具提示不会自动关闭。

工具提示会根据鼠标光标位置自动定位。

