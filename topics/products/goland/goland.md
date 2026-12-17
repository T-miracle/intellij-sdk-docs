<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# GoLand 插件开发

<link-summary>开发 GoLand 插件的简介。</link-summary>

<var name="productID" value="go"/>
<var name="marketplaceProductID" value="go"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

[GoLand](https://www.jetbrains.com/go/) 是基于 IntelliJ 平台的产品。
可使用 [IntelliJ IDEA](idea.md) 开发 GoLand 的插件项目。

## GoLand 插件设置 {id="goland-plugin-setup"}

### Gradle 构建脚本 {id="gradle-build-script"}

#### IntelliJ Platform Gradle Plugin (2.x)

使用 [`goland()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

需要对内置的 `org.jetbrains.plugins.go` 插件添加依赖项时，必须使用 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具。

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
    goland("<versionNumber>")
    bundledPlugin("org.jetbrains.plugins.go")
  }
}
```

#### Gradle IntelliJ Plugin (1.x)

{collapsible="true" default-state="collapsed"}

<primary-label ref="Obsolete"/>

<include from="tools_gradle_intellij_plugin.md" element-id="gradlePluginObsolete"/>

<tabs>

<tab title="GoLand IDE">

针对 GoLand IDE 的配置遵循 [使用产品特定属性配置插件项目](dev_alternate_products.md#using-a-product-specific-attribute) 中描述的方法。

自 2020.2 版本起，可以在 Gradle 构建脚本中配置 `GO` 用于 `intellij.type`。
要使用 Go 语言 API，仅指定 `GO` 平台类型是不够的——必须额外添加对 `org.jetbrains.plugins.go` 插件的依赖。

<tabs>
<tab title="Kotlin">

```kotlin
intellij {
  version.set("2020.3")
  type.set("GO")

  // required if Go language API is needed:
  plugins.set(listOf("org.jetbrains.plugins.go"))
}
```

</tab>
<tab title="Groovy">

```groovy
intellij {
  version = '2020.3'
  type = 'GO'

  // required if Go language API is needed:
  plugins = ['org.jetbrains.plugins.go']
}
```

</tab>
</tabs>

</tab>

<tab title="使用插件">

GoLand 插件项目的配置遵循 [使用 IntelliJ IDEA 产品属性配置插件项目](dev_alternate_products.md#using-the-intellij-idea-product-attribute) 中描述的方法，以及 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml)。

下表总结了在插件项目 Gradle 构建脚本中需要设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。
要了解这些属性在 PhpStorm 的类似 Gradle 构建脚本中如何体现，请参阅 [](dev_alternate_products.md#configuring-gradle-build-script-using-the-intellij-idea-product-attribute)。

Go 插件版本被明确声明，因为其未内置在 IntelliJ IDEA Ultimate 版本中。
选择一个与 IntelliJ IDEA Ultimate 版本兼容的 [版本](https://plugins.jetbrains.com/plugin/9568-go/versions) Go 插件版本。

| Gradle IntelliJ Plugin 属性                                                 | 属性值                                                                                                                                                                                                          |
|----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)       | `IU` 用于 IntelliJ IDEA Ultimate。                                                                                                                     |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) | 设置为与 GoLand 目标版本相同的 `IU` BRANCH.BUILD，即 例如`193.5233.102`。                                                                                                                                     |
| [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) | <p>`org.jetbrains.plugins.go:193.5233.102.83` 用于 Go 插件。</p><p> 请参阅下文获取 Go 插件版本信息。</p>                                                                                                  |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)           | <p>本地安装的 GoLand 目标版本路径。例如，在 macOS 上：</p><p><path>/Users/\$USERNAME\$/Library/Application Support/JetBrains/Toolbox/apps/Goland/ch-0/193.5233.112/GoLand.app/Contents</path>。</p> |

</tab>

</tabs>

### plugin.xml

根据插件要求，<path>plugin.xml</path> 文件中需要以下 [`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 条目：

* `com.intellij.modules.platform` - 始终必需。
  详情请参阅 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml)。
* `org.jetbrains.plugins.go` - 如果插件中使用了 Go 插件 API，则必需。
* `com.intellij.modules.goland`（2020.2+）或 `com.intellij.modules.go`（2020.2 之前）- 如果插件仅针对 GoLand IDE，则必需。
  即使存在 Go 插件，该插件也不会在其他 IDE 中被加载。

### 面向除 GoLand 以外的 IDE {id="targeting-ides-other-than-goland"}

依赖于 `com.intellij.modules.goland` 可使插件仅安装在 GoLand IDE 中。
然而，Go 插件可以安装在 [IntelliJ IDEA Ultimate](https://www.jetbrains.com/idea/) 以及可能的其他 IDE 中。
为了使插件与 GoLand 及其他支持 Go 语言的 IDE 兼容，建议依赖：

* `org.jetbrains.plugins.go` - 插件仅在 Go 插件实际安装在运行中的 IDE 时才会被加载。
* `com.intellij.modules.go-capable` - 插件将在能够安装 Go 插件的 IDE 中被加载。
  注意，当该模块存在时，Go 插件并不一定需要实际安装。

## 可用的 GoLandAPI {id="available-goland-apis"}

> 请参阅 [](goland_extension_point_list.md) 以获取完整列表。
>
{style="note"}

使用 [从使用者的角度探索 API](plugin_compatibility.md#exploring-apis-as-a-consumer) 过程来识别库 <path>intellij-go-\$version\$.jar</path>，其中 `$version$` 对应 Go 插件的版本。
使用每个受支持版本的 GoLand 对插件进行测试。

## GoLand 测试框架 {id="goland-test-framework"}

请参阅 [该问题](https://github.com/JetBrains/intellij-platform-gradle-plugin/issues/477#issuecomment-845022914) 以获取所需的额外依赖配置。

## GoLand 的开源插件 {id="open-source-plugins-for-goland"}

在学习新 API 时，参考一些代表性项目会很有帮助：

* [Go 方法生成器](https://github.com/pkondratev/Intellij-go-method-generator)
* [Go 构建生成器](https://github.com/OddCN/go-builder-generator-idea-plugin)

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
