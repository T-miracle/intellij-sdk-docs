<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 其他 Swing 组件

<link-summary>IntelliJ 平台提供的有用 Swing 组件概览。</link-summary>

### `Messages`

[`Messages`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/Messages.java)
提供了一种显示简单消息框、输入对话框（带有文本字段的模态对话框）以及选择对话框（带有组合框的模态对话框）的方法。
在 macOS 上，消息框使用原生 UI。

`showCheckboxMessageDialog()` 函数提供了一种简单的方法来在消息中实现一个 <control>Do not show this again</control> 复选框。

> 建议在适当情况下使用非模态通知而不是模态消息框。
> 请参阅 [](notification_balloons.md) 主题以获取更多信息。
>
{title="避免使用模态对话框"}

### `JBSplitter`

[`JBSplitter`](%gh-ic%/platform/platform-api/src/com/intellij/ui/JBSplitter.java) 是标准的替代方案
[Swing `JSplitPane`](https://docs.oracle.com/en/java/javase/24/docs/api/java.desktop/javax/swing/JSplitPane.html).
与一些其他 JetBrains 增强的 Swing 组件不同，它不是即插即用的替代品，且具有不同的 API。
然而，为了实现一致的用户体验，建议使用 `JBSplitter` 而不是标准的 `JSplitPane`。

要将组件添加到拆分器中，请调用 `setFirstComponent()` 和 `setSecondComponent()` 方法。

`JBSplitter` 支持自动记住拆分比例。
要启用此功能，请调用 `setSplitterProportionKey()` 方法，并传入用于存储比例的唯一 ID。

### `JBTabs`

[`JBTabs`](%gh-ic%/platform/platform-api/src/com/intellij/ui/tabs/JBTabs.java) 是一个标签控件的实现，用于编辑器标签和少数其他组件。
它与标准 Swing 选项卡相比外观和感觉有显著不同，并且在 macOS 平台上看起来不够原生，
因此开发人员需根据实际情况选择更合适的选项卡控件。

### 工具栏 {id="toolbars"}

请参阅 [](toolbar.md) 中的用户界面指南以获取概览。

[](action_system.md#buildingToolbarPopupMenu) 涵盖了基于 `AnAction` 的工具栏创建。
