<!-- Copyright 2000-2024 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 工具窗口

<link-summary>在IDE的子窗口中展示额外的信息和控件</link-summary>

<tldr>

**帮助：**[Tool windows](https://www.jetbrains.com/help/idea/tool-windows.html)

**UI指南：**[](tool_window.md)

</tldr>

_工具窗口_ 是IDE用来展示信息的子窗口。
这些窗口通常在主窗口的边缘有自己的工具栏（称为 _窗口工具栏_，_Tool window bars_），其中包含一个或多个 _工具窗口按钮_ (_Tool window buttons_)，这些按钮会激活窗口，而窗口会显示在主窗口的左边、底边或右边。

每一边都有两个工具窗口分组，第一组(primary)和第二组(secondary)，每一组在同一时间内只能显示一个工具窗口。

每个窗口都能显示多个标签页（在API中被称为“contents”）。
例如，<control>运行</control>窗口为每一个正在运行的配置显示一个标签页，而版本控制相关的窗口则根据项目使用的版本控制系统显示一组固定的标签页。

在插件中使用工具窗口有两种方法。
使用[声明式配置](#declarative-setup)，这样工具窗口按钮则永远可见，用户可以随时激活它并使用插件的功能。
另一种方式是[编程式配置](#programmatic-setup)，这样工具窗口可以显示某个特定操作的结果，并能在操作完成后关闭。

### 声明式配置 {id="declarative-setup"}

使用扩展点`com.intellij.toolWindow`在<path>[plugin.xml](plugin_configuration_file.md)</path>中注册工具窗口。
该扩展点的属性指定了显示工具窗口按钮的必要数据：

* 与展示在按钮上的文字相关的工具窗口的`id`（必需）
可以通过在[resource bundle](plugin_configuration_file.md#idea-plugin__resource-bundle)中指定相应的翻译键`toolwindow.stripe.[id]`（将空格替换为`_`）来进行本地化（代码洞察在2020.3及之后的版本中可用）。

* 显示在按钮上的`icon`（13×13像素，灰色纯色，参见UI指南中的[](tool_window.md)和[](icons.md)）

* `anchor`属性，指定窗口停靠位置（“left”（默认），“right”或“bottom”）

* `secondary`属性，指定窗口展示在第一组还是第二组

* `factoryClass`属性（必需），由[`ToolWindowFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowFactory.kt)扩展来的工厂类。

当用户按下工具窗口按钮时，工厂类的`createToolWindowContent()`方法被调用，并初始化窗口界面。
这确保了没有用的工具窗口不会产生启动时间和内存上的开销；如果用户不与该窗口交互，则相关的代码不会被加载或调用。

#### 选择性显示

如果该工具窗口不适用于所有项目：

<tabs>

<tab title="2023.3 and later">

实现`ToolwindowFactory.isApplicableAsync(Project)`。

</tab>

<tab title="2021.1 and later">

实现`ToolwindowFactory.isApplicable(Project)`。

</tab>

<tab title="2019.3 and earlier">

在<path>plugin.xml</path>中将属性`conditionClass`绑定到实现了[`Condition<Project>`](%gh-ic%/platform/util/src/com/intellij/openapi/util/Condition.java)的类上（可以与`ToolWindowFactory`的实现是同一个类）。

</tab>

</tabs>

注意，该条件只会在项目加载时判断一次。
如果要在用户工作时动态地显示、隐藏工具窗口，请使用[编程式配置](#programmatic-setup)来注册窗口。

### 编程式配置 {id="programmatic-setup"}

对于仅在特定操作后才展示的工具窗口，请使用[`ToolWindowManager.registerToolWindow(String,RegisterToolWindowTaskBuilder)`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt)。

在计划与工具窗口相关的EDT事件时，请始终使用[`ToolWindowManager.invokeLater()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt)，而不是“普通的”`Application.invokeLater()`。

## Contents（标签页）

显示多个工具窗口的内容时需要使用[文件索引](indexing_and_psi_stubs.md)。
因此，除非`ToolWindowFactory`工厂类被标记为[dumb aware](indexing_and_psi_stubs.md#DumbAwareAPI)，工具窗口在构建索引时会被禁用。

正如先前提到的，工具窗口可以包含多个标签页。
调用[`ToolWindow.getContentManager()`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/wm/ToolWindow.java)来管理工具窗口的内容。
要添加标签页，首先调用[`ContentManager.getFactory().createContent()`](%gh-ic%/platform/ide-core/src/com/intellij/ui/content/ContentManager.java)创建它，再调用[`ContentManager.addContent()`](%gh-ic%/platform/ide-core/src/com/intellij/ui/content/ContentManager.java)将其添加到工具窗口中。
调用`Content.setDisposer()`注册相关的`Disposable`（参考[](disposers.md)）。

[`SimpleToolWindowPanel`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/ui/SimpleToolWindowPanel.java)是一个方便的基类，支持[工具栏](basic_action_system.md#buildingToolbarPopupMenu)和垂直或水平布局。

### 关闭标签页

插件可以决定用户能否全部或部分关闭标签页。
前者可以通过向`registerToolWindow()`中传递`canCloseContents`参数，或在<path>plugin.xml</path>中指定`canCloseContents="true"`做到。
默认值为`false`；通过`ContentManager`调用`setClosable(true)`会被忽略，除非`canCloseContents`被显式地设置。

如果允许关闭标签页，插件可以通过[`Content.setCloseable(false)`](%gh-ic%/platform/ide-core/src/com/intellij/ui/content/Content.java)来阻止某个特定标签页被关闭。

## 工具窗口FAQ

### 访问工具窗口

调用[`ToolWindowManager.getToolWindow()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt)，并指定[注册](#declarative-setup)时的`id`。

### 工具窗口消息

可以通过[`ToolWindowManager.notifyByBalloon()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/ToolWindowManager.kt)为给定的窗口显示消息。

### 事件

项目级别的[`ToolWindowManagerListener`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/wm/ex/ToolWindowManagerListener.java)允许你监听工具窗口的注册、显示事件（参考[](plugin_listeners.md)）。

## 示例插件

为了弄清如何创建工具窗口，请参考[示例](%gh-sdk-samples-master%/tool_window)中的**工具窗口**样例。

关于如何配置并运行示例插件，请参考[](code_samples.md)。

该插件创建了一个<control>Sample Calendar</control>工具窗口，可以显示系统日期、时间以及时区。
打开后，看起来应该是这样的：

![Sample Calendar](sample_calendar.png){width="403"}
