<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 用户界面组件

<link-summary>IntelliJ 平台提供的用户界面组件简介。</link-summary>

<tldr>

**UI 规范**：[概述](ui_guidelines_welcome.topic)

</tldr>

IntelliJ 平台包含大量自定义 [Swing](https://en.wikipedia.org/wiki/Swing_(Java)) 组件。
在插件中使用这些组件，将确保插件在外观和行为上与 IDE 其他部分的界面保持一致，并且通常相比使用默认 Swing 组件可减少代码量。
使用检查 <ui-path>Plugin DevKit | Code | Undesirable class usage</ui-path> 来突出显示平台提供的替换组件。

<snippet id="inspectingExistingUI">

> 使用 [UI 检查器](internal_ui_inspector.md) 来定位底层的 Swing 组件实现，或在运行时检查现有 UI。
>
{title="检查现有界面"}

</snippet>

> [对话框](dialog_wrapper.md) 或 [设置](settings.md) 等 UI 表单应使用 [Kotlin UI DSL](kotlin_ui_dsl.md)（IntelliJ 平台 2021.3 及更高版本）。
>
> 使用 _UI Designer_ 插件配合 Kotlin 是 [不支持](https://youtrack.jetbrains.com/issue/KTIJ-791)。
>
{style="note"}

请参阅 [](writing_short.md) 中的 UI 指南，关于编写与 UI 相关的文本。

在使用 [Figma](https://www.figma.com) 设计 UI 时，请参阅 [](UI_kit.md)。

以下组件尤为值得关注：

* 菜单和工具栏是使用 [](action_system.md) 构建的。
* [](tool_windows.md)
* [](dialog_wrapper.md)
* [](popups.md)
* [](informing_users.md)
  * [](notification_balloons.md)
* [](file_and_class_choosers.md)
* [](editor_components.md)
* [](lists_and_trees.md)
* [](status_bar_widgets.md)
* 表格（TableView）（待定）
* 拖放辅助工具（待定）
* [](misc_swing_components.md)

参阅 [](ui_faq.md)。

<include from="snippets.topic" element-id="missingContent"/>
