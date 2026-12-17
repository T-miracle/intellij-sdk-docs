<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 构建号范围

<link-summary>通过指定插件的 since-build 和 until-build 范围来定义产品兼容性。</link-summary>

使用此构建号范围参考来正确设置插件描述文件中的 `since-build` 和 `until-build` 值。

在 <path>[plugin.xml](plugin_configuration_file.md)</path> 中设置实际值由 `patchPluginXml` Gradle 任务管理
（参考：[2.x](tools_intellij_platform_gradle_plugin_tasks.md#patchPluginXml)，[1.x](tools_gradle_intellij_plugin.md#tasks-patchpluginxml)）。
请参阅 [](configuring_plugin_project.md#patching-the-plugin-configuration-file) 以获取更多详情。

### 构建编号 {id="build-numbers"}

关于 `since-build` 和 `until-build` 的值，请注意以下事项：

#### 有效值 {id="valid-values"}

值必须表示 [实际构建号](#build-number-format)。
不得使用任意编造的数字。
违规情况将由 [插件验证器](verifying_plugin_compatibility.md) 高亮显示，此类插件将在 JetBrains Marketplace 被拒绝。

例如，`233.*` 对 `since-build` 无效。
`999.*`、`234.*`（最大值为 `233.*`）和 `223.9999` 任一值对 `until-build` 均无效。

#### 开放式兼容性 {id="open-end-compatibility"}

若未指定 `until-build` 属性，则将包含所有未来的构建版本。
这包括尚未发布的未来版本，甚至可能涉及新的 IDE，这可能影响后续的兼容性。

参阅 [`until-build`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-pluginConfiguration-ideaVersion-untilBuild)
有关必要的 Gradle 配置的文档。

#### 分支版本兼容性 {id="branch-version-compatibility"}

为支持特定分支（主版本）的所有发布版本，可为 `until-build` 使用点星后缀（`.* `）。

例如，`232.*` 适用于所有 2023.2.x 版本。

> 在发布之前，插件必须使用 [](verifying_plugin_compatibility.md#plugin-verifier) 针对指定版本范围（以及指定的兼容产品）进行检查，以确保二进制兼容性。
> 任何额外报告的错误/警告也应尽可能修复。
>
> 在 [JetBrains Marketplace](https://plugins.jetbrains.com) 上托管的插件会自动进行检查。
> 根据 [审批指南](https://plugins.jetbrains.com/legal/approval-guidelines)，JetBrains 将在必要时限制不兼容的插件版本。
>
{title="强制检查兼容性" style="warning"}

### 构建号格式 {id="build-number-format"}

用于表示一个版本的构建号是一个多部分构建号。
它由以下部分组成：

* 产品 ID（`IU` 用于 IDEA Ultimate，`RM` 用于 RubyMine，`PY` 用于 PyCharm，`PS` 用于 PhpStorm 等）
* 分支编号（`223`）
* 分支中的构建号（`9559`）

分支编号基于 `YYYY.R`[IDE 发布版本号](https://blog.jetbrains.com/blog/2016/03/09/jetbrains-toolbox-release-and-versioning-changes/)。
分支编号由年份的最后两位数字和 `R` 版本号组成。
例如，`231` 对应 20**23.1**，`232` 对应 20**23.2**，`233` 对应 20**23.3**。

构建号可能包含多个组件：`IU-162.94.11`，`IU-162.94.11.256.42`。
这为第三方插件和 IDE 开发者提供了更大的灵活性。
插件可以更精确地指定兼容版本（例如，要求特定的补丁版本）；IDE 提供商可以基于特定的 IntelliJ 平台版本设定构建号，并附加一个内部版本（例如，`256.42` 在 `XX-162.94.11.256.42` 中），以便插件开发者为其 IDE 指定兼容性。

多部分构建号也可以用于 `idea-version` 的 `since-build` 和 `until-build` 属性中。
这些值通常不包含产品 ID，仅包含分支号和构建号，例如：

<compare type="top-bottom" first-title="213 分支的任意版本" second-title="指定构建号">

```xml
<!-- 2021.3, 2021.3.1, 2021.3.2, ... -->
<idea-version since-build="213" until-build="213.*"/>
```

```xml
<!-- 2021.3.3 or later -->
<idea-version since-build="213.7172.25"/>
```

</compare>

> 特定构建版本及其对应的发布版本可在相应产品下载页面的 _其他版本_ 中找到，例如，[其他 IntelliJ IDEA 版本](https://www.jetbrains.com/idea/download/other/)。
> 针对即将发布的版本，请参阅 [早期访问计划](https://www.jetbrains.com/resources/eap/)。
>
> 有关 JetBrains IDE 的支持政策，请参阅 [“哪些基于 IntelliJ 的 IDE 被支持？”](https://intellij-support.jetbrains.com/hc/en-us/articles/360019574859-What-versions-of-IntelliJ-based-IDEs-are-supported-)。
>
{style="note" title="各产品的构建号"}

### 支持多个 IDE 版本 {id="multipleIDEVersions"}

{id="multipleIDEVersions"}

<include from="configuring_gradle.md" element-id="whichPlatformVersion"/>

当支持多个主要版本时，强烈建议基于 _最低_ 支持版本进行构建，以确保向后兼容性。
在支持具有不同底层 Java 版本范围的平台版本（[请参阅下文](#platformVersions)）的情况下，这是 _必需的_。

[](verifying_plugin_compatibility.md) 介绍了工具支持，以确保与所选版本范围及 IDE 的兼容性。

请参阅 [不兼容的 API 变更](api_changes_list.md) 和 [重要 API 变更](api_notable.md)，了解各 IDE 版本间已知的不兼容变更及相关变更。

在某些情况下，由于无法通过其他方式解决的不兼容性，可能需要为每个主要 IDE 版本保留一个专用分支和相应的插件发布版本。
IDE 将自动安装仅与之兼容的构建版本。

### 平台版本 {id="platformVersions"}

{id="platformVersions"}

请注意，这里没有 `YY0`。
在 `YYYY.R` 版本号方案中，`R` 部分从 1 开始。

<include from="snippets.topic" element-id="gradlePluginVersion"/>

_早期访问计划_（EAP）的即将发布版本已可在 [此处](https://eap.jetbrains.com) 获取。

| IntelliJ 平台版本 | 分支                    | Java 版本 |
|---------------------------|---------------------------|--------------|
| 2026.3                    | [263](%gh-ic-263-master%) | 25           |
| 2026.2                    | [262](%gh-ic-262-master%) | **25**       |
| 2026.1                    | [261](%gh-ic-261-master%) | 21           |
| 2025.3                    | [253](%gh-ic-253-master%) | 21           |
| 2025.2                    | [252](%gh-ic-252-master%) | 21           |
| 2025.1                    | [251](%gh-ic-251-master%) | 21           |

#### 早期版本 {id="earlier-versions"}

{collapsible="true"}

| IntelliJ 平台版本 | 分支                    | Java 版本                                                                                            |
|---------------------------|---------------------------|---------------------------------------------------------------------------------------------------------|
| 2024.3                    | [243](%gh-ic-243-master%) | 21                                                                                                      |
| 2024.2                    | [242](%gh-ic-242-master%) | **21**                                                                                                  |
| 2024.1                    | [241](%gh-ic-241-master%) | 17                                                                                                      |
| 2023.3                    | [233](%gh-ic-233-master%) | 17                                                                                                      |
| 2023.2                    | [232](%gh-ic-232-master%) | 17                                                                                                      |
| 2023.1                    | [231](%gh-ic-231-master%) | 17                                                                                                      |
| 2022.3                    | [223](%gh-ic-223-master%) | **17** ([博客文章](https://blog.jetbrains.com/platform/2022/08/intellij-project-migrates-to-java-17/)) |
| 2022.2                    | [222](%gh-ic-222-master%) | 11                                                                                                      |
| 2022.1                    | [221](%gh-ic-221-master%) | 11                                                                                                      |
| 2021.3                    | [213](%gh-ic-213-master%) | 11                                                                                                      |
| 2021.2                    | [212](%gh-ic-212-master%) | 11                                                                                                      |
| 2021.1                    | [211](%gh-ic-211-master%) | 11                                                                                                      |
| 2020.3                    | [203](%gh-ic-203-master%) | **11** ([博客文章](https://blog.jetbrains.com/platform/2020/09/intellij-project-migrates-to-java-11/)) |
| 2020.2                    | [202](%gh-ic-202-master%) | 8                                                                                                       |
| 2020.1                    | [201](%gh-ic-201-master%) | 8                                                                                                       |
