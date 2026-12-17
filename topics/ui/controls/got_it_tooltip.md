<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# “知道了” 提示框

<link-summary>关于使用“知道了”提示框的 UI 规范。</link-summary>

<tldr>

**实现**：[`GotItTooltip`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/GotItTooltip.kt)

**相关**: [](informing_users.md#gotIt)

</tldr>

“知道了”提示框会向用户说明新或变更的行为，并提供该变更的简要摘要。

![](got_it.png){width=706}

## 结构 {id="structure"}

![](got_it_structure.png){width=706}

### 正文内容 {id="body-text"}

始终添加正文内容。
简要描述提示框中展示的内容。

不要将正文内容用作标题。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_body_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_body_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

### 标题 {id="title"}

如果正文内容为两行或更多行，则添加标题。
标题应简短，并快速说明工具提示的内容。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_title_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_title_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

<chapter title="实现" collapsible="true">

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
GotItTooltip(TOOLTIP_ID, GET_IT_TEXT, parentDisposable)
    .withHeader("The reader mode is on")
```

</tab>
<tab title="Java" group-key="java">

```java
new GotItTooltip(TOOLTIP_ID, GET_IT_TEXT, parentDisposable)
    .withHeader("The reader mode is on");
```

</tab>
</tabs>

</chapter>

### 步骤计数器 {id="step-counter"}

使用步骤计数器来为一系列相关的“知道了”工具提示进行编号。

![](got_it_steps.png){width=706}

### 快捷键 {id="shortcut"}

如果工具提示描述的操作有快捷键，则使用快捷键。

![](got_it_shortcut.png){width=706}

<chapter title="实现" collapsible="true">

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
GotItTooltip(
    TOOLTIP_ID,
    { "You can rename usages ${shortcut("My.Action")}" },
    parentDisposable
)
```

</tab>
<tab title="Java" group-key="java">

```java
new GotItTooltip(
    TOOLTIP_ID,
    gotItTextBuilder -> {
        String shortcut = gotItTextBuilder.shortcut("My.Action");
        return "You can rename usages " + shortcut;
    },
    parentDisposable
);
```

</tab>
</tabs>

</chapter>

### 链接 {id="link"}

如果用户可能希望撤销某个功能的更改或对其进行配置，则添加链接。

<note>只能添加一个链接</note>

![](got_it_link.png){width=706}

<chapter title="实现" collapsible="true">

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
GotItTooltip(TOOLTIP_ID, TOOLTIP_TEXT, parentDisposable)
    .withLink("Disable for all files", this::actionMethodReference)
```

</tab>
<tab title="Java" group-key="java">

```java
new GotItTooltip(TOOLTIP_ID, TOOLTIP_TEXT, parentDisposable)
    .withLink("Disable for all files", this::actionMethodReference);
```

</tab>
</tabs>

</chapter>

如果存在可以进一步解释功能的外部帮助资源，则添加外部链接。

![](got_it_link_ext.png){width=706}

<chapter title="实现" collapsible="true">

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
GotItTooltip(TOOLTIP_ID, GOT_IT_TEXT, parentDisposable)
    .withBrowserLink("How to use", new URL("https://example.com"))
```

</tab>
<tab title="Java" group-key="java">

```java
new GotItTooltip(TOOLTIP_ID, GOT_IT_TEXT, parentDisposable)
    .withBrowserLink("How to use", new URL("https://example.com"));
```

</tab>
</tabs>

</chapter>

## 何时使用 {id="when-to-use"}

### 小型 UI 控件 {id="small-ui-controls"}

指向界面中可能被忽略的小型和关键控件。

### 新功能 {id="new-feature"}

当用户开始使用该功能时，上下文地引导用户了解功能改进。
说明其工作原理，并突出其优势。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_feature_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_feature_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

### 行为变更 {id="changed-behavior"}

为用户任务建议一种新模式，以优化其工作流程。

<!-- TODO: add an example -->

### 行为模糊 {id="ambiguous-behavior"}

解释从 UI 中无法明确看出的行为。

例如，在提取方法时，用户只能在蓝色框中修改方法名称。
提示框说明如何在括号内更改参数顺序及其他方法属性：

![](got_it_ambiguous.png){width=706}

## 不适用的情况 {id="when-not-to-use"}

### 引入一个新工具 {id="presenting-a-new-tool"}

不要将“知道了”提示作为营销工具使用。
它会分散用户注意力，尤其是在启动时。
应通过营销渠道实现此目的。

### 没有可指向的内容 {id="nothing-to-point-to"}

当对话框或工具窗口中没有内容可指向时，请使用 [顶部横幅](banner.md)。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_banner_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_banner_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

### 来自界面的反馈 {id="feedback-from-the-interface"}

不要使用“知道了”提示来向用户提供界面反馈。
请使用 [通知](balloon.md) 代替。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_feedback_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_feedback_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

### 在树形结构或列表中新增选项 {id="new-option-in-a-tree-or-list"}

对于频繁使用的菜单更新，使用徽章而非“知道了”提示框，以避免打断用户的现有工作流程。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_tree_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_tree_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

## 使用方法 {id="how-to-use"}

### 单次使用 {id="single-use"}

仅在一次显示“知道了”提示框。
用户关闭后，永不再次显示。

### 显示一组提示框 {id="showing-a-group-of-tooltips"}

仅在用户主动触发时，依次显示提示框。
用户可通过界面中的相应按钮启动提示框导览，例如。

例如，<control>Start Quick Tour</control> 会启动对新功能的导览：

![](got_it_initiate.png){width=706}

### 文本长度与格式 {id="text-length-and-formatting"}

* 正文文本不超过5行。
  若文本无法完整显示，仅保留关键信息，并添加指向帮助文章的链接。
  帮助文本应为 [简短且描述性](writing_short.md)。

* 标题和正文文本均使用句子大小写，并遵循 [标点符号规则](punctuation.md)。

* 不使用样式格式化。
  这会使工具提示更难阅读。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_content_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_content_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

### 位置设置 {id="positioning"}

不应遮挡用户当前正在处理的信息。

<table style="none" border="false">
  <tr>
    <td width="50%">
      <format color="Green" style="bold">修正 </format><img src="got_it_position_correct.png" alt=""/>
    </td>
    <td width="50%">
      <format color="Red" style="bold">错误 </format><img src="got_it_position_incorrect.png" alt=""/>
    </td>
  </tr>
</table>

<chapter title="实现" collapsible="true">

请参阅 [`GotItTooltip`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/GotItTooltip.kt) 中的四个预定义点提供者。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
GotItTooltip(TOOLTIP_ID, GOT_IT_TEXT, parentDisposable)
    .show(gutterComponent, GotItTooltip.TOP_MIDDLE)
```

</tab>
<tab title="Java" group-key="java">

```java
new GotItTooltip(TOOLTIP_ID, GOT_IT_TEXT, parentDisposable)
    .show(gutterComponent, GotItTooltip.TOP_MIDDLE);
```

</tab>
</tabs>

</chapter>

### 隐藏超时时间 {id="timeout-for-hiding"}

考虑添加超时时间，如果：

* 文本长度不超过 10 个词。
* 工具提示出现在用户当前正在查看的位置。
* 工具提示中没有链接。

例如，“知道了”工具提示由于文本较短，用户刚刚开始执行重命名重构，且很可能正在查看该位置，因此设置了超时：

![](got_it_short.png){width=706}

<chapter title="实现" collapsible="true">

默认超时持续时间为 5 秒。
可设置自定义持续时间：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
GotItTooltip(TOOLTIP_ID, GOT_IT_TEXT, parentDisposable)
    .withTimeout(3000)
```

</tab>
<tab title="Java" group-key="java">

```java
new GotItTooltip(TOOLTIP_ID, GOT_IT_TEXT, parentDisposable)
    .withTimeout(3000);
```

</tab>
</tabs>

</chapter>

### 版本管理 {id="versioning"}

<!--If a tooltip appears automatically after the IDE starts, tie it to the IDE version. Due to the technical limitations, tooltip counters might be reset when the IDE version is updated, and the users might see the same tooltips again.-->

如果工具提示由某个操作或插件安装触发，请不要将其与当前 IDE 版本绑定。
在这种情况下，如果用户首次在下一个 IDE 版本中使用该功能或插件，可能会错过提示信息。

## 内置行为 {id="built-in-behavior"}

### 发生频率 {id="frequency"}

默认情况下，每个用户仅显示一次提示信息。

### 可关闭 {id="closable"}

提示信息在以下情况下消失：

* <shortcut>Esc</shortcut> 被按下
* 用户点击提示信息外部的任意位置
* 超时后

### 多个“知道了”提示信息 {id="multiple-got-it-tooltips"}

如果多个提示信息同时出现，它们会依次显示。

### 文本宽度 {id="text-width"}

 提示信息的宽度会自动调整，以确保右侧边距为 16 px。
默认文本宽度为 280 px。
