<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# AppCode 插件开发

<primary-label ref="Deprecated"/>

<link-summary>开发 AppCode 插件的简介。</link-summary>

<var name="productID" value="objc"/>
<var name="marketplaceProductID" value="appcode"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

面向 [AppCode](https://www.jetbrains.com/objc/) 的插件项目可使用 IntelliJ IDEA 开发，配合 [](tools_gradle_intellij_plugin.md)。

<snippet id="appCodeSunset">

> 自 AppCode 2022.3 版本发布后，JetBrains 将逐步停止该产品的支持。
> 请参阅此 [博客文章](https://blog.jetbrains.com/appcode/2022/12/appcode-2022-3-release-and-end-of-sales-and-support/) 以获取详细信息。
>
{style="warning"}

</snippet>

## 配置目标为 AppCode 的插件项目 {id="configuring-plugin-projects-targeting-appcode"}

> 针对 2020.3 版本，请参阅 [迁移指南](https://blog.jetbrains.com/clion/2020/12/migration-guide-for-plugins-2020-3/)。
>
{style="warning"}

AppCode 插件项目的 Gradle 配置不使用产品特定属性或 IntelliJ IDEA 属性。
取而代之，配置 AppCode 插件项目以使用 [`intellij.localPath`](tools_gradle_intellij_plugin.md#intellij-extension-localpath) 属性。

> AppCode 插件开发需要在本地安装 AppCode。
>
{style="note"}

下表总结了在插件项目 Gradle 构建脚本中需要设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。

| `gradle-intellij-plugin` 属性                                                   | 属性值                                                                                                                                                                                                              |
|--------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`intellij.localPath`](tools_gradle_intellij_plugin.md#intellij-extension-localpath) | <p>本地安装的 AppCode 目标版本路径。例如，对于 macOS：</p><p><path>/Users/\$USERNAME\$/Library/Application Support/JetBrains/Toolbox/apps/AppCode/ch-0/193.5662.55/AppCode.app/Contents</path>。</p> |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)               | <p>本地安装的 AppCode 目标版本路径。例如，对于 macOS：</p><p><path>/Users/\$USERNAME\$/Library/Application Support/JetBrains/Toolbox/apps/AppCode/ch-0/193.5662.55/AppCode.app/Contents</path>。</p> |

对 AppCode API 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明。
如 [功能专用模块](plugin_compatibility.md#modules-specific-to-functionality) 表所述，[`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 标签必须声明 `com.intellij.modules.appcode` 模块依赖，或 `com.intellij.appcode` 插件依赖，以支持仅针对 2020.3 及更高版本的插件。

## 可用的 AppCodeAPI {id="available-appcode-apis"}

> 请参阅 [](appcode_extension_point_list.md) 以获取完整列表。
>
{style="note"}

使用 [从使用者的角度探索 API](plugin_compatibility.md#exploring-apis-as-a-consumer) 流程来识别 AppCode 中的库。
使用每个受支持版本的 AppCode 对插件进行测试。
