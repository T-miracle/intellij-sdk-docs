<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 设置教程

<link-summary>实现自定义设置教程。</link-summary>

如 [](settings_guide.md) 中所述，插件可以为基于 IntelliJ 平台的 IDE 添加设置。
IDE 在用户选择 <ui-path>Settings</ui-path> 时显示设置。
自定义设置被显示，并与 IDE 原生设置功能类似。

## 自定义设置实现概览 {id="overview-of-custom-settings-implementation"}

通过使用 SDK 示例代码 [`settings`](%gh-sdk-samples-master%/settings)，本教程展示了创建自定义应用级设置的步骤。
许多 IntelliJ 平台设置实现使用较少的类，但 `settings` 代码示例将功能分解为三个类以增强可读性：
* [`AppSettingsConfigurable`](%gh-sdk-samples-master%/settings/src/main/java/org/intellij/sdk/settings/AppSettingsConfigurable.java) 类似于 MVC 模型中的控制器——它与另外两个设置类以及 IntelliJ 平台进行交互，
* [`AppSettings`](%gh-sdk-samples-master%/settings/src/main/java/org/intellij/sdk/settings/AppSettings.java) 类似于模型，因为它持久化存储设置，
* [`AppSettingsComponent`](%gh-sdk-samples-master%/settings/src/main/java/org/intellij/sdk/settings/AppSettingsComponent.java) 类似于视图，因为它显示并捕获设置值的编辑。

