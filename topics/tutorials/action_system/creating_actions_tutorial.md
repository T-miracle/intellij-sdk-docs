<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 创建操作

<link-summary>实现并注册自定义操作。</link-summary>

插件可以为现有的 IDE 菜单和工具栏添加操作，也可以添加新的菜单和工具栏。
IntelliJ 平台在响应用户与 IDE 的交互时，会调用插件的操作。
然而，插件的操作必须首先被定义并注册到 IntelliJ 平台中。

使用 SDK 示例代码 [`action_basics`](%gh-sdk-samples-master%/action_basics)，本教程将演示创建插件操作的步骤。

## 创建自定义操作 {id="creating-a-custom-action"}

自定义操作扩展 [`AnAction`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java)。
扩展该类的类应重写 `AnAction.update()`，并必须重写 `AnAction.actionPerformed()`。
* `update()` 方法实现了启用或禁用操作的代码。
* `actionPerformed()` 方法实现了当用户调用操作时执行的代码。
* 当目标为 IntelliJ 平台 2022.3 或更高版本时，必须实现 `AnAction.getActionUpdateThread()`

以示例说明，[`PopupDialogAction`](%gh-sdk-samples-master%/action_basics/src/main/java/org/intellij/sdk/action/PopupDialogAction.java) 为 `action_basics` 代码示例重写了 `AnAction`。

```java
public class PopupDialogAction extends AnAction {

  @Override
  public void update(@NotNull AnActionEvent event) {
    // Using the event, evaluate the context,
    // and enable or disable the action.
  }

  @Override
  public void actionPerformed(@NotNull AnActionEvent event) {
    // Using the event, implement an action.
    // For example, create and show a dialog.
  }

  // Override getActionUpdateThread() when you target 2022.3 or later!

}
```

