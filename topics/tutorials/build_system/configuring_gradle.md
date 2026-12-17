<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 配置 IntelliJ Platform Gradle Plugin

<web-summary>IntelliJ Platform Gradle Plugin(2.x) 插件项目的基本配置和任务。</web-summary>
<link-summary>配置 IntelliJ Platform Gradle Plugin(2.x) 的核心属性和任务。</link-summary>

本节简要介绍实现常见功能所需的最核心 Gradle 插件配置元素。

更高级的选项和主题请参阅：

- [](tools_intellij_platform_gradle_plugin.md) 参考文档
- [](tools_intellij_platform_gradle_plugin_faq.md)
- [](tools_intellij_platform_gradle_plugin_recipes.md)
- [](tools_intellij_platform_gradle_plugin_migration.md)


<include from="snippets.topic" element-id="gradlePluginVersion"/>

## 保持更新 {id="keep-up-to-date"}

IntelliJ Platform Gradle Plugin(2.x) 和 [Gradle](https://gradle.org/install/) 构建系统持续开发中，
并且每次新版本发布都会带来重要的错误修复、新功能和改进，使开发更加高效。

强烈建议持续更新 Gradle 和 IntelliJ Platform Gradle Plugin 到最新版本。
更新的 IDE 版本在较旧的 IntelliJ Platform Gradle Plugin 版本中可能无法得到完全支持。

> 当前 IntelliJ Platform Gradle Plugin(2.x) 版本是 **%intellij-platform-gradle-plugin-version%**
>
{style="note"}

## 配置 {id="setup"}

当前 2.x 版本需要 Gradle 9.0.0 或更高版本，以及基于 IntelliJ 平台 2023.3 或更高版本的目标 IDE；参阅 [](tools_intellij_platform_gradle_plugin.md#requirements)。

有关仓库的必要声明，请参阅 [](tools_intellij_platform_gradle_plugin.md#configuration)。

## 目标平台与依赖项 {id="target-platform-and-dependencies"}

<snippet id="whichPlatformVersion">

> 对于新插件，建议支持当前及之前的稳定版本。
> 例如，如果当前平台版本是 2026.3.\*，则应从目标 2026.2.\* 开始开发插件。
> 这将支持：
> - **2026.3**.* - 当前主要版本
> - **2026.2**.* - 之前的主版本
>
> 通过这种方式，插件可以使用现代 API，使其运行更高效。
>
> 插件发布后，严格更新以支持仅两个最新主版本并非必需。
> 可根据 [统计：在用的产品版本](https://plugins.jetbrains.com/docs/marketplace/product-versions-in-use-statistics.html) 中的下载统计数据考虑支持一些较旧版本。
>
{title="插件应支持哪些版本？"}

</snippet>

如果本地机器上不存在指定的 IntelliJ 平台版本，Gradle 插件将自动下载它。
IntelliJ IDEA 然后对构建及其关联的源代码进行索引，并 [JetBrains Java 运行时](tools_intellij_platform_gradle_plugin_jetbrains_runtime.md)。

要为多个目标平台版本构建插件，请参阅 [](build_number_ranges.md#multipleIDEVersions) 中的重要说明。

### IntelliJ 平台配置 {id="intellij-platform-configuration"}

目标 IDE 平台在 `dependencies {}` 块中设置，
参阅 [](tools_intellij_platform_gradle_plugin.md#setting-up-intellij-platform) 以获取最小示例。

[](tools_intellij_platform_gradle_plugin_dependencies_extension.md#target-platforms) 列出了所有已知目标 IDE 平台的可用扩展函数。

### 插件依赖关系 {id="plugin-dependencies"}

IntelliJ 平台插件项目可以依赖于定义在 `dependencies {}` 块中的内置或第三方插件，
详情请参阅 [](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins)。

运行时依赖必须在 [插件配置](plugin_configuration_file.md)（<path>plugin.xml</path>）文件中按照 [插件依赖关系](plugin_dependencies.md#dependency-declaration-in-pluginxml) 所述添加。

## 运行 IDE 任务 {id="run-ide-task"}

默认情况下，[`runIde`](tools_intellij_platform_gradle_plugin_tasks.md#runIde) 任务将使用与插件构建时相同的 IntelliJ 平台版本，用于 IDE 开发实例。

## 验证插件 {id="verifying-plugin"}

以下任务可用于运行完整性与兼容性测试：

- [`verifyPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPlugin) - 运行 [](verifying_plugin_compatibility.md#plugin-verifier) 工具以检查与指定 IDE 构建的二进制兼容性
- [`verifyPluginStructure`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginStructure) — 验证 [plugin.xml 描述文件](plugin_configuration_file.md) 的完整性和内容，以及插件的归档结构
- [`verifyPluginProjectConfiguration`](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginProjectConfiguration) — 验证插件项目配置

## 发布插件 {id="publishing-plugin"}

在使用 [`publishPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin) 任务前，请查看 [](publishing_plugin.md) 页面。

<include from="snippets.topic" element-id="missingContent"/>
