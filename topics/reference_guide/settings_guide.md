<!-- Copyright 2000-2026 JetBrains s.r.o. and other contributors. Use of this source code is governed by the Apache 2.0 license that can be found in the LICENSE file. -->

# 设置指南

<link-summary>在设置中添加条目。</link-summary>

_设置_ 持久化存储控制基于 IntelliJ 平台的 IDE 行为和外观的状态。
在本页中，“设置”一词在某些平台中等同于“偏好设置”。

插件可以创建和存储设置，以使用 IntelliJ 平台 [持久化模型](persisting_state_of_components.md) 捕获其配置。
这些自定义设置的用户界面（UI）可以添加到 [IDE 设置对话框](https://www.jetbrains.com/help/idea/settings-preferences-dialog.html) 中。
对于 [分离插件](split_mode_and_remote_development.md)，设置的持久化可能还需要前端和后端的显式同步。
请参阅 [](persistent_state_in_split_mode.md)。

设置可以 [影响不同层级](https://www.jetbrains.com/help/idea/configuring-project-and-ide-settings.html) 作用域。
本文档描述在项目和应用（或全局、IDE）层级添加自定义设置。

> 请参阅 [](settings_tutorial.md) 以获取创建简单自定义设置的详细步骤。
>
{style="note"}

<snippet id="settings_ui_inspector">

> 请参阅 [](internal_ui_inspector.md#inspecting-settings) 了解如何在 IDE 实例中收集用于 <control>Settings</control> 对话框的信息。
>
{style="tip"}

</snippet>

## 设置的扩展点 {id="extension-points-for-settings"}

自定义设置的实现声明在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中，通过两个扩展点（EP）之一完成，具体取决于设置的层级。
许多 [属性](#settings-declaration-attributes) 在 EP 声明之间是共享的。

应用程序和项目设置通常基于 [`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java) 实现，因为它们没有运行时依赖。
请参阅 [设置扩展点的实现](#implementations-for-settings-extension-points) 以获取更多信息。

> 为性能考虑，建议在 <path>plugin.xml</path> 描述符的 EP 元素中尽可能多地使用属性声明关于“设置”实现的信息。
> 如果未声明，组件必须被加载以从实现中获取，从而降低 UI 响应性。
>
{style="note"}

### 声明应用程序设置 {id="declaring-application-settings"}

应用程序级别的设置使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.applicationConfigurable"/></include> 进行声明。

一个 `<applicationConfigurable>` 扩展点声明示例如下所示。
该声明表明这些设置是 `tools` 设置组的子设置，实现的FQN为 `com.example.ApplicationSettingsConfigurable`，唯一ID与实现的完整限定名（FQN）相同，向用户显示的（非本地化）标题为“My Application Settings”。
请参阅 [](#settings-declaration-attributes) 以获取更多信息。

```xml
<extensions defaultExtensionNs="com.intellij">
  <applicationConfigurable
      parentId="tools"
      instance="com.example.ApplicationSettingsConfigurable"
      id="com.example.ApplicationSettingsConfigurable"
      displayName="My Application Settings"/>
</extensions>
```

> 若要 [定位](providing_translations.md) 显示名称，而不是使用 `displayName` 属性，应使用 `key` 和 `bundle` 属性，指向一个 [消息包](internationalization.md#message-bundles) 中的键。
> 对于 [`projectConfigurable`](#declaring-project-settings) 扩展也适用。

### 声明项目设置 {id="declaring-project-settings"}

项目级别的设置使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectConfigurable"/></include> 进行声明。

一个 `<projectConfigurable>` 扩展点声明示例如下所示。
与上述应用程序设置示例类似，但包含额外属性 `nonDefaultProject`，表明这些设置不适用于 [默认项目](https://www.jetbrains.com/help/idea/configure-project-settings.html#new-default-settings)。
详情请参阅 [](#settings-declaration-attributes)。

```xml
<extensions defaultExtensionNs="com.intellij">
  <projectConfigurable
      parentId="tools"
      instance="com.example.ProjectSettingsConfigurable"
      id="com.example.ProjectSettingsConfigurable"
      displayName="My Project Settings"
      nonDefaultProject="true"/>
</extensions>
```

### 设置声明属性 {id="settings-declaration-attributes"}

读者被鼓励查阅 [`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java) 的 Javadoc 注释，因为属性信息也适用于 `ConfigurableProvider` 和 `Configurable`，如注释中所述。
本节提供这些注释的一些额外说明。

#### 属性表 {id="table-of-attributes"}

<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.applicationConfigurable"/></include> 和 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectConfigurable"/></include> 支持的属性如下表所示：

| 属性           | 必填                        | <p>属性 </p><p> 值</p>                                                                                                                                                                                                                                                                                                                                                                        | <p>实现 </p><p> 基础</p>                  |
|---------------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| `instance`          | **是** [(1)](#attribute-notes) | 实现的全限定名。更多详情请参阅 [](#the-configurable-interface)。                                                                                                                                                                                                                                                                                                                    | `Configurable`                                     |
| `provider`          | **是** [(1)](#attribute-notes) | 实现的全限定名。更多详情请参阅 [](#the-configurableprovider-class)。                                                                                                                                                                                                                                                                                                                | `ConfigurableProvider`                             |
| `nonDefaultProject` | **是**                         | <p>仅适用于 `com.intellij.projectConfigurable`（项目设置）扩展点。</p><p>`true`= 显示所有项目（除 [默认项目](https://www.jetbrains.com/help/idea/configure-project-settings.html#new-default-settings) 外）的设置。</p><p>`false`= 显示所有项目的设置。</p>                                                                                   | `Configurable`                                     |
| `displayName`       | **是** [(2)](#attribute-notes) | <p>用户可见的非本地化设置名称，用于设置对话框左侧菜单。</p><p> 对于本地化可见名称，可省略 `displayName`，并使用 `key` 和 `bundle` 属性。</p>                                                                                                                                                                                 | <p>`Configurable`</p><p>`ConfigurableProvider`</p> |
| `key` 和 `bundle`  | **是** [(2)](#attribute-notes) | <p>[本地化](internationalization.md#message-bundles) 键和设置名称，对用户可见。</p><p> 对于非本地化可见名称，省略 `key` 和 `bundle`，使用 `displayName`。</p>                                                                                                                                                                                      | <p>`Configurable`</p><p>`ConfigurableProvider`</p> |
| `id`                | **是**                         | <p>该实现的唯一、全限定名称（FQN）。</p><p>FQN 应基于插件 `id` 以确保唯一性。</p>                                                                                                                                                                                                                                                                   | <p>`Configurable`</p><p>`ConfigurableProvider`</p> |
| `parentId`          | **是**                         | <p>该属性用于创建设置的层级结构。此组件被声明为指定 `parentId` 组件的子组件之一。通常用于在设置对话框菜单中放置一个设置面板。`parentId` 的可接受值在 [](#values-for-parent-id-attribute) 中给出。</p><p>`groupId` 已弃用。[(3)](#attribute-notes)</p>                            | <p>`Configurable`</p><p>`ConfigurableProvider`</p> |
| `groupWeight`       | 否                              | <p>指定此组件在父配置组件子组件组内的权重（堆叠顺序）。默认权重为 0，表示顺序中最靠下。</p><p> 如果组内或父组件中的某个子组件具有非零权重，则所有子组件将按权重从高到低排序。若权重相等，则按显示名称升序排序。</p> | <p>`Configurable`</p><p>`ConfigurableProvider`</p> |
| `dynamic`           | 否                              | <p>该组件的子组件通过调用 `getConfigurables()` 方法动态计算。</p><p> 不推荐，因为这会在构建设置树时加载额外的类。如果可能，请改用 XML 属性。</p>                                                                                                                                               | `Configurable.Composite`                           |
| `childrenEPName`    | 否                              | 指定用于计算此组件子组件的扩展点的全限定名称（FQN）。                                                                                                                                                                                                                                                                                        | `Configurable`                                     |
| `beta`              | 否                              | <p>_(2026.3)_ 设为 `true` 时，<control>Settings</control> 树中的设置项名称旁会显示 <control>Beta</control> 标签。</p><p>此属性取代已弃用的标记接口 [`Configurable.Beta`](#configurable-marker-interfaces)。</p>                                                                                                                                                          | <p>`Configurable`</p><p>`ConfigurableProvider`</p> |

##### 属性说明 {id="attribute-notes"}

(1) 根据实现方式，必须指定 `instance` 或 `provider`。

(2) 根据显示的设置名称是否本地化，必须指定 `displayName` 或 `key` 和 `bundle`。

(3) 如果同时指定了 `groupId` 和 `parentId`，将记录一条警告。
同时，请参阅 [](#values-for-parent-id-attribute) 中的 _default_ 条目。

#### 父 ID 属性的值 {id="values-for-parent-id-attribute"}

下表列出了所有 <control>Settings</control> 组及其对应的 `parentId` 属性值。
请参阅 [上一节](#table-of-attributes) 以了解所有支持的属性。

| 组                                                | `parentId` 值 | 详情                                                                                                                                                                                                                                                                                                  |
|------------------------------------------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 外观与行为                                | `appearance`     | 该子组包含用于个性化 IDE 外观的设置，例如：更改主题和字体大小。同时，它还涵盖用于自定义行为的设置，例如键映射、配置插件，以及系统设置，如密码策略、HTTP 代理、更新等。                             |
| 构建、执行、部署                         | `build`          | 包含项目与不同构建工具集成设置的子组，用于配置默认编译器设置、管理服务器访问配置、自定义调试器行为等。                                                                                            |
| 构建集成                                    | `build.tools`    | `build` 的子组。该子组配置项目与 Maven、Gradle 或 Gant 等构建工具的集成。                                                                                                                                                                                     |
| 编辑器                                               | `editor`         | 包含源代码外观个性化设置的子组，例如字体、高亮样式、缩进等。也包含编辑器外观设置，例如行号、光标位置、制表符、源代码检查、模板设置以及文件编码。 |
| 语言和框架                             | `language`       | 包含与项目中使用的特定语言框架和技术相关的设置的子组。                                                                                                                                                                                            |
| 第三方设置                                   | `tools`          | 包含设置的子组，用于配置与第三方应用的集成，指定 SSH 终端连接设置，管理服务器证书和任务，配置图表布局等。                                                                                              |
| 上级父组                                         | `root`           | 所有现有组的不可见父组。仅在基于 IntelliJ 平台构建的 IDE 或包含大量设置的完整套件中使用。请勿将设置放入此组。                                                                                                               |
| <p>`other`</p><p>**不要使用**</p>                  | _default_        | 如果未设置 `parentId` 或 `groupId` 属性，则组件将被添加到 `other` 设置组中。这并不理想；请参阅 `other` 组的描述。                                                                                                                                          |
| <p>通用兜底组 </p><p>**已弃用**</p>                | `other`          | IntelliJ 平台已不再使用此组。请勿使用此组。请改用 `tools` 组。                                                                                                                                                                                                   |
| <p>与项目相关的设置 </p><p>**已弃用**</p> | `project`        | IntelliJ 平台不再使用此组。它本意用于存储一些项目相关设置。请勿使用此组。                                                                                                                                                                          |

## 设置扩展点的实现 {id="implementations-for-settings-extension-points"}

<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.applicationConfigurable"/></include> 和 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectConfigurable"/></include> 的实现可以基于两种基础：
* [`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java)，提供一个带有 Swing 表单的命名可配置组件。
  大多数设置提供者基于 `Configurable` 或其子类或超类。
* [`ConfigurableProvider`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/ConfigurableProvider.java)，可根据运行时条件从设置对话框中隐藏可配置组件。

### `Configurable` 接口 {id="the-configurable-interface"}

`intellij-community` 代码库中的许多设置实现了 `Configurable` 或其子类型，例如 [`SearchableConfigurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/SearchableConfigurable.java)。
读者被鼓励查阅 `Configurable` 的 Javadoc 注释。

#### 构造函数 {id="constructors"}

实现必须满足构造函数的若干要求。
* 使用 [`applicationConfigurable` EP](#declaring-application-settings) 声明的应用程序设置实现，必须具有无参数的默认构造函数。
* 项目设置实现，使用 [`projectConfigurable` EP](#declaring-project-settings) 声明的，必须声明一个接受单个 [`Project`](%gh-ic%/platform/core-api/src/com/intellij/openapi/project/Project.java) 类型参数的构造函数。
* 除 `Project` 外，构造函数注入是不允许的。

对于正确使用扩展点（EP）声明的 `Configurable` 实现，其构造函数不会在用户在设置对话框菜单中选择对应的设置 `displayName` 之前被 IntelliJ 平台调用。

> IntelliJ 平台可能在后台线程上实例化 `Configurable` 实现，因此在构造函数中创建 Swing 组件可能降低 UI 响应性。
>
{style="warning"}

#### IntelliJ 平台与 `Configurable` 的交互 {id="intellij-platform-interactions-with-configurable"}

通用 `Configurable` 实现的实例化在接口文件中有文档说明。
这里回顾了一些高层要点：
* `Configurable.reset()` 方法在 `Configurable.createComponent()` 之后立即被调用。
  在构造函数或 `createComponent()` 中初始化设置值是不必要的。
* 请参阅 [](#constructors) 部分，了解Settings对象在何时被实例化。
* 一旦实例化，`Configurable` 实例的生命周期将持续存在，无论实现中的设置是否被更改，或者用户是否在设置对话框菜单中选择了不同的选项。
* 当在设置对话框中选择 <control>OK</control> 或 <control>Cancel</control> 时，`Configurable` 实例的生命周期结束。
  当关闭设置对话框时，会调用实例的 `Configurable.disposeUIResources()`。

要打开设置对话框或显示特定的 `Configurable`，请参阅 [`ShowSettingsUtil`](%gh-ic%/platform/platform-api/src/com/intellij/openapi/options/ShowSettingsUtil.java)。

#### `Configurable` 标记接口 {id="configurable-marker-interfaces"}

基于 `Configurable` 的实现可以实现标记接口，从而在实现中提供额外的灵活性。

`Configurable.NoScroll`
: 不要在窗体中添加滚动条。
  默认情况下，插件的设置组件会被放入一个可滚动的面板中。
  然而，一个设置面板可以有一个 `JTree`，这需要其自身的 `JScrollPane`。
  因此，应使用 `NoScroll` 来移除外部的 `JScrollPane`。

`Configurable.NoMargin`
: 不要在表单上添加空边框。
  默认情况下，插件的设置组件会添加一个空边框。

`Configurable.Beta`
: _(2022.3)_ 在 <control>Settings</control> 树中设置页面标题旁边添加 <control>Beta</control> 标签。
  **_自 2026.3 版本起已弃用并计划移除_**：<control>Settings</control> 树不再读取此接口。
  请改用 [`beta="true"`](#table-of-attributes) 属性。

#### 基于 `Configurable` 的其他接口 {id="additional-interfaces-based-on-configurable"}

IntelliJ 平台中有一些专门用于特定类型设置的类。
这些子类型基于 `com.intellij.openapi.options.ConfigurableEP`。
例如，<ui-path>Settings | Editor | General | Appearance</ui-path> 允许通过 [`EditorSmartKeysConfigurableEP`](%gh-ic%/platform/lang-impl/src/com/intellij/application/options/editor/EditorSmartKeysConfigurableEP.java) 添加设置。
在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.editorSmartKeysConfigurable"/></include> 中注册。

#### 示例 {id="examples"}

IntelliJ 平台中已有的 `Configurable` 实现可作为参考：
* [`ConsoleConfigurable`](%gh-ic%/platform/lang-impl/src/com/intellij/execution/console/ConsoleConfigurable.java)（应用可配置）
* [`AutoImportOptionsConfigurable`](%gh-ic%/platform/lang-impl/src/com/intellij/application/options/editor/AutoImportOptionsConfigurable.kt)（项目可配置）

### `ConfigurableProvider` 类 {id="the-configurableprovider-class"}

[`ConfigurableProvider`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/ConfigurableProvider.java) 仅在满足其运行时条件时提供 `Configurable` 实现。
IntelliJ 平台首先调用 `ConfigurableProvider.canCreateConfigurable()`，以评估运行时条件，判断当前上下文中是否合理显示设置更改。
如果设置更改在当前上下文中合理，则 `canCreateConfigurable()` 返回 `true`。
在这种情况下，IntelliJ 平台调用 `ConfigurableProvider.createConfigurable()`，返回其设置实现的 `Configurable` 实例。

在某些情况下不提供 `Configuration` 实现，意味着 `ConfigurableProvider` 选择退出设置的显示和修改流程。
使用 `ConfigurableProvider` 作为设置实现基础的声明，通过 [属性](#table-of-attributes) 在扩展点声明中完成。

**示例：**
- [`RunToolbarSettingsConfigurableProvider`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/runToolbar/RunToolbarSettingsConfigurableProvider.kt)
- [`VcsManagerConfigurableProvider`](%gh-ic%/platform/vcs-impl/src/com/intellij/openapi/vcs/configurable/VcsManagerConfigurableProvider.java)
