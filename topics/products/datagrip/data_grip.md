<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# DataGrip 插件开发

<link-summary>开发 DataGrip 插件的简介。</link-summary>

<var name="productID" value="datagrip"/>
<var name="marketplaceProductID" value="dbe"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

[DataGrip](https://www.jetbrains.com/datagrip/) 是基于 IntelliJ 平台的产品。
面向 DataGrip 的插件项目可以使用 [IntelliJ IDEA](idea.md) 开发。

## DataGrip 插件设置 {id="datagrip-plugin-setup"}

### Gradle 构建脚本 {id="gradle-build-script"}

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">


使用 [`datagrip()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

需要对内置的 `com.intellij.database` 插件添加依赖项时，必须使用 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具。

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
    datagrip("<versionNumber>")
    bundledPlugin("com.intellij.database")
  }
}
```

</tab>

<tab title="Gradle IntelliJ Plugin（1.x）">

DataGrip 插件项目的配置遵循 [使用 IntelliJ IDEA 产品属性配置插件项目](dev_alternate_products.md#using-the-intellij-idea-product-attribute) 中描述的方法，以及 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml)。

下表总结了在插件项目 Gradle 构建脚本中需要设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。
要了解这些属性在 PhpStorm 的类似 Gradle 构建脚本中如何体现，请参阅 [](dev_alternate_products.md#configuring-gradle-build-script-using-the-intellij-idea-product-attribute)。

| `gradle-intellij-plugin` 属性                                               | 属性值                                                                                                                                                                                                                  |
|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)       | <p>`IU` 适用于 IntelliJ IDEA Ultimate。</p><p>_`IC` 与必需的 `DatabaseTools` 插件不兼容。</p>                                                                                                                   |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) | `2019.3` 应设置为与 DataGrip 目标版本相同，该版本由 `runIde.ideDir` 设置。                                                                                                                                      |
| [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) | `DatabaseTools` 对内置 `DatabaseTools` 插件的依赖。                                                                                                                                                                |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)           | <p>本地安装的 DataGrip 目标版本路径。例如，对于 macOS：</p><p><path>/Users/\$USERNAME\$/Library/Application Support/JetBrains/Toolbox/apps/datagrip/ch-0/193.5233.139/DataGrip.app/Contents</path>。</p> |

</tab>
</tabs>

### plugin.xml

对 DataGrip API 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明。
如 [功能专用模块](plugin_compatibility.md#modules-specific-to-functionality) 表所示，[`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 标签必须声明 `com.intellij.database`。

注意，DataGrip 插件还必须声明对 `com.intellij.modules.platform` 的依赖，因为 `com.intellij.database` 不被视为模块。
因此，如果没有 `com.intellij.modules.platform` 声明，该插件将被假定为 [旧版插件](plugin_compatibility.md#declaring-plugin-dependencies)，且不会在 DataGrip 中加载。

## 可用的 DataGripAPI {id="available-datagrip-apis"}

> 请参阅 [](data_grip_extension_point_list.md) 以获取完整列表。
>
{style="note"}

使用 [从使用者的角度探索 API](plugin_compatibility.md#exploring-apis-as-a-consumer) 流程来识别 `DatabaseTools` 中的库。
使用每个受支持版本的 DataGrip 对插件进行测试。

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
