<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 工具窗口

<link-summary>在 IDE 的子窗口中显示额外信息和控件。</link-summary>

<tldr>

**产品帮助**：[工具窗口](https://www.jetbrains.com/help/idea/tool-windows.html)

**UI 规范**：[](tool_window.md)

</tldr>

_工具窗口_ 是 IDE 的子窗口，用于显示信息。
这些窗口通常在主窗口边缘拥有自己的工具栏（称为 _工具窗口栏_）。
这些包含一个或多个 _工具窗口按钮_，用于激活显示在主 IDE 窗口左侧、底部和右侧的面板。

每侧包含两个工具窗口组，即主组和次组，且每次只能激活其中一个工具窗口。

每个工具窗口可以显示多个选项卡（或在 API 中称为“内容”）。
例如，<control>Run</control> 工具窗口为每个活动的运行配置显示一个选项卡，而与版本控制相关的工具窗口则根据项目中使用的版本控制系统显示一组固定的选项卡。

在插件中使用工具窗口主要有两种场景。
使用 [声明式配置](#declarative-setup) 时，工具窗口按钮始终可见，用户可随时激活它并与其他插件功能进行交互。
另外，使用 [程序化配置](#programmatic-setup)，可以创建工具窗口以显示特定操作的结果，操作完成后可关闭该窗口。

### 声明式配置 {id="declarative-setup"}

工具窗口通过在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中注册，使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.toolWindow"/></include> 完成注册。
扩展点属性指定了显示工具窗口按钮所需的所有数据：

* `id` 属性（必需）对应工具窗口按钮上显示的文本。
为了提供本地化文本，需在 [资源包](plugin_configuration_file.md#idea-plugin__resource-bundle) 中指定匹配的 `toolwindow.stripe.[id]` 消息键（空格请使用 `_` 转义）。

* 工具窗口按钮上显示的 `icon` 文本（参见UI指南中的 [](tool_window.md) 和 [](icons.md)）

* `anchor`，表示工具窗口在屏幕上的显示位置（“left”（默认），“right”或“bottom”）

* `secondary` 属性，指定工具窗口是在主组还是次组中显示

* `factoryClass` 属性（必需），一个实现 [`ToolWindowFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowFactory.kt) 的类。

当用户点击工具窗口按钮时，工厂类的 `createToolWindowContent()` 方法被调用，并初始化工具窗口的 UI。
此过程确保未使用的工具窗口不会在启动时间或内存使用上造成开销：如果用户未与工具窗口交互，则不会加载或执行任何插件代码。

#### 条件显示 {id="conditional-display"}

如果插件的工具窗口不应在所有项目中显示，插件可以提供相应的条件。

<tabs>

<tab title="2023.3+">

在 Kotlin 中实现挂起 `ToolWindowFactory.isApplicableAsync(Project)`。

</tab>

<tab title="早期版本">

实现 `ToolWindowFactory.isApplicable(Project)`。

</tab>

</tabs>

> 条件仅在项目加载时评估一次。

为了在用户工作时动态显示和隐藏工具窗口，请使用 [程序化配置](#programmatic-setup) 进行工具窗口注册。

### 程序化配置 {id="programmatic-setup"}

对于仅在调用特定操作后才显示的工具窗口，请使用 [`ToolWindowManager.registerToolWindow(String, RegisterToolWindowTaskBuilder)`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt)。

在调度与工具窗口相关的EDT任务时，始终使用 [`ToolWindowManager.invokeLater()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt) 而不是“普通”的 `Application.invokeLater()`（参阅 [](threading_model.md)）。

## 内容（选项卡） {id="contents-tabs"}

显示多个工具窗口的内容需要访问 [索引](indexing_and_psi_stubs.md)。
因此，在构建索引期间，默认情况下工具窗口会被禁用，除非 `ToolWindowFactory` 被标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

如前所述，工具窗口可以包含多个内容（选项卡）。
为了管理工具窗口的内容，请调用 [`ToolWindow.getContentManager()`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/wm/ToolWindow.java)。
为了添加一个 [`Content`](%gh-ic%/platform/ide-core/src/com/intellij/ui/content/Content.java)（选项卡），首先通过调用 `ContentManager.getFactory().createContent()` 创建它，
然后使用 `ContentManager.addContent()` 将其添加到工具窗口中。
通过 `Content.setPreferredFocusableComponent()` 设置首选焦点组件。
使用 `Content.setDisposer()` 注册一个关联的 `Disposable`（参阅 [](disposers.md)）。

参阅 [`SimpleToolWindowPanel`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/SimpleToolWindowPanel.java) 作为便捷的基类，
支持 [工具栏](action_system.md#buildingToolbarPopupMenu) 以及垂直或水平布局。

### 关闭标签页 {id="closing-tabs"}

插件可以控制用户是否被允许关闭标签页，是全局控制，还是按内容单独控制。
前者通过将 `canCloseContents` 参数传递给 `registerToolWindow()` 函数，或在 `canCloseContents="true"` 中指定 <path>plugin.xml</path> 来实现。
默认值为 `false`；对 `ContentManager` 内容调用 `setClosable(true)` 将被忽略，除非显式设置了 `canCloseContents`。

如果在一般情况下允许关闭标签页，插件可以通过调用 [`Content.setCloseable(false)`](%gh-ic%/platform/ide-core/src/com/intellij/ui/content/Content.java) 来禁用特定标签页的关闭。

## 工具窗口常见问题 {id="tool-window-faq"}

### 访问工具窗口 {id="accessing-tool-window"}

使用 [`ToolWindowManager.getToolWindow()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt) 指定用于 [注册](#declarative-setup) 的 `id`。

### 工具窗口通知 {id="tool-window-notification"}

为工具窗口显示气泡通知可以这样做：
- [注册通知](notification_balloons.md#tool-window-notifications) 用于特定的工具窗口
- 通过调用 [`ToolWindowManager.notifyByBalloon()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt)

### 事件 {id="events"}

项目级主题 [`ToolWindowManagerListener`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ex/ToolWindowManagerListener.java) 允许监听工具窗口注册/显示事件（参见 [](plugin_listeners.md)）。

## 示例插件 {id="sample-plugin"}

为了明确如何开发创建工具窗口的插件，请参阅 toolWindow 示例插件，该插件位于 [代码示例](%gh-sdk-samples-master%/tool_window)。

请参阅 [](code_samples.md) 了解如何设置和运行插件。

该插件创建了 <control>Sample Calendar</control> 工具窗口，用于显示系统日期、时间及时区。
当打开时，该工具窗口类似于以下屏幕：

![示例日历](sample_calendar.png){width="403"}

## 测试 {id="testing"}

对工具窗口的一种测试方法是实现 [UI 集成测试](integration_tests_ui.md)。
一个端到端示例，演示如何安装插件、激活其工具窗口并检查其界面，请参阅 [插件 UI 测试示例](integration_tests_ui.md#plugin-ui-test-example)。

在 UI 测试中获取工具窗口，请使用 [`IdeaFrameUI.toolWindow()`](%gh-ic%/platform/remote-driver/test-sdk/src/com/intellij/driver/sdk/ui/components/common/IdeaFrameUiExt.kt)。
