<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# RubyMine 插件开发

<link-summary>开发 RubyMine 插件的简介。</link-summary>

<var name="productID" value="ruby"/>
<var name="marketplaceProductID" value="ruby"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

[RubyMine](https://www.jetbrains.com/ruby/) 是基于 IntelliJ 平台的产品。
可使用 [IntelliJ IDEA](idea.md) 开发 RubyMine 的插件项目。

## RubyMine 插件设置 {id="rubymine-plugin-setup"}

### Gradle 构建脚本 {id="gradle-build-script"}

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">

使用 [`rubymine()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

需要对内置的 `org.jetbrains.plugins.ruby` 插件添加依赖项时，必须使用 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具。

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
    rubymine("<versionNumber>")
    bundledPlugin("org.jetbrains.plugins.ruby")
  }
}
```

</tab>

<tab title="Gradle IntelliJ Plugin（1.x）">

RubyMine 插件项目的配置方法遵循 [](dev_alternate_products.md#using-the-intellij-idea-product-attribute) 和 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml) 中描述的方法。

下表总结了在 Gradle 构建脚本中为 RubyMine 插件项目设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。
要了解这些属性在 PhpStorm 的类似 Gradle 构建脚本中如何体现，请参阅 [](dev_alternate_products.md#configuring-gradle-build-script-using-the-intellij-idea-product-attribute)。

| `gradle-intellij-plugin` 属性                                               | 属性值                                                                                                                                                                                                                |
|----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)       | `IU` 用于 IntelliJ IDEA Ultimate。                                                                                                                                                                                               |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version) | 设置为与 RubyMine 目标版本相同的 `IU` BRANCH.BUILD，即 例如`192.7142.36`。                                                                                                                                          |
| [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins) | <p>`org.jetbrains.plugins.ruby:2019.2.20191029` 用于 Ruby 插件。</p><p> 请参阅下方关于 Ruby 插件版本信息的内容。</p>                                                                                                  |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)           | <p>本地安装的 RubyMine 目标版本路径。例如，在 macOS 上：</p><p><path>/Users/\$USERNAME\$/Library/Application Support/JetBrains/Toolbox/apps/RubyMine/ch-0/192.7142.37/RubyMine.app/Contents</path>。</p> |

所需的 `org.jetbrains.plugins.ruby` 插件与 IntelliJ IDEA 开源构建不兼容，但与 IntelliJ IDEA（`IU`）兼容。
产品兼容性由 Ruby 插件 [版本页面](https://plugins.jetbrains.com/plugin/1293-ruby/versions) 决定。
Ruby 插件未内置在 `IU` 中，因此必须显式声明 Ruby 插件版本以支持目标 RubyMine（和 `IU`）BRANCH.BUILD 版本。
正确的 Ruby 插件版本也由 Ruby 插件版本页面确定。

</tab>
</tabs>

### plugin.xml

对 Ruby 插件 API 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明。
如 [功能专用模块](plugin_compatibility.md#modules-specific-to-functionality) 表中所述，[`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 标签必须包含 `com.intellij.modules.ruby`。

## 可用的 RubyMineAPI {id="available-rubymine-apis"}

> 请参阅 [](rubymine_extension_point_list.md) 以获取完整列表。
>
{style="note"}

使用 [从使用者的角度探索 API](plugin_compatibility.md#exploring-apis-as-a-consumer) 流程来识别库 <path>ruby.jar</path>。
使用每个受支持版本的 RubyMine 对插件进行测试。

### RubyMine 测试框架 {id="rubymine-test-framework"}

为使用现有测试基类，请添加来自 [](tools_intellij_platform_gradle_plugin_types.md#TestFrameworkType-Plugin) 的 `TestFrameworkType.Plugin.Ruby` 测试框架。

或者，显式指定 `com.jetbrains.intellij.idea:ruby-test-framework:$VERSION$` 作为 `testImplementation` 依赖项（请参阅 [IntelliJ 平台构件仓库](intellij_artifacts.md#gradle-example-for-an-individual-module-from-the-intellij-platform)）。

## RubyMine 的开源插件 {id="open-source-plugins-for-rubymine"}

在学习新 API 时，参考一些代表性项目会很有帮助：

* [Ruby-Doc-Adder](https://github.com/aristotll/RubyDocAdder)
* [Ruby 动态代码洞察](https://github.com/JetBrains/ruby-type-inference)
* [Railways](https://github.com/basgren/railways)

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
