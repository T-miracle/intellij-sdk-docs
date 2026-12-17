<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 内部操作 – UI 检查器

<web-summary>
探索 UI 检查器工具，以检查 IDE 用户界面组件的属性。
学习如何使用它来检查、查找代码位置，并获取特定组件属性的详细信息。
</web-summary>

<link-summary>UI 检查器允许检查运行中的 IDE 实例中任何 UI 组件的属性。</link-summary>

_UI 检查器_ 是一个用于查询 IDE 用户界面元素并获取每个元素内部描述的工具。

<include from="internal_actions_intro.md" element-id="enable_internal_mode_tip"></include>

## 使用 UI 检查器 {id="using-the-ui-inspector"}

将光标定位在 UI 元素上，并在点击左键时按 <shortcut>Ctrl+Alt</shortcut>（在 macOS 上为 <shortcut>Ctrl+Option</shortcut>）可显示 Swing 组件的属性。

例如，要获取工具栏中 <control>Build Project</control> 按钮“锤子”图标的信息（绿色高亮部分），将鼠标悬停在图标上，然后按住 <shortcut>Ctrl/Cmd+Alt</shortcut> 并点击鼠标。

_UI 检查器_ 显示图标详情：

![内部图标信息](internal_ui_inspector_icon_info.png)

## `added-at` 属性 {id="added-at-property"}

有时，仅检查复杂组件的属性不足以理解该组件是如何创建和配置的。
_UI 检查器_ 提供了查找所选组件被添加位置的功能，这使得更轻松地了解可以使用哪些 API 来构建具有类似复杂度的自定义组件。

为了找到组件被添加的位置，选择 <control>added-at</control> 属性以显示调用堆栈：

![添加时间的堆栈跟踪](internal_ui_inspector_added_at.png)

## 特定组件属性 {id="specific-component-properties"}

IntelliJ 平台中使用的各种组件会暴露额外的属性。
这些信息有助于定位底层实现、相关操作等。

自定义的 Swing 组件也可以通过 [`UiInspectorContextProvider`](%gh-ic%/platform/platform-api/src/com/intellij/internal/inspector/UiInspectorContextProvider.java) 或其专用子类提供额外属性。

### 编辑器 {id="editor"}

| 类型                                                                                                                                           | 属性                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| <p>[`ActiveGutterRenderer`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/markup/ActiveGutterRenderer.java)<br/>(2023.1+)</p> | <p><control>Clicked Renderer (Class)</control> - `ActiveGutterRenderer` 实例/类</p>                                                                                                                                                                                                                                                                                                                                                                    |
| <p>[`GutterIconRenderer`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/editor/markup/GutterIconRenderer.java)<br/>(2023.1+)</p>     | <p><control>Clicked Renderer (Class)</control> - `GutterIconRenderer` 实例/类 </p><p><control>Accessible Name</control> - `GutterIconRenderer.getAccessibleName()`</p><p><control>Icon</control> - `GutterIconRenderer.getIcon()`</p><p><control>Marker Info - Element / Navigation Handler</control> - [`LineMarkerInfo.getElement() / getNavigationHandler()`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/daemon/LineMarkerInfo.java)</p> |
| [`GutterMark`](%gh-ic%/platform/editor-ui-api/src/com/intellij/codeInsight/daemon/GutterMark.java)                                             | <p><control>gutter renderer</control> - [`GutterMark`](%gh-ic%/platform/editor-ui-api/src/com/intellij/codeInsight/daemon/GutterMark.java) 实现</p>                                                                                                                                                                                                                                                                                                 |
| <p>[`Inlay`](inlay_hints.md)<br/>(2023.1+)</p>                                                                                                 | <p><control>Inlay Renderer (Class)</control> - `Inlay.getRenderer()` 实例/类 </p><p><control>Inlay Gutter Renderer</control> - `Inlay.getGutterIconRenderer()`</p><p><control>Inlay Properties</control> - `Inlay.getProperties()`</p>                                                                                                                                                                                                                  |
| [`IntentionAction`/`QuickFix`](code_inspections_and_intentions.md)                                                                             | <p><control>intention action</control>/<control>quick fix</control> - [`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java) / [`QuickFix`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInspection/QuickFix.java) 实现</p>                                                                                                                                                           |

### 操作 {id="action"}

| 类型                                | 属性                                                                                                                                                                                                                                                          |
|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`AnAction`](action_system.md)      | <p><control>Action</control> - [`AnAction`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java) 实现 </p><p><control>Action ID</control> - 操作 `id`</p><p><control>Action Plugin ID</control> - 贡献插件</p> |
| [`ActionToolbar`](action_system.md) | <p><control>Toolbar Group</control> - 操作组 ID</p><p><control>All Toolbar Groups</control> - 包含的操作组 ID</p><p><control>Target component</control> - `ActionToolbar.setTargetComponent()`</p>                                                 |

### IDE 与 UI 组件 {id="ide-and-ui-components"}

| 类型                                 | 属性                                                                                                                                                                                                                                              |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`DialogWrapper`](dialog_wrapper.md) | <control>dialogWrapperClass</control> - [`DialogWrapper`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/DialogWrapper.java) 实现                                                                                                  |
| [`ToolWindow`](tool_windows.md)      | <p><control>Tool Window ID</control> - `id`</p><p><control>Tool Window Icon</control> - `icon`</p><p><control>Tool Window Factory</control> - [`ToolWindowFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowFactory.kt)</p> |
| [`Tree`](lists_and_trees.md)         | <control>treeModelClass</control> - `javax.swing.tree.TreeModel` 实现                                                                                                                                                                         |

