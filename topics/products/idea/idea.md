<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# IntelliJ IDEA 插件开发

<link-summary>开发 IntelliJ IDEA 插件的简介。</link-summary>

<var name="productID" value="idea"/>
<var name="marketplaceProductID" value="idea"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

## IntelliJ IDEA 插件设置 {id="ideaPluginSetup"}

{id="ideaPluginSetup"}

### Gradle 构建脚本 {id="gradle-build-script"}

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">

使用 [`intellijIdea()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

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
    intellijIdea("<versionNumber>")
  }
}
```

</tab>
<tab title="Gradle IntelliJ Plugin（1.x）">

IntelliJ IDEA 插件项目的配置遵循 [使用 IntelliJ IDEA 产品属性配置插件项目](dev_alternate_products.md#using-the-intellij-idea-product-attribute) 中描述的方法。

| `gradle-intellij-plugin` 属性                                               | 属性值                   |
|----------------------------------------------------------------------------------|-----------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)       | `IU` 用于 [IntelliJ IDEA](idea.md) |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) | IDE 版本，例如 `2022.2`        |

</tab>
</tabs>

## 可用 API {id="available-api"}

请参阅 [](intellij_community_plugins_extension_point_list.md) 以获取内置插件提供的 API。

### IntelliJ IDEA 中的特定产品 API {id="product-specific-apis-in-intellij-idea"}

以下页面描述了在 IntelliJ IDEA 中可用的针对 API：

* [Spring API](spring_api.md)
* [Tomcat 集成](tomcat_integration.md)

## Java 插件 {id="java-plugin"}

<tldr>

**Java 插件扩展点**：[](intellij_community_plugins_extension_point_list.md#java-plugin)

</tldr>

使用插件 ID `com.intellij.java` 配置内置的 Java [插件依赖项](plugin_dependencies.md)。

[PSI 常用操作示例](psi_cookbook.md#java-specific) 列出了若干常见的 Java PSI 操作。

根据具体功能，插件也可针对 [](uast.md) 进行开发，以支持多种 JVM 语言，包括 Java 和 Kotlin。

### Java 测试框架 {id="java-test-framework"}

为使用现有测试基类，请添加来自 [](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType-Plugin) 的 `TestFrameworkType.Plugin.Java` 测试框架。

或者，显式指定 `com.jetbrains.intellij.java:java-test-framework:$VERSION$` 作为 `testImplementation` 依赖项（请参阅 [IntelliJ 平台构件仓库](intellij_artifacts.md#gradle-example-for-an-individual-module-from-the-intellij-platform)）。

## Kotlin 插件 {id="kotlin-plugin"}

<tldr>

**Kotlin 插件扩展点**：[](intellij_community_plugins_extension_point_list.md#kotlin-plugin)

</tldr>

使用插件 ID `org.jetbrains.kotlin` 配置内置的 Kotlin [插件依赖项](plugin_dependencies.md)。

[Kotlin PSI](https://kotlin.github.io/analysis-api/fundamentals.html#kotlin-psi) 解释了与 IntelliJ IDEAPSI之间的差异，并介绍了分析 API 作为与 Kotlin 代码交互的新推荐方式。

另请参阅 [UAST](uast.md) 以了解如何支持多种 JVM 语言，包括 Kotlin。

### 分析 API {id="analysis-api"}

> 分析 API 自2024.2版本起可用。

自 IntelliJ IDEA2025.1版本起，K2 Kotlin 模式默认启用。
为确保插件与最新的 IntelliJ IDEA 版本兼容，请迁移到分析 API，并声明与K2编译器的兼容性。

关于迁移的详细信息，请参阅 [从 K1 迁移](https://kotlin.github.io/analysis-api/migrating-from-k1.html)。

有关分析 API 的完整信息，请参阅 [Kotlin 分析 API 文档](https://kotlin.github.io/analysis-api/index_md.html)。

### 测试K1（K2）模式 {id="testing-k1-k2-mode"}

请参阅 [在 K1 中本地进行测试](https://kotlin.github.io/analysis-api/testing-in-k1-locally.html)。

### Kotlin 代码常见问题解答 {id="kotlin-code-faq"}

[如何缩短引用？](https://intellij-support.jetbrains.com/hc/en-us/community/posts/360010025120-Add-new-parameter-into-kotlin-data-class-from-IDEA-plugin?page=1#community_comment_360002950760)

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
