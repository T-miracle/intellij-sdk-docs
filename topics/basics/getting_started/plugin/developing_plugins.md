<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 开始开发插件

<link-summary>使用 IntelliJ IDEA 和 IntelliJ Platform Gradle Plugin 开发插件。</link-summary>

<include from="intellij_platform.md" element-id="pluginAlternatives"></include>

在 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 中安装 [Plugin DevKit](https://plugins.jetbrains.com/plugin/22851-plugin-devkit) 即可开发 IntelliJ 平台插件。
插件开发工具一直在改进，建议使用最新版 IDE 和 Plugin DevKit。

开始开发前，请先了解实现良好[插件用户体验](plugin_user_experience.md)的各项要求。

## Gradle 构建系统 {id="gradle-build-system"}

推荐使用 [Gradle 构建系统](https://www.gradle.org) 和专用的 [IntelliJ Platform Gradle Plugin](tools_intellij_platform_gradle_plugin.md) 构建 IntelliJ 平台插件。

IntelliJ IDEA 提供了开发所需的 _Gradle_ 和 _Plugin DevKit_ 插件。
请按照[安装插件](https://www.jetbrains.com/help/idea/managing-plugins.html)中的说明确认两者均已安装并启用。

### IntelliJ Platform Gradle Plugin

IntelliJ Platform Gradle Plugin 管理插件项目的依赖，包括基础 IDE 和其他[插件依赖项](plugin_dependencies.md)。
它提供了运行安装了插件的 IDE、打包插件以及将插件[发布](publishing_plugin.md#publishing-plugin-with-gradle)到 [JetBrains Marketplace](https://plugins.jetbrains.com) 的任务。
还可以用它检查[平台 API 变更](api_changes_list.md)对插件的影响并验证向后兼容性。

### Gradle 的替代方案 {id="alternatives-to-gradle"}

现有项目仍支持旧版 _DevKit_ 项目模型和工作流，官方也推荐使用它们[创建主题插件](developing_themes.md)。
请参阅[将 DevKit 插件迁移到 Gradle](migrating_plugin_devkit_to_gradle.md)。

使用 Scala 实现的插件可以选用专门的 [SBT 插件](https://github.com/JetBrains/sbt-idea-plugin)。

## 插件开发工作流程 {id="plugin-development-workflow"}

* [](creating_plugin_project.md)
* [](configuring_gradle.md) （可选）
* [](configuring_split_mode.md) （可选）
* [](using_kotlin.md) （可选）
* [](plugin_signing.md)
* [](publishing_plugin.md)