## 检查设置 {id="inspecting-settings"}

在 [内部模式](enabling_internal.md) 中启用 <ui-path>Internal Actions | UI | Debugging Info in UI</ui-path> (2024.2+) (早期版本为 <ui-path>View | Appearance | Details in Tree View</ui-path>) 以在树形结构中显示设置页面 `id`。

检查 <control>Settings</control> 对话框时，部分额外属性可用（2023.1+）。

> _UI Inspector_ 必须在打开 <control>Settings</control> 对话框之后才被调用。

| <p>设置页面 </p><p> 参考</p>                                                                                             | 属性                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| <p>_所有设置_</p><p>[](settings_guide.md)</p>                                                                                | <p><control>Configurable class</control> - [`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java) 实现 </p><p><control>Configurable ID</control> - `id` 属性 </p><p><control>Configurable weight</control> - `groupWeight` 属性</p>                                                                                                                                                                                                                                                                                                                                                                                                                            |
| <p><ui-path>Editor &#124; Color Scheme</ui-path></p><p>[](syntax_highlighting_and_error_highlighting.md#text-attributes-key)</p> | <p><control>Text Attributes Key</control> - [`TextAttributesKey`](%gh-ic%/platform/core-api/src/com/intellij/openapi/editor/colors/TextAttributesKey.java) 外部名称</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| <p><ui-path>Editor &#124; File Types</ui-path></p><p>[](registering_file_type.md)</p>                                            | <p><control>FileTypeID</control> - `FileType.getName()`</p><p><control>FileType Class</control> - [`FileType`](%gh-ic%/platform/core-api/src/com/intellij/openapi/fileTypes/FileType.java) 实现</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| <p><ui-path>Editor &#124; Inspections</ui-path></p><p>[](code_inspections.md)</p>                                                | <p><control>Inspection key</control> - 检查 `id`</p><p><control>Inspection tool class</control> - 检查实现</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| <p><ui-path>Editor &#124; Inlays</ui-path></p><p>[](inlay_hints.md)</p>                                                          | <p><control>Inlay Group Key</control> - [`InlayGroupSettingProvider.getGroup().key`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hints/settings/InlayGroupSettingProvider.kt)</p><p><control>Inlay Group Key</control> - [`InlayGroup.key`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hints/InlayHintsProvider.kt)</p><p><control>Inlay Provider Model ID</control> - [`InlayProviderSettingsModel.id`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hints/settings/InlayProviderSettingsModel.kt)</p><p><control>Inlay ImmediateConfigurable ID</control> - [`ImmediateConfigurable.Case.id`](%gh-ic%/platform/lang-api/src/com/intellij/codeInsight/hints/InlayHintsProvider.kt)</p> |
| <p><ui-path>Editor &#124; Intentions</ui-path></p><p>[](code_intentions.md)</p>                                                  | <p><control>Intention Class</control> - [`IntentionAction`](%gh-ic%/platform/analysis-api/src/com/intellij/codeInsight/intention/IntentionAction.java) 实现 </p><p><control>Intention description directory</control> - `<descriptionDirectoryName>`</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| <p><ui-path>Plugins</ui-path></p><p>[](plugin_configuration_file.md)</p>                                                         | <p><control>Plugin ID</control> - 插件 `<id>`</p><p><control>Plugin Dependencies</control> - 依赖插件的 ID</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

## 可访问性检查 {id="accessibility-checks"}

自 2025.2 起，_UI Inspector_ 包含 <control>Show Accessibility Issues</control> 按钮，可启用针对常见可访问性问题的检查，类似于浏览器工具（如 Google Chrome Lighthouse）或应用程序（如 Windows 可访问性洞察）。
这些问题通常在 UI 中不可见，但仍然可能阻止依赖辅助技术（如屏幕阅读器或语音控制）的用户与 UI 交互。

对于每个问题，属性表中的受影响值包含一个描述，说明其影响内容及修复方法。

![可访问性检查](internal_ui_inspector_accessibility_checks.png)

> 参阅 [可访问性指南](accessibility.md) 以了解更多关于可访问性最佳实践的信息。
