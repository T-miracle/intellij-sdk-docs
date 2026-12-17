<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# PyCharm 插件开发

<link-summary>开发 PyCharm 插件的简介。</link-summary>

<var name="productID" value="pycharm"/>
<var name="marketplaceProductID" value="pycharm_ce"/>
<include from="snippets.topic" element-id="jetbrainsIDE_TLDR"/>

[PyCharm](https://www.jetbrains.com/pycharm/) 是基于 IntelliJ 平台的产品。
可使用 [IntelliJ IDEA](idea.md) 开发 PyCharm 的插件项目。

## PyCharm 插件设置 {id="pycharm-plugin-setup"}

### Gradle 构建脚本 {id="gradle-build-script"}

<tabs>
<tab title="IntelliJ Platform Gradle Plugin（2.x）">

使用 [`pycharm()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md) 定义依赖项，请参阅本页顶部的 _Versions_ 链接以获取所有可用版本。
如需使用本地安装，请参阅 [](tools_intellij_platform_gradle_plugin.md#dependenciesLocalPlatform)。

必须通过 [`bundledPlugin()`](tools_intellij_platform_gradle_plugin_dependencies_extension.md#plugins) 辅助工具添加对匹配的内置 `PythonCore`/`Pythonid` 插件的依赖（参阅下文 [](#python-plugins)）。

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
    pycharm("<versionNumber>")
    bundledPlugin("PythonCore")
  }
}
```

</tab>

<tab title="Gradle IntelliJ Plugin（1.x）">

PyCharm 插件项目的配置遵循 [使用产品特定属性配置插件项目](dev_alternate_products.md#using-a-product-specific-attribute) 中描述的方法，以及 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml)。
下表总结了在 Gradle 构建脚本中需要设置的 [](tools_gradle_intellij_plugin.md) 属性。
点击表中 *属性* 列中的条目，可跳转至该属性的文档。

| `gradle-intellij-plugin` 属性                                                               | 属性值                                                                |
|--------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`intellij.type`](tools_gradle_intellij_plugin.md#intellij-extension-type)                       | `PC` 适用于 PyCharm 社区版 <br/>`PY` 适用于 PyCharm 专业版   |
| [`intellij.version`](tools_gradle_intellij_plugin.md#intellij-extension-version)                 | 设置为目标的 `PC` 或 `PY` 版本。                                      |
| [`intellij.plugins`](tools_gradle_intellij_plugin.md#intellij-extension-plugins)                 | 请参阅 [](#python-plugins)。                                                       |
| [`intellij.downloadSources`](tools_gradle_intellij_plugin.md#intellij-extension-downloadsources) | `false` 是必需的，因为没有公开的源代码可用。                |
| [`runIde.ideDir`](tools_gradle_intellij_plugin.md#tasks-runide-idedir)                           | 无需声明；开发实例将自动匹配 `intellij.type`。 |

</tab>
</tabs>

### plugin.xml

对 PyCharm API 的依赖必须在 <path>[plugin.xml](plugin_configuration_file.md)</path> 文件中声明。
如 [配置 plugin.xml 文件](dev_alternate_products.md#configuring-pluginxml) 所述，[`<depends>`](plugin_configuration_file.md#idea-plugin__depends) 标签必须声明 `com.intellij.modules.python`。

### Python 插件 {id="python-plugins"}

| 插件                                                                                         | 插件 ID    | API                              |
|------------------------------------------------------------------------------------------------|--------------|----------------------------------|
| [Python 社区版](https://plugins.jetbrains.com/plugin/7322-python-community-edition) | `PythonCore` | PyCharm 社区版（`PC`） |
| [Python](https://plugins.jetbrains.com/plugin/631-python)                                      | `Pythonid`   | PyCharm(`PY`)                    |

#### Python 插件 2024.2 {id="python242"}

{id="python242"}

<primary-label ref="2024.2"/>

当使用 `Pythonid` 中的功能时，现在需要同时依赖于 `PythonCore` 和 `Pythonid`。

## 可用的 PyCharmAPI {id="available-pycharm-apis"}

参阅 [](intellij_community_plugins_extension_point_list.md) 有关 PyCharm 的说明。

## 其他文章和资源 {id="additional-articles-and-resources"}

* [视频回放：“PyCharm 插件的实时开发”由 Joachim Ansorg 演示](https://blog.jetbrains.com/pycharm/2019/01/webinar-recording-live-development-of-a-pycharm-plugin-with-joachim-ansorg/)

## PyCharm 的开源插件 {id="open-source-plugins-for-pycharm"}

在学习新的开发配置时，拥有参考项目会很有帮助：

* [支持 Flake8](https://github.com/jansorg/pycharm-flake8) 增加了对 flake8 的 `# noqa` 注释在 PyCharm 中的支持。

## 获取帮助 {id="getting-help"}

<include from="snippets.topic" element-id="implementationSupport"></include>
