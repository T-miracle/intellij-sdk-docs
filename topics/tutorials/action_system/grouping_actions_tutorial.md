<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 操作分组

<link-summary>将操作组织到自定义组中，并将其附加到现有组上。</link-summary>

如果实现需要多个操作，或者菜单中操作过多导致过载，这些操作可以被放入组中。
本教程演示了向现有组中添加操作、创建新的操作组，以及包含可变数量操作的操作组。
本教程中讨论的示例代码来自示例代码 [`action_basics`](%gh-sdk-samples-master%/action_basics)。

本教程中部分内容假定读者已熟悉 [](creating_actions_tutorial.md) 教程。

## 简单的操作组 {id="simple-action-groups"}

在这个第一个示例中，操作组将作为顶级菜单项可用，操作以下拉菜单项的形式表示。
该组基于 IntelliJ 平台的默认实现。

### 创建简单组 {id="creating-simple-groups"}

可通过在插件的 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件的 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 部分添加一个 [`<group>`](plugin_configuration_file.md#idea-plugin__actions__group) 元素来注册分组。
本示例的 `<group>` 元素中没有 `class` 属性，因为 IntelliJ 平台框架将为该组提供默认实现类。
如果一组属于该组的操作是静态的，即在运行时不会发生变化，那么将使用此默认实现，这种情况在大多数情况下都成立。
`id` 属性必须是唯一的，因此最好使用插件 ID 或包名。

`popup` 属性决定了该组中的操作是否会被放置在子菜单中。
`icon` 属性指定了要显示的 [`Icon`](icons.md) 对象的全限定名称（FQN）。
未指定 `compact` 属性，这意味着该组将支持子菜单。
请参阅 [](action_system.md#registering-actions-in-pluginxml) 以获取关于这些属性的更多信息。

```xml
<group
    id="org.intellij.sdk.action.GroupedActions"
    text="Static Grouped Actions"
    popup="true"
    icon="SdkIcons.Sdk_default_icon"/>
```

### 将操作组绑定到 UI 组件 {id="binding-action-groups-to-ui-components"}

以下示例展示了如何使用 [`<add-to-group>`](plugin_configuration_file.md#idea-plugin__actions__action__add-to-group) 元素，将自定义操作组相对于 <ui-path>Tools</ui-path> 菜单中的某个条目进行定位。
属性 `relative-to-action` 引用了 `PopupDialogAction` 中操作 `id`，而不是原生 IntelliJ 菜单条目。
而 `PopupDialogAction` 在同一个 [`plugin.xml`](%gh-sdk-samples-master%/action_basics/src/main/resources/META-INF/plugin.xml) 文件中定义。
该组位于操作 `PopupDialogAction` 的单个条目之后，如 [创建操作](creating_actions_tutorial.md#registering-an-action-with-the-new-action-form) 教程中所述。

```xml
<group
    id="org.intellij.sdk.action.GroupedActions"
    text="Static Grouped Actions"
    popup="true"
    icon="SdkIcons.Sdk_default_icon">
  <add-to-group
      group-id="ToolsMenu"
      anchor="after"
      relative-to-action="org.intellij.sdk.action.PopupDialogAction"/>
</group>
```

### 向静态分组操作中添加一个新操作 {id="adding-a-new-action-to-the-static-grouped-actions"}

`PopupDialogAction` 的实现将被重用，并在新创建的静态组中注册。
重用的 `PopupDialogAction` 实现的 `id` 属性被设置为一个唯一值 `org.intellij.sdk.action.GroupPopDialogAction`。
此值使该新的 [`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) 条目与之前在 [创建操作](creating_actions_tutorial.md#registering-an-action-with-the-new-action-form) 教程中用于注册此操作实现的 `id` 区分开来。
唯一的 `id` 支持在一个菜单或分组中多次复用操作类。
该组中的操作将在菜单中显示为“一个分组操作”。

```xml
<group
    id="org.intellij.sdk.action.GroupedActions"
    text="Static Grouped Actions"
    popup="true"
    icon="SdkIcons.Sdk_default_icon">
  <add-to-group
      group-id="ToolsMenu"
      anchor="after"
      relative-to-action="org.intellij.sdk.action.PopupDialogAction"/>
  <action
      class="org.intellij.sdk.action.PopupDialogAction"
      id="org.intellij.sdk.action.GroupPopDialogAction"
      text="A Group Action"
      description="SDK static grouped action example"
      icon="SdkIcons.Sdk_default_icon">
  </action>
</group>
```

在执行上述步骤后，该操作组及其内容将在 <ui-path>Tools</ui-path> 菜单中可用。
基础的 `PopupDialogAction` 实现被复用到 <ui-path>Tools</ui-path> 菜单中的两个条目中：
* 一次用于顶部菜单条目 <ui-path>Tools | Pop Dialog Action</ui-path>，其操作 `id` 等于 `org.intellij.sdk.action.PopupDialogAction`，如 [创建操作](creating_actions_tutorial.md#registering-an-action-with-the-new-action-form) 教程中所设置。
* 第二次用于菜单条目 <ui-path>Tools | Static Grouped Actions | A Group Action</ui-path>，其操作 `id` 等于 `org.intellij.sdk.action.GroupPopDialogAction`。

![简单操作组](grouped_action.png){width="550"}

## 实现自定义操作组类 {id="implementing-custom-action-group-classes"}

在某些情况下，操作组的具体行为需要依赖上下文。
解决方案类似于创建一个 [依赖于上下文的单个操作入口](creating_actions_tutorial.md#extending-the-update-method)。

下面的步骤展示了如何在满足特定条件时使一组操作可用且可见。
在这种情况下，条件是存在一个可用的编辑器实例。
需要此条件，因为自定义操作组被添加到一个仅在编辑时启用的 IntelliJ 菜单中。

### 扩展 `DefaultActionGroup` {id="extending-defaultactiongroup"}

[`DefaultActionGroup`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/actionSystem/DefaultActionGroup.java) 是 [`ActionGroup`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ActionGroup.java) 的一个实现。
`DefaultActionGroup` 用于向组中添加子操作及其之间的分隔线。
如果一组属于该组的操作在运行时不会发生变化，则使用此类。

例如，扩展 `DefaultActionGroup` 以在 `action_basics` 代码示例中创建 `CustomDefaultActionGroup`：

```java
public class CustomDefaultActionGroup extends DefaultActionGroup {
  @Override
  public void update(AnActionEvent event) {
    // Enable/disable depending on whether a user is editing...
  }
}
```

### 注册自定义操作组 {id="registering-the-custom-action-group"}

与静态操作组的情况类似，操作 [`<group>`](plugin_configuration_file.md#idea-plugin__actions__group) 应声明在 <path>plugin.xml</path> 文件的 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 部分中，例如 [action_basics](%gh-sdk-samples-master%/action_basics/src/main/resources/META-INF/plugin.xml) 插件。
为了演示目的，此实现将使用本地化。

下面的 `<group>` 元素声明显示了：
* 一个可选的资源包声明，位于 `<actions>` 部分之外，用于本地化操作。
* `<group>` 元素中 `class` 属性的存在告知 IntelliJ 平台框架使用 `CustomDefaultActionGroup` 而非默认实现。
* 将组的 `popup` 属性设置为允许子菜单。
* `text` 和 `description` 属性在 `<group>` 声明中被省略，改由本地化资源包来定义它们。
* 组中没有 `icon` 属性；`CustomDefaultActionGroup` 的实现将 [为组添加图标](#providing-specific-behavior-for-the-custom-group)。
* [`<add-to-group>`](plugin_configuration_file.md#idea-plugin__actions__action__add-to-group) 元素指定了将组添加到现有 `EditorPopupMenu` 的首个位置。

```xml
<resource-bundle>messages.BasicActionsBundle</resource-bundle>

<actions>
  <group
      id="org.intellij.sdk.action.CustomDefaultActionGroup"
      class="org.intellij.sdk.action.CustomDefaultActionGroup"
      popup="true">
    <add-to-group group-id="EditorPopupMenu" anchor="first"/>
  </group>
</actions>
```

### 向自定义组中添加操作 {id="adding-actions-to-the-custom-group"}

与 [静态分组操作](#adding-a-new-action-to-the-static-grouped-actions) 相同，`PopupDialogAction` 操作作为 [`<action>`](plugin_configuration_file.md#idea-plugin__actions__action) 元素被添加到 [`<group>`](plugin_configuration_file.md#idea-plugin__actions__group) 元素中。
在下面的 `<action>` 元素声明中：
* `<action>` 元素中的 `class` 属性具有相同的全限定名（FQN），以复用该操作实现。
* `id` 属性是唯一的，用于与其他在操作机制（Action System）中使用该实现的情况区分开来。
* `text` 和 `description` 属性在 `<action>` 声明中被省略；它们改由本地化资源包来定义。
* 该 SDK 图标已声明用于此操作。

```xml
<group
    id="org.intellij.sdk.action.CustomDefaultActionGroup"
    class="org.intellij.sdk.action.CustomDefaultActionGroup"
    popup="true"
    icon="SdkIcons.Sdk_default_icon">
  <add-to-group group-id="EditorPopupMenu" anchor="first"/>
  <action
      id="org.intellij.sdk.action.CustomGroupedAction"
      class="org.intellij.sdk.action.PopupDialogAction"
      icon="SdkIcons.Sdk_default_icon"/>
</group>
```

现在必须根据 [](action_system.md#localizing-actions-and-groups) 在资源包 [`BasicActionsBundle.properties`](%gh-sdk-samples-master%/action_basics/src/main/resources/messages/BasicActionsBundle.properties) 文件中提供 `text` 和 `description` 属性的翻译。
注意存在两组 `text` 和 `description` 的翻译，一组用于操作，另一组用于组。
可能还存在另一组操作的翻译，如果该操作使用了 [`<override-text>`](plugin_configuration_file.md#idea-plugin__actions__action__override-text) 属性。

```properties
action.org.intellij.sdk.action.CustomGroupedAction.text=A Popup Action [EN]
action.org.intellij.sdk.action.CustomGroupedAction.description=SDK popup grouped action example [EN]
group.org.intellij.sdk.action.CustomDefaultActionGroup.text=Popup Grouped Actions [EN]
group.org.intellij.sdk.action.CustomDefaultActionGroup.description=Custom defaultActionGroup demo [EN]
```

### 为自定义组提供特定行为 {id="providing-specific-behavior-for-the-custom-group"}

重写 `CustomDefaultActionGroup.update()` 方法，使组仅在存在编辑器实例时才可见。
此外，添加了一个自定义图标，以演示组图标可以根据操作上下文进行更改：

```java
public class CustomDefaultActionGroup extends DefaultActionGroup {
  @Override
  public void update(AnActionEvent event) {
    // Enable/disable depending on whether a user is editing
    Editor editor = event.getData(CommonDataKeys.EDITOR);
    event.getPresentation().setEnabled(editor != null);
    // Take this opportunity to set an icon for the group.
    event.getPresentation().setIcon(SdkIcons.Sdk_default_icon);
  }
}
```

编译并运行上述代码示例后，打开文件并在编辑器中右键点击，编辑器上下文菜单将弹出，其中第一个位置包含一组新的操作。
请注意，组和操作来自资源文件，所有内容都包含后缀 " [EN]"。
新的组也将有一个图标：

![自定义操作组](editor_popup_menu.png)

## 包含动态操作集的操作组 {id="action-groups-with-dynamic-actions-sets"}

如果属于自定义组的一组操作根据上下文而变化，则该组必须扩展 [`ActionGroup`](%gh-ic%/platform/editor-ui-api/src/com/intellij/openapi/actionSystem/ActionGroup.java)。
`ActionGroup` 中的操作集是动态定义的。

### 创建可变操作组 {id="creating-variable-action-group"}

为了创建包含可变数量操作的操作组，需扩展 `ActionGroup`。
例如，如 [`DynamicActionGroup`](%gh-sdk-samples-master%/action_basics/src/main/java/org/intellij/sdk/action/DynamicActionGroup.java) 所示，来自 `action_basics` 代码示例：

```java
public class DynamicActionGroup extends ActionGroup {
}
```

### 注册可变操作组 {id="registering-a-variable-action-group"}

为了注册动态菜单组，需要在 [`plugin`.xml](%gh-sdk-samples-master%/action_basics/src/main/resources/META-INF/plugin.xml) 的 [`<actions>`](plugin_configuration_file.md#idea-plugin__actions) 部分中添加 [`<group>`](plugin_configuration_file.md#idea-plugin__actions__group) 属性。
启用时，该组会出现在 <ui-path>Tools</ui-path> 菜单中位于 [静态分组操作](#binding-action-groups-to-ui-components) 下方：

```xml
<group
    id="org.intellij.sdk.action.DynamicActionGroup"
    class="org.intellij.sdk.action.DynamicActionGroup"
    popup="true"
    text="Dynamically Grouped Actions"
    description="SDK dynamically grouped action example"
    icon="SdkIcons.Sdk_default_icon">
  <add-to-group
      group-id="ToolsMenu"
      anchor="after"
      relative-to-action="org.intellij.sdk.action.GroupedActions"/>
</group>
```

> 如果一个 `<group>` 元素的 `class` 属性指向一个继承自 `ActionGroup` 的类，则该组中的任何静态 `<action>` 声明都会抛出异常。
> 对于静态定义的组，使用 `DefaultActionGroup`。
>
{style="warning"}

### 向动态组添加子操作 {id="adding-child-actions-to-the-dynamic-group"}

要向 `DynamicActionGroup` 添加操作，应在 `DynamicActionGroup.getChildren()` 方法中返回一个非空的 `AnAction` 实例数组。
此处再次复用 `PopupDialogAction` 的实现。
正是这个用例促使 `PopupDialogAction` 重写了构造函数：

```java
public class DynamicActionGroup extends ActionGroup {
  @NotNull
  @Override
  public AnAction[] getChildren(AnActionEvent event) {
    return new AnAction[]{
        new PopupDialogAction(
            "Action Added at Runtime",
            "Dynamic Action Demo",
            SdkIcons.Sdk_default_icon)
    };
  }
}
```

在实现了 `DynamicActionGroup` 并使其返回非空操作数组之后，<ui-path>Tools</ui-path> 菜单的第三个位置将包含一组新的操作：

![动态操作组](dynamic_action_group.png){width="600"}
