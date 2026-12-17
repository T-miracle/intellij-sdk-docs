<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# WebStorm 插件开发

<link-summary>开发 WebStorm 插件的简介。</link-summary>

<var name="productID" value="webstorm"/>
<var name="marketplaceProductID" value="webstorm"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

[WebStorm](https://www.jetbrains.com/webstorm/) 是基于 IntelliJ 平台的产品。
可使用 [IntelliJ IDEA](idea.md) 开发 WebStorm 的插件项目。

> WebStorm 适用于非商业用途

> 请参考 [为 WebStorm 编写插件——面向 JavaScript 开发者的教程](learning_resources.md#articles) 博客系列文章开始学习
> 并观看 [如何为 JetBrains IDE 编写插件（Analog.js 示例）](learning_resources.md#webinars) 网络研讨会。
>
{style="note"}

## WebStorm 插件设置 {id="webstorm-plugin-setup"}

### Gradle 构建脚本 {id="gradle-build-script"}

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">

使用 [`webstorm()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

需要对内置的 `JavaScript` 插件添加依赖项时，必须使用 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具。

最小 <path>build.gradle.kts</path> 配置：

```kotlin
repositories {
  mavenCentral()
  intellijPlatform {
    defaultRepositories()
  }
}

dependencies {
  intellijPlatform {
    webstorm("<versionNumber>")
    bundledPlugin("JavaScript")
  }
}
```

</tab>

<tab title="Gradle IntelliJ Plugin（1.x）">

WebStorm 插件项目的配置方法遵循 [使用 IntelliJ IDEA 产品属性配置插件项目](dev_alternate_products.md#using-the-intellij-idea-product-attribute) 和 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml) 中关于 PhpStorm 的说明。

下表总结了在插件项目 Gradle 构建脚本中需要设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。
要了解这些属性在 PhpStorm 的类似 Gradle 构建脚本中如何体现，请参阅 [](dev_alternate_products.md#configuring-gradle-build-script-using-the-intellij-idea-product-attribute)。

| `gradle-intellij-plugin` 属性                                               | 属性值                                                                                                                                                                                                                 |
|----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)       | `IU` 用于 [](idea.md)。                                                                                                                                                                                                           |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) | `192.7142.36` 设置为与 BRANCH.BUILD 相同的 WebStorm 目标版本。                                                                                                                                                      |
| [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) | 依赖于 `JavaScript` 插件。                                                                                                                                                                                          |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)           | <p>本地安装的 WebStorm 目标版本路径。例如，对于 macOS：</p><p><path>/Users/\$USERNAME\$/Library/Application Support/JetBrains/Toolbox/apps/WebStorm/ch-0/192.7142.35/WebStorm.app/Contents</path>。</p> |

</tab>
</tabs>

### plugin.xml

对 WebStorm API 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明。
如 [功能专用模块](plugin_compatibility.md#modules-specific-to-functionality) 表中所述，[`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 标签必须声明 `JavaScript`。

注意，对于 WebStorm，<path>plugin.xml</path> 文件也必须声明对 `com.intellij.modules.platform` 的依赖，因为 `JavaScript` 不被视为模块。
否则，该插件将被假定为 [旧版插件](plugin_compatibility.md#declaring-plugin-dependencies)，且不会在 WebStorm 中加载。

## 可用的 WebStormAPI {id="available-webstorm-apis"}

> 请参阅 [](webstorm_extension_point_list.md) 以获取完整列表。
>
{style="note"}

请参阅 [从使用者的角度探索 API](plugin_compatibility.md#exploring-apis-as-a-consumer)。
使用每个受支持版本的 WebStorm 对插件进行测试。

### JavaScript 测试框架 {id="javascript-test-framework"}

<primary-label ref="2020.3"/>

为使用现有测试基类，请添加来自 [](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType-Plugin) 的 `TestFrameworkType.Plugin.JavaScript` 测试框架。

或者，显式指定 `com.jetbrains.intellij.javascript:javascript-test-framework:$VERSION$` 作为 `testImplementation` 依赖项（请参阅 [IntelliJ 平台构件仓库](intellij_artifacts.md#gradle-example-for-an-individual-module-from-the-intellij-platform)）。

## WebStorm 的开源插件 {id="open-source-plugins-for-webstorm"}

在学习新插件开发时，参考一些代表性项目会很有帮助：

* [Vue.js](%gh-ij-plugins%/vuejs)
* [JS 工具箱](https://github.com/andresdominguez/jsToolbox)
* [deep-js-completion](https://github.com/klesun/deep-js-completion)
* [TypeScript 的运行配置](https://github.com/bluelovers/idea-run-typescript)

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
