<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 创建通知气泡

<tldr>

**UI 规范**：[](balloon.md)

**产品帮助**：[通知](https://www.jetbrains.com/help/idea/notifications.html)

**视频概览**：[通知气泡](https://www.youtube.com/watch?v=e0ietjbbTms)

</tldr>

<link-summary>使用通知气泡在不打断开发流程的情况下展示相关信息。</link-summary>

有时需要在不打断开发者工作流的情况下显示相关信息。
最通用的方法是使用 *通知气泡*。
它们向用户传达与项目或 IDE 相关的事件或系统状态。

要显示通知，需提供两个要素。
首先，一个通知组，作为可配置的通道。
然后，通知实例本身。

## 通知组 {id="notification-group"}

在插件描述文件中声明一个通知组作为扩展。
使用 [`com.intellij.notificationGroup`](https://jb.gg/ipe?extensions=com.intellij.notificationGroup) 扩展点进行注册。
设置显示类型为 `BALLOON` 常量。
然后提供一个可读的用户标识符。

```xml
<extensions defaultExtensionNs="com.intellij">
   <notificationGroup id="Bagel" displayType="BALLOON" />
</extensions>
```

> 一个好的 ID 完成这个短语：“本组的通知向用户传达……”。
> 请参阅 [用户界面指南，以获取命名规范的更多建议](balloon.md#naming-a-notification-group)。
>
{style="tip"}

## 时间线通知 {id="timeline-notification"}

接下来，创建一个新的 [`Notification`](%gh-ic%/platform/ide-core/src/com/intellij/notification/Notifications.java) 实例。
构造函数接受三个参数：

1. 通知组 ID
2. 内容文本
3. 类型（控制显示的图标）

使用 `notify` 方法，并传入当前项目以在关联的窗口中显示通知。

```kotlin
Notification("Bagel", "Bagel was eaten", NotificationType.INFORMATION)
   .notify(e.project)
```

> 使用 [Plugin DevKit](https://plugins.jetbrains.com/plugin/22851-plugin-devkit/) 获取通知组标识符的代码提示。
>
{style="tip"}

默认情况下，通知是 *定时* 的，将在 10 秒后自动消失。
然而，它会保留在 <control>Notifications</control> 工具窗口的 *时间线* 部分，直到被清除。

## 配置通知 {id="configuring-notifications"}

通知在 <ui-path>Settings | Appearance & Behavior | Notifications</ui-path> 中进行配置。
观察 <control>Bagel</control> 通知组，其中 <control>Popup type</control> 设置为 <control>Balloon</control>，且 <control>Show in tool window</control> 被勾选。

请参阅 [通知 产品帮助](https://www.jetbrains.com/help/idea/notifications.html#notifications_tool_window) 以获取具体的用户可见选项。

## 通知图标 {id="notification-icons"}

根据 [通知严重性](balloon.md#message-severity) 自定义通知图标。
使用 [`NotificationType`](%gh-ic%/platform/ide-core/src/com/intellij/notification/NotificationType.java) 中的常量。

1. 通用信息：`INFORMATION`。
2. 需要用户操作的中断或事件：`WARNING`。
3. 严重事件或状态：`ERROR`。

尽可能使用插件或功能图标代替 <control>Information</control> 图标。
请参阅 [图标](#icons) 部分以获取更多信息。

## 通知操作 {id="notification-actions"}

通知气泡 [可包含操作](balloon.md#actions)，以链接或按钮的形式呈现。

```kotlin
Notification("Bagel", "Bagel was eaten", NotificationType.INFORMATION)
  .addAction(NotificationAction.createSimpleExpiring("Track calories") {
    // add an action
  })
  .notify(e.project)
```

将 `addAction` 方法与 `createSimpleExpiring` 方法链式调用，后者为操作处理器提供尾随lambda。
当用户点击时，通知会自动消失。
但其仍保留在通知工具窗口中，超链接变为灰色。

### 多个操作 {id="multiple-actions"}

超过两个操作 [会隐藏](balloon.md#number-of-actions) 在一个 <control>More</control> 菜单中。
将最重要的操作放在前面。

## 通知标题和内容 {id="notification-title-and-body"}

为了提供更多上下文，[使用标题和内容](balloon.md#text)。
标题简要描述发生了什么，内容部分解释影响或用户可以采取的措施。
重载的构造函数接受一个额外的字符串作为内容前的标题——那就是标题。

```kotlin
Notification("Bagel", "Bagel was eaten", getBagelCounterMessage(), NotificationType.INFORMATION)
  .notify(e.project)
```

> 通知内容可能包含 HTML 代码，用于展示目的。
>
{style="note"}

## 建议 {id="suggestions"}

在某些情况下，功能需要提示或通知用户采取行动或提供输入。

[*建议*](balloon.md#suggest-an-action-to-configure-a-project-or-an-ide) 将主要操作显示为一个显眼的按钮。
与定时通知不同，建议不会自动消失。
用户必须主动操作并明确关闭它们。
它们的通知组配置为 `STICKY_BALLOON`。

```xml
<notificationGroup id="Bagel File"
                   displayType="STICKY_BALLOON" />
```

要将通知标记为建议，将其建议类型设置为 `true`。

```kotlin
Notification("Bagel File", "Bagel file detected", NotificationType.INFORMATION)
  .setSuggestionType(true)
  // ...
```

建议在 <control>Notifications</control> 工具窗口中有一个专门的区域。

> 一个 `Notification` 具有 `expire` 方法用于显式过期。
>
{style="tip"}

## 工具窗口通知 {id="tool-window-notifications"}

一个 [工具窗口](tool_windows.md) 可以触发一个长时间运行的操作。
例如，<control>Find in Files</control> 操作需要几秒钟时间在大型项目树中搜索字符串，该操作在后台执行。
当没有匹配项时，会显示一个通知气泡。
然而，与通常位置不同，通知气泡直接显示在工具窗口图标旁边。
在插件描述文件中，声明通知组时将显示类型设置为 `TOOL_WINDOW`。
由于通知组的通知明确绑定到特定工具窗口，需在 `toolWindowId` 属性中提供其标识符。

```xml
<notificationGroup
  id="Order in Bakery"
  displayType="TOOL_WINDOW"
  toolWindowId="Bakery"
/>

<toolWindow
  id="Bakery"
  ...
/>
```

`toolWindowId` 与在 `com.intellij.toolWindow` 扩展中声明的 `id` 值相匹配。

在代码中，使用标准的 `Notification.notify` 方法来显示它。

```kotlin
Notification("Order in Bakery", "Bagel is ready", NotificationType.INFORMATION)
  .addAction(NotificationAction.createSimpleExpiring("Eat bagel") {
      // handle 'Eat bagel' link
   })
notification.notify(e.project)
```

这类通知在任意按键输入或鼠标点击时会自动消失。
由于空间限制，通知标题应尽可能简短。
此外，最多使用一个通知操作，该操作将作为超链接显示。
通常，工具窗口通知不需要在 <control>Notifications</control> 工具窗口中显示。
参阅 [对应部分](#notification-balloons-without-entries-in-the-notifications-tool-window) 以了解实现细节。

## 图标 {id="icons"}

[用户界面指南建议](balloon.md#information) 使用插件或功能图标，而不是通用的 _Information_ 图标。
[提供一个图标](icons.md#icons-class) 及其对应的常量。
`Notification.setIcon` 重写了构造函数参数中的图标。

```kotlin
Notification("Bagel", "Bagel was eaten", NotificationType.INFORMATION)
  .setIcon(Icons.Bagel)
  //...
```

## 定位支持 {id="localization"}

通知组标识符不是技术标识符，而是一个可直接映射到 IDE 设置用户界面的人可读字符串。
然而，它支持本地化。

> 请参阅 [内置翻译](providing_translations.md#bundled-translations) 以获取有关目录结构和资源包格式的更多信息。
>
{style="tip"}

请确保插件描述文件声明了一个 [插件资源包](plugin_configuration_file.md#idea-plugin__resource-bundle)：

```xml
<resource-bundle>messages.BagelBundle</resource-bundle>
```

然后声明一个 `key` 元素，其中包含本地化的通知组 ID。

```xml
<notificationGroup id="Bagel File"
  key="bagel.file.notification.group"
  displayType="STICKY_BALLOON" />
```

> `id` 属性是必需的，即使其在默认资源包键中已本地化。
 可选地，在 `bundle` 属性中提供资源包名称，以覆盖来自 `<resource-bundle>` 元素的资源包名称。
>
{style="warning"}

## 配置通知显示设置 {id="configuring-notification-display-settings"}

某些使用场景需要为通知气泡指定特定的显示配置。
请谨慎使用，因为它们可能违背默认用户体验指南。

### 未在通知工具窗口中显示的通知气泡 {id="notification-balloons-without-entries-in-the-notifications-tool-window"}

有时，有些通知不需要记录在 <control>Notification</control> 工具窗口中。
这是工具窗口通知的标准情况。
然而，还有其他使用场景。
一个 <control>Hotswap Reload</control> 操作或一个 <control>Breakpoint Hit</control> 会以通知气泡形式显示，然后完全隐藏。
这样的通知组具有 `isLogByDefault` 属性设置为 `false`。
这与 <control>Show in tool window</control> 选项被禁用相匹配。

### 无通知气泡的 notifications 工具窗口入口 {id="notifications-tool-window-entry-without-a-notification-balloon"}

若要将新条目记录到 <control>Notifications</control> 工具窗口入口中但不显示气泡，需将 `displayType` 配置为 `NONE`。
这与 <control>Popup type</control> 列表被设置为 <control>No popup</control> 相匹配。

## 过时 API {id="obsolete-api"}

以前，有多种 SDK 方法用于通知气泡。
这些方法被认为已过时或过于复杂。

- `NotificationGroup` 被视为内部数据结构。
其工厂方法被替换为 `Notification` 构造函数及后续的构建器方法。
`NotificationGroupManager` 及其 `getNotificationGroup` 方法不再必要，因为通知组的引用通过通知组标识符解析。
- `Notifications.Bus.notify` 方法可以被 `Notification` 实例上的 `notify` 方法替代。
- `NotificationsManager` 被视为内部组件。
其方法应被 `Notification` 中的相应方法替代。

## 总结 {id="summary"}

- 通知组是用户可配置的通知通道。
直接映射到 IDE 设置中的配置项。
- 时间线通知显示 10 秒后自动消失。
主操作以超链接形式显示。
在通知组中使用 `BALLOON` 常量。
- *建议* 需要显式关闭。
主操作以按钮形式显示。
在通知组中使用 `STICKY_BALLON` 常量。
需要在 `Notification` 实例上调用 `setNotificationType(true)`。
建议在 *通知* 工具窗口的专用区域中显示。
- *工具窗口通知* 会直观地指向特定的工具窗口。
主操作以超链接形式显示。
点击或按键操作后会自动消失。
- 使用 `Notification` 创建实例，通过其构建方法进行配置，并使用 `notify` 方法显示通知。

