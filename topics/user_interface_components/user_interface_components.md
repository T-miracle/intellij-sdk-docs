<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# UI组件

<link-summary>介绍由IntelliJ平台提供的UI组件</link-summary>

<tldr>

**UI指南：**[](ui_guidelines_welcome.topic)

</tldr>

IntelliJ平台提供大量自定义的[Swing](https://en.wikipedia.org/wiki/Swing_(Java))组件，使用这些组件可以确保您的插件和IDE的其他UI拥有一致的外观和工作方式，并且相较于默认的Swing组件，通常能减少代码量。
启用检查项<ui-path>Plugin DevKit | Code | Undesirable class usage</ui-path>以高亮显示平台提供的替代组件建议。

<snippet id="inspectingExistingUI">

> 使用[](internal_ui_inspector.md)查看背后的Swing组件实现，或者在运行时检查一个存在的UI。
>
{title="Inspecting existing UI"}

</snippet>

> 外观类似[](dialog_wrapper.md)或[](settings.md)的UI应该使用[Kotlin UI DSL](kotlin_ui_dsl_version_2.md) (IntelliJ平台2021.3+)。
>
> 和Kotlin一起使用 _UI Designer_ 插件是[不受支持](https://youtrack.jetbrains.com/issue/KTIJ-791)的。
>
{style="note"}

关于编写UI相关的文本，请参考UI指南中的[](writing_short.md)。

使用[Figma](https://www.figma.com)设计UI时，请参考[](UI_kit.md)。

以下内容值得留意：

* 使用[](basic_action_system.md)构建菜单和工具栏
* [](tool_windows.md)
* [](dialog_wrapper.md)
* [](popups.md)
* [](notifications.md)
* [](file_and_class_choosers.md)
* [](editor_components.md)
* [](lists_and_trees.md)
* [](status_bar_widgets.md)
* Tables (TableView) (TBD)
* Drag & Drop Helpers (TBD)
* [](misc_swing_components.md)

另请查看[](ui_faq.md)。

<include from="snippets.md" element-id="missingContent"/>
