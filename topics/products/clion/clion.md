<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# CLion 插件开发

<link-summary>CLion 插件开发入门。</link-summary>

<var name="productID" value="clion"/>
<var name="marketplaceProductID" value="clion"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

[CLion](https://www.jetbrains.com/clion/) 是基于 IntelliJ 平台的产品。
CLion 的插件项目可使用 [IntelliJ IDEA](idea.md) 进行开发。

> CLion 对非商业用途免费

> 自 CLion 2025.3 版本起，CLion Nova — 基于 ReSharperC++ 引擎的 C/C++ 语言引擎 — 默认启用。
> 自 CLion 2026.2 版本起，之前的 _Classic_ 引擎不再随 IDE 分发包内置。
> 如果插件使用了经典 C/C++ 语言 API（`OCFileType`、`OCLanguage`、`OCFile` 及其他 `com.jetbrains.cidr.lang` 类），请参阅 [C/C++ 语言引擎：Nova 和经典引擎](#language-engine) 以获取必要的变更。
>
{style="warning"}

## CLion 插件设置 {id="clion-plugin-setup"}

### Gradle 构建脚本 {id="gradle-build-script"}

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">

使用 [`clion()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

需要对内置的 `com.intellij.clion` 插件添加依赖项时，必须使用 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具。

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
    clion("<versionNumber>")
    bundledPlugin("com.intellij.clion")
  }
}
```

</tab>

<tab title="Gradle IntelliJ Plugin（1.x）">

> 针对 2020.3 版本时，请参阅此 [迁移指南](https://blog.jetbrains.com/clion/2020/12/migration-guide-for-plugins-2020-3/)。
>
{style="warning"}

CLion 插件项目的配置遵循 [使用产品特定属性配置插件项目](dev_alternate_products.md#using-a-product-specific-attribute) 和 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml) 中描述的方法。

下表总结了在插件项目 Gradle 构建脚本中需要设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。

| `gradle-intellij-plugin` 属性                                                               | 属性值                                                                |
|--------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)                       | `CL` 适用于产品 CLion。                                                    |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version)                 | 设置为目标 CLion 版本，例如`2019.3.1`。                            |
| [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins)                 | 无需特定声明。                                             |
| [`intellij.downloadSources`](tools_gradle_intellij_plugin.md#intellij-extension-downloadsources) | `false` 是必需的，因为没有公开的源代码可用。                |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)                           | 无需声明；开发实例将自动匹配 `intellij.type`。 |

</tab>
</tabs>

### plugin.xml

对 CLion API 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明。
如 [功能专用模块](plugin_compatibility.md#modules-specific-to-functionality) 表中所述，[`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 标签必须声明 `com.intellij.modules.clion` 模块依赖。
或在仅针对 2020.3 及更高版本时使用 `com.intellij.clion` 插件依赖。

## C/C++ 语言引擎：Nova 和经典引擎 {id="language-engine"}

CLion 提供了两个 C/C++ 语言引擎：

* **Nova** – 基于 ReSharper C++ 引擎的当前引擎。
  自 CLion 2025.3 起默认启用，并且自 CLion 2026.2 起成为 IDE 内唯一捆绑的引擎。
* **Classic** – 原始的 IDE 内部引擎，依赖于 `com.intellij.cidr.lang` 插件和 `com.jetbrains.cidr.lang` API。
  自 CLion 2026.2 起不再捆绑，仅作为独立的 JetBrains Marketplace 插件分发。

> **Classic C/C++ 引擎已被弃用。**
> Nova 为默认引擎，两者互斥，因此基于 Classic 的插件仅适用于用户切换回 Classic 的情况。
> 新插件应针对 Nova API 进行开发，并迁移现有插件——否则其用户仍被锁定在 Classic 上。
>
{style="warning"}

### 使用 Classic C/C++ 语言 API {id="using-the-classic-cc-language-apis"}

经典的 C/C++ 语言支持 — 包括 `OCFileType`、`OCLanguage`、`OCFile` 以及 `com.jetbrains.cidr.lang` 包中的其余内容 — 可在 [通过经典引擎实现 C/C++ 语言支持](https://plugins.jetbrains.com/plugin/32355-c-c--language-support-via-classic-engine) 插件（ID `com.intellij.cidr.lang`）中获得。

由于该插件不再内置，需使用 [`plugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#non-bundled-plugin) 函数声明对其市场版本的依赖：

```kotlin

dependencies {
  intellijPlatform {
    clion("<versionNumber>")
    bundledPlugin("com.intellij.clion")

    // C/C++ Language Support via Classic Engine (unbundled since 2026.2)
    plugin("com.intellij.cidr.lang", "<pluginVersion>")
  }
}
```

> 可使用 [`compatiblePlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#compatible-plugins) 辅助工具来自动解析与目标 CLion 兼容的版本。
>
{style="tip"}

<path>[plugin.xml](plugin_configuration_file.md)</path> 文件中的 `com.intellij.modules.cidr.lang` 模块依赖保持不变：

```xml
<depends>com.intellij.modules.cidr.lang</depends>
```

### 迁移到 Nova {id="migrating-to-nova"}

Nova 使用位于 `com.jetbrains.rider.cpp.fileType` 包中的不同类来表示 C/C++ 文件：

| 经典版（`com.jetbrains.cidr.lang`） | Nova 版（`com.jetbrains.rider.cpp.fileType`） |
|-------------------------------------|-------------------------------------------|
| `OCFileType`                        | `CppFileType`                             |
| `OCLanguage`                        | `CppLanguage`                             |
| `psi.OCFile`                        | `psi.CppFile`                             |

Nova 在独立的后端进程中执行 C/C++ 代码分析，并不暴露前端 PSI 模型。
除了上述文件类型和语言（以及通过 `com.jetbrains.rider.cpp.fileType.psi.CppElement` 进行的基本遍历）之外，经典前端 API 无任何替代方案，包括：

* PSI 元素 — `com.jetbrains.cidr.lang.psi.OCFile`、`com.jetbrains.cidr.lang.psi.OCIncludeDirective`、`com.jetbrains.cidr.lang.psi.OCPragma` 以及 `com.jetbrains.cidr.lang.psi` 包中的其余部分
* symbols — `com.jetbrains.cidr.lang.symbols` 包
* 类型 — `com.jetbrains.cidr.lang.types.OCType`
* 解析与引用 — `com.jetbrains.cidr.lang.resolve` 包

> 依赖这些 API 的插件无法完全迁移到 Nova。
> 如果需要这些 API，请继续依赖 [通过经典引擎实现 C/C++ 语言支持](https://plugins.jetbrains.com/plugin/32355-c-c--language-support-via-classic-engine) 插件。
>
{style="note"}

如果插件目前尚无法迁移到 CLion Nova，请关注并投票支持 [CPP-36085](https://youtrack.jetbrains.com/issue/CPP-36085) 以跟踪经典插件向 Nova 迁移的改进。

## CLion 可用 API {id="available-clion-apis"}

> 请参阅 [](clion_extension_point_list.md) 以获取完整列表。
>
{style="note"}

使用 [从使用者的角度探索 API](plugin_compatibility.md#exploring-apis-as-a-consumer) 流程来识别外部库 `Gradle:com.jetbrains:clion:<version>` 下的 JAR 文件。
使用所有受支持的 CLion 版本对插件进行测试。

## CLion 开源插件 {id="open-source-plugins-for-clion"}

在学习新 API 时，参考一些代表性项目会很有帮助：

* [C/C++ 覆盖率](https://github.com/zero9178/C-Cpp-Coverage-for-CLion)
* [C/C++ 单文件执行](https://github.com/corochann/SingleFileExecutionPlugin)

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
