<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 通知用户

<link-summary>在不打断用户工作流程的情况下，通过显示需要确认的模态消息框来通知用户错误、操作状态或其他事件。</link-summary>

<tldr>

**UI 规范**：[](notification_types.md)

</tldr>

一个核心设计原则是避免使用模态消息框来通知用户关于错误或其他需要用户关注的情况。
作为替代方案，IntelliJ 平台提供了多种非模态通知 UI 选项。

### 对话框 {id="dialogs"}

<tldr>

**UI 规范**：[](validation_errors.md)

</tldr>

在对话框中工作时，当按下 <control>OK</control> 按钮时，请不要检查输入的有效性，并通过模态对话框通知用户输入数据无效。
相反，请使用
[`DialogWrapper.doValidate()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java)
如 [对话框](dialog_wrapper.md#input-validation) 部分所述。

### 编辑器提示 {id="editor-hints"}

对于从编辑器中调用的操作（例如重构、导航操作以及各种代码洞察功能），最好通过使用 [`HintManager`](%gh-ic%/platform/platform-api/src/com/intellij/codeInsight/hint/HintManager.java) 来通知用户无法执行该操作。

其 `showErrorHint()` 方法会在编辑器上方显示一个浮动弹出窗口，当用户在编辑器中开始执行其他操作时，该窗口会自动隐藏。
其他 [`HintManager`](%gh-ic%/platform/platform-api/src/com/intellij/codeInsight/hint/HintManager.java) 方法可用于在编辑器上显示其他类型的非模态通知提示。

### 编辑器横幅 {id="editor-banner"}

<tldr>

**UI 规范**：[](banner.md)

</tldr>

在文件编辑器顶部显示的通知是请求用户执行重要操作的绝佳方式，否则若被忽略将影响其使用体验（例如缺少 SDK，需要用户输入的项目配置）。

注册 [`EditorNotificationProvider`](%gh-ic%/platform/platform-api/src/com/intellij/ui/EditorNotificationProvider.java) 的实现。
使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.editorNotificationProvider"/></include>。
如果不需要访问索引，可以将该方法标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

常见的 UI 实现是 [`EditorNotificationPanel`](%gh-ic%/platform/platform-api/src/com/intellij/ui/EditorNotificationPanel.java)。

### “知道了”通知 {id="gotIt"}

{id="gotIt"}

<tldr>

**UI 规范**：[](got_it_tooltip.md)

</tldr>

用于通过 [`GotItTooltip`](%gh-ic%/platform/platform-impl/src/com/intellij/ui/GotItTooltip.kt) 强调重要新功能或变更。

### 通知气泡 {id="balloons"}

{id="balloons"}

显示非模态通知的最通用方式是使用 [通知气泡](notification_balloons.md)。
