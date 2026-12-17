<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 操作机制（Action System）

<web-summary>
为菜单和工具栏添加自定义操作。
实现并注册操作，高效处理用户交互。
</web-summary>

<link-summary>将自定义操作添加到基于 IntelliJ 平台的 IDE 菜单和工具栏中。</link-summary>

<tldr>

**产品帮助**：[菜单和工具栏](https://www.jetbrains.com/help/idea/customize-actions-menus-and-toolbars.html)

**UI 规范**：[](toolbar.md)

</tldr>

_操作机制（Action System）_ 允许插件向基于 IntelliJ 平台的 IDE 添加菜单项和工具栏按钮。
例如，其中一个操作类负责 <ui-path>File | Open File...</ui-path> 菜单项和 <control>Open...</control> 工具栏按钮。

IntelliJ 平台中的操作必须先 [实现](#action-implementation)，再 [注册](#registering-actions)。
操作的实现决定了操作在哪些上下文中可用，以及在 UI 中被选择时的功能。
注册决定了操作在 IDE UI 中的显示位置。
一旦实现并注册，操作将接收来自 IntelliJ 平台的回调，以响应用户的操作。

[](creating_actions_tutorial.md) 教程描述了在插件中添加自定义操作的过程。
[](grouping_actions_tutorial.md) 教程演示了可以包含操作的三种组类型。

## 操作实现 {id="action-implementation"}

操作是一个从 [`AnAction`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnAction.java) 派生的类（另请参阅 [](#useful-action-base-classes) 下方）。
IntelliJ 平台在用户与菜单项或工具栏按钮交互时，会调用操作方法。

> 基于 `AnAction` 的类不得包含任何类字段。
> 这是因为 `AnAction` 的实例在整个应用程序生命周期中都存在。
> 如果 `AnAction` 的实现使用字段存储生命周期更短的数据，并且未能及时清除该数据，则会发生数据泄漏。
> 例如，任何存在于 `Project` 上下文中的 `AnAction` 数据，都会导致 `Project` 在用户关闭后仍保留在内存中。
>
{style="warning" title="禁止声明字段"}

> 对于在 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 期间可用的操作，应扩展自
> [`DumbAwareAction`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/project/DumbAwareAction.java) 而不是 `AnAction`。
>
> 不应重写 `AnAction.isDumbAware()` 而是。
>
{title="索引期间可用的操作"}

### 主实现重写 {id="principal-implementation-overrides"}

每个 IntelliJ 平台操作都应重写 `AnAction.update()`，并且必须重写 `AnAction.actionPerformed()`。

#### `AnAction.update()`

IntelliJ 平台框架通过调用操作的 `AnAction.update()` 方法来更新操作状态。
操作的状态（启用、可见）决定了该操作在 UI 中是否可用。
该方法接收一个 [`AnActionEvent`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/AnActionEvent.java) 类型的对象，其中包含操作当前上下文的信息。

通过修改与事件上下文关联的 [`Presentation`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/Presentation.java) 对象中的状态，使操作变得可用。
如 [重写 `AnAction.update()` 方法](#overriding-the-anactionupdate-method) 所述，必须确保 `update()` 方法_执行迅速_，并尽快将控制权返回给平台。

#### `AnAction.getActionUpdateThread()`
<primary-label ref="2022.3"/>

`AnAction.getActionUpdateThread()` 返回一个 [`ActionUpdateThread`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ActionUpdateThread.java)，
该值指定了 `update()` 方法是否在 [背景线程（BGT）或事件分派线程（EDT）](threading_model.md) 上被调用。
推荐的方法是在后台线程（BGT）上执行更新，这能保证整个应用对
[PSI](psi.md)、[虚拟文件系统](virtual_file_system.md)（VFS）或 [项目模型](project_model.md) 的读取访问权限。
在 BGT 上运行更新会话的操作不应直接访问 Swing 组件层次结构。
相反，指定在其 EDT 上运行更新的操作不得访问 PSI、VFS 或项目数据，但可以访问 Swing 组件和其他 UI 模型。

所有可访问的数据均由 `DataContext` 提供，如 [](#determining-the-action-context) 中所述。
当需要从 BGT 切换到 EDT 时，操作可以使用 `AnActionEvent.getUpdateSession()` 来访问
[`UpdateSession`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/UpdateSession.java)
并随后调用 `UpdateSession.compute()` 在 EDT 上执行函数。

检查 <ui-path>Plugin DevKit | Code | ActionUpdateThread is missing</ui-path> 会突出显示 `AnAction.getActionUpdateThread()` 实现的缺失。

#### `AnAction.actionPerformed()`

如果可用且被用户选择，操作的方法 `AnAction.actionPerformed()` 将由 IntelliJ 平台调用。
此方法承担了操作的主要工作：它包含在操作被调用时执行的代码。
`actionPerformed()` 方法也接收 `AnActionEvent` 作为参数，用于访问项目、文件、选择等上下文数据。
请参阅 [重写 `AnAction.actionPerformed()` 方法](#overriding-the-anactionactionperformed-method) 以获取更多信息。

#### 其他事项 {id="miscellaneous"}
在 `AnAction` 中还有其他需要重写的 方法，例如更改操作的默认 `Presentation` 对象。
在使用动态操作组注册操作时，重写操作构造函数也有一个使用场景，详见 [操作分组](grouping_actions_tutorial.md#adding-child-actions-to-the-dynamic-group) 教程。

### 重写 `AnAction.update()` 方法 {id="overriding-the-anactionupdate-method"}

`AnAction.update()` 方法会由 IntelliJ 平台周期性调用，以响应用户的操作。
`update()` 方法使操作能够评估当前上下文，并启用或禁用其功能。
实现者必须确保在更改呈现和可用性状态时处理所有变体和状态转换；否则，该操作将“卡住”。

> `AnAction.update()` 方法可以在 [事件分派线程（EDT）](threading_model.md) 上频繁调用。
> 它必须_执行非常迅速_；不得执行任何实际工作。
> 例如，检查树或列表中的选择是合理的，但操作文件系统则不是。
>
> 如果无法快速确定操作的新状态，则应在 `AnAction.actionPerformed()` 方法中进行评估
> 并且如果上下文不合适，用户应 [被通知](informing_users.md) 相应处理。
>
{style="warning" title="性能"}

#### 确定操作上下文 {id="determining-the-action-context"}

传递给 `update()` 的 `AnActionEvent` 对象携带了操作当前上下文的信息。
上下文信息可通过 `AnActionEvent` 的方法获取，例如呈现信息以及操作是否由工具栏触发。
可通过 `AnActionEvent.getData()` 方法获取额外的上下文信息。
在 [`CommonDataKeys`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/CommonDataKeys.java) 中定义的键会被传递给 `getData()` 方法，以获取诸如 `Project`、`Editor`、`PsiFile` 以及其他信息的对象。
获取这些信息的开销较小，适用于 `AnAction.update()`。

#### 启用和设置操作的可见性 {id="enabling-and-setting-visibility-for-an-action"}

基于操作上下文的信息，`AnAction.update()` 方法可以启用、禁用或隐藏一个操作。
操作的启用/禁用状态和可见性是通过 `Presentation` 对象的方法设置的，该对象通过 `AnActionEvent.getPresentation()` 访问。

默认的 `Presentation` 对象是一组关于菜单或工具栏操作的描述性信息。
每个操作的上下文——它可能出现在多个菜单、工具栏或导航搜索位置——都有一个唯一的呈现方式。
操作的文本、描述、图标以及可见性和启用/禁用状态等属性，存储在呈现（presentation）中。
呈现中的属性从 [操作注册](#registering-actions) 初始化。
然而，某些属性可以在运行时通过与操作关联的 `Presentation` 对象的方法进行修改。

操作的启用/禁用状态使用 `Presentation.setEnabled()` 设置。
操作的可见性状态使用 `Presentation.setVisible()` 设置。
如果操作处于启用状态，当用户在 IDE 中选择该操作时，可以调用 `AnAction.actionPerformed()`。
菜单操作显示在注册时指定的 UI 位置。
工具栏操作根据用户交互显示其启用（或选中）图标。

当操作被禁用时，`AnAction.actionPerformed()` 将不会被调用。
工具栏操作在禁用状态下显示其相应的图标。
一个禁用操作在菜单中的可见性取决于其所在主机菜单（例如，“ToolsMenu”）是否设置了 `compact` 属性。
请参阅 [操作分组](#grouping-actions) 以获取关于 `compact` 属性以及菜单操作可见性的更多信息。

> 如果将一个操作添加到工具栏，其 `update()` 可以在有用户活动或焦点转移时被调用。
> 如果在没有这些事件的情况下操作的可用性发生变化，则需调用 [`ActivityTracker.getInstance().inc()`](%gh-ic%/platform/platform-api/src/com/intellij/ide/ActivityTracker.java) 以通知操作子系统更新所有工具栏操作。
>
{style="note"}

一个根据项目是否打开来启用菜单操作的示例在 [`PopupDialogAction.update()`](%gh-sdk-samples-master%/action_basics/src/main/java/org/intellij/sdk/action/PopupDialogAction.java) 中演示。

### 重写 `AnAction.actionPerformed()` 方法 {id="overriding-the-anactionactionperformed-method"}

当用户从菜单或工具栏选择一个启用的操作时，该操作的 `AnAction.actionPerformed()` 方法会被调用。
此方法包含执行该操作的代码，实际工作都在这里完成。

> 可重用的逻辑必须*不*通过 `AnAction` 实现中的 `static` 方法（Java）或 `companion object`（Kotlin）暴露。
>
> 相反，应在工具类或 [服务](plugin_services.md) 中引入专用方法。
>
{title="复用逻辑" style="warning"}

通过使用 `AnActionEvent` 方法和 `CommonDataKeys`，可以获取诸如 `Project`、`Editor`、`PsiFile` 以及其他信息的对象。
例如，`actionPerformed()` 方法可以修改、删除或向编辑器中打开的文件添加 PSI 元素。

在 `AnAction.actionPerformed()` 方法中执行的代码应高效运行，但不必满足 `update()` 方法同等严格的性能要求。

检查 PSI 元素的示例在 `action_basics`SDK 代码示例中 [`PopupDialogAction.actionPerformed()`](%gh-sdk-samples-master%/action_basics/src/main/java/org/intellij/sdk/action/PopupDialogAction.java) 有展示。

### 操作 ID {id="action-ids"}

每个操作和操作组都必须具有唯一标识符（请参阅 [`action`](plugin_configuration_file.md#idea-plugin__actions__action) 和 [`group`](plugin_configuration_file.md#idea-plugin__actions__group) 的 `id` 属性规范）。

一个操作在 IDE UI 中的每个上下文中都需要唯一的标识符，即使其实现的全限定名（FQN）是共享的。
IntelliJ 平台的标准操作 ID 定义在 [`IdeActions`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/IdeActions.java) 中。

### 操作分组 {id="grouping-actions"}

组织将操作划分为逻辑 UI 结构，这些结构本身可以包含其他组。
一组操作可以构成一个工具栏或一个菜单。
组的子组可以形成菜单的子菜单。

操作可以被包含在多个组中，因此会在 UI 的不同位置出现。
操作必须在 UI 中每个出现的位置拥有唯一的标识符。
请参阅 [操作声明参考](#action-declaration-reference) 部分，了解如何指定位置。

#### 展示 {id="presentation"}

每当操作出现在一个位置时，都会创建一个新的 [`Presentation`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/Presentation.java)。
因此，同一操作在用户界面的不同位置显示时，可能具有不同的文本或图标。
通过复制 `AnAction.getTemplatePresentation()` 方法返回的Presentation创建操作的不同呈现形式。

#### `compact` 属性 {id="the-compact-attribute"}

组的 `compact` 属性指定该组内操作在禁用时是否可见。
请参阅 [在 plugin.xml 中注册操作](#registering-actions-in-pluginxml) 了解如何为组设置 `compact` 属性。
如果菜单组的 `compact` 属性为 `true`，则菜单中的操作仅在状态为启用且可见时才显示。
相反，如果 `compact` 属性为 `false`，则菜单中的操作在状态为禁用但可见时也会显示。
一些菜单（如 <ui-path>Tools</ui-path>）设置了 `compact` 属性，因此如果操作未启用，则无法在 <ui-path>Tools</ui-path> 菜单中显示该操作。

| 主菜单 `compact`&nbsp; 设置 | 操作启用 | 可见性已启用 | 菜单项可见？ | 菜单项显示为灰色？ |
|:--------------------------------:|:--------------:|:------------------:|:------------------:|:-----------------------:|
|                T                 |     **F**      |         T          |       **F**        |           N/A           |
|                T                 |       T        |         T          |         T          |            F            |
|                F                 |     **F**      |         T          |       **T**        |          **T**          |
|                F                 |       T        |         T          |         T          |            F            |

`compact` 与其他可见性、启用状态的组合均导致灰色外观为 N/A，因为菜单项不可见。

请参阅 [](grouping_actions_tutorial.md) 教程以获取创建操作组的示例。

## 注册操作 {id="registering-actions"}

注册操作主要有两种方式：通过 [在 <path>plugin.xml</path> 文件中注册它](#registering-actions-in-pluginxml) 或 [通过代码](#registering-actions-from-code)。

### 在 plugin.xml 中注册操作 {id="registering-actions-in-pluginxml"}

在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中注册操作在以下参考示例中有所演示，这些示例详细说明了 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 部分中使用的所有元素和属性，并解释了每个元素的含义。

#### 操作声明参考 {id="action-declaration-reference"}

操作可能出现的位置由 [`ActionPlaces`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/ActionPlaces.java) 中的常量定义。
IntelliJ 平台的操作组 ID 定义在 [`PlatformActions.xml`](%gh-ic%/platform/platform-impl/resources/idea/PlatformActions.xml) 中。

此信息及其他详情也可通过使用 [代码补全](https://www.jetbrains.com/help/idea/auto-completing-code.html#invoke-basic-completion)、[快速定义](https://www.jetbrains.com/help/idea/viewing-reference-information.html#view-definition-symbols) 和 [快速文档](https://www.jetbrains.com/help/idea/viewing-reference-information.html#inline-quick-documentation) 功能获取。

> 为了查找现有的 Action ID（例如，在 `relative-to-action` 中使用），可以使用 [UI 检查器](internal_ui_inspector.md)。

> 请参阅 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 元素及其子元素的文档以获取详细信息。
>
{style="note"}

```xml
<actions>

  <action
      id="VssIntegration.GarbageCollection"
      class="com.example.impl.CollectGarbage"
      text="Garbage Collector: Collect _Garbage"
      description="Run garbage collector"
      icon="icons/garbage.png">

    <!--
    The second <override-text> element uses the alternate attribute
    "use-text-of-place" to define a location (EditorPopup) to use the
    same text as is used in MainMenu. It is a way to specify the use
    of an alternate menu text in multiple discrete menu groups.
    -->
    <override-text place="MainMenu" text="Collect _Garbage"/>
    <override-text place="EditorPopup" use-text-of-place="MainMenu"/>

    <!-- Provide alternative names for searching action by name -->
    <synonym text="GC"/>

    <add-to-group
        group-id="ToolsMenu"
        relative-to-action="GenerateJavadoc"
        anchor="after"/>

    <!-- Add the first and second keystrokes to all keymaps... -->
    <keyboard-shortcut
        keymap="$default"
        first-keystroke="control alt G"
        second-keystroke="C"/>

    <!-- ...except the "Mac OS X" keymap and its children. -->
    <keyboard-shortcut
        keymap="Mac OS X"
        first-keystroke="control alt G"
        second-keystroke="C"
        remove="true"/>

    <!-- The "Mac OS X 10.5+" keymap and its children will have only
    this keyboard shortcut for this action. -->
    <keyboard-shortcut
        keymap="Mac OS X 10.5+"
        first-keystroke="control alt G"
        second-keystroke="C"
        replace-all="true"/>

    <mouse-shortcut
        keymap="$default"
        keystroke="control button3 doubleClick"/>
  </action>

  <!--
  This action declares neither a text nor a description attribute.
  If it has a resource bundle declared, the text and descriptions
  will be retrieved based on the action-id incorporated in the key
  for a translated string.
  -->
  <action
      id="sdk.action.PopupDialogAction"
      class="sdk.action.PopupDialogAction"
      icon="SdkIcons.Sdk_default_icon"/>

  <group
      class="com.example.impl.MyActionGroup"
      id="TestActionGroup"
      text="Test Group"
      description="Group with test actions"
      icon="icons/testGroup.png"
      popup="true"
      compact="true">

    <action
        id="VssIntegration.TestAction"
        class="com.example.impl.TestAction"
        text="My Test Action"
        description="My test action"/>

    <!-- The <separator> element defines a separator between actions.
    It can also have an <add-to-group> child element. -->
    <separator/>

    <!-- A group that is excluded from "Help | Find Action..."
    and "Navigate | Search Everywhere" -->
    <group id="TestActionSubGroup" searchable="false"/>

    <!-- The <reference> element allows adding an existing action to
    the group. The mandatory "ref" attribute specifies the ID of
    the action to add. -->
    <reference ref="EditorCopy"/>

    <add-to-group
        group-id="MainMenu"
        relative-to-action="HelpMenu"
        anchor="before"/>
  </group>
</actions>
```

#### 操作和组的本地化 {id="localizing-actions-and-groups"}

> 在 `AnAction` 构造函数中硬编码呈现方式是不推荐的，使用检查 <control>Plugin DevKit | Code | Eager creation of action presentation</control>（2023.3）来突出此类问题。
>
> 请参阅 [扩展 DefaultActionGroup](grouping_actions_tutorial.md#extending-defaultactiongroup) 以获取操作和组本地化的教程。

操作和组的本地化使用 [资源包](internationalization.md#message-bundles)，其中包含名为 <path>\$NAME\$Bundle.properties</path> 的属性文件，每个文件由 `key=value` 个键值对组成。
[`action_basics`](%gh-sdk-samples-master%/action_basics) 插件演示了如何使用资源包来本地化添加到编辑器弹出菜单中的组和操作条目。

在本地化操作和组时，`text` 和 `description` 属性不会在 <path>plugin.xml</path> 中声明。
相反，这些属性值会根据区域设置而变化，并在资源包中声明。

资源包的名称和位置必须在 <path>plugin.xml</path> 文件中声明。
在 `action_basics` 情况下，仅提供默认本地化资源包（<path>/resources/messages/BasicActionsBundle.properties</path>）：

```xml
<resource-bundle>messages.BasicActionsBundle</resource-bundle>
```

##### 专用资源包 {id="dedicated-resource-bundle"}
<primary-label ref="2020.1"/>

如有必要，可以在 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 中定义用于操作和组的专用资源包：

```xml
<actions resource-bundle="messages.MyActionsBundle">
  <!-- action/group defined here will use keys
  from MyActionsBundle.properties -->
</actions>
```

<tabs>

<tab title="操作">

对于操作，属性文件中的键采用此特定结构中的操作 ID：
* `action.<action-id>.text=Translated Action Text`
* `action.<action-id>.description=Translated Action Description`

_2020.1_<br/>
如果 `<override-text>` 用于操作 ID，键包含 `place` 属性：
* `action.<action-id>.<place>.text=Place-dependent Translated Action Text`

</tab>

<tab title="组">

对于组，属性文件中的键采用此特定结构中的组 ID：
* `group.<group-id>.text=Translated Group Text`
* `group.<group-id>.description=Translated Group Description`

_2020.3_<br/>
如果 `<override-text>` 用于组 ID，键包含 `place` 属性：
* `group.<group-id>.<place>.text=Place-dependent Translated Group Text`

</tab>

</tabs>

### 从代码中注册操作 {id="registering-actions-from-code"}

从代码中注册操作需要两个步骤：
* 首先，必须将一个从 `AnAction` 派生的类实例传递给 [`ActionManager`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ActionManager.java) 的 `registerAction()` 方法，以将操作与一个ID关联起来。
* 其次，该操作需要被添加到一个或多个组中。
  通过ID获取一个操作组实例时，必须调用 `ActionManager.getAction()` 并将返回值强制转换为 [`DefaultActionGroup`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/DefaultActionGroup.java)。


## 从操作构建工具栏/弹出菜单
{id="buildingToolbarPopupMenu"}

如果插件需要在其用户界面中包含一个由操作组构建的工具栏或弹出菜单，则是通过 [`ActionPopupMenu`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ActionPopupMenu.java) 和 [`ActionToolbar`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ActionToolbar.java) 实现的。
这些对象可以通过调用 `ActionManager.createActionPopupMenu()` 和 `createActionToolbar()` 方法创建。
为了从此类对象获取一个Swing组件，需调用相应的 `getComponent()` 方法。
参阅 [](popups.md#action-groups) 以了解更高级的弹出菜单。

如果将一个操作工具栏附加到特定组件（例如工具窗口中的面板）上，请调用 `ActionToolbar.setTargetComponent()` 并传递相关组件的实例作为参数。
设置目标可确保工具栏按钮的状态依赖于相关组件的状态，而不是IDE框架内的当前焦点位置。

要将一个操作组添加到可自定义操作列表的 <ui-path>Settings | Appearance & Behavior | Menus and Toolbars</ui-path> 中，请实现
[`CustomizableActionGroupProvider`](%gh-ic%/platform/platform-impl/src/com/intellij/ide/ui/customization/CustomizableActionGroupProvider.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.customizableActionGroupProvider"/></include> 中注册，
并确保 [操作组](plugin_configuration_file.md#idea-plugin__actions__group) 定义了 `text` 属性或为 [本地化的](#localizing-actions-and-groups)。

请参阅UI指南中的 [](toolbar.md) 以获取概览。

## 有用的行动基类 {id="useful-action-base-classes"}

### 切换/选择 {id="toggleselection"}

使用 [`ToggleAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/ToggleAction.java)
或 [`DumbAwareToggleAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/project/DumbAwareToggleAction.java)
用于具有“选中”/“按下”状态的操作（例如带复选框的菜单项、工具栏操作按钮）。
参阅 [`ToggleOptionAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/ToggleOptionAction.java)。

#### 弹出菜单
{id="toggleActionPopupMenus"}

<primary-label ref="2024.2"/>

在下拉菜单中，`ToggleAction` 默认不再关闭下拉菜单。
使用 [`Presentation.setKeepPopupOnPerform()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/Presentation.java)
与 [`KeepPopupOnPerform.IfRequested`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/KeepPopupOnPerform.java) 配合使用
在操作构造函数或其 `update()` 方法中。

### 返回/前进导航 {id="backforward-navigation"}

使用 [`BackAction`](%gh-ic%/platform/platform-api/src/com/intellij/ui/navigation/BackAction.java) 和
[`ForwardAction`](%gh-ic%/platform/platform-api/src/com/intellij/ui/navigation/ForwardAction.java) 提供导航路径，路径信息来自
[`History`](%gh-ic%/platform/platform-api/src/com/intellij/ui/navigation/History.java)（通过 `History.KEY` 获取）。

### 运行时占位操作 {id="runtime-placeholder-action"}

对于在运行时注册的操作（例如，在工具窗口工具栏中），添加一个 [`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) 条目，
[`EmptyAction`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/EmptyAction.java)
以“保留”操作 ID，使其在 <ui-path>Settings | Keymap</ui-path> 中可见。

## 程序化执行操作 {id="executing-actions-programmatically"}

有时需要程序化执行操作，例如执行一个实现其他位置所需逻辑的操作，而该实现超出了插件的控制范围。
执行操作可以通过 [`ActionUtils.invokeAction()`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/ex/ActionUtil.kt) 实现。

> 尽可能避免程序化执行操作。
> 如果一个由程序执行的操作在插件的控制之下，请将其逻辑提取到一个 [服务](plugin_services.md) 或工具类中，并直接调用该类，而无需操作执行上下文。
>
{style="warning"}

## 操作 ID 代码洞察{action-id-code-insight} {id="action-id-code-insight"}
<primary-label ref="2025.1"/>

对定义的操作和分组提供代码洞察的插件是 _Plugin DevKit_ 插件。

### 内置位置 {id="builtin-places"}

- IntelliJ 平台 API，例如 [`ActionManager.getAction()`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ActionManager.java)
- 测试框架 API，例如 [`CodeInsightTestFixture.performEditorAction()`](%gh-ic%/platform/testFramework/src/com/intellij/testFramework/fixtures/CodeInsightTestFixture.java)
- 命名为 `ACTION_ID` 的字符串字面量字段
- 在 [`IdeActions`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/actionSystem/IdeActions.java) 中定义的常量

### 自定义位置 {id="custom-places"}

可通过内置的 _IntelliLang_ 插件配置额外位置，以提供 _操作 ID_ 引用。
常见使用场景包括插件特定的测试工具代码或配置文件。

#### 代码 {id="code"}

对于字符串字面量常量、参数和返回值，使用 [`@Language`](%gh-java-annotations%/common/src/main/java/org/intellij/lang/annotations/Language.java)
带有 `devkit-action-id` 的注解。

```Java
public abstract class MyPluginTestCase
    extends LightPlatformCodeInsightTestCase {

  protected void doTestInvokingSomeAction(
      @Language("devkit-action-id") @NonNls final String actionId
      /* more parameters */) {
  }

}
```

#### 其他位置 {id="other-places"}

为其他位置（例如 XML 文件）设置 _Action ID_ 引用，请执行以下步骤：

<procedure title="在其他位置注入">

1. 导航到源代码中的位置
2. 触发 <control>Inject language or reference</control> 意图操作
3. 选择 <control>Action ID Reference</control>

</procedure>
