<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 状态栏组件

<link-summary>通过自定义小部件扩展状态栏，提供关于当前文件、项目、IDE 及类似信息。</link-summary>

<tldr>

**产品帮助**：[状态栏](https://www.jetbrains.com/help/idea/guided-tour-around-the-user-interface.html#status-bar)

</tldr>

IntelliJ 平台允许插件扩展 IDE 状态栏，添加额外的自定义小部件。

状态栏小部件是小型 UI 元素，用于向用户展示当前文件、项目、IDE 及类似场景下的有用信息和设置。
例如，状态栏包含显示当前文件编码或项目当前 VCS 分支的小部件。

由于其显著的展示位置和空间限制，应仅用于那些足够相关、可以“始终”显示的信息或设置。

扩展状态栏以添加新小部件的起点是
[`StatusBarWidgetFactory`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/StatusBarWidgetFactory.java)
接口，该接口在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.statusBarWidgetFactory"/></include> 中注册。
注意：`id` 属性必须在 <path>plugin.xml</path> 注册中提供，并与 `StatusBarWidgetFactory.getId()` 中的值匹配。

如果小部件提供与编辑器文件相关的信息或功能，请考虑扩展
[`StatusBarEditorBasedWidgetFactory`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/wm/impl/status/widget/StatusBarEditorBasedWidgetFactory.kt)
类。

每个小部件工厂从 `createWidget()` 返回一个新的小部件。
为了控制小部件的释放，需实现 `disposeWidget()`。
要释放它，请使用 `Disposer.dispose(widget)`。

任何小部件都必须实现
[`StatusBarWidget`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/wm/StatusBarWidget.kt)
接口表示。

为了复用 IntelliJ 平台的实现，可扩展以下两个类之一：

- [`EditorBasedWidget`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/wm/impl/status/EditorBasedWidget.kt)
- [`EditorBasedStatusBarPopup`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/wm/impl/status/EditorBasedStatusBarPopup.kt)

## `EditorBasedWidget`

`EditorBasedWidget` 是基本的小部件实现。
要实现它，请重写 `ID()`，该方法返回小部件的唯一 ID。
此标识符可能在之后获取小部件实例时是必需的。

使用现有的预定义小部件外观选项：

- `com.intellij.openapi.wm.StatusBarWidget.IconPresentation`

  仅包含图标的小部件。

  示例：
  [`PowerSaveStatusWidgetFactory`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/wm/impl/status/PowerSaveStatusWidgetFactory.java)

- `com.intellij.openapi.wm.StatusBarWidget.TextPresentation`

  仅包含文本的小部件。

  示例：
  [`SkipWindowDeactivationEventsAction`](%gh-ic%/plugins/dev/intellij.dev.core/src/SkipWindowDeactivationEventsAction.kt)

- `com.intellij.openapi.wm.StatusBarWidget.MultipleTextValuesPresentation`

  包含文本和弹出菜单的小部件。

  示例：
  [`DvcsStatusWidget`](%gh-ic%/platform/dvcs-impl/src/com/intellij/dvcs/ui/DvcsStatusWidget.java)

> 注意，它们不能组合使用，例如无法同时获得图标和文本。
>
{style="note"}

要使用所选外观，请返回一个实现上述接口之一的类，该接口来自 `getPresentation()`。

要创建包含自定义内容的小部件，它应实现
[`CustomStatusBarWidget`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/wm/CustomStatusBarWidget.java)
接口表示。
重写 `getComponent()` 以返回用于显示的自定义小部件组件。

示例：
[`MemoryUsagePanel`](%gh-ic%/platform/platform-impl/src/com/intellij/openapi/wm/impl/status/MemoryUsagePanel.java)

## `EditorBasedStatusBarPopup`

`EditorBasedStatusBarPopup` 是所有具有包含操作列表弹出菜单的小部件的基础。
例如，当前文件的编码控件。

要显示的组件由 `createComponent()` 返回。
每次控件更新时，IDE 调用 `updateComponent()` 来更新该组件。
在 `updateComponent()` 的实现中，描述控件如何根据当前状态进行变化。

实现 `getWidgetState()` 以返回控件的当前状态。
此状态将在控件更新时传递给 `updateComponent()`。
该方法接受当前在编辑器中打开的文件。
为了创建自定义状态类，需继承 `EditorBasedStatusBarPopup.WidgetState.WidgetState`。

实现 `ID()` 并返回控件的唯一 ID。
此标识符可能在之后获取小部件实例时是必需的。

实现 `createInstance()` 并返回新的控件实例。

最后，实现 `createPopup()` 方法，该方法返回当控件被点击时将显示的 [弹出窗口](popups.md)。

可通过 `registerCustomListeners()` 注册自定义监听器，以接收控件更新通知。

要更新一个组件，使用 `update()`。

## 在 LightEdit 模式下显示组件 {id="showing-widget-in-lightedit-mode"}

默认情况下，组件不会在 [LightEdit](https://www.jetbrains.com/help/idea/lightedit-mode.html) 模式下显示。
要显示一个组件，需在组件工厂中实现
[`LightEditCompatible`](%gh-ic%/platform/core-api/src/com/intellij/ide/lightEdit/LightEditCompatible.java)
在小部件工厂中。

## FAQ

### 如何程序化获取一个组件？ {id="how-to-get-a-widget-programmatically"}

```kotlin
val widget = WindowManager.getInstance().getStatusBar(project)
    .getWidget(MyWidget.ID) as MyWidget

```
