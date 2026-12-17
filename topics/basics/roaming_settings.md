<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 设置漫游

<web-summary>
通过导出设置和“备份与同步”插件，在不同 IDE 安装之间共享应用级组件的持久状态。
</web-summary>

<link-summary>在不同 IDE 安装之间共享应用级组件的持久状态。</link-summary>

<tldr>

**产品帮助**：[共享 IDE 设置](https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html)

**引用**: [](persisting_state_of_components.md)

</tldr>

组件的持久状态可以在不同 IDE 安装之间共享和同步。
这使得用户在每台开发机器上都能拥有相同的设置。
以这种方式共享设置被称为 _漫游_。

设置可以通过以下方式共享：
- _[导出设置](https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html#import-export-settings)_ 功能，允许用户手动导出设置并将其导入到另一个 IDE 安装中。
- _[备份与同步](https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html#IDE_settings_sync)_ 插件，通过用户的 [JetBrains 账户](https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html) 进行设置同步。
  该插件必须在 IDE 中安装并启用。
  用户可以选择需要同步的设置类别。

> 在 2022.3 版本之前，设置也可以通过内置的 [_设置仓库_](https://plugins.jetbrains.com/plugin/7566-settings-repository-deprecated-) 插件进行同步，
> 该插件将设置存储在用户创建并配置的 Git 仓库中。
> 该插件自那时起已移出内置，并且不再维护。
>
{style="note"}

仔细决定哪些持久化组件状态是可共享的。
只共享不特定于某台机器的设置。
例如，用户特定目录的路径不应被共享。
如果一个组件同时包含可共享和不可共享的数据，请将其拆分为两个独立的持久化状态组件。

## Roamable 组件的要求 {id="requirements-for-roamable-components"}

仅 [应用级](plugin_services.md#types) 服务实现的 [`PersistentStateComponent`](persisting_state_of_components.md) 状态可以被共享。
项目级别的状态存储在项目文件中，通常通过版本控制进行共享。

一个支持漫游的持久化状态组件必须在插件配置文件中作为服务声明，使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.applicationService"/></include>（参阅 [](plugin_services.md#declaring-a-service)）。

> [轻量级服务](plugin_services.md#light-services) 无法可靠地被检测到用于漫游。
> 如果应用级别的轻量级服务是 `PersistentStateComponent`，则必须通过 `roamingType = RoamingType.DISABLED` 禁用漫游功能（参阅 [](plugin_services.md#light-service-restrictions)）。
>
{style="warning"}

以下示例展示了一个可漫游的应用级持久化状态组件。
它存储在自定义 <path>myPlugin.xml</path> 文件中，使用默认的漫游类型，提供一个 [可呈现名称](#presentable-name-in-export-settings)，并定义一个 [设置类别](#backup-and-sync-plugin)。
这样的组件同时支持 [](#export-settings) 功能和 [](#backup-and-sync-plugin)：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
@State(
  name = "MyPluginSettings",
  storages = [Storage("myPlugin.xml")],
  presentableName = MyPluginSettings.MyPluginSettingsName::class,
  category = SettingsCategory.TOOLS
)
class MyPluginSettings :
    SerializablePersistentStateComponent<MyPluginSettings.State>(State()) {

  var value: String
    get() = state.value
    set(value) {
      updateState {
        it.copy(value = value)
      }
    }

  data class State(
    @Property val value: String = "default value"
  )

  class MyPluginSettingsName :
      com.intellij.openapi.components.State.NameGetter() {
    override fun get() = "My Plugin"
  }
}
```

</tab>
<tab title="Java" group-key="java">

```java
@State(
    name = "MyPluginSettings",
    storages = @Storage("myPlugin.xml"),
    presentableName = MyPluginSettings.MyPluginSettingsName.class,
    category = SettingsCategory.TOOLS
)
public class MyPluginSettings
    implements PersistentStateComponent<MyPluginSettings.State> {

  public static class State {
    public String value = "default value";
  }

  private State myState = new State();

  @Override
  public State getState() {
    return myState;
  }

  @Override
  public void loadState(State state) {
    myState = state;
  }

  public static class MyPluginSettingsName
      extends com.intellij.openapi.components.State.NameGetter {
    @Override
    public String get() {
      return "My Plugin";
    }
  }
}
```

</tab>
</tabs>

持久化状态组件在插件配置文件中声明：

```xml
<extensions defaultExtensionNs="com.intellij">
  <applicationService
      serviceImplementation="com.example.MyPluginSettings"/>
</extensions>
```

## 漫游类型 {id="roaming-types"}

[`@Storage`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/Storage.java) 注解的 `roamingType` 属性指定了设置是否以及如何共享。
可用值定义在 [`RoamingType`](%gh-ic%/platform/core-api/src/com/intellij/openapi/components/RoamingType.java) 中：

| `RoamingType` | 说明                                                                    |
|---------------|--------------------------------------------------------------------------------|
| `DEFAULT`     | 设置被共享（默认值）。                                           |
| `PER_OS`      | 设置在操作系统级别上共享。                                      |
| `LOCAL`       | 设置不共享，但可以在同一台机器上的其他 IDE 之间迁移。 |
| `DISABLED`    | 设置不共享。                                                        |

如果组件状态依赖于操作系统，例如包含特定于操作系统的键盘快捷键或路径，将 `roamingType` 设置为 `RoamingType.PER_OS`。

> 如果多个组件将状态存储在同一个文件中，它们必须使用相同的 `roamingType` 值。
>
{style="warning"}

> 由 [`StoragePathMacros.NON_ROAMABLE_FILE`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/StoragePathMacros.java) 常量定义的 <path>other.xml</path> 文件是一种不可迁移的存储。
> 存储在该文件中的组件状态永远不会被导出、备份或同步，无论 `roamingType` 的值如何。
>
{style="warning"}

## 导出设置 {id="export-settings"}

[_导出设置_](https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html#import-export-settings) 功能允许用户将所选设置保存到归档文件中，并将其导入到另一个 IDE 安装中。

默认情况下，如果插件配置文件中声明的所有应用级持久化组件的存储：
- 是一个显式指定的自定义文件。
  以下存储不支持漫游，存储在其中的组件不会被导出：
  - [`StoragePathMacros.NON_ROAMABLE_FILE`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/StoragePathMacros.java) (<path>other.xml</path>)
  - [`StoragePathMacros.WORKSPACE_FILE`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/StoragePathMacros.java)（工作区文件）
  - [`StoragePathMacros.CACHE_FILE`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/StoragePathMacros.java)（缓存文件）

  请参阅 [](persisting_state_of_components.md#defining-the-storage-location)。
- 具有 `roamingType` 设置为 `RoamingType.DEFAULT`（默认值）或 `RoamingType.PER_OS`。
  忽略 `roamingType` 属性等同于将其设置为 `RoamingType.DEFAULT`。

以下示例展示了一个可导出组件的最小注解：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
@State(
  name = "MyPluginSettings",
  storages = [Storage("myPlugin.xml")]
)
```

</tab>
<tab title="Java" group-key="java">

```java
@State(
    name = "MyPluginSettings",
    storages = @Storage("myPlugin.xml")
)
```

</tab>
</tabs>

为了使组件无论其漫游类型如何都可导出，请在 [`@State`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/State.java) 或 `@Storage` 注解中设置 `exportable = true`。

### 导出设置中的可呈现名称 {id="presentable-name-in-export-settings"}

_导出设置_ 对话框会以一个可呈现的名称列出每个可导出的持久化组件。
IDE 会按照以下顺序确定该名称。

#### 1. 显式指定 `presentableName` {id="1-explicit-presentablename"}

将 `@State` 的 `presentableName` 属性设置为继承 [`State.NameGetter`](%gh-ic-master%/platform/projectModel-api/src/com/intellij/openapi/components/State.java) 的类。
参阅 [](#requirements-for-roamable-components) 中的示例。

#### 2. 资源包键 {id="2-resource-bundle-key"}

如果未设置 `presentableName`，IDE 会查找以下键：

```properties
exportable.<name>.presentable.name=My Plugin Settings
```

`<name>` 是 `@State` 的 `name` 属性的值。
对于上述示例，该键为 `exportable.MyPluginSettings.presentable.name`。

IDE 仅在插件配置文件中声明的 [`<resource-bundle>`](plugin_configuration_file.md#idea-plugin__resource-bundle) 元素对应的资源包中进行搜索。

#### 3. 降级方案 {id="3-fallback"}

如果在步骤 1 和 2 中未找到名称，IDE 会显示 `name` 属性值，去掉 `.Settings` 后缀。
例如，`MyPlugin.Settings` 显示为 `MyPlugin`。

> 为提供本地化且用户友好的名称，请使用步骤 1 或步骤 2。
> `name` 属性是内部标识符，对用户而言通常不够清晰。
>
{style="note"}

## 备份与同步插件 {id="backup-and-sync-plugin"}
<primary-label ref="2022.3"/>

> 该功能仅在安装并启用了 IDE 中的 _Backup and Sync_ 插件时生效。
> 在版本 2024.3 之前，该插件名为 _Settings Sync_。
>
{style="note"}

_Backup and Sync_ 插件通过用户的 [JetBrains 账户](https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html) 进行设置同步。

要将组件状态包含在 _Backup and Sync_ 同步中，必须满足以下要求：
- `@Storage` 注解的 `roamingType` 属性必须为 `DEFAULT`（当属性被省略时也如此）或 `PER_OS`。
  `LOCAL` 或 `DISABLED` 值为组件状态的组件状态不会被同步。
- 同一存储文件中没有其他 `PersistentStateComponent` 存储项具有不同的 `roamingType` 值。
- `@State` 注解的 `category` 属性被显式设置为除 `OTHER` 以外的值。

将 `category` 设置为最能描述组件状态的 [`SettingsCategory`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/SettingsCategory.java) 常量。
每个类别对应于“备份与同步”设置中的一个选项，用户可以单独启用或禁用每个类别的同步：

| 类别        | `SettingsCategory` | 相关设置                                           |
|-----------------|--------------------|------------------------------------------------------------|
| UI 设置     | `UI`               | 主题、编辑器字体、工具栏和通知。            |
| 键位映射         | `KEYMAP`           | 键位映射和键盘快捷键。                            |
| 代码设置   | `CODE`             | 代码风格、文件类型、检查项和实时模板。   |
| 插件         | `PLUGINS`          | 已安装插件及其插件状态。                        |
| 工具           | `TOOLS`            | 工具集成、版本控制和调试器。          |
| 系统设置 | `SYSTEM`           | 未被其他类别涵盖的系统级 IDE 设置。 |
| –               | `OTHER`            | 默认值，永不同步。                         |

[_备份与同步_ 设置](https://www.jetbrains.com/help/idea/sharing-your-ide-settings.html#enable-backup-sync) 列表中列出每个已安装的非内置插件，位于其 [插件名称](plugin_configuration_file.md#idea-plugin__name) 下。
插件旁边的复选框控制该插件本身的同步。
当勾选该复选框时，_备份与同步_ 会在其他 IDE 安装中安装、启用或禁用插件，以匹配当前 IDE 的状态。
该复选框不控制插件设置的同步，其依赖于其组件的 `category`。

## 支持导出设置和备份与同步 {id="supporting-export-settings-and-backup-and-sync"}

为了让持久化状态组件的状态同时被 [](#export-settings) 特性及 [](#backup-and-sync-plugin) 所使用，必须满足以下条件：
1. 该组件是作为插件配置文件中声明的应用级服务（参见 [](#requirements-for-roamable-components)）。
2. 组件的状态存储在自定义存储文件中，例如 <path>myPlugin.xml</path>。
3. `@Storage` 注解的 `roamingType` 属性被显式设置为 `RoamingType.DEFAULT` 或 `RoamingType.PER_OS`。
   忽略该属性等同于 `RoamingType.DEFAULT`，但显式设置可明确表达共享状态的意图。
4. `category` 属性的 `@State` 注解被设置为一个不同于 `OTHER` 的 `SettingsCategory` 常量。
   否则，组件状态可以导出，但不会被_Backup and Sync_插件同步。
5. 组件在_导出设置_对话框中具有友好的名称（参见 [](#presentable-name-in-export-settings)）。
   要么 `@State` 注解的 `presentableName` 属性被设置，要么插件的资源包定义了 `exportable.<name>.presentable.name` 键。
6. 同一个文件中存储的所有组件具有相同的 `roamingType` 值。
