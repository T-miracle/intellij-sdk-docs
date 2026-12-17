<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PhpStorm 插件开发

<link-summary>开发 PhpStorm 插件的简介。</link-summary>

<var name="productID" value="phpstorm"/>
<var name="marketplaceProductID" value="phpstorm"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

[PhpStorm](https://www.jetbrains.com/phpstorm/) 是基于 IntelliJ 平台的产品。
面向 PhpStorm 的插件项目可以使用 [IntelliJ IDEA](idea.md) 开发。

参阅：

* [](plugin_alternatives.md#phpstorm-advanced-metadata)
* [](php_open_api.md)
* [](existing_plugins.md)

## PhpStorm 插件设置 {id="phpstorm-plugin-setup"}

### Gradle 构建脚本 {id="gradle-build-script"}

#### IntelliJ Platform Gradle Plugin (2.x)

使用 [`phpstorm()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

需要对内置的 `com.jetbrains.php` 插件添加依赖项时，必须使用 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具。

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
    phpstorm("<versionNumber>")
    bundledPlugin("com.jetbrains.php")
  }
}
```

#### Gradle IntelliJ Plugin (1.x)

{collapsible="true" default-state="collapsed"}

<primary-label ref="Obsolete"/>

<include from="tools_gradle_intellij_plugin.md" element-id="gradlePluginObsolete"/>

<tabs>

<tab title="PhpStorm IDE">

针对 PhpStorm IDE 的配置遵循 [使用产品特定属性配置插件项目](dev_alternate_products.md#using-a-product-specific-attribute) 中描述的方法。

配置 IntelliJ 平台类型 `PS` 的功能是在 [](tools_gradle_intellij_plugin.md) 1.8.0 中引入的。
仅支持 PhpStorm 2022.2 及更高版本。

下表总结了在插件项目 Gradle 构建脚本中需要设置的 Gradle IntelliJ Plugin 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。

| `gradle-intellij-plugin` 属性                                               | 属性值                                                         |
|----------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)       | `PS` 用于 PhpStorm。                                                      |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) | 设置为目标 `PS` 版本（仅支持 2022.2 及以上版本）。 |

</tab>

<tab title="PHP 插件">

针对 2022.2 之前版本的 PhpStorm 插件是使用 IntelliJ IDEA 的终极版开发的。
开发 PhpStorm 插件时必须使用包含 PHP 插件的 IntelliJ IDEA，因为 PHP 插件与 IntelliJ IDEA 开源构建不兼容。
然而，这种 IntelliJ IDEA 终极版配置可能会意外使用在 PhpStorm 中不可用的 API。
推荐的最佳实践是使用 PhpStorm 进行测试。

配置基于 Gradle 的 PhpStorm 插件项目被用作 [使用 IntelliJ IDEA 产品属性配置插件项目](dev_alternate_products.md#using-the-intellij-idea-product-attribute) 部分的教程。
讨论了许多技术，例如根据目标版本的 PhpStorm 选择 IntelliJ IDEA Ultimate 的版本。

下表总结了在插件项目 Gradle 构建脚本中需要设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。
要查看这些属性在 PhpStorm 的 Gradle 构建脚本中如何体现，请参阅 [](dev_alternate_products.md#configuring-gradle-build-script-using-the-intellij-idea-product-attribute)。

| `gradle-intellij-plugin` 属性                                               | 属性值                                                                                                                                                                                                                 |
|----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)       | `IU` 用于 IntelliJ IDEA。所需的 PHP 插件与 IntelliJ IDEA 开源构建不兼容。                                                                                                                         |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) | 设置为与 PhpStorm 目标版本相同的 `IU` BRANCH.BUILD，即 例如`193.5233.102`。                                                                                                                                          |
| [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) | <p>`com.jetbrains.php:193.5233.102` 用于 PHP 插件。</p><p> 请参阅下方的 PHP 插件版本信息。</p>                                                                                                                 |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)           | <p>本地安装的 PhpStorm 目标版本路径。例如，在 macOS 上：</p><p><path>/Users/\$USERNAME\$/Library/Application Support/JetBrains/Toolbox/apps/PhpStorm/ch-0/193.5233.101/PhpStorm.app/Contents</path>。</p> |

PHP 插件版本被明确声明，因为它不包含在 IntelliJ IDEA Ultimate Edition 中。
选择与 [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) 兼容的 PHP 插件 [版本](https://plugins.jetbrains.com/plugin/6610-php/versions)。

</tab>

</tabs>

### plugin.xml

对 PHP 插件 API（`com.jetbrains.php`）的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明，如教程 [配置 plugin.xml](dev_alternate_products.md#configuring-pluginxml) 部分所示。

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
