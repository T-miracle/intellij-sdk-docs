<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 运行配置

<link-summary>实现运行配置管理支持。</link-summary>

<tldr>

**产品帮助**：[运行/调试配置](https://www.jetbrains.com/idea/help/run-debug-configuration.html)

</tldr>

一个运行配置是一种特定类型的 [运行配置文件](execution.md#configuration-classes)。
运行配置可以从 UI 中管理，并在 IDE 重启之间持久化。
它们允许用户指定执行选项，例如工作目录、环境变量、程序参数以及其他运行进程所需的参数。
运行配置可以从 <control>Run</control> 工具栏、编辑器中启动，并可通过操作或其他组件程序化地执行。

## 架构概览 {id="architecture-overview"}

以下图表展示了关键的运行配置类：

```plantuml
@startuml

skinparam DefaultFontName JetBrains Sans
skinparam DefaultFontSize 14
hide empty members
hide circle

interface RunProfile
interface ConfigurationType
abstract class ConfigurationFactory
interface RunConfiguration
abstract class SettingsEditor


ConfigurationType *-- "*" ConfigurationFactory
ConfigurationFactory --> RunConfiguration: creates
RunConfiguration o-- "0..*" SettingsEditor
RunConfiguration -l|> RunProfile

@enduml
```

运行配置 API（除 `SettingsEditor` 外，该类被多个 IntelliJ 平台 API 共享）是 [执行 API](execution.md) 的一部分。

### `ConfigurationType`

运行配置实现的入口是 [`ConfigurationType`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/ConfigurationType.java)。
它负责运行配置类型及其实例的展示，并包含 [配置工厂](#configurationfactory)。
单个配置类型可以有多个配置工厂，例如Docker 配置类型可以为以下内容创建运行配置：
* Dockerfile
* Docker 镜像
* Docker-compose

要查看 IDE 中可用的配置类型列表，请前往 <ui-path>Run \| Edit Configurations</ui-path>，并点击 <control>Add</control> 按钮（<control>+</control> 图标）。

`ConfigurationType` 实现注册在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.configurationType"/></include> 中。

配置类型实现的标准基类为：
* [`SimpleConfigurationType`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/runConfigurationType.kt) - 用于具有单个配置工厂的配置类型。
  实际上，这种配置类型本身也是一个配置工厂，无需单独设置工厂。
* [`ConfigurationTypeBase`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/runConfigurationType.kt) - 用于具有多个配置工厂的配置类型。
  工厂应在构造函数中通过调用 `addFactory()` 方法添加。

将配置类型标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI) 会使该类型的所有配置在索引期间可用。

有时需要从运行配置 UI 之外的上下文程序化地提供运行配置。
实现 [`VirtualConfigurationType`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/VirtualConfigurationType.java) 会阻止在 <control>Run/Debug Configurations</control> 面板中添加和删除该类型的运行配置。
编辑其模板也不可实现。

### `ConfigurationFactory`

[`ConfigurationFactory`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/ConfigurationFactory.java) 的实现负责创建 [运行配置](#runconfiguration) 实例。
需要实现的唯一方法是 `createTemplateConfiguration()`，该方法在每个项目中被调用一次以创建运行配置模板。
实际的运行配置在 `createConfiguration()` 方法中通过克隆模板创建。

配置工厂的呈现继承自包含的配置类型。
如果需要自定义，可以在工厂类中重写呈现方法。

默认情况下，由给定工厂创建的配置在 [索引模式（Dumb Mode）](indexing_and_psi_stubs.md#dumb-mode) 中不可编辑。
要在索引模式下启用编辑，需从 `isEditableInDumbMode()` 返回 `true`。

### `RunConfiguration`

[`RunConfiguration`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunConfiguration.java) 扩展 [`RunProfile`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunProfile.java)，表示一个可被 [执行 API](execution.md) 运行的命名配置文件。

在实现运行配置类时，可考虑使用其中一个标准基类：
* [`RunConfigurationBase`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunConfigurationBase.java)- 一个通用基类，包含运行配置最基本的实现。
* [`LocatableConfigurationBase`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/LocatableConfigurationBase.java)- 用于 [可从上下文创建的配置](#creating-a-run-configuration-from-context) 的基类。
* [`ModuleBasedConfiguration`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/ModuleBasedConfiguration.java)- 用于与特定 [模块](module.md) 关联的配置的基类（例如Java 运行配置使用选定模块来确定运行类路径）。

### `SettingsEditor`

运行配置可能允许编辑其通用设置以及针对 [程序运行器](execution.md#execution-classes) 的特定设置。
如果需要，一个 `RunConfiguration` 实现应从以下返回一个 [`SettingsEditor`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/SettingsEditor.java) 实例：
* `getConfigurationEditor()` 用于编辑运行配置设置
* `getRunnerSettingsEditor()` 用于编辑特定程序运行器的设置

一个 `SettingsEditor` 实现必须提供以下方法：
* `getComponent()`- 创建用于显示设置控件的UI组件
* `applyEditorTo()`- 将当前编辑器UI状态复制到目标设置对象中
* `resetEditorFrom()`- 将当前编辑器UI状态重置为初始设置状态

在运行配置设置的情况下，设置对象就是 `RunConfiguration` 本身。
针对特定程序运行器的设置必须实现 [`ConfigurationPerRunnerSettings`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/ConfigurationPerRunnerSettings.java)。

如果设置编辑器需要验证，应实现 [`CheckableRunConfigurationEditor`](%gh-ic%/platform/execution/src/com/intellij/execution/impl/CheckableRunConfigurationEditor.java)。

如果设置编辑器较为复杂，请参阅 [](#simplifying-settings-editors) 以获取解决方案。

**示例：** [DemoSettingsEditor](%gh-sdk-samples-master%/run_configuration/src/main/java/org/jetbrains/sdk/runConfiguration/DemoSettingsEditor.java) 来自 `run_configuration` 代码示例。

## 持久化 {id="persistence"}

运行配置设置是持久化的。
它们存储在文件系统中，并在 IDE 重启后重新加载。
设置的持久化和加载由 `writeExternal()` 和 `readExternal()` 方法分别在 `RunConfiguration` 中完成。

实际存储的配置由 [`RunnerAndConfigurationSettings`](%gh-ic%/platform/execution/src/com/intellij/execution/RunnerAndConfigurationSettings.java) 实例表示，它结合了运行配置与运行器特定的设置，并存储通用的运行配置标志和属性。

## 程序化创建运行配置 {id="creating-a-run-configuration-programmatically"}

如果插件需要通过代码创建运行配置，例如从自定义操作中调用，请执行以下步骤：
1. [`RunManager.createConfiguration()`](%gh-ic%/platform/execution/src/com/intellij/execution/RunManager.kt) - 创建 `RunnerAndConfigurationSettings` 的实例。
2. [`RunManager.addConfiguration()`](%gh-ic%/platform/execution/src/com/intellij/execution/RunManager.kt) - 通过将其添加到项目中存储的共享配置列表或工作区文件中存储的本地配置列表中，使创建的配置持久化。

## 从上下文创建运行配置 {id="creating-a-run-configuration-from-context"}

可通过上下文菜单创建运行配置并立即执行。例如，在编辑器或项目视图中右键点击应用程序的主方法、测试类或测试方法。
这是通过实现 [`LazyRunConfigurationProducer`](%gh-ic%/platform/execution/src/com/intellij/execution/actions/LazyRunConfigurationProducer.kt) 完成的。
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.runConfigurationProducer"/></include> 中注册提供。

该扩展需要实现以下方法：
* `getConfigurationFactory()`- 返回创建指定类型运行配置的工厂，该类型由扩展类实现指定。
* `setupConfigurationFromContext()`- 接收指定类型的空白配置以及一个 [`ConfigurationContext`](%gh-ic%/platform/execution/src/com/intellij/execution/actions/ConfigurationContext.java)，其中包含关于源代码位置的信息（可通过调用 `getLocation()` 或 `getPsiLocation()` 访问）。
  实现需要检查该位置是否适用于该配置类型（例如如果位于支持语言的文件中）。
  如果适用，则将正确的上下文特定设置放入运行配置并返回 `true`。
  否则返回 `false`。
* `isConfigurationFromContext()`- 检查配置是否是从指定上下文创建的。
  该方法允许复用当前上下文中的现有运行配置，而不是创建一个新的配置，从而可能忽略用户在现有配置中的自定义设置。

如果不需要访问索引，可以将该方法标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。
如果运行配置在首次执行前需要额外数据，可重写 [`RunConfigurationProducer.onFirstRun()`](%gh-ic%/platform/execution/src/com/intellij/execution/actions/RunConfigurationProducer.java) 以提供该数据，或显示用户界面以从用户处获取数据。

为了支持从上下文自动命名创建的配置，配置应扩展 [`LocatableConfigurationBase`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/LocatableConfigurationBase.java)。
它支持根据配置设置生成配置名称，并跟踪用户是否修改了该名称。

## 从 gutter 中运行配置 {id="running-configurations-from-the-gutter"}

如果运行配置与 PSI 元素（例如、可执行方法、测试等）密切相关，则可以允许通过 [点击编辑器 gutter 图标](https://www.jetbrains.com/help/idea/running-applications.html#run-from-editor) 来运行配置。
这是通过实现 [`RunLineMarkerContributor`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/lineMarker/RunLineMarkerContributor.java) 实现的，它为给定的 PSI 元素提供信息，例如图标、工具提示内容以及可用的操作。

提供这些信息的标准方法是 `getInfo()`。
如果计算信息较慢，应实现 `getSlowInfo()`，该机制由编辑器高亮机制使用，以批量收集信息，并一次性应用所有信息，从而避免图标闪烁。
如果不需要访问索引，可以将该方法标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

为了提供标准的执行操作（如 _Run_、_Debug_ 等），使用 [`ExecutorAction.getActions()`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/lineMarker/ExecutorAction.kt)。

## 程序化启动运行配置 {id="starting-a-run-configuration-programmatically"}

运行现有运行配置最简单的方法是使用 [`ProgramRunnerUtil.executeConfiguration(RunnerAndConfigurationSettings, Executor)`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/ProgramRunnerUtil.java)。
`RunnerAndConfigurationSettings` 可通过 例如、`RunManager.getConfigurationSettings(ConfigurationType)` 获取。
可以通过静态方法获取执行器，如果需要的执行器提供了该方法，或者通过 [`ExecutorRegistry.getExecutorById()`](%gh-ic%/platform/execution/src/com/intellij/execution/ExecutorRegistry.java)。

## 验证运行配置 {id="validating-a-run-configuration"}

为了检查运行配置是否正确配置且可执行，需实现 `RunConfiguration.checkConfiguration()`。
如果运行配置设置不完整，该方法应抛出以下异常之一：
- [`RuntimeConfigurationWarning`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RuntimeConfigurationWarning.java) - 在不影响执行的问题情况下
- [`RuntimeConfigurationException`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RuntimeConfigurationException.java) - 在非致命错误情况下，允许执行该配置
- [`RuntimeConfigurationError`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RuntimeConfigurationError.java) - 在致命错误情况下，使无法执行该运行配置

如果配置包含任何警告或错误，其图标将被添加错误指示器，且消息将在配置设置页面上显示。
在情况 `RuntimeConfigurationError` 中，如果用户尝试执行配置，系统将显示运行配置设置对话框，以便用户在执行前修复问题。

所有提到的异常都允许为报告的问题提供快速修复方案。
如果提供了快速修复实现，快速修复按钮将显示在错误消息旁边。

## 简化设置编辑器 {id="simplifying-settings-editors"}

如果运行配置设置编辑器较为复杂，可考虑实现以下一种解决方案以简化界面：
- [](#fragmented-settings-editor)- 自 2021.1 版本起推荐的方案
- [](#settings-editor-groups)

### 片段化设置编辑器 {id="fragmented-settings-editor"}

片段化设置可实现更简洁的运行配置设置编辑器。
片段化编辑器由可复用的片段构成，这些片段可在不同的运行配置编辑器之间共享。

当用户从模板创建新的运行配置时，最初只显示必要的片段。
更高级的选项被隐藏，并且必须由用户从 <control>Modify options</control> 下拉菜单中显式启用。
这使得编辑器更小，摆脱了无用设置字段的杂乱。

为了在运行配置中实现分片设置编辑器，需扩展 [`RunConfigurationFragmentedEditor`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/ui/RunConfigurationFragmentedEditor.java) 并实现 `createRunFragments()`。
该方法必须返回一个 [`SettingsEditorFragment`](%gh-ic%/platform/platform-api/src/com/intellij/execution/ui/SettingsEditorFragment.java) 实例列表，这些实例代表用户可以启用和配置的特定设置片段。

**示例：**
- [`JavaApplicationSettingsEditor`](%gh-ic%/java/execution/impl/src/com/intellij/execution/application/JavaApplicationSettingsEditor.java)
- [`MavenRunConfigurationSettingsEditor`](%gh-ic%/plugins/maven/src/main/java/org/jetbrains/idea/maven/execution/run/configuration/MavenRunConfigurationSettingsEditor.kt)

### 设置编辑器组 {id="settings-editor-groups"}

复杂的设置编辑器可以被拆分为更小的编辑器，专注于特定区域，例如：
- <control>Configuration</control>- 包含主要配置设置
- <control>Logs</control>- 包含与日志相关的设置
- <control>Coverage</control>- 包含与代码覆盖率相关的设置
- etc.

这些编辑器应添加到 [`SettingsEditorGroup`](%gh-ic%/platform/ide-core/src/com/intellij/openapi/options/SettingsEditorGroup.java) 对象中，该对象是 `SettingsEditor` 本身的实现，必须从 `getConfigurationEditor()` 或 `getRunnerSettingsEditor()` 返回。
每个添加到组中的编辑器都会在单独的选项卡中显示。

**示例：** [`ApplicationConfiguration.getConfigurationEditor()`](%gh-ic%/java/execution/impl/src/com/intellij/execution/application/ApplicationConfiguration.java)


## 重构支持 {id="refactoring-support"}

一些运行配置在其设置中包含对类、文件或目录的引用，当相应元素被重命名或移动时，这些设置通常需要更新。
为了支持此功能，运行配置需要实现 [`RefactoringListenerProvider`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RefactoringListenerProvider.java)。

`RefactoringListenerProvider.getRefactoringElementListener()` 的实现应检查重构元素是否被引用自运行配置。
如果是，则返回一个 [`RefactoringElementListener`](%gh-ic%/platform/analysis-api/src/com/intellij/refactoring/listeners/RefactoringElementListener.java)，以根据元素的新名称和位置更新运行配置。

## 修改现有运行配置 {id="modifying-existing-run-configurations"}

插件可以在运行前修改现有的运行配置，例如通过添加额外的进程参数。
然而，平台中没有单一的全局扩展点，不同的 IDE 提供不同的配置基类和扩展点，允许对其进行修改。
要了解特定情况下的可能性，请查看 [`RunConfigurationExtensionBase`](%gh-ic%/platform/execution/src/com/intellij/execution/configuration/RunConfigurationExtensionBase.java) 的继承者。
示例：
* 在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.runConfigurationExtension"/></include> 中注册的 [`RunConfigurationExtension`](%gh-ic%/java/execution/impl/src/com/intellij/execution/RunConfigurationExtension.java) 实现可以修改继承自 [`RunConfigurationBase`](%gh-ic%/platform/execution/src/com/intellij/execution/configurations/RunConfigurationBase.java) 的 Java 运行配置。
* 在 <include from="snippets.topic" element-id="ep"><var name="ep" value="Pythonid.runConfigurationExtension"/></include> 中注册的 [`PythonRunConfigurationExtension`](%gh-ic%/python/src/com/jetbrains/python/run/PythonRunConfigurationExtension.java) 实现可以修改继承自 [`AbstractPythonRunConfiguration`](%gh-ic%/python/src/com/jetbrains/python/run/AbstractPythonRunConfiguration.java) 的配置
etc.

## 在运行配置中引用环境变量 {id="referencing-environment-variables-in-run-configurations"}

运行配置可以定义特定于该配置的用户环境变量，并包含系统环境变量。
有时，引用已存在的变量在新创建的变量中是方便的，例如如果用户创建了一个 `EXTENDED_PATH` 变量，并从自定义入口构建该变量，且系统使用了 `PATH` 变量，则应在值中通过围绕它使用 `$` 字符进行引用：`/additional/entry:$PATH$`。

为了将变量引用替换为实际引用，需要调用 [`EnvironmentUtil.inlineParentOccurrences()`](%gh-ic%/platform/util/src/com/intellij/util/EnvironmentUtil.java)（自 2023.2 版本起可用）。

## 在运行任务之前 {id="before-run-tasks"}

有时需要在配置实际运行之前执行特定任务，例如构建项目，运行构建工具的准备任务，启动网页浏览器等。
插件可以提供自定义任务，用户可将其添加到创建的运行配置中。

为了提供自定义任务，需实现 [`BeforeRunTaskProvider`](%gh-ic%/platform/execution/src/com/intellij/execution/BeforeRunTaskProvider.java)
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.stepsBeforeRunProvider"/></include> 中注册它。
提供者实现负责为给定的运行配置创建任务实例，并执行该任务。

如果不需要访问索引，可以将该方法标记为 [智能模式感知](indexing_and_psi_stubs.md#DumbAwareAPI)。

## 宏 {id="macros"}

宏是动态变量，可以在运行配置中引用，并在执行运行配置时展开为实际值。

例如，名称为 `ProjectFileDir` 的宏可以在运行配置命令行参数中引用为 `$ProjectFileDir$`。
当用户执行运行配置时，该宏会被展开为当前项目目录的绝对路径。

内置宏的列表可在 [IntelliJ IDEA Web 帮助](https://www.jetbrains.com/help/idea/built-in-macros.html) 及其他产品文档页面中找到。

> 注意，宏 API 并不局限于执行或运行配置 API，也可用于其他场景。

### 在运行配置编辑器中添加宏选择器 {id="adding-macro-selector-in-run-configuration-editor"}

可通过将该类的 [`MacrosDialog.addMacroSupport()`](%gh-ic%/platform/execution-impl/src/com/intellij/ide/macro/MacrosDialog.java) 或类似方法安装到运行配置编辑器的文本字段中，来添加宏选择支持。
安装后，文本字段将通过一个按钮扩展，该按钮调用宏对话框，对话框中列出可用的宏及其描述和预览。
从列表中选择并接受一个宏后，该宏占位符将被插入到文本字段的当前光标位置。

### 执行前展开宏 {id="expanding-macros-before-execution"}

在运行配置中使用的宏必须在进程执行前展开为实际值。
通常在 `RunProfile.getState()` 方法中完成，该方法在 [执行流程](execution.md#execution-workflow) 期间被调用。
为了展开配置值，可使用 [`ProgramParametersConfigurator`](%gh-ic%/platform/execution-impl/src/com/intellij/execution/util/ProgramParametersConfigurator.java) 中的一个方法：`expandMacros()`、`expandPathAndMacros()` 或 `expandMacrosAndParseParameters()`。
详情请参阅其 Javadoc 文档。

### 提供自定义宏 {id="providing-custom-macros"}

如果预定义的宏列表不够用，插件可以通过扩展 [`Macro`](%gh-ic%/platform/macro/src/com/intellij/ide/macro/Macro.java) 提供自定义宏
并在 <include from="snippets.topic" element-id="ep"><var name="ep" value="com.intellij.macro"/></include> 中注册它。
