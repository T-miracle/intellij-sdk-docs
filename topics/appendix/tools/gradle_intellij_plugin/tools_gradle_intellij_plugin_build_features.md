<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# Gradle IntelliJ Plugin (1.x) – 构建特性
<primary-label ref="Obsolete"/>

<link-summary>Gradle IntelliJ Plugin (1.x) 特性标志的概述。</link-summary>

<include from="tools_gradle_intellij_plugin.md" element-id="gradlePluginObsolete"/>

随着 Gradle IntelliJ Plugin 的持续发布，新功能被引入，这些功能需要进一步研究，收集更多开发者反馈，或在特定条件下启用或禁用。
构建特性是特性标志概念的实现，用于控制 Gradle IntelliJ Plugin 的某些行为。

为了启用或禁用某个特定功能，请在 <path>gradle.properties</path> 文件中添加一个项目属性，其格式如下：

```properties
org.jetbrains.intellij.buildFeature.<buildFeatureName>=<true|false>
```

E.g., 以禁用 [`selfUpdateCheck`](#selfupdatecheck) 功能，请添加以下行：

```properties
org.jetbrains.intellij.buildFeature.selfUpdateCheck=false
```


## `noSearchableOptionsWarning`

当 [`buildSearchableOptions`](tools_gradle_intellij_plugin.md#tasks-buildsearchableoptions) 未产生任何结果时，例如 当插件未实现任何 [设置](settings.md) 时，会显示警告提示，建议 [禁用该任务](tools_gradle_intellij_plugin_faq.md#how-to-disable-building-searchable-options) 以提升性能。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.buildFeature.noSearchableOptionsWarning=false
```


## `paidPluginSearchableOptionsWarning`

由于 IDE 的限制，无法以无界面模式运行 IDE 以收集付费插件的可搜索选项。
由于付费插件需要提供有效许可证并显示 UI 对话框，无法处理此类情况，任务将失败。
此功能标志在付费插件运行任务时显示指定警告。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.buildFeature.paidPluginSearchableOptionsWarning=false
```


## `selfUpdateCheck`

检查当前使用的 Gradle IntelliJ Plugin 是否过时，并判断是否有新版本可用。
插件在每次运行时都会执行更新检查，向 GitHub 发布页面请求最新的版本重定向 URL，通过 `HEAD`HTTP 请求：
`https://github.com/JetBrains/intellij-platform-gradle-plugin/releases/latest`.

如果当前版本已过时，插件将发出警告，显示当前版本和最新版本信息。

功能支持 Gradle [`--offline`](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:command_line_execution_options) 模式。

> 强烈建议始终使用最新可用版本。
> 更早版本的插件可能无法完全支持最新的 IDE 版本。

{type="narrow"}
默认值
: `true`

示例
:
```properties
org.jetbrains.intellij.buildFeature.selfUpdateCheck=false
```