> `AnAction` 的实现不包含任何类字段。
> 此限制可防止内存泄漏。
> 关于原因的更多详情，请参阅 [](action_system.md#action-implementation)。
>
{style="warning"}

在当前阶段，`update()` 隐式默认始终启用该操作。
`actionPerformed()` 的实现本身不执行任何操作。
这些方法在 [](#developing-the-anaction-methods) 部分中已完整实现。

在完善这些方法之前，为了完成该最小实现，`PopupDialogAction` 必须被注册到IntelliJ平台。

## 注册自定义操作 {id="registering-a-custom-action"}

操作是通过在代码中声明或在 [插件配置文件](plugin_configuration_file.md) 的 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 部分中声明来注册的。
本节描述如何使用 IDE工具——<control>New Action</control> 表单——向 <path>plugin.xml</path> 文件中添加声明，然后手动调整注册属性。
关于操作注册的更详细说明，请参阅本指南的 [](action_system.md#registering-actions) 部分。

### 使用新操作表单注册操作 {id="registering-an-action-with-the-new-action-form"}

为了注册 `PopupDialogAction` 并设置其基本属性，请调用 <control>Register Action</control> 快速修复功能。
要执行此操作，可以将鼠标悬停在 `PopupDialogAction` 类名上并点击快速修复链接，或者将光标定位到类名处，按 <shortcut>Alt+Enter</shortcut>，然后选择快速修复选项。

填写 <control>New Action</control> 表单以设置 `PopupDialogAction` 的参数：

![新的操作](new_action.png){width="800"}

表单中的字段包括：

* <control>Action ID</control>- 每个操作都必须具有唯一的 [ID](plugin_configuration_file.md#idea-plugin__actions__action)。
  如果该操作类仅在 IDE 用户界面的一个位置使用，则其完全限定类名（FQN）是一个良好的默认 ID。
  如果在多个位置使用操作类，则需要对 ID 进行处理，例如为每个 ID 添加后缀到 FQN 上。
* <control>Class Name</control>- 操作的 FQN 实现类。
  如果同一操作在 IDE 用户界面的多个位置被使用，可以复用其实现的全限定名（FQN），但需使用不同的 _Action ID_。
* <control>Name</control> - 菜单中显示的文本。
* <control>Description</control> - 显示的提示文本。
* <control>Add to Group</control> - 将该操作添加到的操作组——菜单或工具栏。
  在组列表上点击并输入文本将触发搜索，例如 "ToolsMenu"。
* <control>Anchor</control> - 该菜单操作在 <ui-path>Tools</ui-path> 菜单中的位置，相对于该菜单内的其他操作。

在这种情况下，`PopupDialogAction` 将出现在 <ui-path>Tools</ui-path> 菜单中，位于顶部，且无快捷键。

完成 <control>New Action</control> 表单并应用更改后，插件的 <path>plugins.xml</path> 文件中的 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 部分将包含：

```xml
<actions>
  <action
      id="org.intellij.sdk.action.PopupDialogAction"
      class="org.intellij.sdk.action.PopupDialogAction"
      text="Popup Dialog Action"
      description="SDK action example">
    <add-to-group group-id="ToolsMenu" anchor="first"/>
  </action>
</actions>
```

[`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) 元素声明：
- <control>Action ID</control> (`id`)
- <control>Class Name</control> (`class`)
- <control>Name</control> (`text`)
- <control>Description</control>

来自 <control>New Action</control> 表单。

[`<add-to-group>`](plugin_configuration_file.md#idea-plugin__actions__action__add-to-group) 元素声明操作将出现在何处，并与表单中的条目名称相对应。

这种声明已经足够，但关于添加更多属性的详细说明将在下一节中讨论。

### 手动设置注册属性 {id="setting-registration-attributes-manually"}

操作声明可以手动添加到 <path>plugin.xml</path> 文件中。
以下是声明元素和属性的完整列表，详见 [](action_system.md#registering-actions-in-pluginxml)。
属性可以通过从 <control>New Action</control> 表单中选择，或直接在 <path>plugin.xml</path> 文件中编辑注册声明来添加。

[`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) 声明中关于 `PopupDialogAction` 在 `action_basics`[plugin.xml](%gh-sdk-samples-master%/action_basics/src/main/resources/META-INF/plugin.xml) 文件中的声明。
它还包含一个 [`Icon`](icons.md) 属性，并包含声明文本覆盖、键盘和鼠标快捷键，以及操作应添加到哪个菜单组的元素。

完整的声明为：

```xml
<action
    id="org.intellij.sdk.action.PopupDialogAction"
    class="org.intellij.sdk.action.PopupDialogAction"
    text="Action Basics Plugin: Popup Dialog Action"
    description="SDK action example"
    icon="SdkIcons.Sdk_default_icon">
  <override-text place="MainMenu" text="Popup Dialog Action"/>
  <keyboard-shortcut
      keymap="$default"
      first-keystroke="control alt A"
      second-keystroke="C"/>
  <mouse-shortcut
      keymap="$default"
      keystroke="control button3 doubleClick"/>
  <add-to-group group-id="ToolsMenu" anchor="first"/>
</action>
```

#### 使用 `override-text` 为操作声明 {id="using-override-text-for-an-action"}

上面的例子使用了 [`override-text`](plugin_configuration_file.md#idea-plugin__actions__action__override-text) 元素，以确保在主菜单结构中任何位置显示较短的文本“Popup Dialog Action”。
否则，会显示默认的、更详细的文本“Action Basics Plugin: Popup Dialog Action”。

> 使用检查 <ui-path>Settings | Editor | Inspections | Plugin DevKit | Code | Component/Action not registered</ui-path> 来报告未注册的操作。

## 测试最小化自定义操作实现 {id="testing-the-minimal-custom-action-implementation"}

在执行上述步骤后，[编译并运行](creating_plugin_project.md#running-the-plugin) 加载插件以查看新创建的操作作为 <ui-path>Tools</ui-path> 菜单项，该菜单项位于主菜单的上下文中：

![注册操作](tools_menu_item_action.png){width="350"}

要查看由 `override-text` 元素声明的替代、更详细的文本，请使用 <ui-path>Help | Find Action...</ui-path> 并搜索“Pop Dialog Action”。
搜索结果显示了在主菜单之外的上下文中的详细菜单文本：

![重写文本显示](find_action.png){width="500"}

从菜单、键盘/鼠标快捷键或 <control>Find Action</control> 中选择操作，在当前阶段不会产生任何效果，因为实现为空。
然而，它确认了新条目出现在 <ui-path>Tools | Pop Dialog Action</ui-path> 和 <ui-path>Help | Find Action...</ui-path> 中。

## 开发 `AnAction` 方法 {id="developing-the-anaction-methods"}

此时，新的操作 `PopupDialogAction` 已注册到 IntelliJ 平台中，并在用户与 IDE <ui-path>Tools</ui-path> 菜单交互时触发 `update()` 和 `actionPerformed()` 方法。
然而，这两个方法均未实现任何实际工作代码。

本节描述如何为这些方法添加有用的代码。
`update()` 方法默认始终启用该操作，这对于中期测试是可接受的。
因此，首先开发 `actionPerformed()`。

### 扩展 `actionPerformed()` 方法 {id="extending-the-actionperformed-method"}

为 `PopupDialogAction.actionPerformed()` 方法添加代码，使该操作能够执行实际功能。
以下代码从 `anActionEvent` 输入参数中获取信息，并构建一个消息对话框。
显示一个通用图标，以及来自调用菜单操作的 `message` 和 `title` 属性。
然而，该方法中的代码可能会影响项目、触发检查、修改文件内容等。

为了演示目的，`AnActionEvent.getData()` 方法会检查 [`Navigatable`](%gh-ic%/platform/core-api/src/com/intellij/pom/Navigatable.java) 对象是否可用。
如果可用，则将所选元素的信息添加到对话框中。

请参阅 [](action_system.md#determining-the-action-context) 以了解如何从 `AnActionEvent` 输入参数中获取信息。

```java
```
{src="action_basics/src/main/java/org/intellij/sdk/action/PopupDialogAction.java" include-symbol="actionPerformed"}

### 扩展 `update()` 方法 {id="extending-the-update-method"}

在 `PopupDialogAction.update()` 中添加代码可以更精细地控制操作的可见性和可用性。
操作的状态和（或）显示形式可以根据上下文动态变化。

> 该方法需要_执行非常迅速_。
> 关于此约束的更多信息，请参阅 [](action_system.md#overriding-the-anactionupdate-method) 中的警告。
>
{style="warning"}

在本示例中，`update()` 方法依赖于一个 `Project` 对象的存在。
此要求意味着用户必须至少打开一个项目，以便 `PopupDialogAction` 可用。
因此，`update()` 方法会在 `Project` 对象未定义的上下文中禁用该操作。

可用性（启用和可见）是在 `Presentation` 对象上设置的。
同时设置启用状态和可见性，即使在主机菜单设置下也能保持一致行为，如 [](action_system.md#grouping-actions) 中所述。

```java
```
{src="action_basics/src/main/java/org/intellij/sdk/action/PopupDialogAction.java" include-symbol="update"}

`update()` 方法在启用 `PopupDialogAction` 之前，并未检查 `Navigatable` 对象是否可用。
此检查是不必要的，因为使用 `Navigatable` 对象在 `actionPerformed()` 中是机会性的。
请参阅 [确定操作上下文](action_system.md#determining-the-action-context) 以了解如何从 `AnActionEvent` 输入参数中获取信息。

### 其他方法的重写 {id="other-methods-overrides"}

`PopupDialogAction` 中的构造函数被重写，但这只是由于该类被用于动态创建菜单操作所导致的副作用。
否则，对于 `AnAction` 不需要重写构造函数。

## 测试自定义操作 {id="testing-the-custom-action"}

编译并运行插件项目后，调用该操作时，对话框将弹出：

![操作执行](action_performed.png){width="800"}