实现结构在项目设置中相同，但在 [`Configurable` implementation](settings_guide.md#constructors) 和 [扩展点（EP）声明](settings_guide.md#declaring-project-settings) 处存在细微差异。

> 参阅
> [`MarkdownSettings`](%gh-ic%/plugins/markdown/core/src/org/intellij/plugins/markdown/settings/MarkdownSettings.kt)
> 以及
> [`MarkdownSettingsConfigurable`](%gh-ic%/plugins/markdown/core/src/org/intellij/plugins/markdown/settings/MarkdownSettingsConfigurable.kt)
> 使用 [Kotlin UI DSL](kotlin_ui_dsl.md) 编写的 Kotlin 设置示例类。
>
{style="note"}

## `AppSettings` 类 {id="the-appsettings-class"}

`AppSettings` 持久化存储自定义设置。
它基于 [IntelliJ 平台持久化模型](persisting_state_of_components.md#using-persistentstatecomponent)。

### 声明 `AppSettings` {id="declaring-appsettings"}

若未使用 [轻量级服务](plugin_services.md#light-services)，则持久化数据类必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明为 [服务](plugin_services.md#declaring-a-service) 扩展点。
如果这些是项目设置，则会使用 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.projectService"/></include>。
然而，由于这些是应用设置，<include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.applicationService"/></include> 将使用实现类的全限定名（FQN）：

```xml
<extensions defaultExtensionNs="com.intellij">
  <applicationService
      serviceImplementation="org.intellij.sdk.settings.AppSettings"/>
</extensions>
```

### 创建 `AppSettings` 实现 {id="creating-the-appsettings-implementation"}

如 [实现 PersistentStateComponent 接口](persisting_state_of_components.md#implementing-the-persistentstatecomponent-interface) 所述，`AppSettings` 采用通过独立状态类参数化的 [`PersistentStateComponent`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/PersistentStateComponent.java) 模式：

```java
```
{src="settings/src/main/java/org/intellij/sdk/settings/AppSettings.java" include-symbol="AppSettings"}

#### `@Storage` 注解 {id="storage-annotation"}

位于类声明上方的 [`@State`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/State.java) 注解，[定义数据存储位置](persisting_state_of_components.md#defining-the-storage-location)。
对于 `AppSettings`，数据 `name` 参数是类的全限定名（FQN）。
使用全限定名（FQN）是最佳实践，如果自定义数据需要存储在标准项目或工作区文件中，则必须使用。

`storages` 参数使用 [`@Storage`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/Storage.java) 注解来为 `AppSettings` 数据定义一个自定义文件名。
在这种情况下，文件位于 IDE 的 `options` 目录下的 [配置目录](https://www.jetbrains.com/help/idea/tuning-the-ide.html#config-directory) 中。

#### 持久化状态类 {id="persistent-state-class"}

`AppSettings` 的实现包含一个内部状态类，具有两个公共字段：一个 `String` 和一个 `boolean`。
概念上，这两个字段分别存储用户的名称以及该用户是否为 IntelliJ IDEA 用户。
请参阅 [实现状态类](persisting_state_of_components.md#implementing-the-state-class) 以了解 `PersistentStateComponent` 如何序列化公共字段。

#### `AppSettings` 方法 {id="appsettings-methods"}

由于该类的字段非常有限且简单，因此未使用封装机制。
实现功能所需仅是重写 IntelliJ 平台在加载新组件状态时（`PersistentStateComponent.loadState()`）和保存状态时（`PersistentStateComponent.getState()`）调用的两个方法。
有关这些方法的更多信息，请参阅 [`PersistentStateComponent`](%gh-ic%/platform/projectModel-api/src/com/intellij/openapi/components/PersistentStateComponent.java)。

已添加一个静态便捷方法 – `AppSettings.getInstance()` – 可以让 `AppSettingsConfigurable` 轻松获取到 `AppSetting` 的引用。

## `AppSettingsComponent` 类 {id="the-appsettingscomponent-class"}

[`AppSettingsComponent`](%gh-sdk-samples-master%/settings/src/main/java/org/intellij/sdk/settings/AppSettingsComponent.java) 的作用是为自定义设置向 IDE 设置对话框提供一个 `JPanel`。
`AppSettingsComponent` 包含一个 `JPanel`，并负责其生命周期。
`AppSettingsComponent` 由 `AppSettingsConfigurable` 实例化。

### 创建 `AppSettingsComponent` 实现 {id="creating-the-appsettingscomponent-implementation"}

`AppSettingsComponent` 定义了一个 `JPanel`，其中包含一个 [`JBTextField`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBTextField.java) 和一个 [`JBCheckBox`](%gh-ic%/platform/platform-api/src/com/intellij/ui/components/JBCheckBox.java)，用于存储并显示与 [`AppSettings.State` 的数据字段](#persistent-state-class) 相关联的数据：

```java
```
{src="settings/src/main/java/org/intellij/sdk/settings/AppSettingsComponent.java" include-symbol="AppSettingsComponent"}

#### `AppSettingsComponent` 方法 {id="appsettingscomponent-methods"}

构造函数使用便捷的 [`FormBuilder`](%gh-ic%/platform/platform-api/src/com/intellij/util/ui/FormBuilder.java) 构建 `JPanel`，并保存对 `JPanel` 的引用。
类的其余部分是简单的访问器和修改器，用于封装在 `JPanel` 上使用的 UI 组件。

## `AppSettingsConfigurable` 类 {id="the-appsettingsconfigurable-class"}

[`AppSettingsConfigurable`](%gh-sdk-samples-master%/settings/src/main/java/org/intellij/sdk/settings/AppSettingsConfigurable.java) 的方法由 IntelliJ 平台调用，而 `AppSettingsConfigurable` 会与 `AppSettingsComponent` 和 `AppSettings` 交互。

### 声明 `AppSettingsConfigurable` {id="declaring-the-appsettingsconfigurable"}

如 [声明应用程序设置](settings_guide.md#declaring-application-settings) 所述，`com.intellij.applicationConfigurable` 作为扩展点（EP）使用。
关于此声明的详细说明可在 [声明应用程序设置](settings_guide.md#declaring-application-settings) 中找到：

```xml
<extensions defaultExtensionNs="com.intellij">
  <applicationConfigurable
      parentId="tools"
      instance="org.intellij.sdk.settings.AppSettingsConfigurable"
      id="org.intellij.sdk.settings.AppSettingsConfigurable"
      displayName="SDK: Application Settings Example"/>
</extensions>
```

### 创建 `AppSettingsConfigurable` 实现 {id="creating-the-appsettingsconfigurable-implementation"}

`AppSettingsConfigurable` 实现了 [`Configurable`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/Configurable.java)。
该类有一个字段用于持有对 `AppSettingsComponent` 的引用。

```java
```
{src="settings/src/main/java/org/intellij/sdk/settings/AppSettingsConfigurable.java" include-symbol="AppSettingsConfigurable"}

#### `AppSettingsConfigurable` 方法 {id="appsettingsconfigurable-methods"}

本类中的所有方法都是对 `Configurable` 中方法的重写。
阅读 `Configurable` 方法的 Javadoc 注释是被鼓励的。
同时，请查阅关于 [IntelliJ 平台交互](settings_guide.md#intellij-platform-interactions-with-configurable) 与 `Configurable` 方法的说明笔记。

## 测试自定义设置插件 {id="testing-the-custom-settings-plugin"}

在执行上述步骤后，编译并运行插件于开发实例中，以查看设置对话框中的自定义设置。
通过选择 <ui-path>Settings | Tools | SDK: Application Settings Example</ui-path> 打开 IDE 设置。
设置已预加载默认值：

![“设置默认值”](settings_defaults.png){width="700"}

现在将设置值修改为 "John Doe"，并点击复选框。
点击 <control>OK</control> 按钮关闭设置对话框并保存更改。
退出开发实例。

打开文件 <path>code_samples/settings/build/idea-sandbox/config/options/SdkSettingsPlugin.xml</path> 以查看设置是否持久存储。

> 在本演示中，该文件位于 <path>code_samples/settings/build/idea-sandbox/config/options/</path>。
> 请参阅 [IDE 开发实例](ide_development_instance.md) 了解开发实例的一般情况，或参阅 [默认 IDE 目录](https://www.jetbrains.com/help/idea/tuning-the-ide.html#default-dirs) 如果 **settings** 插件直接安装在 IDE 中。
