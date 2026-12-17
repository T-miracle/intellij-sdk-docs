<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 为插件配置分离模式

<link-summary>配置 Gradle，使插件能够以独立的前端和后端进程进行运行、调试和测试。</link-summary>

> 使用 [IDE 插件生成器](creating_plugin_project.md#create-ide-plugin) 且启用 <control>Split Mode (Remote Dev)</control> 功能创建的插件，默认配置为分离模式。

在 Gradle 构建脚本中配置分离模式，可使开发沙箱 IDE 运行在模拟 [远程开发](split_mode_and_remote_development.md) 场景的模式下，前端和后端进程均在本地运行。
要使插件在分离模式下原生运行，请参阅 [插件模块化](modular_plugins.md)。

## 基本配置 {id="basic-configuration"}

> 分离模式需要 [IntelliJ 平台 Gradle 插件 **2.x**](tools_intellij_platform_gradle_plugin.md)。
>
{style="warning"}

在 `intellijPlatform {}` 扩展点中启用分离模式：

```kotlin
intellijPlatform {
  splitMode = true
  pluginInstallationTarget = SplitModeAware.PluginInstallationTarget.BOTH
}
```

两个相关属性为：

- [`splitMode`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-splitMode)– 启动独立的前端和后端进程
- [`pluginInstallationTarget`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginInstallationTarget)– 选择插件的安装位置

## 选择安装目标 {id="choosing-the-installation-target"}

根据被测试的代码选择 `pluginInstallationTarget`：

- `BACKEND` 用于仅后端功能
- `FRONTEND` 用于仅前端功能
- `BOTH` 适用于包含前端、后端和共享模块的典型模块化插件

在拆分插件开发中，`BOTH` 是最常用的选择。

> `pluginInstallationTarget` 仅控制插件在本地运行开发沙箱中的放置位置。
> 它不描述分离模式下的最终用户安装或同步行为。
> 请参阅 [插件管理](plugin_management_in_split_mode.md)。
>
{style="note"}

## 自定义运行和测试任务 {id="custom-run-and-test-tasks"}

可使用 `intellijPlatformTesting` 声明自定义分离模式任务：

```kotlin
val runIdeCustomSplitMode by intellijPlatformTesting.runIde.registering {
  splitMode = true
  pluginInstallationTarget = SplitModeAware.PluginInstallationTarget.BOTH
}

val testIdeUiSplitMode by intellijPlatformTesting.testIdeUi.registering {
  splitMode = true
  pluginInstallationTarget = SplitModeAware.PluginInstallationTarget.BOTH
}
```

这些任务拥有专用沙箱，可像其他开发或测试任务一样使用。
请参阅 [](tools_intellij_platform_gradle_plugin_testing_extension.md) 以获取更多详情。
Gradle `splitMode` 和 `pluginInstallationTarget` 属性配置这些 Gradle 任务的沙箱；它们不会告诉 Starter 启动分离模式 IDE。
对于基于 Starter 的 UI 测试，在创建 Starter 上下文之前需配置 `ConfigurationStorage.splitMode(...)`，如本 [参数化示例](https://github.com/JetBrains/ide-starter-examples/blob/main/intellij.tools.ide.starter.examples.plugins/src/integrationTest/kotlin/PluginTest.kt#L73-L104) 所示。

## 配置调试和跟踪日志 {id="configuring-debug-and-trace-logs"}

从 IntelliJ Platform Gradle Plugin 2.15.0 开始，Split Mode 提供了专用的 `runIdeBackend` 和 `runIdeFrontend` 任务，因此可以分别为每个进程启用额外的日志类别。

```kotlin
tasks {
  // Set up the additional debug/trace log categories if needed.
  runIdeBackend {
    systemProperty("idea.log.debug.categories", "com.example.plugin.backend")
  }
  runIdeFrontend {
    systemProperty("idea.log.trace.categories", "com.example.plugin.frontend")
  }
}
```

将 `idea.log.debug.categories` 或 `idea.log.trace.categories` 设置为应在相应 IDE 进程中启用的包或日志类别名称。
使用逗号分隔的列表来启用多个类别。
如需，任一属性均可应用于任一任务。

## 典型下一步 {id="typical-next-step"}

在 Gradle 配置完成后，下一步是决定插件代码应如何在前端、后端和共享模块之间进行分布。
请参阅 [](split_mode_feature_development.md)。

## 所需的 Gradle 插件和库版本 {id="required-gradle-plugin-and-library-versions"}

下表列出了针对特定 IntelliJ 平台版本推荐的 Gradle 插件和库版本，以确保与 split mode 开发的兼容性。

### Gradle 插件 {id="gradle-plugins"}

| **IntelliJ 平台** | `rpc`          | `org.jetbrains.kotlin.plugin.serialization` |
|-----------------------|----------------|---------------------------------------------|
| **2026.3**            | 2.4.0-RC-0.1   | 2.4.0                                       |
| **2026.2**            | 2.4.0-RC-0.1   | 2.4.0                                       |
| **2026.1**            | 2.3.20-RC2-0.1 | 2.3.20                                      |
| **2025.3**            | 2.1.20-0.1     | 2.1.20                                      |

{style=header-column}


### 库 {id="libraries"}

| **IntelliJ 平台** | `kotlinx-serialization-core-jvm` | `kotlinx-serialization-json-jvm` |
|-----------------------|----------------------------------|----------------------------------|
| **2026.3**            | 1.11.0                            | 1.11.0                            |
| **2026.2**            | 1.9.0                            | 1.9.0                            |
| **2026.1**            | 1.9.0                            | 1.9.0                            |
| **2025.3**            | 1.7.3                            | 1.7.3                            |
{style=header-column}
