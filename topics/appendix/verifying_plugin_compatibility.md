<!-- Copyright 2000-2025 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 验证插件兼容性

<web-summary>
使用插件验证器和检查功能验证插件二进制兼容性，以确保插件与最新 IDE 版本正确工作。
</web-summary>

<link-summary>保证兼容性的工具。</link-summary>

请参阅 [](api_changes_list.md) 了解已知的不兼容变更。

对于标注了 [`@ApiStatus.Internal`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/ApiStatus.java) 的 API，详情及替代方案请参阅 [](api_internal.md)。

参阅 [](build_number_ranges.md#multipleIDEVersions)。

## 插件验证器 {id="plugin-verifier"}

<tldr id="tldr">

**当前版本**：%plugin-verifier-version%

**GitHub**: [发布版本与变更日志](https://github.com/JetBrains/intellij-plugin-verifier/releases), [问题跟踪器](https://youtrack.jetbrains.com/issues/MP?q=%23%7BPlugin%20Verifier%7D%20)

**JetBrains 平台论坛**：[插件验证器](https://platform.jetbrains.com/c/intellij-platform/plugin-verifier/7) 分类

</tldr>

插件验证器检查基于 IntelliJ 的 IDE 构建与 IntelliJ 平台插件之间的二进制兼容性。

### 与 Gradle 集成 {id="using-with-gradle"}

[Gradle 构建](creating_plugin_project.md) 中的集成可直接通过专用的 Gradle 任务提供。

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">

使用 [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) 任务。

</tab>
<tab title="Gradle IntelliJ Plugin（1.x）">

使用 [`runPluginVerifier`](tools_gradle_intellij_plugin.md#tasks-runpluginverifier) 任务。

</tab>
</tabs>

与持续集成（CI）环境的集成，只需将相应的 Gradle 任务作为另一个质量检查步骤运行即可。
参阅 IntelliJ 平台插件模板 [GitHub 工作流配置文件](https://github.com/JetBrains/intellij-platform-plugin-template/blob/main/.github/workflows/build.yml) 作为参考。

#### 在 IDE 中的导航 {id="navigation-in-the-ide"}
<primary-label ref="2023.3"/>

报告的位置会被高亮，并在 <control>Gradle</control> 工具窗口输出中链接到插件的源代码。

### JetBrains Marketplace

对于托管在 [JetBrains Marketplace](https://plugins.jetbrains.com) 上的插件，其与新版本 IDE 的兼容性可轻松通过内置的 [插件验证器](https://blog.jetbrains.com/platform/2018/07/plugins-repository-now-integrates-with-the-plugin-verification-tool/) 验证。

### 其他用法 {id="other-usages"}

如果插件托管在 GitHub 上，且项目未使用 Gradle，则可考虑使用第三方 GitHub 操作 [IntelliJ 平台插件验证器](https://github.com/marketplace/actions/intellij-platform-plugin-verifier) 或 [IntelliJ 插件验证器](https://github.com/marketplace/actions/intellij-plugin-verifier)。

在所有其他情况下，[intellij-plugin-verifier](https://github.com/JetBrains/intellij-plugin-verifier) 也可独立使用。

## IDE 支持 {id="ide-support"}

API 的状态通过在 [`ApiStatus`](%gh-java-annotations%/common/src/main/java/org/jetbrains/annotations/ApiStatus.java) 中定义的各种注解进行标记，请参阅其文档以获取更多详情。
请使用下方说明的专用 [IDE 检查](https://www.jetbrains.com/help/idea/code-inspection.html) 高亮功能，尽早发现并避免问题。

### 不稳定 API {id="unstable-api"}

- `@ApiStatus.Experimental` 被视为不稳定，可能会被破坏或移除。
- `@ApiStatus.Internal` 不得在插件中使用，请参阅 [](api_internal.md) 以获取更多详情及替代方案。
- `@ApiStatus.ScheduledForRemoval` 表示该 API 将在未来的版本中被移除。

检查：<control>JVM languages | Unstable API Usage</control> 和 <control>JVM languages | Unstable type is used in signature</control>

### 过时 API {id="obsolete-api"}
<primary-label ref="2023.1"/>

被 `@ApiStatus.Obsolete` 注解的 API 已被更好的替代方案取代，新代码中不得使用。

检查：<control>Plugin DevKit | Code | Usages of ApiStatus.@Obsolete</control>

### 无法扩展的 API {id="non-extendable-api"}

被 `@ApiStatus.NonExtendable` 注解的 API 不得被扩展、实现或重写。

检查：<control>JVM languages | Class, interface, or method should not be extended</control>

### 仅允许重写的 API {id="override-only-api"}

被 `@ApiStatus.OverrideOnly` 注解的 API 不得由客户端直接调用。

检查：<control>JVM languages | Method can only be overridden</control>

### plugin.xml

使用被弃用或被 `@ApiStatus.Experimental` 或 `@ApiStatus.Internal` 注解的 [扩展点](plugin_extensions.md)，也会在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中被高亮显示。

检查：<control>Plugin DevKit | Plugin descriptor | Plugin.xml validity</control>

### API 兼容性 {id="api-compatibility"}

一个插件可能会指定一个 [兼容性范围](build_number_ranges.md)，其中包括某些 API 在特定版本中不可用的发布版本。
在底层，它使用一个通过 `@ApiStatus.AvailableSince` 生成的数据构件，该构件会自动附加到项目中。

检查：<control>Plugin DevKit | Code | Usage of IntelliJ API not available in older IDEs</control>

> 如果值未直接在 [<path>plugin.xml</path>](plugin_configuration_file.md) 中指定（例如当通过 `patchPluginXml` Gradle 任务提供值时（参考：[2.x](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml), [1.x](tools_gradle_intellij_plugin.md#tasks-patchpluginxml)）），则必须在检查设置中显式设置。
